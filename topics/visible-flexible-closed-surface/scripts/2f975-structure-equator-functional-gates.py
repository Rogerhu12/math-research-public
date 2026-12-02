"""Outward full-circle equatorial normal and tangential-functional gates.

The input is the literal R435 waist ancestry after an equator restoration. All
circle means of the trigonometric polynomials in the gate use exact quadrature;
midpoint departures are paid by Bernstein and the radius of each interval.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import importlib
import json
import numpy as np

R=importlib.import_module('3f95_short_waist_correlated_radial')
T,S,I=R.T,R.S,R.I
def plus(a,b):
    return [a0+b0 for a0,b0 in zip(a,b)]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('field',type=Path)
    ap.add_argument('--nodes',type=int,default=4096);ap.add_argument('--arc',type=int,default=4096)
    o=ap.parse_args();co=T.Coeff(o.field,o.arc)
    if co.sha!='efd135564447985747a10f379d8add68095672b5ca86d47de148ddc9fd35765a':
        raise ValueError('literal efd13556 restored waist required')
    if o.nodes<=728:raise ValueError('underintegrated equatorial polynomials')
    root=S.F.Bound()
    _,av=root.enclose(Q(1),Q(1))
    # The defining outer root has P(1)=0 exactly. q=1/2 by symmetry of the
    # base meridian used in the coordinate, independent of the XYZ correction.
    data=S.physical(S.rows([I(1)]),I(0),S.rows([T.box(*av)]),True,False)
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,C,Cv,Cvv=data
    speed=(rv.square()+zv.square()).sqrt()
    qp=-speed/co.arc.L
    qpp=-(rv*rvv+zv*zvv)/(speed*co.arc.L)
    b,bs,bss=[T.stack([x]) for x in co.cell(I(.5))]
    def expand(x):return I(x.l[...,None],x.h[...,None])
    pars=(b,bs*expand(qp),bss*expand(qp).square()+bs*expand(qpp))
    tab=R.table(o.nodes,co.ks)
    dp=T.jets(pars,tab)
    cn=R.trig(o.nodes,3,True);sn=R.trig(o.nodes,3,False);ep=T.rat(S.eps)
    V=plus((rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Cv*cn),dp[1])
    U=plus((8*ep*B*sn,r,-3*ep*C*sn),dp[2])
    M=plus((8*ep*Bv*sn,rv,-3*ep*Cv*sn),dp[4])
    L=plus((24*ep*B*cn-r,8*ep*B*sn,-9*ep*C*cn),dp[5])
    ev=S.norm2(V); gu=S.norm2(U);mix=S.dot(V,U)
    E=R.mean(ev);G=R.mean(gu);Gp=2*R.mean(S.dot(U,M))
    T0=S.dot(S.cross(V,U),L)
    h1=S.dot(V,L)+Gp/(2*E)*ev;h2=S.dot(U,L)+Gp/(2*E)*mix
    # R.mean's common rounding padding is deliberately not used for tiny
    # squares; their interval arithmetic includes a directed sum of magnitudes.
    sq=R.mean(h1.square()+h2.square())
    degree=3*max(4,int(co.ks.max()))
    Bc=T.rat(Q(1,2)*(Q(22,7)*degree/o.nodes)**2)
    nodes=max(float(np.max(abs(T0.l))),float(np.max(abs(T0.h))))
    sup=I(nodes)/(1-Bc)
    lo=(I(float(np.min(T0.l)))-Bc*sup).l
    hi=(I(float(np.max(T0.h)))+Bc*sup).h
    if not (hi<0 or lo>0) or not float(sq.l[0,0])>0:
        raise ArithmeticError(('incomplete interval gate',lo,hi,sq.l,sq.h))
    def pair(q):return [float(q.l.ravel()[0]),float(q.h.ravel()[0])]
    print(json.dumps(dict(field=co.sha,angular_degree=degree,nodes=o.nodes,
             meridian=pair(co.arc.L),E=pair(E),G=pair(G),Gp=pair(Gp),circle_cross_dot_L=[float(lo),float(hi)],
             mean_tangent_functional_norm2=pair(sq)),allow_nan=False),flush=True)

if __name__=='__main__':main()
