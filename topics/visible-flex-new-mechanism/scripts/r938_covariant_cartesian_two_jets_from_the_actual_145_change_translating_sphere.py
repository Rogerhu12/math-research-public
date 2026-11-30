"""Covariant jets of the actual fixed reference, plus mobile-cap and recorded geodesic columns."""
import numpy as np
from r938_material_geodesic_rows_and_nonplanar_directions_on_the_full_sleeve import (
    SpatialSections,smoothstep,chart,canonical,exponential,square,tip_labels,constant,prod)

def contracted_jets(material,Y):
    return np.einsum('nkh,nhd->nkd',material,Y,optimize=True)

class WholeGauss(SpatialSections):
    def __init__(self,size,hot,centers,newcenters,times,independent=False):
        super().__init__(size,hot,centers,times,independent)
        self.parent_n=self.nvar
        u,y,h=np.moveaxis(self.material,-1,0)
        one=constant(np.ones(len(u)))
        mask=one.copy()
        for x,yy,hh in tip_labels()[:2]:
            mask=prod(mask,one-exponential(-square((u-constant(x))/.075)-square((y-constant(yy))/.06)-square((h-constant(hh))/.06)))
        extra=[]
        # These broad affine-cap fields change both ends independently, except the two marked values.
        for d in (-1,1):
            win=prod(mask,smoothstep((d*u-constant(.18))/.27))
            for a in (one,(u-constant(d*.43))/.20,y/.10,h/.10):extra.append(prod(win,a))
        # Each actual recorded patch receives all three linear and six quadratic terms.
        for lab in newcenters:
            x,yy,hh=chart([lab])[0,0]
            a=(u-constant(x))/.081;b=(y-constant(yy))/.064;c=(h-constant(hh))/.064
            w=prod(mask,exponential(-square(a)-square(b)-square(c)))
            for p in (one,a,b,c,square(a),prod(a,b),prod(a,c),square(b),prod(b,c),square(c)):
                extra.append(prod(w,p))
        new=np.stack(extra,axis=2)
        self.extra=np.concatenate((self.extra[:,:,:-2],new,self.extra[:,:,-2:]),axis=2)
        self.nvar=self.old_n+self.extra.shape[2]
        # Pull every derivative back to a common orthonormal initial tangent frame.
        # Subtract the fixed reference Christoffel term before contracting the Hessian.
        F=self.f;T=F[:,1:3];H=F[:,3:6]
        dual=np.linalg.solve(self.g,T)
        gamma=H@dual.transpose(0,2,1)
        self.op=np.zeros((len(F),5,6));self.op[:,:2,1:3]=self.W
        for row,(i,j) in enumerate(((0,0),(0,1),(1,1)),2):
            a=self.W[:,i];b=self.W[:,j]
            coeff=np.stack((a[:,0]*b[:,0],a[:,0]*b[:,1]+a[:,1]*b[:,0],a[:,1]*b[:,1]),axis=1)
            self.op[:,row,3:6]=coeff
            self.op[:,row,1:3]=-np.einsum('ni,nik->nk',coeff,gamma)
        J=contracted_jets(self.op,F)
        n=np.cross(J[:,0],J[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        II=np.einsum('nkd,nd->nk',J[:,2:],n)
        self.K=II[:,0]*II[:,2]-II[:,1]**2
    def sample(self,q,dummy,tau):
        r,pack=super().sample(q,dummy,tau);r=dict(r)
        J=contracted_jets(self.op,pack[0]);T=J[:,:2];H=J[:,2:];n=pack[1]
        kn=np.einsum('nd,nkd->nk',n,H)
        dt=np.sqrt(np.sum((H-kn[:,:,None]*n[:,None,:])**2,axis=2))*tau
        a,b=np.unravel_index(np.argmax(dt),dt.shape)
        gerr=tau**2*(np.prod(pack[6],axis=1)-self.K);i=np.argmax(abs(gerr))
        r['fixed_connection_tangent_hessian']=[float(dt[a,b]),int(b),self.label(a),float(np.mean(dt))]
        r['gauss_equation_after_the_actual_step']=[float(gerr[i]),self.label(i),float(np.mean(abs(gerr)))]
        r['reference_principal_bound_infeasible_at_radius']=int(np.count_nonzero(abs(self.K)*tau**2>1.))
        r['merit']+=.09*np.log1p(float(dt[a,b]))+.08*np.log1p(float(abs(gerr[i])))
        return r,pack
