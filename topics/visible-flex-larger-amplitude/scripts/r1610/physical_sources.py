"""Run or reproduce the byte-identical R1610 scientific sources.

python physical_sources.py --verify
SCIENCE_INPUT=0_.08 python physical_sources.py all_time_normals
SCIENCE_INPUT=32_.332 python physical_sources.py two_parameter_caps
python physical_sources.py radial_seam --emit rim_jet.py
"""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha1
import json
from pathlib import Path


ROOT=Path(__file__).resolve().parent
SOURCES=json.loads((ROOT/"physical_sources.json").read_text(encoding="utf-8"))


def physical_source(name):
    entry=SOURCES[name]
    tag=entry["base"]
    text=(physical_source(tag[1:]) if tag.startswith("@") else
          (ROOT/tag).read_text(encoding="utf-8"))
    lines=text.splitlines(keepends=True)
    for start,count,insert in reversed(entry["edits"]):
        lines[start:start+count]=[insert]
    text="".join(lines)
    raw=text.encode("utf-8")
    blob=sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    if len(raw)!=entry["bytes"] or blob!=entry["sha"]:
        raise ValueError(f"source identity differs for {name}")
    return text


def retained_basis(key,ns):
    words=json.loads((ROOT/"normal-words.json").read_text(encoding="utf-8"))
    chebs=[[Fraction(1)],[Fraction(-1),0,Fraction(2)]]
    add,mul,scale=(ns[z] for z in ("add","mul","scale"))
    for _ in range(2,7):
        chebs.append(add(scale(mul(chebs[-1],chebs[1]),2),scale(chebs[-2],-1)))
    groups={}
    for j,i,text in words[key]:
        term=[Fraction(0)]*j+scale(mul([1,0,-1],chebs[i]),Fraction(text))
        groups[j]=add(groups.get(j,[]),term)
    return [(j,ns["derivative_entries"](p,j)) for j,p in sorted(groups.items())]


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("name",nargs="?",choices=tuple(SOURCES))
    parser.add_argument("--verify",action="store_true")
    parser.add_argument("--emit",type=Path)
    parser.add_argument("--native-fit",action="store_true",
                        help="use the original R1604 artifact reader for the normal words")
    cfg=parser.parse_args()
    if cfg.verify:
        for name,entry in SOURCES.items():
            physical_source(name)
            print(name,entry["bytes"],entry["sha"])
        return
    if not cfg.name:
        parser.error("select a scientific source or --verify")
    text=physical_source(cfg.name)
    if cfg.emit is not None:
        cfg.emit.write_bytes(text.encode("utf-8"))
        return
    namespace={"__name__":"r1610_scientific_source","__file__":str(ROOT/(cfg.name+".py"))}
    exec(compile(text,namespace["__file__"],"exec"),namespace)
    if cfg.name=="all_time_normals" and not cfg.native_fit:
        namespace["basis"]=lambda key:retained_basis(key,namespace)
    namespace["main"]()


if __name__=="__main__":main()
