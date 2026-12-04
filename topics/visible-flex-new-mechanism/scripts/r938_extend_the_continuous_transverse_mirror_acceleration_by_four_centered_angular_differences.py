"""A C2 transverse lift of one continuous radial trace, using a fourth primitive and normalized moments."""
from math import comb, factorial

import numpy as np
from scipy.interpolate import BPoly


def build_trace(source, knots, tolerance, max_depth):
    """Use one C0 piecewise quartic; the first and last control on adjacent spans are literally shared."""
    interior=np.array([.25,.5,.75])
    probes=np.array([.0694318442029737,.3300094782075719,.6699905217924281,.9305681557970262])
    n=4
    interp=np.stack([comb(n,j)*interior**j*(1-interior)**(n-j) for j in range(n+1)],axis=1)
    check=np.stack([comb(n,j)*probes**j*(1-probes)**(n-j) for j in range(n+1)],axis=1)
    inv=np.linalg.inv(interp[:,1:-1])
    controls=[];edges=[knots[0]];errors=[]
    values={}
    def node(x):
        if x not in values:values[x]=np.asarray(source(np.array([x]))[0],dtype=float)
        return values[x]
    def part(a,b,depth):
        l,r=node(a),node(b)
        val=np.asarray(source(a+(b-a)*interior))
        inner=np.einsum('ij,j...->i...',inv,val-np.multiply.outer(interp[:,0],l)-np.multiply.outer(interp[:,4],r))
        coef=np.concatenate((l[None],inner,r[None]),axis=0)
        err=np.max(abs(np.einsum('ij,j...->i...',check,coef)-source(a+(b-a)*probes)))
        if err>tolerance and depth<max_depth:
            m=(a+b)/2
            part(a,m,depth+1);part(m,b,depth+1)
            return
        if not np.isfinite(err) or err>tolerance:raise ArithmeticError('Transverse acceleration interpolation did not resolve a span')
        edges.append(b);controls.append(coef);errors.append(err)
    for a,b in zip(knots[:-1],knots[1:],strict=True):
        if not b>a:raise ValueError('Trace knots must be strictly increasing')
        part(float(a),float(b),0)
    return BPoly(np.stack(controls,axis=1),np.asarray(edges),extrapolate=False),dict(
        spans=len(controls),largest_independent_probe_error=float(max(errors)),
        largest_absolute_control=float(np.max(np.abs(np.asarray(controls)))),interpolation_tolerance=tolerance)


class FourDifferences:
    def __init__(self,poly):
        self.poly=poly
        # The highest integrand power is three times a degree-four Bernstein trace.
        self.nodes,self.weights=np.polynomial.legendre.leggauss(4)
        self.nodes=(self.nodes+1)/2;self.weights=self.weights/2

    def value(self,x):
        return self.poly(np.clip(x,self.poly.x[0],self.poly.x[-1]))

    def moments(self,s,probes):
        """Return int_0^1 (1-t)^(3-m)/(3-m)! [C(s+rt)-C(s)] dt for each query r; m=4 is point evaluation."""
        shape=probes.shape;offset=probes.ravel();base=self.value(s)
        work=np.zeros((5,len(offset))+base.shape)
        flat=base.size;current=base.ravel();breaks=self.poly.x-s
        for sign in (-1,1):
            idx=np.flatnonzero(sign*offset>0)
            if not idx.size:continue
            q=sign*offset[idx];inside=sign*breaks
            x=np.unique(np.r_[0.,q,inside[(inside>0)&(inside<q.max())]])
            a=x[:-1];h=np.diff(x)
            z=a[:,None]+h[:,None]*self.nodes[None,:]
            y=self.value(s+sign*z).reshape((len(h),len(self.nodes),flat))-current
            where=np.searchsorted(x,q)-1
            # Each signed cumulative moment is scaled at its evaluation point. The
            # negative half is integrated in positive radius, with its own field.
            store=[]
            for k in range(4):
                incr=h[:,None]*np.einsum('ij,ijd,j->id',z**k,y,self.weights,optimize=True)
                ints=np.cumsum(incr,axis=0)[where]/q[:,None]**(k+1)
                store.append(ints)
            for m in range(4):
                n=3-m
                I=sum((-1)**k*store[k]/(factorial(k)*factorial(n-k)) for k in range(n+1))
                work[m,idx]=I.reshape((len(idx),)+base.shape)
            work[4,idx]=self.value(s+offset[idx])-base
        return work.reshape((5,)+shape+base.shape)

    def jet(self,s,v,scale,side):
        """Rectangular radial/angle jets. At a mirror only the radial derivatives of the first angular trace and the physical two-jet are required."""
        if not scale>0 or side not in (0,1):raise ValueError('A positive scale and a mirror side are required')
        v=np.asarray(v,dtype=float)
        if v.ndim!=1 or np.any((v<0)|(v>1)):raise ValueError('The quarter parameter must lie in [0,1]')
        t=v if side==0 else 1-v;orientation=1-2*side
        weights=np.array([1.,-4.,-4.,1.]);shifts=scale*np.array([-2.,-1.,1.,2.])
        base=self.value(s);extra=(None,)*base.ndim
        J=np.zeros((3,3,len(v))+base.shape)
        for j in range(3):
            J[0,j]=((orientation**j/factorial(2-j))*t**(2-j))[(slice(None),)+extra]*base
        idx=np.flatnonzero(t>0)
        if not idx.size:return J
        d=t[idx];allI=self.moments(s,shifts[:,None]*d[None,:])
        for i in range(3):
            coeff=weights*shifts**(4-i)
            for j in range(3):
                out=sum(comb(j,k)*(-1)**(j-k)*factorial(j-k+1)*
                        np.einsum('a,ax...->x...',coeff,allI[i+k]) for k in range(j+1))
                factor=(orientation**j/(2*scale**4))*d**(2-i-j)
                J[i,j,idx]+=factor[(slice(None),)+extra]*out
        # C'(s) and C''(s) along a composite radial polynomial need not exist at
        # every knot. J[1:,2] at t=0 are unused by the length and six-jet readers.
        return J
