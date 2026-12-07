"""Stream a common certified material clock and test an enlarged, fully bordered R571 head."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

notes = Path(__file__).resolve().parent
prefix = "2026-12-07-e68bc6c3-"
old = "2026-12-06-e68bc6c3-R487-low-schur-"
raw = "089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb"
degree = 96

def pinned(name, digest):
    data = (notes / name).read_bytes()
    if hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() != digest:
        raise ValueError(f"changed source: {name}")
    return data.decode()

def edit(source, before, after, count=1):
    if source.count(before) != count:
        raise ValueError(f"changed source fragment: {before[:65]}")
    return source.replace(before, after)

def run_source(source, suffix, command, args):
    with tempfile.NamedTemporaryFile(mode="w", suffix=suffix, dir=notes) as file:
        file.write(source)
        file.flush()
        subprocess.run([*command, file.name, *args], check=True)

def coefficients(area):
    # A delta quadrature weight equals its one nonzero summand exactly.
    # Export this summand instead of multiplying every coefficient by 512 zeros.
    projection = pinned(old+"true-physical-projection.mjs","4835ca22029da4f5346b269ca4ae9e08fb20dc64")
    projection = edit(projection,"return {projectPoints,halfNodes",
        "return {delta:(i,odd)=>odd?[zero,...sinRows[i].slice(1)]:cosRows[i],projectPoints,halfNodes")
    with tempfile.NamedTemporaryFile(mode="w",suffix=".mjs",dir=notes) as weights:
        weights.write(projection)
        weights.flush()
        data = pinned(old+"ritz-coefficients.mjs","fe85d21aa95271a66d40a13633241602f254cbc0")
        data = edit(data,old+"true-physical-projection.mjs",Path(weights.name).name)
        data = edit(data,"const O=2,M=14,half=256","const O=2,M=96,half=512")
        data = edit(data,"  const node=Array.from({length:N},(_,i)=>i===k?[z128,z128]:[0n,0n]);\n","")
        data = edit(data,"p.project(node,0n,!!a)","p.delta(k,!!a)")
        run_source(data,"-"+old+"ritz-coefficients.mjs",["node","--max-old-space-size=4230"],
                   [area/"physical-input.v8",raw,area])

def moments(area,m,d0):
    data = pinned(prefix+"R562-signed-schur-moments.py","0109183660554175c6d1d66b26435c963ae3f3ee")
    data = edit(data,"m=15",f"m={m}")
    data = edit(data,"8,31,4",f"8,{degree+1},4")
    data = edit(data,".09605485",str(d0),2)
    data = edit(data,"range(0,nt,48)","range(0,nt,16)")
    data = edit(data,"min(nt,st+48)","min(nt,st+16)")
    run_source(data,".py",[sys.executable],[area])

def inertia(area,m,d0):
    data = pinned(prefix+"R571-material25-local-inertia.py","bd5b78e1746a976ade785398c4ccbc767b4e6bb6")
    meta = json.loads((area/"moment-inertia.json").read_text())
    H2 = 1+(1+9*m*m)/4549.86**2
    lower = d0-.000128*H2
    alpha = (math.sqrt(meta["bubble"]*d0)+.000128*H2)/lower
    alpha = math.ceil((alpha+1e-10)*1e6)/1e6
    beta = (math.hypot(meta["zero"][0]/16+.00008435*math.sqrt(H2),meta["zero"][1])
            +math.sqrt(H2)*4.283e-8)/lower
    beta = math.ceil((beta+1e-10)*1e6)/1e6
    data = edit(data,"I('.000002055')","I('.000005')")
    data = edit(data,"'m!==24'",f"'m!=={m}'")
    data = edit(data,"I(5184)",f"I({9*m*m})")
    data = edit(data,".0919088",str(d0))
    data = edit(data,"I('.0917')",f"I('{d0-.00021:.8f}')")
    data = edit(data,".34*meta.zero",f"{alpha}*meta.zero")
    data = edit(data,"1.342*.00008435",f"{(1+math.sqrt(H2)*alpha)*(1+1e-12):.13f}*.00008435")
    data = edit(data,"const rounded=[.000193,.000087]","const rounded=[.01,.01]")
    data = edit(data,".000074050L','.000193L",".000074050L','(exactPrice[0]*(1+1e-11L)+1e-13L)")
    data = edit(data,".000085160L','.000087L",".000085160L','(exactPrice[1]*(1+1e-11L)+1e-13L)")
    line = "with tempfile.NamedTemporaryFile(suffix='.cpp'"
    data = edit(data,line,
       "cpp=once(cpp,'19602*25, span = 50','19602*"+str(m+1)+", span = "+str(2*(m+1))+"')\n"
       +line)
    data = edit(data,"[(160,19),(125,20),(100,20),(147,20),(85,20),(182,19),(65,21),(110,21),(200,19)]",
       "[(100,20),(160,19),(62,21),(45,21),(215,19),(28,22),(86,20),(130,20),(190,19),"
       "(55,21),(72,20),(110,20),(235,19),(39,21),(150,19),(22,22),(182,19),(92,20),(14,23),(65,20),"
       "(265,19),(51,22),(80,20),(121,20),(105,19),(174,19),(10,23),(7,24)]")
    data = edit(data,"['gap']>.000016","['gap']>.0000005")
    data = edit(data,"(area/'r571-inertia.json').write_text(json.dumps(results,indent=2)+'\\n')",
       "out=dict(m="+str(m)+",zeroCoercivity="+repr(lower)+",alpha="+repr(alpha)+",beta="+repr(beta)+
       ",moments=json.loads((area/'moment-inertia.json').read_text()),counts=results)\n"
       "(area/'matched-intermediate-counts.json').write_text(json.dumps(out)+'\\n')")
    caps = pinned(old+"material-arrow-inertia.mjs","02dd54c5456563f782cf65d09fdcc51ba7ea9adb")
    caps = edit(caps,".000948544",".000088311")
    caps = edit(caps,".000083152",".000016163")
    with tempfile.NamedTemporaryFile(mode="w",suffix=".mjs",dir=notes) as cap:
        cap.write(caps)
        cap.flush()
        tag = "src=src.split('const scales=')"
        data = edit(data,tag,
             "src=once(src,'"+old+"material-arrow-inertia.mjs','"+Path(cap.name).name+"')\n    "+tag)
        run_source(data,".py",[sys.executable],[area])

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("stage",choices=["coefficients","moments","inertia"])
    p.add_argument("directory",type=Path)
    p.add_argument("--mode",type=int,choices=[31,39,46],default=31)
    opts=p.parse_args()
    data=opts.directory.resolve()
    if opts.stage=="coefficients":
        coefficients(data)
    else:
        q=1/4549.86
        t=3*opts.mode*q
        d0=math.floor((.1004-2*.437*math.sqrt(.1004)*t-16.4*t*t-39*q*q-1e-10)*1e7)/1e7
        (moments if opts.stage=="moments" else inertia)(data,opts.mode,d0)
