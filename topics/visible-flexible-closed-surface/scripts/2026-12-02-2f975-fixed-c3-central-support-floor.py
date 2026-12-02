"""Directed relative-Gram values where every edge-supported time/XYZ column vanishes."""
import argparse
from fractions import Fraction as Q
import importlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
A=importlib.import_module('2026-12-02-2f975-fixed-c3-curvature-diameter-point')
P=A.P

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('native','metric','overlay','field','out'):p.add_argument(n,type=Path)
    p.add_argument('--arc',type=int,default=16384)
    a=p.parse_args();f=A.M.load(a.native,a.metric,a.overlay,a.field)
    with TemporaryDirectory() as tmp:
        e=A.Z.Circle(f,a.native,a.metric,a.overlay,a.arc,Path(tmp))
        sites=[]
        for x,w in [(Q(273,40000),Q(6812,10**6)),(Q(0),Q(1,128)),(Q(0),Q(1,12)),(Q(0),Q(1,6))]:
            v=1-x;sub=[(v,v)];ph=P.C.parts(e.root,sub,True,False,v<P.S.d)
            q=1-(e.ar.at(v,v)+P.ratio(Q(1,10)))/e.ar.L
            if not (q.l.min()>.16 and q.h.max()<.84):raise ArithmeticError('point intersects edge support')
            _,_,error=A.row(e,0,x,w,Q(0))
            sites.append(dict(chart=0,x=str(x),w=str(w),h='0',Gram=A.bounds(error),
                              q=A.bounds(q)))
            print(json.dumps(sites[-1]),flush=True)
        selected=np.flatnonzero(f.ix)
        support=[[str(Q(float(f.s.bs.t[i+3]))),str(Q(float(f.s.bs.t[i+9])))] for i in selected]
        assert all(Q(b)<=Q(4,25) or Q(a)>=Q(21,25) for a,b in support)
        assert all(not (Q(a)<=Q(1,2)<=Q(b)) for a,b in support)
    out=dict(field=f.physical,metric=f.metric_id,archive=A.M.S.sha(a.field),source=A.M.S.sha(__file__),
             arc=a.arc,sites=sites,selected_rows=len(support),support=support)
    a.out.write_text(json.dumps(out))
if __name__=='__main__':main()
