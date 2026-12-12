"""文件存储层。

不用数据库，理由见 CLAUDE.md：蔡蔡要能直接打开看，要好备份，
要能被 Claude Code 直接 grep 和读取。

布局：
    data/raw/YYYY-MM-DD.jsonl   当日原始抓取，只追加
    data/pool/<slug>.md         产品档案，frontmatter 存结构化数据，正文留给人写
    data/analysis/<slug>.md     分析结果
    data/reports/YYYY-MM-DD.md  每日简报
    data/brief-progress/*.yaml  未完成日报的批次断点，成功后删除
"""

from __future__ import annotations

import json
import os
import re
import tempfile
from datetime import date
from pathlib import Path
from typing import Any, Iterable, Iterator

import yaml

from .models import (
    DiscoveryEvent,
    Evidence,
    MarketObservation,
    Product,
    RawItem,
    ReqReview,
    Sighting,
    local_day,
    today,
)

# Prefer the native safe parser for tens of thousands of records on each build.
_SAFE_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def _load_yaml(text: str) -> Any:
    return yaml.load(text, Loader=_SAFE_LOADER)


# 正文分隔标记。这一行以下是自由区，机器写入时永不覆盖。
NOTES_MARKER = "## 笔记"
_FRONTMATTER_DELIMITER = re.compile(r"^---\s*$", re.MULTILINE)


def project_root() -> Path:
    """项目根目录。允许用 XOCTO_HOME 覆盖，方便测试和迁移。"""
    env = os.environ.get("XOCTO_HOME")
    if env:
        return Path(env).expanduser().resolve()
    # store.py -> xocto -> src -> 项目根
    return Path(__file__).resolve().parents[2]


