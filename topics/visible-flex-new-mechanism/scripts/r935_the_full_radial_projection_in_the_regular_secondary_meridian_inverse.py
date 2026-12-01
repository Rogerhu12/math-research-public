"""Keep the chosen third-order meridian displacement in its actual secondary eigenprojection."""
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.linalg import null_space
from scipy.special import eval_jacobi
from r935_threefold_ground_and_fifth_meridian_equations_on_a_new_even_sextic import FixedInverse,Jacobi,meridian,parts


class Resolvent(FixedInverse):
    def __init__(self,model,cfg,k,co,eigenvalue):
        super().__init__(model,cfg)
        self.k=int(k)
        self.lam=float(eigenvalue)
        if self.lam==0:
            raise ValueError('the pole itself has no regular inverse')
        n=cfg['quadrature']
        z=self.z[:n]
        self.massw=2*self.w[:n]
        s,S,R,Rp,rho,rp,pot,*_=meridian(model,z)
        f=Legendre(co)
        u=s**(k+1)*f(z)
        uz=s**(k-1)*(S*f.deriv()(z)-(k+1)*z*f(z))
        self.u,self.r,self.rp,self.h,self.uz=u,rho,rp,pot,uz
        _,self.labels,self.exps,mat,_=self.blocks[k]
        mass=[]
        for axis,j in self.labels:
            e=self.exps[axis]
            basis=s**e*eval_jacobi(j,max(e-1,0),max(e-1,0),z)
            mass.append(float(self.massw@(u*basis)) if axis<2 else 0.)
        m=np.array(mass)
        self.particular=m/(m@m)
        self.mat=mat
        ker=null_space(m[None,:])
        B=self.weights[:,None]*(mat@ker)
        scale=np.maximum(1.e-19,np.linalg.norm(B,axis=0))
        U,sv,V=np.linalg.svd(B/scale,full_matrices=False)
        use=sv>cfg['svd']*sv[0]
        self.complement=(ker@(V[use].T/scale[:,None]))@(U[:,use].T/sv[use,None])
        self.rank=int(use.sum())
        self.projection_audit={}

    def solve(self,rows,order):
        fields,audit=super().solve(rows,order)
        if order!=3:
            return fields,audit
        k=self.k;n=len(self.u);p=self.p
        cos=2*np.cos(k*p)/len(p);sin=2*np.sin(k*p)/len(p)
        e,d,g=rows
        E=e[:n]@cos;D=d[:n]@sin;G=g[:n]@cos
        u,r,rz,h,uz=self.u,self.r,self.rp,self.h,self.uz
        K=float(self.massw@(-k*k*u*E/(2*r)+k*(uz/r-u*rz/r**2)*D-k*k*u*h*G/(2*r)))
        A=G/(2*r)
        moment=-K/self.lam+float(self.massw@(u*A))
        rhs=np.r_[(e@cos)/self.speed**2,np.sqrt(2)*(d@sin)/(self.speed*self.rho),(g@cos)/self.rho**2]
        x0=self.particular*moment
        x=x0+self.complement@(self.weights*(rhs-self.mat@x0))
        cs=np.zeros((len(self.exps),self.cfg['degree']+1))
        for (axis,j),value in zip(self.labels,x):
            cs[axis,j]=value
        fields[k]=[Jacobi(max(e-1,0),c) for e,c in zip(self.exps,cs)]
        debt=float(np.max(np.abs(self.mat@x-rhs)))
        audit=[(a,self.rank+1,debt) if a==k else (a,b,c) for a,b,c in audit]
        self.projection_audit=dict(k=k,lambda_secondary=self.lam,normalized_L2_squared=float(self.massw@(u*u)),
                                   forcing_negative_work=-K,prescribed_radial_moment=moment,three_row_residual=debt)
        return fields,audit

    def whole_sizes(self,axis,fields):
        from r935_enclose_two_whole_cartesian_meridian_fields_on_the_selected_octic_metric import whole_field_sizes
        return whole_field_sizes(self.model,axis,fields)

    def derivative_sizes(self,fields):
        z,p=self.check_z,self.p
        s,S,R,Rp,rho,rp,*_=meridian(self.model,z)
        out=[]
        for field in fields[:2]:
            Z,T=parts(field,z,p,3)
            energy=np.sum(Z*Z,axis=2)/(1+rp[:,None]**2)+np.sum(T*T,axis=2)/rho[:,None]**2
            out.append(float(np.sqrt(np.max(energy))))
        return out
