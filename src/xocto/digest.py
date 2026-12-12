"""Publish an evidence-only edition independently of model availability."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import date, timedelta
import re

import yaml

from .models import local_day, today
from .store import Store, _atomic_write


@dataclass(frozen=True)
class Project:
    name: str
    stars: int
    language: str
    topics: tuple[str, ...]

    @property
    def url(self) -> str:
        return f"https://github.com/{self.name}"


def _projects(store: Store, day: date) -> dict[str, Project]:
    # Only use structured public repository records, never unreviewed descriptions,
    # headlines, URLs or fallback metrics from release announcements.
    projects = {}
    for item in store.read_raw(day):
        if item.source != "github" or local_day(item.collected_at) != day.isoformat():
            continue
        name = str(item.extra.get("full_name") or "")
        stars = item.metrics.get("stars")
        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}/[A-Za-z0-9_][A-Za-z0-9_.-]{0,99}", name):
            continue
        if type(stars) is not int or stars < 0 or item.extra.get("repo_url") != f"https://github.com/{name}":
            continue
        language = str(item.extra.get("language") or "")
        topics = tuple(str(t) for t in (item.extra.get("topics") or [])
                       if re.fullmatch(r"[a-z0-9-]{1,40}", str(t)))[:4]
        projects[name.lower()] = Project(name, stars,
            language if re.fullmatch(r"[a-zA-Z0-9+#. -]{1,32}", language) else "", topics)
    return projects


def _edition(day: date, projects: dict[str, Project], previous: dict[str, Project],
             *, english: bool) -> str:
    def tr(zh: str, en: str) -> str:
        return en if english else zh

    changes = {key: p.stars - previous[key].stars for key, p in projects.items() if key in previous}
    rising = sorted((key for key, n in changes.items() if n > 0),
                    key=lambda key: (-changes[key], key))
    if rising:
        selected = rising[:8]
        hook = tr(f"开源速报 · {projects[selected[0]].name} 比上次采样多了 {changes[selected[0]]:,} 个星标",
                  f"Open-source snapshot · {projects[selected[0]].name} gained {changes[selected[0]]:,} stars")
        title = tr("与昨日样本相比，哪些项目受到更多关注", "Projects gaining attention since yesterday’s sample")
    else:
        selected = sorted(projects, key=lambda key: (-projects[key].stars, key))[:8]
        hook = tr(f"开源速报 · 本次跟踪了 {len(projects)} 个公开项目",
                  f"Open-source snapshot · {len(projects)} public projects tracked")
        title = tr("本次样本中的高关注项目", "Most starred projects in this sample")

    highlights = []
    lines = [tr("本期为数据速报，仅记录公开项目的关注度变化，尚未完成产品分析。",
                "This preliminary snapshot covers public repository activity. Product analysis is pending."),
             f"## {title}"]
    for key in selected:
        p = projects[key]
        stats = tr(f"累计 {p.stars:,} 个星标", f"{p.stars:,} stars in total")
        if rising:
            stats = tr(f"新增 {changes[key]:,} 个星标，", f"Up {changes[key]:,} stars, ") + stats
        details = " · ".join(filter(None, [p.language, *p.topics]))
        highlights.append(f"{p.name}  ·  {stats}" + (f"  ·  {p.language}" if p.language else ""))
        lines.append(f"**[{p.name}]({p.url})**\\\n{stats}" + (f"\\\n{details}" if details else ""))
    lines += [tr("## 如何读这些数字", "## Reading the numbers"),
              tr(f"按北京时间统计。本次记录了 {len(projects)} 个项目，其中 {len(changes)} 个也出现在昨日样本中。"
                 "增量按两次采样的星标总数之差计算，采样间隔可能不足或超过 24 小时。星标只能反映关注度，不能证明使用量或付费意愿。",
                 f"Dates use Beijing time. This sample covers {len(projects)} projects, including {len(changes)} also seen yesterday. "
                 "Gains are differences between snapshots, which may be more or less than 24 hours apart. "
                 "Stars measure attention. They do not establish adoption or willingness to pay.")]
    meta = yaml.safe_dump(dict(day=day.isoformat(), hook=hook, highlights=highlights[:3]),
                          allow_unicode=True, sort_keys=False)
    return f"---\n{meta}---\n\n" + "\n\n".join(lines) + "\n"


def publish(store: Store, day: date) -> bool:
    if all((store.reports_dir / lang / f"{day}.md").exists() for lang in ("", "en")):
        return True
    projects = _projects(store, day)
    if not projects:
        return False
    previous = _projects(store, day - timedelta(days=1))
    for lang in ("", "en"):
        path = store.data_dir / "digests" / lang / f"{day}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        _atomic_write(path, _edition(day, projects, previous, english=bool(lang)))
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", type=date.fromisoformat, default=today())
    target = parser.parse_args().date
    if not publish(Store(), target):
        raise SystemExit(f"No valid project data for {target}")
    print(f"Bilingual edition available for {target}")
