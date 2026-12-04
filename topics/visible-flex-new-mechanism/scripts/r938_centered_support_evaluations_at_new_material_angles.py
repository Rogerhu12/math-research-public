"""Centered support evaluations for new material angles; the full finite-center definition is unchanged."""
import numpy as np
from r938_extended_entropy_arithmetic_for_the_unfinished_actual_height_roots import PreciseSupport,LD

class FastPreciseSupport(PreciseSupport):
    def geometry(self,a,u,c=None,full=True):
        extended=np.asarray(a).dtype==np.dtype(LD) or np.asarray(u).dtype==np.dtype(LD)
        _,_,W=super().geometry(np.asarray(a,dtype=LD),np.asarray(u,dtype=LD),c,full)
        return None,None,W if extended else np.asarray(W,dtype=float)
    def normal_position(self,n,radius=False):
        rows=[];radii=[]
        for v in np.atleast_2d(n):
            v=np.asarray(v,dtype=LD);v/=np.sqrt(np.sum(v*v))
            model=self.small_model(v);p,m,f=model.weights(v[None])
            rows.append(m[0]+f[0]*v)
            if radius:
                D=model.centers-m[0]
                cov=np.einsum('k,ki,kj->ij',p[0],D,D)
                P=np.eye(3,dtype=LD)-v[:,None]*v[None,:]
                radii.append(f[0]*P+P@cov@P/model.temp)
        X=np.asarray(rows,dtype=float)
        return (X,np.asarray(radii,dtype=float)) if radius else X
