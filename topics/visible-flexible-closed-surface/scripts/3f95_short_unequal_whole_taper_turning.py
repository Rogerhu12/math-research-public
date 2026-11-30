"""Whole-taper physical modes for the two-moment position, including its fourth-order flat seam."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('pricing',HERE/'3f95_short_unequal_signed_logsum.py')
P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
M=P.M;J=M.J
ORule=M.Rule
OGrid=M.Grid


class Rule(ORule):
    def __init__(self,seed,x,y,order):
        super().__init__(seed,x,y,order)
        a,ap,app,appp=self.a,self.ap,self.app,self.appp
        f=-a*ap/5.387
        fx=-(ap**2+a*app)/5.387
        fxx=-(3*ap*app+a*appp)/5.387
        v=2*a-1;T=[];Tx=[];Txx=[]
        for i in range(M.X.NX):
            c=Chebyshev.basis(i)
            T.append(c(v));Tx.append(2*ap*c.deriv(1)(v));Txx.append(2*app*c.deriv(1)(v)+4*ap**2*c.deriv(2)(v))
        b,bx,bxx=np.asarray(T).T,np.asarray(Tx).T,np.asarray(Txx).T
        self.rad=[[f[:,None]*b,fx[:,None]*b+f[:,None]*bx,fxx[:,None]*b+2*fx[:,None]*bx+f[:,None]*bxx],
                  [b,bx,bxx]]


class Grid(OGrid):
    def __init__(self,*args):
        super().__init__(*args);self.rule=Rule(args[0],self.x,self.y,args[-1])
        if not np.array_equal(self.rule.all_y,ORule(args[0],self.x,self.y,args[-1]).all_y):
            raise ValueError('changed material quadrature')


def whole_fixture():
    M.Rule=Rule;M.Grid=Grid;M.fixture()
    s=M.N.Surface(10).s
    # The old two-dimensional support stopped at .37. This independent actual coordinate column acts beyond it.
    r=Rule(s,[.375,.383,.396],[0,.0096,.0194,.02648],12);g=r.target()
    z=np.zeros(M.SHAPE);direction=z.copy();direction[0,0,0,0]=.2
    def form(c):
        r.coefficient=c
        j,_=r.phase(.54,g)
        return s.first_form(j)
    p,q=form(z),form(direction)
    diff=float(abs(q-p).max())
    if diff<1e-11:raise AssertionError(diff)
    print(json.dumps(dict(physical_first_coordinate_beyond_old_cut=diff)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixture',action='store_true');p.add_argument('--steps',type=int);q=p.parse_args()
    if q.fixture:P.fixture();whole_fixture()
    if q.steps:
        M.Rule=Rule;M.Grid=Grid;J.exchange=P.exchange
        M.run(q.steps)
