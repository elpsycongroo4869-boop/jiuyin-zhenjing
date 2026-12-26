#!/usr/bin/env python3
"""可选的本地 Markdown 装备目录。每次只展开选中的一条。"""
import argparse
import json
from pathlib import Path, PureWindowsPath
import re
import sys
from urllib.parse import unquote, urlsplit


LINK = re.compile(r"^\s*(?:[-*+]\s+)?\[([^\]]+)\]\(([^)]+)\)\s*(.*)$")
STAGE = re.compile(r"\[([^\[\]]+)\]\s*$")


def local_file(root, target):
    uri = urlsplit(target)
    if uri.scheme or uri.netloc or target.startswith("//"):
        raise ValueError("外部链接请手动查阅")
    name = unquote(uri.path).replace("\\", "/")
    rel = Path(name)
    if (PureWindowsPath(name).anchor or ".." in rel.parts or ":" in name
            or rel.suffix.lower() != ".md"):
        raise ValueError("请使用库内 Markdown 相对路径")
    path = (root / rel).resolve(strict=True)
    if root not in path.parents or path.suffix.lower() != ".md" or not path.is_file():
        raise ValueError("请检查库内文件或符号链接的实际位置")
    return path


def entries(root):
    index = local_file(root, "index.md")
    with index.open(encoding="utf-8-sig") as f:
        for number, line in enumerate(f, start=1):
            match = LINK.fullmatch(line.strip())
            if match:
                title, target, summary = (s.strip() for s in match.groups())
                tag = STAGE.search(summary)
                stages = []
                if tag:
                    summary = summary[:tag.start()].rstrip()
                    stages = [s.strip().casefold() for s in tag[1].split("/")]
                yield number, title, target, summary, stages


def selected(root, numbers):
    records = {n: target for n, _, target, _, _ in entries(root) if n in numbers}
    if set(records) != set(numbers):
        raise ValueError("行号已失效，请重新检索")
    return [local_file(root, records[n]) for n in numbers]


def recent(history):
    if history is None:
        return set()
    if history.suffix.lower() != ".jsonl" or history.is_symlink():
        raise ValueError("请指定单独的普通 .jsonl 账本")
    if not history.exists():
        return set()
    if not history.is_file():
        raise ValueError("请指定普通文件")
    rows = []
    with history.open(encoding="utf-8") as f:
        for line in f:
            record = json.loads(line)
            if (not isinstance(record, dict) or set(record) != {"items"}
                    or not isinstance(record["items"], list)
                    or any(not isinstance(s, str) for s in record["items"])
                    or not line.endswith("\n")):
                raise ValueError("账本格式不完整，请保留原件并检查")
            rows = (rows + [record["items"]])[-3:]
    return {name for row in rows for name in row}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    init = commands.add_parser("init", help="新建空白目录")
    find = commands.add_parser("find", help="按名称与简介查询")
    show = commands.add_parser("show", help="按行号读取单条")
    record = commands.add_parser("record", help="追加一案的使用记录")
    for sub in (init, find, show, record):
        sub.add_argument("root", type=Path, help="个人库目录")
    find.add_argument("query", nargs="?", default="")
    find.add_argument("--stage", default="", help="同时保留通用条目")
    find.add_argument("--limit", type=int, default=3, choices=range(1, 11))
    show.add_argument("line", type=int)
    record.add_argument("lines", nargs="*", type=int)
    for sub in (find, record):
        sub.add_argument("--history", type=Path, required=sub is record)
    args = parser.parse_args()
    root = args.root.expanduser().resolve()
    if args.action == "init":
        root.mkdir(parents=True, exist_ok=True)
        index = root / "index.md"
        with index.open("x", encoding="utf-8") as f:
            f.write("# 我的装备库\n\n")
        print(index)
        return
    if args.action == "show":
        path, = selected(root, [args.line])
        print(path.read_text(encoding="utf-8-sig").rstrip())
        return
    used = recent(args.history)
    if args.action == "record":
        paths = selected(root, args.lines)
        names = sorted({p.relative_to(root).as_posix() for p in paths})
        with args.history.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"items": names}, ensure_ascii=False) + "\n")
        print("已登记一案")
        return
    count = 0
    for n, title, target, summary, stages in entries(root):
        if args.stage and stages and args.stage.casefold() not in stages:
            continue
        if args.query.casefold() not in (title + " " + summary).casefold():
            continue
        key = unquote(target.split("#", 1)[0].split("?", 1)[0]).replace("\\", "/")
        note = " · 近三案用过" if Path(key).as_posix() in used else ""
        print(f"{n}  {title}  {summary}{note}".rstrip())
        count += 1
        if count >= args.limit:
            break
    if not count:
        print("暂无匹配，可按自己的构思继续。", file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, RuntimeError) as error:
        sys.exit(f"未完成：{error}")
