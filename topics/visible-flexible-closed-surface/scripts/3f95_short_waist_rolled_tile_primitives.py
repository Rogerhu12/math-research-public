"""Evaluate the certified R421 angular primitives only at requested curvature cells."""
import importlib.util
from fractions import Fraction as Q
from pathlib import Path
import numpy as np


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


P = module('3f95_short_waist_rolled_sparse_phase_cells')
E, I = P.E, P.I

class Prefix:
    """The two true primitives use all angular cells. Higher jets use only a selected slice."""
    def __init__(self, n):
        assert n % 6 == 0
        self.n = n
        j = np.arange(n, dtype=np.int64)
        ds = 2 * E.PI / n
        alpha = E.alpha
        self.k = E.rat(1) + E.rat(2*alpha**2) + E.S.box(-12*alpha**4, alpha**4/12)
        self.lam = (self.k.square() - 1).sqrt()
        f3, g3 = E.trig(n,j,3), E.trig(n,j,3,True)
        ell, d = f3*E.rat(alpha), g3*E.rat(3*alpha)
        sl,cl = E.S.D.small_trig(ell), E.S.D.small_trig(ell,True)
        w = (cl*cl + d*d).sqrt()
        dcells = ds*(1-w/self.k)
        self.delta = E.anyprefix(dcells,E.cumulative(dcells))
        sd,cd = E.S.D.small_trig(self.delta), E.S.D.small_trig(self.delta,True)
        cx,sx = E.trig(n,j,cos=True), E.trig(n,j)
        self.cu = E.unit(cx*cd+sx*sd)
        self.su = E.unit(sx*cd-cx*sd)
        dg = [E.rat(E.r0)*(z-ref) for z,ref in zip((-cl*sd,cl*cd,sl),(0,1,0))]
        blocks = [z*(w/self.k)*ds for z in E.toworld(dg,self.cu,self.su)]
        sums = [E.cumulative(z) for z in blocks]
        start = [-sums[0][n//3]*E.rat(Q(2,3)), I(0), -sums[2][n//2]/2]
        self.gamma = E.tolocal([v+E.anyprefix(z,s) for v,z,s in zip(start,blocks,sums)],
                                self.cu,self.su)

    def selected(self, ids):
        n,alpha,k,lam = self.n,E.alpha,self.k,self.lam
        f3,g3 = E.trig(n,ids,3), E.trig(n,ids,3,True)
        ell = E.Jet(f3,3*g3,-9*f3)*E.rat(alpha)
        d = E.Jet(g3,-3*f3,-9*g3)*E.rat(3*alpha)
        sl,cl=E.pair(ell)
        w=(cl*cl+d*d).sqrt()
        delta=self.delta[ids]
        sd,cd=E.pair(E.Jet(delta,1))
        T=[-cl*sd,cl*cd,sl]
        normal=[(-cl*cd+d*sl*sd)/w,(-cl*sd-d*sl*cd)/w,d*cl/w]
        binormal=E.S.cross(T,normal)
        e=[(-x+y*lam)/k for x,y in zip(normal,binormal)]
        N=E.S.cross(e,T)
        U=(cl*cl+2*d*d)*sl-9*cl*ell
        beta=(U*(-k/lam))/(w*w*w)
        A=[q*(beta*beta)*(lam/E.rat(E.r0)) for q in N]
        rate=k/w.v
        def deriv(row):
            return [[a.v for a in row],[a.d*rate for a in row],
                    [(a.dd-a.d*w.d/w.v)*rate.square() for a in row]]
        er=((1,0,0),(0,1,0),(-1,0,0))
        e=[[v-I(ref) for v,ref in zip(row,er[i])] for i,row in enumerate(deriv(e))]
        tu=deriv(T)
        dg=[E.rat(E.r0)*(a-v) for a,v in zip(tu[0],er[1])]
        ddg=[E.rat(E.r0)*(a-v) for a,v in zip(tu[1],er[2])]
        return [[x[ids] for x in self.gamma],dg,ddg],e,deriv(A),delta,self.cu[ids],self.su[ids]


def check():
    n=384
    ids=np.array([0,1,2,17,61,127,128,191,192,278,383])
    old=E.analytic(n)
    new=Prefix(n).selected(ids)
    def compare(a,b):
        if isinstance(a,(list,tuple)):
            assert len(a)==len(b)
            for x,y in zip(a,b):compare(x,y)
        else:
            x=a[ids] if np.ndim(a.l) else a
            assert np.array_equal(x.l,b.l) and np.array_equal(x.h,b.h)
    compare(old,new)
    print('original R421 and streamed primitives agree at all selected endpoints',flush=True)

if __name__=='__main__':check()
