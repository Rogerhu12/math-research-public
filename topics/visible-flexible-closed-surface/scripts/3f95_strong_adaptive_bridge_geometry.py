"""Nested interval subdivision for exact R336-geometry consumers on new fields."""
import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def observe(o):
    path=ROOT/"3f95_strong_outer_bridge_geometry.py";s=path.read_text()
    if sha256(path.read_bytes()).hexdigest()!="16d34c7c22aea7dc1e3eb908f216e0073f61d6a35a1ce3242587ab58d2d0c7c7":
        raise ValueError("Wrong exact interval consumer")
    def once(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError("Ambiguous interval instrument")
        s=s.replace(a,b)
    once("sub=max(1,math.ceil(float(W)*o.radial))","sub=max(1,math.ceil(float(W)*o.radial))*FACTOR")
    once("            z0=Q(ii,sub);","""            parent=(str(T),ii//2)
            if PARENTS is not None and parent not in PARENTS:continue
            needed=np.ones(N,dtype=bool) if PARENTS is None else np.isin(np.arange(N)//2,PARENTS[parent])
            z0=Q(ii,sub);""")
    once("            if np.any(~ok)","""            accepted=ok&needed
            badrows=np.flatnonzero((~ok)&needed)
            if len(badrows):CHILDREN[str(T),ii]=badrows.tolist()
            ok=ok|(~needed)
            if np.any(~ok)""")
    once("missing+=int((~ok).sum());cells+=N","missing+=int((~ok).sum());cells+=int(needed.sum())")
    once('            for key,q in (("support"', '            if not accepted.any():continue\n            for key,q in (("support"')
    once('float(np.min(q)))','float(np.min(q[accepted])))')
    once('float(np.max(pn[1]))','float(np.max(pn[1][accepted]))')
    once('float(np.max(mix[1]))','float(np.max(mix[1][accepted]))')
    env=dict(__name__="audited_geometry",__file__=str(path))
    exec(compile(s,str(path),"exec"),env)
    parents=None;rows=[];base=o.angles
    for depth in range(o.depth+1):
        env.update(PARENTS=parents,CHILDREN={},FACTOR=2**depth)
        o.angles=base*2**depth
        result=env["verify"](o)
        if parents is not None and result["cells"]!=4*sum(map(len,parents.values())):
            raise ArithmeticError("A failed parent box was not completely subdivided")
        parents=env["CHILDREN"]
        record=dict(depth=depth,cells=result["cells"],unresolved=result["unresolved"],acceptedBounds=result["bounds"])
        rows.append(record);print(json.dumps(record),flush=True)
        with o.out.with_suffix(".progress.json").open("w") as f:json.dump(rows,f)
        if not parents:break
    ids={k:v for k,v in result.items() if k.endswith("SHA")}
    return dict(**ids,originalSHA=sha256(path.read_bytes()).hexdigest(),adaptiveSHA=sha256(Path(__file__).read_bytes()).hexdigest(),
                nestedBase=[o.radial,base],maximumDepth=o.depth,stages=rows,remaining=sum(map(len,parents.values())) if parents else 0)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("collar","port","seed","frenet","local","out"):p.add_argument(k,type=Path)
    p.add_argument("--radial",type=int,default=2000);p.add_argument("--angles",type=int,default=320)
    p.add_argument("--depth",type=int,default=3);p.add_argument("--collar-modes",type=int,default=320)
    p.set_defaults(height=1.55,kappa=8.68,inlet_only=False)
    o=p.parse_args();r=observe(o)
    with o.out.open("x") as f:json.dump(r,f,indent=2);f.write("\n")
