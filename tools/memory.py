#!/usr/bin/env python3
"""Mimi (rockfight) 项目记忆校验与索引生成工具（仅依赖 Python 标准库）。

用法：
    python tools/memory.py check   # 校验记忆文件并重建索引；有错误时退出码为 1
    python tools/memory.py index   # 只重建索引
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
MEM = ROOT / "_memory"
WP_DIR = MEM / "workpackages"
ADR_DIR = MEM / "decisions"
LOG_DIR = MEM / "worklog"

REQUIRED_FILES = [
    "AGENTS.md",
    "README.md",
    "_memory/README.md",
    "_memory/00-project-brief.md",
    "_memory/01-status.md",
    "_memory/02-roadmap.md",
    "_memory/glossary.md",
    "_memory/open-questions.md",
    "_memory/templates/workpackage.md",
    "_memory/templates/adr.md",
    "_memory/templates/worklog.md",
]

WP_STATUS = {"todo", "in_progress", "blocked", "review", "done", "dropped"}
WP_VERIFICATION = {"none", "self_checked", "verified_local", "verified_target"}
WP_KEYS = ["id", "title", "status", "verification", "owner", "depends_on", "milestone", "updated"]
WP_NEEDS_OWNER = {"in_progress", "blocked", "review", "done"}

ADR_STATUS = {"proposed", "accepted", "superseded", "rejected"}
ADR_KEYS = ["id", "title", "status", "date", "deciders", "supersedes", "superseded_by"]

LOG_KEYS = ["date", "author", "workpackages"]
LOG_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-[a-z0-9][a-z0-9-]*\.md$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

GENERATED_NOTE = "<!-- 由 tools/memory.py 自动生成，请勿手工编辑 -->"


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def err(self, path: Path, msg: str) -> None:
        self.errors.append(f"[错误] {rel(path)}: {msg}")

    def warn(self, path: Path, msg: str) -> None:
        self.warnings.append(f"[提醒] {rel(path)}: {msg}")


def rel(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def parse_frontmatter(path: Path) -> dict | None:
    """解析简单 frontmatter：key: value，以及 key: [a, b] 形式的列表。"""
    text = path.read_text(encoding="utf-8-sig")  # 兼容 Windows 编辑器写入的 BOM
    if not text.startswith("---"):
        return None
    lines = text.splitlines()
    data: dict = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return data
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            data[key.strip()] = [v.strip() for v in inner.split(",") if v.strip()] if inner else []
        else:
            data[key.strip()] = value
    return None  # 未找到结束分隔线


def load_docs(folder: Path, prefix: str, keys: list[str], rep: Report) -> dict[str, tuple[Path, dict]]:
    docs: dict[str, tuple[Path, dict]] = {}
    if not folder.exists():
        return docs
    for path in sorted(folder.glob(f"{prefix}-*.md")):
        fm = parse_frontmatter(path)
        if fm is None:
            rep.err(path, "缺少或无法解析 frontmatter")
            continue
        for k in keys:
            if k not in fm:
                rep.err(path, f"frontmatter 缺少字段 `{k}`")
        doc_id = fm.get("id", "")
        if not re.fullmatch(rf"{prefix}-\d{{4}}", str(doc_id)):
            rep.err(path, f"id `{doc_id}` 格式应为 {prefix}-0000")
            continue
        if not path.name.startswith(doc_id + "-"):
            rep.err(path, f"文件名应以 `{doc_id}-` 开头")
        if doc_id in docs:
            rep.err(path, f"id `{doc_id}` 与 {rel(docs[doc_id][0])} 重复")
            continue
        docs[doc_id] = (path, fm)
    return docs


def check_workpackages(wps: dict, rep: Report) -> None:
    for wp_id, (path, fm) in wps.items():
        status = fm.get("status", "")
        if status not in WP_STATUS:
            rep.err(path, f"status `{status}` 不在 {sorted(WP_STATUS)} 中")
        ver = fm.get("verification", "")
        if ver not in WP_VERIFICATION:
            rep.err(path, f"verification `{ver}` 不在 {sorted(WP_VERIFICATION)} 中")
        if status in WP_NEEDS_OWNER and not fm.get("owner"):
            rep.err(path, f"status 为 `{status}` 时必须填写 owner")
        if status == "done" and ver == "none":
            rep.warn(path, "已 done 但 verification 为 none，请确认是否经过验证")
        if not DATE.match(str(fm.get("updated", ""))):
            rep.err(path, "updated 应为 YYYY-MM-DD")
        deps = fm.get("depends_on", [])
        if not isinstance(deps, list):
            rep.err(path, "depends_on 应为列表，如 [WP-0002]")
            deps = []
        for dep in deps:
            if dep == wp_id:
                rep.err(path, "不能依赖自身")
            elif dep not in wps:
                rep.err(path, f"依赖 `{dep}` 不存在")


def check_adrs(adrs: dict, rep: Report) -> None:
    for adr_id, (path, fm) in adrs.items():
        status = fm.get("status", "")
        if status not in ADR_STATUS:
            rep.err(path, f"status `{status}` 不在 {sorted(ADR_STATUS)} 中")
        if not DATE.match(str(fm.get("date", ""))):
            rep.err(path, "date 应为 YYYY-MM-DD")
        sup_by = fm.get("superseded_by", "")
        if status == "superseded":
            if not sup_by:
                rep.err(path, "status 为 superseded 时必须填写 superseded_by")
            elif sup_by not in adrs:
                rep.err(path, f"superseded_by `{sup_by}` 不存在")
        for s in fm.get("supersedes", []) or []:
            if s not in adrs:
                rep.err(path, f"supersedes `{s}` 不存在")


def check_worklogs(wps: dict, rep: Report) -> str | None:
    latest = None
    if not LOG_DIR.exists():
        return latest
    for path in sorted(LOG_DIR.rglob("*.md")):
        m = LOG_NAME.match(path.name)
        if not m:
            rep.err(path, "日志文件名应为 YYYY-MM-DD-<作者>-<主题>.md（小写字母、数字、连字符）")
            continue
        file_date = m.group(1)
        if path.parent.name != file_date[:4]:
            rep.err(path, f"应放在 worklog/{file_date[:4]}/ 下")
        fm = parse_frontmatter(path)
        if fm is None:
            rep.err(path, "缺少或无法解析 frontmatter")
            continue
        for k in LOG_KEYS:
            if k not in fm:
                rep.err(path, f"frontmatter 缺少字段 `{k}`")
        if fm.get("date") and fm.get("date") != file_date:
            rep.err(path, f"frontmatter date `{fm.get('date')}` 与文件名日期不一致")
        for wp in fm.get("workpackages", []) or []:
            if wp not in wps:
                rep.err(path, f"引用的工作包 `{wp}` 不存在")
        latest = max(latest or file_date, file_date)
    return latest


def check_links(rep: Report) -> None:
    files = [p for p in ROOT.glob("*.md")] + [p for p in MEM.rglob("*.md") if "templates" not in p.parts]
    for path in files:
        text = path.read_text(encoding="utf-8-sig")
        text = re.sub(r"```.*?```", "", text, flags=re.S)  # 忽略代码块
        for target in LINK.findall(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                continue
            target_path = unquote(target.split("#", 1)[0])
            if not target_path:
                continue
            if not (path.parent / target_path).exists():
                rep.err(path, f"链接目标不存在：{target}")


def check_status_freshness(latest_log: str | None, rep: Report) -> None:
    status_path = MEM / "01-status.md"
    fm = parse_frontmatter(status_path) if status_path.exists() else None
    if not fm or not DATE.match(str(fm.get("updated", ""))):
        rep.err(status_path, "frontmatter 需要 updated: YYYY-MM-DD")
        return
    if latest_log and fm["updated"] < latest_log:
        rep.warn(status_path, f"最近日志为 {latest_log}，状态快照仍停留在 {fm['updated']}，请确认是否需要更新")


def cell(value) -> str:
    if isinstance(value, list):
        value = ", ".join(value) if value else "—"
    return str(value or "—").replace("|", "\\|")


def build_indexes(wps: dict, adrs: dict) -> None:
    order = ["in_progress", "blocked", "review", "todo", "done", "dropped"]
    lines = [
        "# 工作包看板",
        "",
        GENERATED_NOTE,
        "",
        "按状态排序。认领、更新请直接修改对应的工作包文件，然后运行 `python tools/memory.py index`。",
        "",
        "| 编号 | 标题 | 状态 | 验证 | 负责人 | 依赖 | 里程碑 | 更新 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]

    def wp_key(item):
        _, (_, fm) = item
        st = fm.get("status", "")
        return (order.index(st) if st in order else len(order), item[0])

    for wp_id, (path, fm) in sorted(wps.items(), key=wp_key):
        lines.append(
            f"| [{wp_id}]({path.name}) | {cell(fm.get('title'))} | {cell(fm.get('status'))} | "
            f"{cell(fm.get('verification'))} | {cell(fm.get('owner'))} | {cell(fm.get('depends_on'))} | "
            f"{cell(fm.get('milestone'))} | {cell(fm.get('updated'))} |"
        )
    WP_DIR.mkdir(parents=True, exist_ok=True)
    (WP_DIR / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    lines = [
        "# 架构决策索引",
        "",
        GENERATED_NOTE,
        "",
        "新增决策请复制 `_memory/templates/adr.md`。",
        "",
        "| 编号 | 标题 | 状态 | 日期 | 取代 | 被取代 |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for adr_id, (path, fm) in sorted(adrs.items()):
        lines.append(
            f"| [{adr_id}]({path.name}) | {cell(fm.get('title'))} | {cell(fm.get('status'))} | "
            f"{cell(fm.get('date'))} | {cell(fm.get('supersedes'))} | {cell(fm.get('superseded_by'))} |"
        )
    ADR_DIR.mkdir(parents=True, exist_ok=True)
    (ADR_DIR / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main(argv: list[str]) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

    cmd = argv[1] if len(argv) > 1 else "check"
    if cmd not in {"check", "index"}:
        print(__doc__)
        return 2

    rep = Report()
    wps = load_docs(WP_DIR, "WP", WP_KEYS, rep)
    adrs = load_docs(ADR_DIR, "ADR", ADR_KEYS, rep)
    build_indexes(wps, adrs)
    print(f"已重建索引：{len(wps)} 个工作包，{len(adrs)} 条决策")

    if cmd == "index":
        return 0

    for f in REQUIRED_FILES:
        if not (ROOT / f).exists():
            rep.err(ROOT / f, "必需文件缺失")
    check_workpackages(wps, rep)
    check_adrs(adrs, rep)
    latest_log = check_worklogs(wps, rep)
    check_links(rep)
    check_status_freshness(latest_log, rep)

    for line in rep.warnings + rep.errors:
        print(line)
    if rep.errors:
        print(f"校验失败：{len(rep.errors)} 个错误，{len(rep.warnings)} 个提醒")
        return 1
    print(f"校验通过：0 个错误，{len(rep.warnings)} 个提醒")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
