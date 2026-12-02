"""Evaluate both actual C2 shoulders of the frozen-metric Cauchy-front candidate."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

from cauchy_front import March,OriginalMetric
from matched_center import cauchy,dot,original,profiles
from audit_original import derivative_angle


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    p.add_argument("--extent",type=float,default=.008);p.add_argument("--order",type=int,default=22)
    p.add_argument("--phase",type=float,default=.23)
    p.add_argument("--widths",nargs="+",type=float,default=[.035,.055,.08])
    p.add_argument("--c0",type=float,default=.002);p.add_argument("--reference-order",type=int,default=768)
    args=p.parse_args();sys.path.insert(0,str(args.source))
    from meridian_piecewise_evaluator import activate
    from window_fixed_fit import WindowField
    activate();field=WindowField(args.source)
    u=2*np.pi*np.arange(args.reference_order)/args.reference_order
    xi=brentq(lambda y:original(field,y,np.array([0.]),u)[1][-1],.50004,.50009,xtol=5e-15)
    metric=OriginalMetric(field,xi,u,args.extent)
    e,r,_,ry,_=metric.literal(xi)
    n=3*(args.order+8);theta=2*np.pi*np.arange(n)/n
    central=original(field,xi,theta,u)[0]
    X=cauchy(r,ry/np.sqrt(e),theta,args.c0,.1)[0];X[:,2]+=central[0,:,2].mean()
    N=192;theta=2*np.pi*(np.arange(N)+args.phase)/N
    for sign in (-1,1):
        fr=March(metric,xi,X,args.order,sign*args.extent,.65)
        if abs(fr.end-xi-sign*args.extent)>1e-11:
            print(json.dumps(dict(front_failed=fr.failure,side=sign,actual_end=fr.end)),flush=True)
            continue
        boundary=fr.end
        old=original(field,boundary,theta,u)[0]
        new=fr.jets(boundary,N,args.phase)
        dif=np.array([new[j]-old[j] for j in (0,1,3)])
        d1=derivative_angle(dif,1);d2=derivative_angle(dif,2)
        for width in args.widths:
            delta=1e-5
            # Radial graft agrees through order two with the front at its boundary
            # and with the original complete shell at the far side of the shoulder.
            ys=boundary+sign*np.unique(np.r_[np.linspace(0,width,101),delta*np.linspace(0,1,23)])
            bounds={}
            def keep(key,values,y):
                j=int(np.argmax(values))
                if key not in bounds or values[j]>bounds[key][0]:bounds[key]=[float(values[j]),float(y),j]
            for y in ys:
                old,(e,r,*_)=original(field,y,theta,u)
                w,wp,wpp=profiles(y-boundary,width,delta)
                def term(a,x):return np.einsum("i,iaj->aj",a,x)
                add=np.stack((term(w,dif),term(wp,dif),term(w,d1),term(wpp,dif),term(wp,d1),term(w,d2)))
                X0,Y,T,YY,YT,TT=old+add
                E,F,G=dot(Y,Y),dot(Y,T),dot(T,T)
                P,Q,R=E/e-1,F/(np.sqrt(e)*r),G/r**2-1
                gram=abs(P+R)/2+np.hypot((P-R)/2,Q)
                normal=np.cross(Y,T);area=np.linalg.norm(normal,axis=1);normal/=area[:,None]
                a,b,c=dot(YY,normal),dot(YT,normal),dot(TT,normal)
                H=(G*a-2*F*b+E*c)/(2*area**2)
                k=abs(H)+np.sqrt(np.maximum(0,H**2-(a*c-b*b)/area**2))
                E0,F0,G0=dot(old[1],old[1]),dot(old[1],old[2]),dot(old[2],old[2])
                dy,du=add[1:3]
                slope=np.sqrt(np.maximum(0,(G0*dot(dy,dy)-2*F0*dot(dy,du)+E0*dot(du,du))/(E0*G0-F0**2)))
                keep("gram",gram,y);keep("curvature",k,y);keep("difference",np.linalg.norm(add[0],axis=1),y)
                keep("differential_change",slope,y)
            print(json.dumps(dict(physical_splice=True,side=sign,c0=args.c0,order=args.order,
                                  central_extent=args.extent,width=width,boundary=boundary,
                                  jets=np.linalg.norm(dif,axis=-1).max(axis=1).tolist(),audit=bounds)),flush=True)


if __name__=="__main__":
    main()
