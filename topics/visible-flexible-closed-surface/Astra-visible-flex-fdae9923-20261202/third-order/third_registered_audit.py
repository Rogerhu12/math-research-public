"""Full own-metric phase defects, angular/curvature defects and exact material witness for the cubic shell."""
from pathlib import Path
import argparse,hashlib
from fractions import Fraction as F
import numpy as np
from third_shell import FullThird
from reference_audit import dot,radial_metric
from chart_collar_march import second_form,unitgram

def run(a):
    FullThird.checkpoint=a.field;FullThird.stage=a.stage;f=FullThird(a.source,a.parent,768)
    co=f.field.sp.c[-1];c=f.third.c[-1];q=F(9,20000);w=2*abs(q*F(float(co[0]))+F(float(c[0]))*F(float(a.stage))+F(float(c[3]))*F(float(a.stage)));print('exact material by centered triples',w,float(w),flush=True)
    y=np.unique(np.r_[0.,(np.arange(a.ny)+.39)/a.ny,.4,.5,1.]);u=(np.arange(a.nu)+.31)*2*np.pi/a.nu
    for h in a.phases:
        worst=[0.]*6; where=[None]*6
        for p in y:
            z=f.physical(p,u);rings=f.ring(float(p));mv,_=f.material_jets(p,u,h*np.pi/3,rings)
            v,w=z[1:3];E,F0,G=dot(v,v),dot(v,w),dot(w,w);M=[None]*3+[E,F0,G];g=unitgram(mv[1],mv[2],M)
            area,l,b,c,up,lo=second_form(*mv[1:]);ref=second_form(*z[1:]);ga=abs(up*lo-ref[-1]*ref[-2]);
            x=z[0];rr=np.sqrt(dot(x,x));rdx=[g,ga,np.maximum(abs(up),abs(lo)),2*rr,abs(F0)/np.sqrt(E*G),np.abs(np.ptp(E)/E.mean())*np.ones_like(E)]
            for j,d in enumerate(rdx):
                k=int(np.argmax(d));s=float(d[k]);
                if s>worst[j]:worst[j]=s;where[j]=(float(p),float(u[k]))
        print('s',h,'gram,Gauss,focal,2maxR,Frel,Ewidth',worst,'where',where,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True);p.add_argument('--field',type=Path,required=True);p.add_argument('--stage',type=float,default=1.);p.add_argument('--ny',type=int,default=73);p.add_argument('--nu',type=int,default=87);p.add_argument('--phases',nargs='+',type=float,default=[0,.25,.5,.75,1]);run(p.parse_args())
