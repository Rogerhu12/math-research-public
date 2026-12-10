"""Restore, verify, or run an original R1614 scientific source.

python sources.py --verify
SCIENCE_INPUT=polar_4_5 python sources.py angular_disk
python sources.py compact_polynomial --emit compact.py
"""
from argparse import ArgumentParser
from hashlib import sha1
import json
from pathlib import Path
import sys


ROOT=Path(__file__).resolve().parent
SOURCES=json.loads((ROOT/"physical_sources.json").read_text(encoding="utf-8"))


def source(name):
    entry=SOURCES[name]
    base=entry["base"]
    text=(source(base[1:]) if base.startswith("@") else
          (ROOT/base).read_text(encoding="utf-8"))
    lines=text.splitlines(keepends=True)
    for start,remove,insert in reversed(entry["edits"]):
        lines[start:start+remove]=[insert]
    text="".join(lines)
    raw=text.encode("utf-8")
    oid=sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    if (oid,len(raw))!=(entry["sha"],entry["bytes"]):
        raise ValueError(f"source identity differs for {name}")
    return text


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("name",choices=tuple(SOURCES),nargs="?")
    parser.add_argument("--verify",action="store_true")
    parser.add_argument("--emit",type=Path)
    args=parser.parse_args()
    if args.verify:
        for name,entry in SOURCES.items():
            source(name)
            print(name,entry["bytes"],entry["sha"])
        return
    if args.name is None:parser.error("select a name or --verify")
    literal=source(args.name)
    if args.emit:
        args.emit.write_bytes(literal.encode("utf-8"));return
    sys.path[:0]=[str(ROOT.parent/folder) for folder in ("r1600","r1604")]
    filename=str(ROOT/(args.name+".py"))
    scope={"__name__":"__main__","__file__":filename}
    exec(compile(literal,filename,"exec"),scope)


if __name__=="__main__":main()
