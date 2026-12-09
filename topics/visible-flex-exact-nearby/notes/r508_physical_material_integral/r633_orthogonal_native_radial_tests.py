"""Exact trial definition by cellwise Legendre projection on the native cubic intervals."""
import numpy as np
from r623_native_reference_material_defects import MASS,ld,leg

D=np.longdouble


class BankProjection:
    def __init__(self,series,x,w):
        # Each binary proposal is a literal degree-11 polynomial in its
        # own exact rational panel coordinate. Define the trial using the
        # EXACT projections; this numerical copy encloses those constants.
        order=np.arange(11)
        self.coeff={}
        self.ranges={}
        scale=D(0)
        for j in np.unique(series.bank):
            indices=np.flatnonzero(series.bank==j)
            if not np.array_equal(indices,np.arange(indices[0],indices[-1]+1)):
                raise ValueError('disconnected occurrence of a native cubic')
            lo=series.edges[indices[0]][0]
            hi=series.edges[indices[-1]][1]
            moments=np.zeros((11,355),dtype=D)
            # These 24 directed nodes integrate degree 11+10=21.
            for i in indices:
                a,b=series.edges[i]
                current=np.asarray(series.d[i],dtype=D)
                sz=np.sqrt(np.sum(MASS*np.sum(abs(current),axis=0)**2))
                scale=max(scale,sz)
                v=leg(2*x-1,11)@current
                t=ld((2*a-lo-hi)/(hi-lo))+ld(2*(b-a)/(hi-lo))*x
                q=leg(t,10)
                moments+=ld((b-a)/(hi-lo))*(q.T@(w[:,None]*v))
            self.coeff[int(j)]=(2*order+1)[:,None]*moments
            self.ranges[int(j)]=(lo,hi)
        # The Legendre coordinates use exact rational endpoints before the
        # extended cast, so only [−1,1] arguments occur. Each signed term is
        # bounded by the sum of input coefficient moduli. Up to 16384 panel
        # sums, 24 Gauss products, 11 coefficient rows and the norm of the
        # reconstruction (sum_{k=0}^{10}(2k+1)=121) fit the separate
        # absolute 3e-8 of the original scale on platforms with >=63 bits.
        if np.finfo(D).nmant<62:
            raise ValueError('extended accumulation required')
        self.scale=scale
        self.fee=D('3e-8')*scale+D('1e-70')

    def value(self,j,l,r,x):
        a,b=self.ranges[j]
        if not a<=l<r<=b:raise ValueError('wrong cubic interval')
        t=ld((2*l-a-b)/(b-a))+ld(2*(r-l)/(b-a))*x
        return leg(t,10)@self.coeff[j]
