"""Directed local Gauss and oriented endpoint tests for a separately fitted waist."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np

sp=importlib.util.spec_from_file_location('rich_bound',Path(__file__).with_name('3f95_short_waist_correlated_radial.py'))
C=importlib.util.module_from_spec(sp)
sp.loader.exec_module(C)
T,S,I=C.T,C.S,C.I


def original(ph,cn,sn):
    r,rv,rvv,z,zv,zvv,b,bv,bvv,d,dv,dvv=ph
    e=C.rat(S.eps)
    return [(r-3*e*b*cn,e*b*sn,z+e*d*cn),(rv-3*e*bv*cn,e*bv*sn,zv+e*dv*cn),
            (8*e*b*sn,r,-3*e*d*sn),(rvv-3*e*bvv*cn,e*bvv*sn,zvv+e*dvv*cn),
            (8*e*bv*sn,rv,-3*e*dv*sn),(24*e*b*cn-r,8*e*b*sn,-9*e*d*cn)]


def jets(co,v,n,upper):
    sub=[(v,v)]
    ph=C.parts(None,sub,upper,True,False)
    key=C.table(n,co.ks)
    cn=C.trig(n,3,True);sn=C.trig(n,3,False)
    bare=original(ph,cn,sn)
    increment=T.jets(co.params(sub,ph,upper,True),key)
    return [tuple(x+y for x,y in zip(a,b)) for a,b in zip(bare,increment)]


def dual(field,reference,v,arc=32768):
    ref=T.Coeff(reference,arc)
    co=T.Coeff(field,arc)
    raw=np.load(reference,allow_pickle=False)
    m=len(ref.ks);a=raw['c'].reshape(ref.n+ref.mult-2,2*m+1,3)
    if np.any(a[:,:m+1,1]!=0) or np.any(a[:,m+1:][:,:,[0,2]]!=0):
        raise ValueError('mixed mean parity of actual metric')
    n=6*int(np.ceil((2*max(4,len(co.ks),len(ref.ks))+5)/6))
    out=[]
    interval=lambda x:[float(np.min(x.l)),float(np.max(x.h))]
    for upper in (True,False):
        _,V,U,A,B,D=jets(ref,v,n,upper)
        mean=lambda x:C.mean(x)
        E=mean(S.dot(V,V));G=mean(S.dot(U,U))
        Ev=2*mean(S.dot(V,A));Gv=2*mean(S.dot(U,B))
        Gvv=2*mean(S.dot(B,B)-S.dot(A,D))
        K=(Ev*Gv/E+Gv.square()/G-2*Gvv)/(4*E*G)
        _,V,U,A,B,D=jets(co,v,n,upper)
        cross=S.cross(V,U)
        l,h,m=S.dot(cross,A),S.dot(cross,D),S.dot(cross,B)
        det=l*h-m.square()
        for k in range(n//6):
            k2=(k-n//6)%n
            if K.l.min()>0 and min(det.l[0,k],det.l[0,k2])>0 and \
                    (l.h[0,k]<0<l.l[0,k2] or l.h[0,k2]<0<l.l[0,k]):
                out.append(dict(upper=upper,v=str(v),u_fraction_of_2pi=str(Q(k,n)),K=interval(K),
                    initial_l=interval(l[0,k]),terminal_l=interval(l[0,k2]),
                    initial_det=interval(det[0,k]),terminal_det=interval(det[0,k2])))
                break
    return dict(positive_K_opposite_definite=out,field=co.sha,metric=ref.sha,
                archive=hashlib.sha256(field.read_bytes()).hexdigest(),
                reference_archive=hashlib.sha256(reference.read_bytes()).hexdigest(),
                orientation='common increasing flat radius and material longitude; unnormalized normal V cross U',
                scope='excludes an exact continuously C2 isometry with these two oriented endpoint second-form signs')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('reference',type=Path)
    p.add_argument('--v',type=Q,default=Q(3,10))
    o=p.parse_args();print(json.dumps(dual(o.field,o.reference,o.v)),flush=True)

