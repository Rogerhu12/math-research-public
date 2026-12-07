"""Directed origin support of the R1330 raw body and its actual opposite-sign polar splice."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess


def digest(data):
    return hashlib.sha256(data).hexdigest()


CART = "c9e73f4a_cartesian_bound.cpp"
CURV = "c9e73f4a_curvature_bound.cpp"
GRAM = "c9e73f4a_global_gram_bound.cpp"
OPP = "199e704e_normal_opposite.py"
BASE = "199e704e_construction_bound.cpp"
EARLY = "199e704e_normal_developed.cpp"

IDENTITY = {
    CART: "d3deefe0cd1318dcf20130f98d5e6a1e53b3dce9b130cccca717b23c75c3d8b8",
    CURV: "3520fcc6d3223b2ba808be88a07a34d5a300aa8ca996d9d7e8d323e986555987",
    GRAM: "817f1283d6cc69701fbe068de4478925fe7b9eaa33b73195f3cee6a3d332b9d5",
    OPP: "52f3f36e0a34c4b2a2e96de8cdaf5f81d823645f63ebcb7d914f66b3a802d7dd",
}
PACKETS = {
    "body.packet": "d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1",
    "material.packet": "03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e",
}


def checked(path, expected):
    data = path.read_bytes()
    if digest(data) != expected:
        raise ValueError(f"different input {path}: {digest(data)}")
    return data


def prepare(source, work, cxx):
    source = source.resolve()
    work.mkdir(parents=True, exist_ok=True)
    contents = {n: checked(source/n, h).decode() for n,h in IDENTITY.items()}
    spec = importlib.util.spec_from_file_location("opposite", source / OPP)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    base, early = module.signed_sources(source)
    assert digest(base.encode()) == "a5455f4c33f6748a20a343899b692a14a38aae5ec187948a0512a710ab6818d0"
    old = "auto r=rows7(Z,Test::Tube,frac(389207,100000));auto diam=rows7(Z,Test::Diameter,H(0));r.push_back(diam[0]);"
    if base.count(old) != 1:
        raise ValueError("ambiguous splice row")
    base = base.replace(old, "auto r=rows7(Z,Test::Tube,frac(389207,100000));")
    cart = contents[CART]
    left = "    D area=posroot(n2),k=area*D{C,H(0),H(0)};"
    right = "    return {E+e,(E+e)*(G+g)-(F+f)*(F+f),E-e,(E-e)*(G-g)-(F-f)*(F-f),h};"
    if cart.count(left) != 1 or cart.count(right) != 1:
        raise ValueError("ambiguous body row")
    cart = cart[:cart.index(left)] + "    return {dot(X,n)-D{frac(1,10),H(0),H(0)}*posroot(n2)};" + cart[cart.index(right)+len(right):]
    for name, data in [(BASE,base),(EARLY,early),(CART,cart),(CURV,contents[CURV]),(GRAM,contents[GRAM])]:
        (work/name).write_text(data)
    def compile_one(pair):
        file, binary = pair
        subprocess.run([cxx,"-O3","-std=c++17","-ffp-contract=off","-fno-fast-math","-I",str(source),
                        str(work/file),"-o",str(work/binary)], check=True)
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(compile_one, [(CART,"body"),(EARLY,"splice")]))


def run(work, packets, jobs):
    for name, word in PACKETS.items():
        checked(packets/name,word)
    def command(pair):
        name,args=pair
        with (work/(name+".log")).open("w") as out:
            subprocess.run(args, stdout=out, check=True)
    body=str(packets/"body.packet")
    raw=[(f"raw{k}",[str(work/"body"),body,"tube",str(k),str(jobs)]) for k in range(jobs)]
    splice=[("splice",[str(work/"splice"),body,str(packets/"material.packet"),"geometry"])]
    with ThreadPoolExecutor(jobs+1) as pool:
        list(pool.map(command,raw+splice))
    totals=[]
    for checks,pattern,expected in [
        (raw,r"^piece (\d+) of 308 tube ok 1 tested (\d+) leaves (\d+) depth (\d+) lower (\S+)$",range(308)),
        (splice,r"^earlier_developed_piece (\d+) 256 (\d+) (\d+) (\d+) (\S+)$",range(1062,1072))]:
        found={}
        for name,_ in checks:
            log=(work/(name+".log")).read_text()
            for match in re.finditer(pattern,log,re.M):
                idx, tested, leaves, depth, lower=match.groups()
                if int(idx) in found or not float(lower)>0:
                    raise ValueError("invalid interval receipt")
                found[int(idx)]=(int(tested),int(leaves),int(depth),float(lower))
        if sorted(found)!=list(expected):
            raise ValueError(f"missing pieces: {sorted(set(expected)-found.keys())}")
        data=list(found.values())
        totals.append(dict(pieces=len(data),angles=256,tested=sum(v[0] for v in data),
                           leaves=sum(v[1] for v in data),depth=max(v[2] for v in data),
                           min_raw_row=min(v[3] for v in data)))
    print(json.dumps(dict(packets=PACKETS,threshold="1/10",raw=totals[0],signed_splice=totals[1]),sort_keys=True))


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage",choices=["build","run","both"])
    p.add_argument("sources",type=Path)
    p.add_argument("work",type=Path)
    p.add_argument("packets",type=Path)
    p.add_argument("--cxx",default="g++")
    p.add_argument("--jobs",type=int,default=3)
    a=p.parse_args()
    if a.jobs<1:
        p.error("positive worker count needed")
    if a.stage in ("build","both"):
        prepare(a.sources,a.work.resolve(),a.cxx)
    if a.stage in ("run","both"):
        run(a.work.resolve(),a.packets.resolve(),a.jobs)
