"""Whole active support transversality and a horizontal endpoint image witness."""
import argparse
from fractions import Fraction
import hashlib
import importlib
import json
from pathlib import Path
import numpy as np

R=importlib.import_module('3f95_short_waist_correlated_radial')
T,S,I=R.T,R.S,R.I


def add(x,y):
    return [a+b for a,b in zip(x,y,strict=True)]


def main():
    p=argparse.ArgumentParser();p.add_argument('field',type=Path)
    p.add_argument('--rad',type=int,default=512);p.add_argument('--angles',type=int,default=384)
    p.add_argument('--arc',type=int,default=8192);o=p.parse_args()
    co=T.Coeff(o.field,o.arc);R.exact_at(co.arc);root=S.F.Bound();ep=T.rat(S.eps)
    tb=[]
    for half in (0,1):
        ct,st,phi=T.angle_table(o.angles,co.ks,half,0)
        cn,sn=[S.D.trig_table(o.angles,3,k)*(-1)**half for k in (True,False)]
        tb.append((ct,st,phi,cn,sn))
    intervals=sorted({Fraction(i,o.rad) for i in range(o.rad+1)}|{S.d,Fraction(1,10),Fraction(1,4),Fraction(1,2),Fraction(3,4)})
    ranges=list(zip(intervals,intervals[1:]));sup=np.inf;nr=np.inf;off=-np.inf
    xmin=+np.inf;xmax=-np.inf;upp=-np.inf;low=+np.inf;finite=0;area=np.inf;worst=None
    for up,flat in ((True,False),(False,False),(True,True),(False,True)):
        for early in (True,False):
            rr=[z for z in ranges if (z[1]<=S.d)==early]
            for j in range(0,len(rr),12):
                batch=rr[j:j+12];ph=R.parts(root,batch,up,flat,early)
                r,rv,_,z,zv,_,B,Bv,_,C,Cv,_=ph
                pars=co.params(batch,ph,up,flat)
                for ct,st,phi,cn,sn in tb:
                    def local(a,b):
                        x,y,z=T.series(pars[a],phi[b]);return [x*ct+y*st,-x*st+y*ct,z]
                    X=add((r-3*ep*B*cn,ep*B*sn,z+ep*C*cn),local(0,0))
                    V=add((rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Cv*cn),local(1,0))
                    U=add((8*ep*B*sn,r,-3*ep*C*sn),local(0,1))
                    W=S.cross(U,V);norm=S.norm2(W).sqrt();area=min(area,float(np.min(norm.l)))
                    if np.min(norm.l)<=0:raise ArithmeticError('unresolved immersion')
                    n=[(-1 if up else 1)*a/norm for a in W]
                    rho=S.norm2(X[:2]).sqrt()
                    # Positive support transversality and offset ordering in
                    # the exact degree-one tube criterion used by R398/R435.
                    support=((1-T.rat(S.axis)/rho)*S.dot(X[:2],W[:2])+X[2]*W[2])*(I(-1 if up else 1)/norm)
                    offs=T.rat(S.axis)*(X[0]*n[1]-X[1]*n[0]).square()/S.powi(rho-T.rat(S.tube),3)
                    site=np.unravel_index(support.l.argmin(),support.l.shape)
                    if support.l[site]<sup:
                        sup=float(support.l[site]);worst=[up,flat,str(batch[site[0]][0]),str(batch[site[0]][1]),int(site[1])]
                    nr=min(nr,float(np.min(rho.l)))
                    off=max(off,float(np.max(offs.h)))
                    worldx=X[0]*ct-X[1]*st
                    xmin=min(xmin,float(np.min(worldx.l)));xmax=max(xmax,float(np.max(worldx.h)))
                    # For each NONEMPTY closed chart cell this interval encloses
                    # every value, hence any such cell pays an existential bound.
                    low=min(low,float(np.min(worldx.h)));upp=max(upp,float(np.max(worldx.l)))
                    finite+=len(batch)*o.angles
    print(json.dumps(dict(field=co.sha,archive=hashlib.sha256(o.field.read_bytes()).hexdigest(),
            rad=o.rad,angles_per_half=o.angles,arc=o.arc,closed_boxes=finite,
            oriented_support_lower=sup,worst_support=worst,area_density_lower=area,horizontal_radius_lower=nr,
            offset_quotient_upper=off,x_axis_min_interval=[xmin,low],x_axis_max_interval=[upp,xmax],
            positive_minus_negative_support_lower=float((I(upp)+I(xmin)).l)),allow_nan=False),flush=True)


if __name__=='__main__':main()
