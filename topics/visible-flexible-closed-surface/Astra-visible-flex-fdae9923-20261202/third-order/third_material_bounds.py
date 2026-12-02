"""Exact lower material motion and elementary diameter/marker-separation bounds of the cubic field."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys,argparse,numpy as np

def check(a):
    P=np.load(a.field);co=P['coeff'];zero=P['zero'].reshape(2,2);digest=lambda v:sha256(v.astype('<f8').tobytes()).hexdigest()
    assert digest(co)=='d74313c4a655c4298120de1aa1c628434dd5f5567c4a4580a8d9f4c4a8c002af' and digest(zero)=='eced88559e772ae30baed4dbf1f3a683eb009fca575a952e8677f9e62294dcb8'
    assert np.array_equal(P['knots'],np.r_[np.zeros(6),np.arange(1,256)/256,np.ones(6)])
    sys.path.insert(0,str(a.source));from finite_twojet import splines
    sp=splines(256);assert digest(sp.c)=='bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411'
    frac=lambda p:F(float(p));mag=[frac(x) for x in abs(co).max(axis=0)];M=[frac(x) for x in abs(zero).max(axis=0)]
    v=(M[0]+mag[0]+mag[3],mag[1]+mag[4],M[1]+mag[2]+mag[5]);d=F(73,10000);assert sum(x*x for x in v)<d*d
    mat=2*abs(F(9,20000)*frac(sp.c[-1,0])+frac(co[-1,0])+frac(co[-1,3]));D=F(126201,100000)+2*d
    print('component bounds',[float(w) for w in v],'position',float(d),'material',mat,float(mat),'diameter',float(D),'ratio',float(mat/D),'abs height on shell lower',float(F(7,1000)-v[2]))
    assert mat/D>F(568,10000) and F(7,1000)-v[2]>F(54,10000)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--field',type=Path,required=True);check(p.parse_args())
