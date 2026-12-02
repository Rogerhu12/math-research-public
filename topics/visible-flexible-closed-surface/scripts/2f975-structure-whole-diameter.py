"""Complete radial interval cover and angular Taylor bound for the fitted waist radius."""
import argparse
import hashlib
import importlib
import json
from fractions import Fraction
from pathlib import Path
import numpy as np

R=importlib.import_module('3f95_short_waist_correlated_radial')
T,S,I=R.T,R.S,R.I


def add(a,b):
    return [x+y for x,y in zip(a,b,strict=True)]


def main():
    p=argparse.ArgumentParser()
    p.add_argument('field',type=Path)
    p.add_argument('--rad',type=int,default=512)
    p.add_argument('--angles',type=int,default=768)
    p.add_argument('--arc',type=int,default=8192)
    o=p.parse_args()
    co=T.Coeff(o.field,o.arc)
    R.exact_at(co.arc)
    n=o.angles;degree=2*max(4,max(map(int,co.ks)))
    factor=I(1)-(S.D.PI*degree/n).square()/2
    if factor.l<=0: raise ValueError('angular Taylor bound needs more nodes')
    tb=R.table(n,co.ks)
    ct,st,phi=tb;cn,sn=R.trig(n,3,True),R.trig(n,3,False)
    ep=T.rat(S.eps)
    root=S.F.Bound()
    ed=sorted({Fraction(i,o.rad) for i in range(o.rad+1)}|{S.d,Fraction(1,10),Fraction(1,4),Fraction(1,2),Fraction(3,4)})
    sub=list(zip(ed,ed[1:]))
    maxnorm2=0.;cells=0;worst=None
    for upper,flat in ((True,False),(False,False),(True,True),(False,True)):
        for early in (True,False):
            boxes=[x for x in sub if (x[1]<=S.d if early else x[0]>=S.d)]
            for j in range(0,len(boxes),12):
                chunk=boxes[j:j+12]
                phys=R.parts(root,chunk,upper,flat,early)
                r,_,_,z,_,_,B,_,_,C,_,_=phys
                c,_,_=co.params(chunk,phys,upper,flat)
                def angular(order):
                    x,y,z0=T.series(c,phi[order])
                    return [x*ct+y*st,-x*st+y*ct,z0]
                X=add((r-3*ep*B*cn,ep*B*sn,z+ep*C*cn),angular(0))
                U=add((8*ep*B*sn,r,-3*ep*C*sn),angular(1))
                L=add((24*ep*B*cn-r,8*ep*B*sn,-9*ep*C*cn),angular(2))
                val=S.norm2(X)
                second=2*(S.norm2(U)+S.dot(X,L))
                sup=I(max(np.max(np.abs(second.l)),np.max(np.abs(second.h))))/factor
                bound=(I(np.max(val.h))+(S.D.PI/n).square()*sup/2).h
                if bound>maxnorm2:
                    maxnorm2=float(bound)
                    worst=[upper,flat,str(chunk[0][0]),str(chunk[-1][1])]
                cells+=len(chunk)*n
    # Inactive region (including the four marked patches) lies inside the
    # cylinder rho<=1.02, abs(z)<=c*fz+0.001; its radius lies below the paid
    # active maximum. The mark amplitude bound is verified in R434/R435.
    inactive=T.rat(Fraction(51,50)).square()+(T.rat(S.c*S.fz)+T.rat(Fraction(1,1000))).square()
    whole=float((2*I(max(maxnorm2,float(inactive.h))).sqrt()).h)
    print(json.dumps(dict(field=co.sha,archive=hashlib.sha256(o.field.read_bytes()).hexdigest(),
              geometry='diameter upper via radius about origin',rad=o.rad,angles=n,arc=o.arc,
              angular_degree=degree,active_nodes_over_closed_radial_intervals=cells,
              active_radius_squared_upper=maxnorm2,inactive_radius_squared_upper=float(inactive.h),
              full_diameter_upper=whole,worst=worst),allow_nan=False),flush=True)


if __name__=='__main__':main()
