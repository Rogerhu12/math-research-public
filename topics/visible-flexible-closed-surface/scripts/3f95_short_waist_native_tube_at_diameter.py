"""Use the measured diameter and the complete normal-offset controls of this closed family."""
import argparse
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np

sp=importlib.util.spec_from_file_location("sylvester",Path(__file__).with_name("3f95_short_waist_native_curvature_mvt.py"))
M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
F,G,A,S,I,rat=M.F,M.G,M.A,M.S,M.I,M.rat

def main(o):
    art=A.digest(o.archive);src=A.digest(__file__);old=json.loads(o.prior.read_text());D=json.loads(o.diameter.read_text())
    r=Q(o.radius);m=Q(37,100)/r
    if not 0<r<=Q(37,100) or Q(D["diameter_upper"])>10*r:raise ValueError("diameter exceeds ratio budget")
    if (art!=o.expected or old["field"]!=art or old["front"]!=F.C.FRONT or D["field"]!=art or D["front"]!=F.C.FRONT or
        not (D["source"]==F.DIAMETER or
        (D["source"]=="8b0c25fead7e577ab2d8d666526745f8bf7c50ad8fbcc2e83e69307f26d0d2da" and
         D.get("cloud_source")=="7b243a3a86d5e4d016b01c64c2711e14c091affebfd27f7b48be6c41d5071f46")) or A.digest(G.__file__)!=F.LEGACY or A.digest(M.__file__)!="01ce8212858b4d7f582ca89709cc7af421ff114b32ae4aca5a3ecb2b908e2f31"):
        raise ValueError("geometry, diameter, or curvature identities")
    earlier_tube="60642235116e28b1b4ee91bc1ec5c6bfbb049dfdaf503e800f5896c0de625a54"
    if old["source"] not in (F.LEGACY,A.digest(F.__file__),earlier_tube,src):raise ValueError("prior geometry")
    if old["source"] in (earlier_tube,src) and r>Q(old["radius"]):
        raise ValueError("the previous normal tube does not cover the requested radius")
    if o.angles<=0 or o.angles%2 or o.split<1:raise ValueError("lattice")
    with np.load(o.archive,allow_pickle=False) as f:
        if str(f["target"])!=F.C.TARGET or str(f["front"])!=F.C.FRONT:raise ValueError("target")
        charts={j:F.C.chart_coordinates(f,j) for j in (3,4,5)};k=f["c3"].shape[2]-1
    total=2+charts[5][0][-1];paid=Q(old["paid"])
    if paid+sum((Q(v[3])-Q(v[2]) for v in old["pending"]),Q())!=total:raise ValueError("old coverage")
    debt={};inherited=0
    for j,i,l,h,*vals in old["pending"]:
        lo,hi=Q(l),Q(h)
        if not (vals[1]>0 and vals[2]>.37 and vals[4]>0):raise ValueError("normal support or hemisphere still needs a separate proof")
        if vals[0]>0:paid+=hi-lo;inherited+=1;continue
        if j==4 and lo<Q(13,120) and hi>Q(7,120):raise ValueError("a marked curvature panel needs the original second-derivative envelope")
        debt.setdefault((j,i),[]).append((lo,hi,vals))
    bank=G.G.Cells(o.angles,k);angle=S.box(-Q(1,o.angles),Q(1,o.angles))*A.N.M.E.PI
    todo=[];tested=0;small=float(old.get("minimum_new_margin",1.e100))
    for (j,i),parts in sorted(debt.items()):
        axis,data=charts[j];a,b=axis[i:i+2]
        # The two-by-two matrices at scaled jets m*dY,m*d2Y are
        # m*((100/37)*m*I +/- II). This only reexpresses the test |K(Y)|<1/r.
        edges=[rat(m)*data[i],rat(m)*data[i+1]]
        cc,bb=M.setup((a,b),edges,0,bank)
        for l,h,vals in parts:
            for t in range(o.split):
                lo=l+(h-l)*t/o.split;hi=l+(h-l)*(t+1)/o.split;mid=(lo+hi)/2
                margin=M.evaluate(cc,bb,rat((mid-a)/(b-a)),S.box((lo-a)/(b-a),(hi-a)/(b-a)),S.box(lo-mid,hi-mid),angle)
                if not np.isfinite(margin):raise ValueError("curvature bounds")
                if margin>0:paid+=hi-lo;small=min(small,margin)
                else:todo.append([j,i,str(lo),str(hi),margin,*vals[1:]])
                tested+=1
    if paid+sum((Q(t[3])-Q(t[2]) for t in todo),Q())!=total:raise ValueError("new coverage")
    audit=dict(field=art,front=F.C.FRONT,source=src,prior=A.digest(o.prior),diameter=A.digest(o.diameter),
               radius=str(r),angles=o.angles,split=o.split,paid=str(paid),total=str(total),tests=tested,
               previous_margin_releases=inherited,minimum_new_margin=small,pending=todo)
    o.out.write_text(json.dumps(audit)+"\n");print(json.dumps({**audit,"pending":len(todo)}),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("archive","prior","diameter","out"):p.add_argument(key,type=Path)
    p.add_argument("--expected",required=True);p.add_argument("--radius",default="369/1000")
    p.add_argument("--angles",type=int,default=1536);p.add_argument("--split",type=int,default=3)
    main(p.parse_args())
