"""Locate a joint intrinsic and extrinsic Gauss contact on a specified fixed-metric curved collar."""
import argparse
import importlib
import json
from pathlib import Path
import numpy as np

F=importlib.import_module('2026-12-02-2f975-fixed-c3-five-time-columns')
A=F.A

def intrinsic(f,j,x):
    o=f.original
    m=max(4,len(o.reference[0].ks))
    w=2*np.pi*np.arange(2*m+3)/(2*m+3)
    _,v,u,a,b,d=np.moveaxis(o._jets(j,x,w,0.,o.reference,False),-2,0)
    E=A.dd(v,v).mean(axis=1);G=A.dd(u,u).mean(axis=1)
    Ev=2*A.dd(v,a).mean(axis=1);Gv=2*A.dd(u,b).mean(axis=1)
    Gvv=2*(A.dd(b,b)-A.dd(a,d)).mean(axis=1)
    return (Ev*Gv/E+Gv**2/G-2*Gvv)/(4*E*G)

def extrinsic(y):
    _,v,u,a,b,d=y
    n=np.cross(v,u);area=np.linalg.norm(n,axis=-1)
    norm=n/area[...,None];speed=np.linalg.norm(v,axis=-1)
    aa,bb,dd=1/speed,-A.dd(v,u)/(speed*area),speed/area
    l,m,z=(A.dd(norm,t) for t in (a,b,d))
    p=l*aa**2;q=aa*(l*bb+m*dd);r=l*bb**2+2*m*bb*dd+z*dd**2
    mid=(p+r)/2;rad=np.hypot((p-r)/2,q)
    return mid-rad,mid+rad

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('native','metric','overlay','field','out'):p.add_argument(n,type=Path)
    p.add_argument('--phase',type=int,default=25);p.add_argument('--angles',type=int,default=241)
    args=p.parse_args();f=F.load(args.native,args.metric,args.overlay,args.field)
    hlist=np.linspace(0,np.pi/3,args.phase);u=(2*np.pi/3)*np.arange(args.angles)/args.angles
    radii=np.linspace(.023,.027,17)
    rec=dict(field=f.physical,metric=f.metric_id,source=F.S.sha(__file__),
             angular=args.angles,time=args.phase,radii=radii.tolist(),charts=[])
    for j in (5,0):
        x=(1-radii if j==0 else radii)
        k=intrinsic(f,j,x);all_rows=[]
        for h in hlist:
            y=f.six(j,x,u+h,h)
            a,b=extrinsic(y)
            cur=a*b
            for i,v in enumerate(radii):
                small=np.minimum(abs(a[i]),abs(b[i]))
                for name,value,pick in [('min_absolute_curvature',small,np.argmin),
                                        ('gauss_minimum',cur[i],np.argmin),
                                        ('gauss_maximum',cur[i],np.argmax),
                                        ('absolute_gauss_difference',abs(cur[i]-k[i]),np.argmax)]:
                    z=pick(value);all_rows.append((name,i,float(value[z]),float(u[z]),float(h),
                                                   float(a[i,z]),float(b[i,z]),float(cur[i,z])))
        rows=[]
        for i,v in enumerate(radii):
            d=dict(v=float(v),Kg=float(k[i]),contacts={})
            for name in ('min_absolute_curvature','gauss_minimum','gauss_maximum','absolute_gauss_difference'):
                pool=[r for r in all_rows if r[:2]==(name,i)]
                pick=min if name in ('min_absolute_curvature','gauss_minimum') else max
                d['contacts'][name]=pick(pool,key=lambda r:r[2])[2:]
            rows.append(d)
        rec['charts'].append(dict(chart=j,rows=rows))
        print(json.dumps(dict(chart=j,ring=rows[8])),flush=True)
    tmp=args.out.with_suffix('.tmp.json');tmp.write_text(json.dumps(rec));tmp.replace(args.out)

if __name__=='__main__':
    main()
