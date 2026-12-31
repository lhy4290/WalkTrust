"""Check the public release or unpack and rebuild the offline report. Python 3.10+."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "index.html"
PARTS = ("style.css", "comparison.js", "portfolio.js")


def check():
    manifest = (ROOT / "data/SHA256SUMS").read_text(encoding="utf8")
    paths = set()
    for line in manifest.splitlines():
        digest, name = line.split("  ", 1)
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT / "data") or path in paths:
            raise ValueError(name)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Checksum mismatch for {name}")
        paths.add(path)
    if len(paths) != 16:
        raise ValueError("Incomplete source manifest")

    html = PAGE.read_text(encoding="utf8")

    def payload(name):
        marker = f'<script id="{name}" type="application/json">'
        return json.loads(html.split(marker, 1)[1].split("</script>", 1)[0])

    data, summary = payload("dataset"), payload("summary")
    rows = data["情境"]
    keys = tuple(data["預設"])
    if len(rows) != 54 or len({tuple(r[k] for k in keys) for r in rows}) != 54:
        raise ValueError("Expected 54 distinct scenarios")
    if (summary["failed"], summary["total"]) != (24, 64):
        raise ValueError("Route counts differ from the report")
    for budget in summary["budgets"]:
        group = [r for r in rows if r["改善長度"] == budget["limit"]]
        passing = sum(r["最佳化平均多幾條"] >= 2 and r["沒有比較差的比例"] >= .9 for r in group)
        if (len(group), passing) != (budget["n"], budget["pass"]):
            raise ValueError(budget)
        print(f'{budget["limit"]} m: {passing}/{len(group)}')
    main, = [r for r in rows if data["預設"].items() <= r.items()]
    print(f'Mean loss: {main["平均損失"]:.2%}')
    print(f'Loss within 20%: {main["損失不超過20p的比例"]:.1%}')
    print(f"{len(paths)} checksums and {len(rows)} scenarios verified")


def unpack(folder):
    source = PAGE.read_bytes().decode("utf8")
    matches = list(re.finditer(r"<(style|script)>(.*?)</\1>", source, re.S))
    if [m[1] for m in matches] != ["style", "script", "script"]:
        raise ValueError("Unexpected inline assets")
    folder.mkdir(parents=True, exist_ok=False)
    for name, match in reversed(list(zip(PARTS, matches))):
        (folder / name).write_bytes(match[2].encode("utf8"))
        source = source[:match.start(2)] + "{{" + name + "}}" + source[match.end(2):]
    (folder / "template.html").write_bytes(source.encode("utf8"))


def build(folder, output):
    html = (folder / "template.html").read_bytes()
    for name in PARTS:
        marker = ("{{" + name + "}}").encode()
        if html.count(marker) != 1:
            raise ValueError(f"Missing or duplicate marker for {name}")
        html = html.replace(marker, (folder / name).read_bytes())
    with output.open("xb") as stream:
        stream.write(html)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("check")
    commands.add_parser("unpack").add_argument("folder", type=Path)
    rebuild = commands.add_parser("build")
    rebuild.add_argument("folder", type=Path)
    rebuild.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.action == "check":
        check()
    elif args.action == "unpack":
        unpack(args.folder)
    else:
        build(args.folder, args.output)
