"""Projected third fields and the pole-subtracted physical fifth scalar on one numerical three-mode ring."""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.sparse import bmat,csr_matrix,diags
from scipy.sparse.linalg import spsolve
from scipy.linalg import solve_banded

from r935_missing_regular_harmonics_at_the_certified_double_octic import product
from r935_recompute_the_quartic_and_two_secondary_works_on_four_mode_meridians import Works


class Fifth(Works):
    def response(self,T):
        g=self.g
        first={-13,-3,3,13}
        sectors=sorted({abs(k) for k in product(first,set(self.even)|{-k for k in self.even})})
        result=np.zeros_like(self.first[3]);unit=None;reports={}
        for j in sectors:
            E,J,G=self.h(T,j)
            rhs=(j*(E+(g.potential-1)*G)/2+self.der(J,-1)+2*g.z*J)/(g.V*g.u**2)
            if j in self.y:
                y=self.y[j]*np.sqrt(g.dx)
                col=csr_matrix(y[:,None])
                H=diags((g.off,g.diagonal(j),g.off),(-1,0,1),format='csr')
                K=bmat([[H,col],[col.T,None]],format='csc')
                aug=spsolve(K,np.r_[rhs,0.])
                beta=aug[:-1];coef=float(aug[-1])*np.sqrt(g.dx)
                reports[str(j)]=dict(rhs_projection=coef,ibp_projection=self.pair(T,j),
                    compatibility_discrepancy=float(coef-self.pair(T,j)))
                if j==5:
                    # beta is orthogonal to the normalized eigenfunction, so add this rank-one residue separately.
                    b=g.u*self.y[j];a=-j*b
                    c=(g.rho*self.der(b,1)-g.rhox*(j*a+b))/(j*g.u**2)
                    unit=self.wave(j,(a,b,c))
            else:
                band=np.zeros((3,g.n));band[0,1:]=g.off;band[1]=g.diagonal(j);band[2,:-1]=g.off
                beta=solve_banded((1,1),band,rhs,check_finite=False)
            b=g.u*beta;a=-G/(2*g.rho)-j*b
            c=(g.rho*self.der(b,1)-g.rhox*(j*a+b)+J)/(j*g.u**2)
            result+=self.wave(j,(a,b,c))
        return result,unit,reports

    def fields(self,der):
        # All circular Cartesian displacements respect the equator: horizontal even, vertical odd.
        x,p=der;n=self.g.n
        reflect=x[::-1]*np.array([-1.,-1.,1.])
        xx=np.gradient(np.concatenate((reflect,x)),self.g.dx,axis=0,edge_order=2)[n:]
        def angle(v):
            co=np.fft.rfft(v,axis=1)
            k=np.arange(co.shape[1],dtype=float);k[-1]=0.
            return np.fft.irfft(co*(1j*k[None,:,None]),n=v.shape[1],axis=1)
        return [x,p,xx,angle(x),angle(p)]

    def reference(self,P):
        g=self.g
        x=np.stack((g.rhox[:,None]*self.cp,g.rhox[:,None]*self.sp,
                    g.u[:,None]**2*np.ones_like(self.cp)),axis=-1)
        p=np.stack((-g.rho[:,None]*self.sp,g.rho[:,None]*self.cp,
                    np.zeros((g.n,len(self.p)))),axis=-1)
        return np.stack((x,p))/np.sqrt(P)

    def physical(self,V,W,U,unit,P):
        A=[self.fields(self.reference(P))]
        scale=np.sqrt(P);A.extend(self.fields(v*scale) for v in (V,W,U))
        aux=self.fields(unit*scale)
        def dot(v,w):return np.einsum('ijq,ijq->ij',v,w)
        def met(v,w):return [dot(v[0],w[0]),dot(v[0],w[1]),dot(v[1],w[1])]
        def norder(d):
            return sum(np.cross(A[i][0],A[d-i][1]) for i in range(d+1))
        normals=[norder(d) for d in range(4)]
        def adj(d):
            return [sum(dot(normals[i],A[d-i][j]) for i in range(d+1)) for j in (4,3,2)]
        def prod(a,b):return a[0]*b[0]-2*a[1]*b[1]+a[2]*b[2]
        s2,s3=adj(2),adj(3)
        mix=[a+b for a,b in zip(met(A[1],A[2]),met(A[2],A[1]),strict=True)]
        denom=dot(normals[0],normals[0])
        dn=np.cross(aux[0],A[0][1])+np.cross(A[0][0],aux[1])
        unitadj=[dot(dn,A[0][j])+dot(normals[0],aux[j]) for j in (4,3,2)]
        # Conventional common factor, 2 hemispheres and angular integral.
        measure=4*np.pi*self.g.dx/len(self.p)
        vals=(2*prod(s2,met(A[2],A[2]))+3*prod(s3,mix))/denom
        pole=3*prod(unitadj,mix)/denom
        est=lambda a:float(measure*np.sum(a))
        return dict(regular=est(vals),unit=est(pole),regular_abs=est(np.abs(vals)),
                    unit_abs=est(np.abs(pole)),outer_cutoff_regular=est(vals[-4:]))

    def on_ray(self,ray,axis,eigen,fixed_q=None):
        x=ray['x'];q=axis*np.sqrt(ray['s']) if fixed_q is None else fixed_q;P=np.array([1+q,1-q,1.])
        V=self.first[3]+x*self.first[13]
        W=self.second(self.strain(V,V,P,True));T=self.strain(V,W,P)
        U,unit,proj=self.response(T)
        v=self.physical(V,W,U,unit,P);c=proj['5']['rhs_projection']
        v['numerator']=c*v['unit'];v['pole_subtracted_product']=eigen*v['regular']+v['numerator']
        v['full']=None if eigen==0 else v['regular']+v['numerator']/eigen
        return dict(x=x,q=float(q),eigenvalue=eigen,projections=proj,fifth=v,**self.radius_check(q))
