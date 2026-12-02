"""Directed intrinsic and two principal curvatures on tiny pricing-selected space-time boxes of v=1/40."""
import argparse
from fractions import Fraction as Q
import importlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
A=importlib.import_module('2026-12-02-2f975-fixed-c3-curvature-diameter-point')
P,Z=A.P,A.Z


def intrinsic(e,upper,ph):
    r=e.r436
    ref=P.T.jets(r.ref.params(e.sub,ph,upper,False),P.K.R.table(384,r.ref.ks))
    v,u,a,m,d=P.K.jets(ph,ref,P.K.R.trig(384,3,True),P.K.R.trig(384,3,False))
    mean=P.K.R.even_mean
    E=mean(P.S.norm2(v));G=mean(P.S.norm2(u));Ev=2*mean(P.S.dot(v,a));Gv=2*mean(P.S.dot(u,m))
    Gvv=2*mean(P.S.norm2(m)-P.S.dot(a,d))
    return (Ev*Gv/E+Gv.square()/G-2*Gvv)/(4*E*G)


def curvature(e,upper,prep,iw,ih,n):
    base,fields,cw,sw=e.row(upper,prep,np.array([iw]),n)
    ind=np.array([2*ih+1])
    def trig(k,cos):
        return P.trigbox(ind,12*n,k,cos)[:,None]
    y=P.warp(base,cw,sw,trig(1,True),trig(1,False),P.ratio(Q(e.f.base.k)))
    weights=(P.I(1),trig(3,True),trig(3,False),trig(6,True),trig(6,False))
    out=[[y[i][j]+sum((a*f[i][j] for a,f in zip(weights,fields,strict=True)),P.I(0)) for j in range(3)] for i in range(6)]
    _,v,u,a,m,d=out
    normal=P.S.cross(v,u);area=P.S.norm2(normal).sqrt()
    # Either continuous orientation gives the same two absolute curvatures
    # and the same signed Gaussian product.
    norm=[t/area for t in normal]
    speed=P.S.norm2(v).sqrt();aa=P.I(1)/speed;bb=-P.S.dot(v,u)/(speed*area);dd=speed/area
    l,m,z=(P.S.dot(norm,t) for t in (a,m,d))
    p=l*aa.square();q=aa*(l*bb+m*dd);r=l*bb.square()+2*m*bb*dd+z*dd.square()
    mid=(p+r)/2;rad=((p-r).square()+4*q.square()).sqrt()/2
    eig=[A.bounds((mid+s*rad).square().sqrt()) for s in (-1,1)]
    small=[min(c[i] for c in eig) for i in (0,1)]
    return A.bounds((l*z-m.square())/area.square()),small


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('native','metric','overlay','field','prices','out'):p.add_argument(arg,type=Path)
    p.add_argument('--arc',type=int,default=16384);p.add_argument('--cells',type=int,default=2**22)
    args=p.parse_args()
    f=A.M.load(args.native,args.metric,args.overlay,args.field)
    prices=json.loads(args.prices.read_text())
    if prices['field']!=f.physical or prices['metric']!=f.metric_id:raise ValueError('wrong pricing input')
    rows=[]
    with TemporaryDirectory() as tmp:
        e=Z.Circle(f,args.native,args.metric,args.overlay,args.arc,Path(tmp))
        for chart in prices['charts']:
            j=chart['chart'];upper=j==0;prep=e.prep(upper);kg=intrinsic(e,upper,prep[0])
            center=next(r for r in chart['rows'] if abs(r['v']-.025)<1e-14)
            for label in ('min_absolute_curvature','absolute_gauss_difference'):
                _,w,h,*_=center['contacts'][label]
                iw=int(np.clip(w/(2*np.pi/3)*args.cells,0,args.cells-1))
                ih=int(np.clip(h/(np.pi/3)*args.cells,0,args.cells-1))
                k,small=curvature(e,upper,prep,iw,ih,args.cells)
                rows.append(dict(chart=j,v='1/40',label=label,body_sector_cell=iw,time_cell=ih,
                                 intrinsic=A.bounds(kg),Gaussian=k,min_absolute_principal=small))
    record=dict(field=f.physical,metric=f.metric_id,archive=A.M.S.sha(args.field),source=A.M.S.sha(__file__),
                prices=A.M.S.sha(args.prices),arc=args.arc,denominator=args.cells,rows=rows)
    tmp=args.out.with_suffix('.tmp.json');tmp.write_text(json.dumps(record));tmp.replace(args.out)
    print(json.dumps(record),flush=True)


if __name__=='__main__':
    main()