class Store:
    """所有落盘操作的唯一入口。"""

    def __init__(self, root: Path | None = None) -> None:
        self.root = root or project_root()
        self.data_dir = self.root / "data"
        self.raw_dir = self.data_dir / "raw"
        self.pool_dir = self.data_dir / "pool"
        self.analysis_dir = self.data_dir / "analysis"
        self.reports_dir = self.data_dir / "reports"
        # 机会流的结构化层。保留产品池兼容层，逐步从单一 Product 档案迁出。
        self.events_dir = self.data_dir / "events"
        self.evidence_dir = self.data_dir / "evidence"
        self.markets_dir = self.data_dir / "markets"
        self.reviews_dir = self.data_dir / "reviews"
        self.brief_progress_dir = self.data_dir / "brief-progress"
        # 案例管线（CASE_PIPELINE_SPEC.md）：独立于产品池的真实生意案例档案。
        self.casestudies_dir = self.data_dir / "casestudies"
        self.config_dir = self.root / "config"

    def ensure_dirs(self) -> None:
        for d in (
            self.raw_dir, self.pool_dir, self.analysis_dir, self.reports_dir,
            self.events_dir, self.evidence_dir, self.markets_dir, self.reviews_dir,
            self.brief_progress_dir, self.casestudies_dir,
        ):
            d.mkdir(parents=True, exist_ok=True)

    # ---------- 原始层 ----------

    def raw_path(self, day: date | None = None) -> Path:
        day = day or today()
        return self.raw_dir / f"{day.isoformat()}.jsonl"

    def read_raw(self, day: date | None = None) -> list[RawItem]:
        """读某天的原始记录。文件不存在返回空列表，损坏的行跳过不中断。"""
        path = self.raw_path(day)
        if not path.exists():
            return []

        items: list[RawItem] = []
        with path.open("r", encoding="utf-8") as fh:
            for lineno, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    items.append(RawItem.from_dict(json.loads(line)))
                except (json.JSONDecodeError, KeyError) as exc:
                    print(f"  ! 跳过损坏的记录 {path.name}:{lineno} — {exc}")
        return items

    def append_raw(
        self, items: Iterable[RawItem], day: date | None = None, *, overwrite: bool = False
    ) -> int:
        """追加原始记录，按 source+external_id 幂等。

        返回实际写入的条数。同一天重复跑，已存在的记录不会重复写入。

        overwrite=True 时整份重写当天存档 —— 只在改了解析逻辑、需要用
        新代码重新解析当天数据时用。这会丢掉当天已存但本次没抓到的记录。
        """
        path = self.raw_path(day)
        path.parent.mkdir(parents=True, exist_ok=True)

        if overwrite:
            rows = list(items)
            body = "".join(
                json.dumps(item.to_dict(), ensure_ascii=False) + "\n" for item in rows
            )
            _atomic_write(path, body)
            return len(rows)

        existing_keys = {item.key for item in self.read_raw(day)}
        new_items = [item for item in items if item.key not in existing_keys]
        if not new_items:
            return 0

        with path.open("a", encoding="utf-8") as fh:
            for item in new_items:
                fh.write(json.dumps(item.to_dict(), ensure_ascii=False) + "\n")
        return len(new_items)

    def raw_days(self) -> list[date]:
        """已有原始数据的日期，升序。"""
        days: list[date] = []
        for path in self.raw_dir.glob("*.jsonl"):
            try:
                days.append(date.fromisoformat(path.stem))
            except ValueError:
                continue
        return sorted(days)

    # ---------- 产品池 ----------

    def product_path(self, slug: str) -> Path:
        return self.pool_dir / f"{slug}.md"

    def load_product(self, slug: str) -> Product | None:
        path = self.product_path(slug)
        if not path.exists():
            return None
        return self._parse_product(path)

    def iter_products(self) -> Iterator[Product]:
        """遍历产品池。单个文件损坏只跳过它，不影响其他。"""
        for path in sorted(self.pool_dir.glob("*.md")):
            product = self._parse_product(path)
            if product is not None:
                yield product

    def save_product(self, product: Product) -> Path:
        """写产品档案。

        正文的「笔记」区如果文件已存在则原样保留 —— 那是人写的东西，
        机器永远不覆盖。
        """
        path = self.product_path(product.slug)
        notes = product.notes
        if path.exists() and not notes:
            existing = self._parse_product(path)
            if existing is not None:
                notes = existing.notes

        front = {
            "slug": product.slug,
            "name": product.name,
            "builder": product.builder,
            "category": product.category,
            "summary_zh": product.summary_zh,
            "inspiration": product.inspiration,
            # 英文站的内容也走同一个文件。漏进这张表就等于每天早上被采集清空一次，
            # 而且不会报错 —— 加字段时读写必须成对改。
            "summary_en": product.summary_en,
            "inspiration_en": product.inspiration_en,
            "priority_review": product.priority_review,
            "project_type": product.project_type,
            "industries": list(product.industries),
            "industries_en": list(product.industries_en),
            "jobs": list(product.jobs),
            "jobs_en": list(product.jobs_en),
            "regions": list(product.regions),
            "regions_en": list(product.regions_en),
            "open_source": product.open_source,
            "url": product.url,
            "canonical_url": product.canonical_url,
            "summary": product.summary,
            "first_seen": product.first_seen,
            "last_seen": product.last_seen,
            "status": product.status,
            "sources": list(product.sources),
            "sightings": [s.to_dict() for s in product.sightings],
        }
        front_yaml = yaml.safe_dump(front, allow_unicode=True, sort_keys=False, width=100)

        body = (
            f"---\n{front_yaml}---\n\n"
            f"# {product.name}\n\n"
            f"{product.summary or '_（源没给简介）_'}\n\n"
            f"{NOTES_MARKER}\n\n"
            f"{notes}\n"
        )
        _atomic_write(path, body)
        return path

    def _parse_product(self, path: Path) -> Product | None:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"  ! 读不了 {path.name} — {exc}")
            return None

        if not text.startswith("---"):
            print(f"  ! {path.name} 缺少 frontmatter，跳过")
            return None

        # 不能按任意 "---" 切分：原始摘要可以带 Markdown 表格分隔线，
        # 例如 "| --- |"。只认独占一行的 YAML frontmatter 分隔符。
        parts = _FRONTMATTER_DELIMITER.split(text, maxsplit=2)
        if len(parts) < 3:
            print(f"  ! {path.name} frontmatter 不完整，跳过")
            return None

        try:
            front = _load_yaml(parts[1]) or {}
        except yaml.YAMLError as exc:
            print(f"  ! {path.name} frontmatter 解析失败 — {exc}")
            return None

        notes = ""
        if NOTES_MARKER in parts[2]:
            notes = parts[2].split(NOTES_MARKER, 1)[1].strip()

        try:
            return Product(
                slug=front["slug"],
                name=front.get("name", front["slug"]),
                url=front.get("url", ""),
                canonical_url=front.get("canonical_url", ""),
                summary=front.get("summary", ""),
                first_seen=front.get("first_seen", ""),
                last_seen=front.get("last_seen", ""),
                status=front.get("status", "pending_filter"),
                sightings=tuple(
                    Sighting.from_dict(s) for s in (front.get("sightings") or [])
                ),
                builder=front.get("builder") or "",
                category=front.get("category") or "",
                summary_zh=front.get("summary_zh") or "",
                inspiration=front.get("inspiration") or "",
                summary_en=front.get("summary_en") or "",
                inspiration_en=front.get("inspiration_en") or "",
                priority_review=bool(front.get("priority_review")),
                project_type=front.get("project_type") or "",
                industries=tuple(str(value) for value in (front.get("industries") or [])),
                industries_en=tuple(str(value) for value in (front.get("industries_en") or [])),
                jobs=tuple(str(value) for value in (front.get("jobs") or [])),
                jobs_en=tuple(str(value) for value in (front.get("jobs_en") or [])),
                regions=tuple(str(value) for value in (front.get("regions") or [])),
                regions_en=tuple(str(value) for value in (front.get("regions_en") or [])),
                open_source=bool(front.get("open_source")),
                notes=notes,
            )
        except KeyError as exc:
            print(f"  ! {path.name} 缺字段 {exc}，跳过")
            return None

    # ---------- 机会流结构化层 ----------

    def event_path(self, day: date) -> Path:
        return self.events_dir / f"{day.isoformat()}.yaml"

    def read_events(self, day: date) -> list[DiscoveryEvent]:
        rows = self._read_yaml_list(self.event_path(day))
        out: list[DiscoveryEvent] = []
        for row in rows:
            try:
                out.append(DiscoveryEvent.from_dict(row))
            except (KeyError, TypeError, ValueError) as exc:
                print(f"  ! 跳过损坏的事件 {day.isoformat()}：{exc}")
        return out

    def append_event(self, event: DiscoveryEvent) -> bool:
        """按事件 ID 幂等追加，返回本次是否写入。"""
        try:
            event_day = date.fromisoformat(local_day(event.discovered_at))
        except ValueError:
            event_day = today()
        path = self.event_path(event_day)
        rows = self._read_yaml_list(path)
        if any(str(row.get("id")) == event.id for row in rows):
            return False
        rows.append(event.to_dict())
        self._write_yaml_list(path, rows)
        return True

    def update_latest_event_summary(
        self, project_slug: str, day: date, summary: str, summary_en: str
    ) -> bool:
        """补齐项目当天最新事件的双语事实摘要；没有对应事件时不写。"""
        path = self.event_path(day)
        rows = self._read_yaml_list(path)
        candidates = [
            (index, row) for index, row in enumerate(rows)
            if str(row.get("project_slug")) == project_slug
        ]
        if not candidates:
            return False
        index, row = max(
            candidates,
            key=lambda pair: str(pair[1].get("discovered_at") or ""),
        )
        updated = {**row, "summary": summary, "summary_en": summary_en}
        if updated == row:
            return False
        rows[index] = updated
        self._write_yaml_list(path, rows)
        return True

    def event_days(self) -> list[date]:
        days: list[date] = []
        for path in self.events_dir.glob("*.yaml"):
            try:
                days.append(date.fromisoformat(path.stem))
            except ValueError:
                continue
        return sorted(days)

    def evidence_path(self, slug: str) -> Path:
        return self.evidence_dir / f"{slug}.yaml"

    def read_evidence(self, slug: str) -> list[Evidence]:
        out: list[Evidence] = []
        for row in self._read_yaml_list(self.evidence_path(slug)):
            try:
                out.append(Evidence.from_dict(row))
            except (KeyError, TypeError, ValueError) as exc:
                print(f"  ! 跳过损坏的证据 {slug}：{exc}")
        return out

    def append_evidence(self, evidence: Evidence) -> bool:
        """按证据 ID 幂等追加，返回本次是否写入。"""
        path = self.evidence_path(evidence.project_slug)
        rows = self._read_yaml_list(path)
        if any(str(row.get("id")) == evidence.id for row in rows):
            return False
        rows.append(evidence.to_dict())
        self._write_yaml_list(path, rows)
        return True

    def market_path(self, slug: str) -> Path:
        return self.markets_dir / f"{slug}.yaml"

    def read_market_observations(self, slug: str) -> list[MarketObservation]:
        out: list[MarketObservation] = []
        for row in self._read_yaml_list(self.market_path(slug)):
            try:
                out.append(MarketObservation.from_dict(row))
            except (KeyError, TypeError, ValueError) as exc:
                print(f"  ! 跳过损坏的市场观察 {slug}：{exc}")
        return out

    def append_market_observation(self, observation: MarketObservation) -> bool:
        path = self.market_path(observation.project_slug)
        rows = self._read_yaml_list(path)
        key = (observation.market, observation.observed_at)
        if any((str(row.get("market")), str(row.get("observed_at"))) == key for row in rows):
            return False
        rows.append(observation.to_dict())
        self._write_yaml_list(path, rows)
        return True

    def review_path(self, slug: str) -> Path:
        return self.reviews_dir / f"{slug}.yaml"

    def read_req_reviews(self, slug: str) -> list[ReqReview]:
        out: list[ReqReview] = []
        for row in self._read_yaml_list(self.review_path(slug)):
            try:
                out.append(ReqReview.from_dict(row))
            except (KeyError, TypeError, ValueError) as exc:
                print(f"  ! 跳过损坏的 `/req` 判断 {slug}：{exc}")
        return out

    def append_req_review(self, review: ReqReview) -> bool:
        path = self.review_path(review.project_slug)
        rows = self._read_yaml_list(path)
        if any(str(row.get("id")) == review.id for row in rows):
            return False
        rows.append(review.to_dict())
        self._write_yaml_list(path, rows)
        return True

    def upsert_req_review(self, review: ReqReview) -> bool:
        """写入一版判断；同一稳定 ID 的后续编辑可替换基础初判。"""
        path = self.review_path(review.project_slug)
        rows = self._read_yaml_list(path)
        replacement = review.to_dict()
        for index, row in enumerate(rows):
            if str(row.get("id")) == review.id:
                if row == replacement:
                    return False
                rows[index] = replacement
                self._write_yaml_list(path, rows)
                return True
        rows.append(replacement)
        self._write_yaml_list(path, rows)
        return True

    @staticmethod
    def _read_yaml_list(path: Path) -> list[dict]:
        if not path.exists():
            return []
        try:
            parsed = _load_yaml(path.read_text(encoding="utf-8")) or []
        except (OSError, yaml.YAMLError) as exc:
            print(f"  ! 读不了 {path.name}：{exc}")
            return []
        if not isinstance(parsed, list):
            print(f"  ! {path.name} 不是列表，跳过")
            return []
        return [row for row in parsed if isinstance(row, dict)]

    @staticmethod
    def _write_yaml_list(path: Path, rows: list[dict]) -> None:
        body = yaml.safe_dump(rows, allow_unicode=True, sort_keys=False, width=100)
        _atomic_write(path, body)

    # ---------- 案例管线 ----------

    def case_path(self, slug: str) -> Path:
        return self.casestudies_dir / f"{slug}.md"

    def case_manifest_path(self) -> Path:
        """案例发现清单：见过的来源 URL → 首次发现时间。采集增量的依据。"""
        return self.casestudies_dir / "manifest.yaml"

    def read_case_manifest(self) -> dict[str, dict[str, Any]]:
        """案例发现清单：来源 URL → 首次发现时间。文件不是档案，单独解析。"""
        path = self.case_manifest_path()
        if not path.exists():
            return {}
        try:
            parsed = _load_yaml(path.read_text(encoding="utf-8"))
        except (OSError, yaml.YAMLError) as exc:
            print(f"  ! 读不了案例清单：{exc}")
            return {}
        if not isinstance(parsed, dict):
            return {}
        return {
            str(key): (value if isinstance(value, dict) else {"seen_at": str(value)})
            for key, value in parsed.items()
        }

    def save_case_manifest(self, manifest: dict[str, dict[str, Any]]) -> None:
        body = yaml.safe_dump(manifest, allow_unicode=True, sort_keys=False, width=200)
        _atomic_write(self.case_manifest_path(), body)

    def save_case_study(self, case: Any) -> Path:
        """写案例档案。正文「笔记」区已存在则保留，与产品档案同一规矩。"""
        import dataclasses

        from .cases import _case_frontmatter

        path = self.case_path(case.slug)
        notes = case.notes
        if path.exists() and not notes:
            existing = self.load_case_study(case.slug)
            if existing is not None:
                notes = existing.notes
        stored = dataclasses.replace(case, notes=notes) if notes != case.notes else case
        front_yaml = yaml.safe_dump(_case_frontmatter(stored), allow_unicode=True, sort_keys=False, width=100)
        body = (
            f"---\n{front_yaml}---\n\n"
            f"# {case.name}\n\n"
            f"{NOTES_MARKER}\n\n{notes}\n"
        )
        _atomic_write(path, body)
        return path

    def load_case_study(self, slug: str) -> Any | None:
        from .cases import case_study_from_dict

        path = self.case_path(slug)
        if not path.exists():
            return None
        return self._parse_case_study(path)

    def iter_case_studies(self, status: str | None = None) -> list[Any]:
        """遍历案例档案。损坏的跳过；manifest.yaml 不是档案，天然被后缀过滤。"""
        from .cases import case_study_from_dict

        out = []
        for path in sorted(self.casestudies_dir.glob("*.md")):
            case = self._parse_case_study(path)
            if case is None:
                continue
            if status and case.status != status:
                continue
            out.append(case)
        return out

    def _parse_case_study(self, path: Path) -> Any | None:
        from .cases import case_study_from_dict

        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"  ! 读不了 {path.name} — {exc}")
            return None
        if not text.startswith("---"):
            print(f"  ! {path.name} 缺少 frontmatter，跳过")
            return None
        parts = _FRONTMATTER_DELIMITER.split(text, maxsplit=2)
        if len(parts) < 3:
            print(f"  ! {path.name} frontmatter 不完整，跳过")
            return None
        try:
            front = _load_yaml(parts[1]) or {}
        except yaml.YAMLError as exc:
            print(f"  ! {path.name} frontmatter 解析失败 — {exc}")
            return None
        notes = ""
        if NOTES_MARKER in parts[2]:
            notes = parts[2].split(NOTES_MARKER, 1)[1].strip()
        try:
            return case_study_from_dict(path.stem, front, notes)
        except Exception as exc:
            print(f"  ! {path.name} 字段异常，跳过 — {exc}")
            return None

    # ---------- 简报 ----------

    def brief_progress_path(self, day: date) -> Path:
        return self.brief_progress_dir / f"{day.isoformat()}.yaml"

    def read_brief_progress(self, day: date) -> dict[str, dict[str, dict[str, Any]]]:
        """读取日报批次断点；损坏的断点按空处理，不能污染正式数据。"""
        path = self.brief_progress_path(day)
        if not path.exists():
            return {"interpretation": {}, "full": {}}
        try:
            raw = _load_yaml(path.read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError) as exc:
            print(f"  ! 读不了日报断点 {path.name}：{exc}")
            return {"interpretation": {}, "full": {}}
        result: dict[str, dict[str, dict[str, Any]]] = {"interpretation": {}, "full": {}}
        for kind in result:
            rows = raw.get(kind) if isinstance(raw, dict) else None
            if not isinstance(rows, dict):
                continue
            result[kind] = {
                str(slug): row for slug, row in rows.items()
                if isinstance(row, dict)
            }
        return result

    def save_brief_batch(self, day: date, kind: str, result: dict[str, Any]) -> None:
        """原子保存一个已通过校验的模型批次，供失败后的下一次运行续接。"""
        if kind not in {"interpretation", "full"}:
            raise ValueError(f"未知日报断点类型：{kind}")
        rows = result.get("products")
        if not isinstance(rows, list):
            raise ValueError("日报断点缺少 products 列表")
        progress = self.read_brief_progress(day)
        for row in rows:
            if not isinstance(row, dict) or not str(row.get("slug") or "").strip():
                raise ValueError("日报断点包含无效产品结果")
            progress[kind][str(row["slug"])] = row
        body = yaml.safe_dump(progress, allow_unicode=True, sort_keys=False, width=100)
        _atomic_write(self.brief_progress_path(day), body)

    def clear_brief_progress(self, day: date) -> None:
        """正式双语日报完成后删除临时断点。"""
        self.brief_progress_path(day).unlink(missing_ok=True)

    def report_path(self, day: date | None = None) -> Path:
        day = day or today()
        return self.reports_dir / f"{day.isoformat()}.md"

    def save_report(self, content: str, day: date | None = None, *, locale: str = "") -> Path:
        """原子写入每日观察；英文版用 ``locale="en"``。

        每日观察是公开产物，模型请求失败时调用方不会走到这里，因而不会用
        半截输出覆盖上一版。
        """
        day = day or today()
        directory = self.reports_dir / locale if locale else self.reports_dir
        path = directory / f"{day.isoformat()}.md"
        _atomic_write(path, content.rstrip() + "\n")
        return path

    def analysis_path(self, slug: str) -> Path:
        return self.analysis_dir / f"{slug}.md"


def _atomic_write(path: Path, content: str) -> None:
    """先写临时文件再 rename，避免写到一半中断导致文件损坏。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(content)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise
