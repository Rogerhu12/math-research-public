"""Use the four distinct R395 material cusp exponents to compare both true image endpoints."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location("gram",Path(__file__).with_name("3f95_short_waist_native_complement_gram.py"))
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
A,I,S,rat=C.A,C.I,C.S,C.rat

def circle(q,degree,phase,deriv=0):
    cos=[rat(Q(a,2)) for a in (2,1,-1,-2,-1,1)]
    h=I(3).sqrt()/2
    sin=[I(0),h,h,I(0),-h,-h]
    raw=q[0]*(1 if deriv==0 else 0)
    for k in range(1,degree+1):
        a=(k*phase)%6
        if deriv==0:raw=raw+q[k]*cos[a]+q[degree+k]*sin[a]
        else:raw=raw+k*(-q[k]*sin[a]+q[degree+k]*cos[a])
    return [raw[j] for j in range(3)]

def main(o):
    with np.load(o.archive,allow_pickle=False) as f:
        if A.digest(o.archive)!=o.expected or str(f["target"])!=C.TARGET or str(f["front"])!=C.FRONT:raise ValueError("foreign target/position")
        v,coeff=C.chart_coordinates(f,4)
        degree=(len(coeff[0][0].l)-1)//2
    x=Q(1,12);i=next(i for i,(l,r) in enumerate(zip(v,v[1:])) if l<=x<=r)
    l,r=v[i],v[i+1];p=A.hermite(l,r,coeff[i],coeff[i+1]);h=rat(r-l)
    t=rat((x-l)/(r-l));P=A.at(p,t);V=A.at([(i+1)*c/h for i,c in enumerate(p[1:])],t)
    phases=[];minz=1.
    for time in (0,1):
        positions=[]
        for chart,k in ((1,0),(1,2),(1,4),(4,0)):
            ah=(k-time)%6
            pt=circle(P,degree,ah)
            v0=circle(V,degree,ah);u0=circle(P,degree,ah,1)
            normal=S.cross(v0,u0);unit=normal[2]/S.norm2(normal).sqrt()
            minz=min(minz,float(unit.square().sqrt().l))
            if chart==1:pt[2]=-pt[2]
            # The final common rotation cancels from every same-phase pair distance.
            positions.append(pt)
        phases.append([S.norm2([x-y for x,y in zip(positions[j],positions[i])]).sqrt()
                      for j in range(4) for i in range(j)])
    separation=[(a-b).square().sqrt() for a,b in zip(*phases)]
    print(json.dumps(dict(archive=o.expected,normal_z_abs_lower=minz,pair_separations=[float(v.l) for v in separation],
                         max_pair_lower=max(float(v.l) for v in separation),source=A.digest(__file__))))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("archive",type=Path);p.add_argument("--expected",required=True);main(p.parse_args())

