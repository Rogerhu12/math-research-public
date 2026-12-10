"""Evaluate exact Q160 physical ray/cap charges with remeasured ordered masses."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
from decimal import Decimal as D
import subprocess

def sub(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a,b)

def main(src, caps, output, mass):
    raw = mass.read_bytes()
    if hashlib.sha256(raw).hexdigest() != "6d317a7e4e51c71f263aeb5b60242bed6d795ddf8f5c6677e650c1acad8d5d6d":
        raise ValueError("physical mass input")
    paid = json.loads(raw)
    if not (D(paid["whole"][0]) < 1718 and D(paid["whole"][1]) < 3976 and D(paid["south"][1]) < 522):
        raise ValueError("complete physical time costs")
    X, Y, YS = "1718", "3976", "522"
    cut = 40000
    work=output.parent/"correlated-nine-sources"
    work.mkdir(exist_ok=True)
    frozen = [
        "R487-directed-time-algebra", "R607-four-head-conjugacy-and-positive-ports",
        "R617-effective-matching", "R617-jost-layer-bounds", "R617-wide-physical-jost-rectangles",
        "R617-separated-physical-cap-bands", "R617-whole-physical-cap-graphs-in-the-finite-matrix",
        "R634-material-cap-reactions", "R634-common-sturm-finite-band",
        "R634-simultaneous-physical-signed-block", "R634-the-joint-material-and-optical-exterior",
        "R634-two-strong-midpoint-and-flat-histories", "R634-complete-eight-group-midpoint-exterior"
    ]
    for name in frozen:
        f, = src.glob("*-"+name+".mjs")
        shutil.copyfile(f,work/f.name)
    def one(stem):
        return next(work.glob("*-"+stem+".mjs"))
    material=one("cap-reactions").read_text()
    material=material[material.index("const {I,U,Z,sq"):material.index("const sha=")]
    algebra=one("directed-time-algebra").name
    (work/"correlated-material.mjs").write_text(f"import * as A from './{algebra}';\n"+material)
    direct=one("flat-histories")
    assert hashlib.sha256(direct.read_bytes()).hexdigest() == "890c78358b477578a31e9b7da3e7c235d09338d7e4cedeb3d715e02939afa95b"
    code=direct.read_text()
    code=sub(code,"product('1.21582',1902)","product('1.21582',"+YS+")")
    code=sub(code,"product('1.21582',8827)","product('1.21582',"+Y+")")
    (work/"correlated-direct.mjs").write_text(code)
    cur=one("midpoint-exterior")
    assert hashlib.sha256(cur.read_bytes()).hexdigest() == "74a025c8f0433969a938ba7ac059ed0df28609862afdcb248ed948afa07b72ad"
    old=cur.read_text()
    s=old[:old.index("const old=api.workingPrices")]
    s=sub(s,"./2026-12-09-e68bc6c3-R634-material-cap-reactions.mjs","./correlated-material.mjs")
    s=sub(s,"./2026-12-09-e68bc6c3-R634-two-strong-midpoint-and-flat-histories.mjs","./correlated-direct.mjs")
    s=sub(s,"const b=body.indexOf(", "body=swap(body,\"old.slice(old.indexOf('const X=prod('),old.indexOf('const capSquares='))\",\"old.slice(old.indexOf('const X=prod('),old.indexOf('const capSquares=')).replace('2150), Y=prod', '"+X+"), Y=prod').replace(\\\"'1.21582',8827)\\\",\\\"'1.21582',"+Y+")\\\").replace(\\\"'1.21582',1902)\\\",\\\"'1.21582',"+YS+")\\\")\");\nconst b=body.indexOf(")
    s += """
const lo=40000,hi=44999;
const starts=[45000,64000,68500,75000,524288,268435456,17179869184,281474976710656];
const near=[[45000,63999],[64000,68499],[68500,74999]];
const job=process.argv[4];
function leg(i,reverse){
 if(i>=5)return I('1e-8');
 const m=starts[i],n=starts[i+1]-1;
 if(i<3)return reverse?api.pair(m,n,lo,hi):api.pair(lo,hi,m,n);
 return api.retainedArm(lo,hi,m,n,reverse);
}
let part;
if(job==='diagonal')part=api.pair(lo,hi,lo,hi).map(String);
else if(job==='near')part=near.map(([a,b])=>near.map(([m,n])=>api.pair(a,b,m,n).map(String)));
else{const i=Number(job.slice(1));if(![0,1,2,3,4,5,6].includes(i))throw Error('unknown angular band');
 part=leg(i,job[0]==='c').map(String);}
writeFileSync(dst+'/'+job+'.json',JSON.stringify(part));
"""
    c=work/"correlated-arms.mjs"
    c.write_text(s)
    output.parent.mkdir(parents=True,exist_ok=True)
    def read_job(job):
        subprocess.run(["node",str(c),str(caps.resolve()),str(output.parent.resolve()),job],check=True)
        return json.loads((output.parent/(job+".json")).read_bytes())
    cell=read_job("diagonal")
    row=[cell]+[read_job(f"r{i}") for i in range(7)]
    col=[cell]+[read_job(f"c{i}") for i in range(7)]
    parts={"lo":cut,"hi":44999,"row":row,"col":col,"oldNear":read_job("near")}
    output.write_text(json.dumps(parts,separators=(",",":"))+"\n")
    assert hashlib.sha256(output.read_bytes()).hexdigest()=="473cde06e831dd02144593b17a91ce870ddbf5df17cac5f42ebdf12a8443aba7"

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("src",type=Path);ap.add_argument("caps",type=Path);ap.add_argument("out",type=Path);ap.add_argument("mass",type=Path)
    ns=ap.parse_args()
    main(ns.src,ns.caps,ns.out,ns.mass)
