"""Finite positive polar curvature fields, evaluated at material points with a fixed physical height and bearing."""
import numpy as np
from scipy.interpolate import BSpline

import r939_apply_a_genuine_height_dependent_rotation_and_linear_horizontal_deformation_to_the_registered_spindle_sphere_with_all_cartesian_derivatives as phys


def polar_from_support(H):
    """From (h,hz,hzz,hphi,hzphi,rho) to q,qz,qzz,qbeta,qzbeta,qbetabeta for q=1/R."""
    h,p,k,hu,b,rho=H
    if np.min(h)<=0 or np.min(rho)<=0:
        raise ArithmeticError('A polar chart needs positive support and curvature radius')
    radius=np.hypot(h,hu)
    q=1/radius
    az=p/h;au=hu/h;v=(b-az*hu)/h
    lzz=k/h-az**2-(h/rho)*v**2
    lzu=(h/rho)*v*(1+au**2)
    luu=1+au**2-(h/rho)*(1+au**2)**2
    return np.array([q,-q*az,q*(az**2-lzz),-q*au,q*(az*au-lzu),q*(au**2-luu)])


def polar_from_cartesian(F):
    """Invert the two actual chart tangents and both Hessian slots to recover the same polar traces."""
    X,T,A=F['X'],F['T'],F['acc'];R=np.linalg.norm(X[:,:2],axis=1)
    er=X[:,:2]/R[:,None];et=np.column_stack((-er[:,1],er[:,0]))
    Ri=np.einsum('ni,nji->nj',er,T[:,:,:2]);bi=np.einsum('ni,nji->nj',et,T[:,:,:2])/R[:,None]
    Rij=np.einsum('ni,njki->njk',er,A[:,:,:,:2])+R[:,None,None]*bi[:,:,None]*bi[:,None,:]
    bij=(np.einsum('ni,njki->njk',et,A[:,:,:,:2])-Ri[:,:,None]*bi[:,None,:]-bi[:,:,None]*Ri[:,None,:])/R[:,None,None]
    J=np.stack((T[:,:,2],bi),axis=2);inv=np.linalg.inv(J)
    dr=np.einsum('nij,nj->ni',inv,Ri)
    rem=Rij-dr[:,0,None,None]*A[:,:,:,2]-dr[:,1,None,None]*bij
    ddr=inv@rem@inv.transpose(0,2,1)
    dq=-dr/R[:,None]**2;ddq=2*dr[:,:,None]*dr[:,None,:]/R[:,None,None]**3-ddr/R[:,None,None]**2
    return np.array([1/R,dq[:,0],ddq[:,0,0],dq[:,1],ddq[:,0,1],ddq[:,1,1]]),J


def sections(world,p,options):
    """Make an explicit trigonometric polynomial per control and angular window from positive atomic measures."""
    lo,hi=options['height_window'];grid=np.r_[np.full(6,lo),options['inner_heights'],np.full(6,hi)]
    space=BSpline(grid,np.eye(len(grid)-6),5,extrapolate=False)
    keep=np.arange(3,len(grid)-9);z=np.array([np.mean(grid[i+1:i+6]) for i in keep])
    if not lo>p.lo or not hi<p.hi:raise ValueError('The varying polar sections must lie strictly inside both fixed cuts')
    n=int(options['samples']);degree=int(options['degree'])
    phi=2*np.pi*np.arange(n)/n
    harmonics=2*np.arange(degree+1)
    factors=(1-np.arange(degree+1)/(degree+1))/(1-harmonics**2)
    windows=options['angular_windows'];coeff=[];floors=[]
    for zz in z:
        H=world.support(np.full(n,zz),phi);h,_,_,hu,_,rho=H
        if min(h.min(),rho.min())<=0:raise ArithmeticError('Invalid source polar section')
        R=np.hypot(h,hu);beta=phi+np.arctan2(hu,h);dbeta=h*rho/R**2
        D=(R/h)**3/rho
        if len(np.unique(np.round(np.mod(beta,np.pi),10)))<=degree:
            raise ArithmeticError('Too few distinct physical bearing lines to give strict Fejer positivity')
        atom=np.exp(-1j*beta[:,None]*harmonics)
        fields=[]
        for f,angle,amp in windows:
            weights=dbeta*D*(1+amp*np.cos(f*(beta-angle)))/dbeta.sum()
            if np.min(weights)<=0:raise ArithmeticError('Polar curvature weights must be positive')
            fields.append((weights@atom)*factors)
        coeff.append(fields);floors.append([D.min(),D.max()])
    return Space(space,keep,np.asarray(coeff),harmonics),np.asarray(floors)


class Space:
    def __init__(self,space,keep,coeff,harmonics):
        self.space=space;self.keep=keep;self.coeff=coeff;self.harmonics=harmonics
        self.shape=coeff.shape[:2]
    def density(self,c):
        return dict(smallest=float(np.min(c)),largest_control_sum=float(np.max(c.sum(axis=1))))
    def table(self,z,beta):
        lo=self.space.t[5];hi=self.space.t[-6];inside=(z>lo)&(z<hi)
        parts=np.array([self.space(np.clip(z,lo,hi),nu=j)[:,self.keep]*inside[:,None] for j in range(3)])
        powers=np.exp(1j*beta[:,None]*self.harmonics)
        powers[:,1:]*=2
        return parts,powers
    def read(self,baseline,table,c):
        """Return true six polar jets after a convex combination. All zero controls give the original function."""
        rr,pp=table;total=c.sum(axis=1)
        a,az,azz=rr@total
        sums=np.einsum('ij,ijh->ih',c,self.coeff)
        # Each angular target is independent of height; only its spline coefficient has a radial derivative.
        def wave(ij,der):
            return np.einsum('nk,kh,nh->n',rr[ij],sums,pp*(1j*self.harmonics)**der,optimize=True).real
        q,qz,qzz,qa,qza,qaa=baseline
        return np.array([(1-a)*q+wave(0,0), (1-a)*qz-az*q+wave(1,0),
            (1-a)*qzz-2*az*qz-azz*q+wave(2,0), (1-a)*qa+wave(0,1),
            (1-a)*qza-az*qa+wave(1,1), (1-a)*qaa+wave(0,2)])
    def project_gradient(self,baseline,table,cost):
        """Adjoint for the zero and two first polar traces. cost has columns (q,qz,qbeta)."""
        q,qz,_,qa,_,_=baseline;rr,pp=table
        source=rr[0]*(cost[:,0]*q+cost[:,1]*qz+cost[:,2]*qa)[:,None]+rr[1]*(cost[:,1]*q)[:,None]
        grad=-source.sum(axis=0)[:,None]*np.ones(self.shape)
        kernels=(rr[0]*cost[:,0,None]+rr[1]*cost[:,1,None]).T@pp
        kernels+=(rr[0]*cost[:,2,None]).T@(pp*(1j*self.harmonics))
        return grad+np.einsum('kh,kjh->kj',kernels,self.coeff).real


def spatial(P,z,beta):
    """Real six-jet in physical (z,beta). Orientation is outward."""
    q,p,k,u,b,v=P;R=1/q;Rz=-p/q**2;Ru=-u/q**2
    Rzz=2*p*p/q**3-k/q**2;Rzu=2*p*u/q**3-b/q**2;Ruu=2*u*u/q**3-v/q**2
    er=np.column_stack((np.cos(beta),np.sin(beta),np.zeros_like(beta)))
    et=np.column_stack((-er[:,1],er[:,0],np.zeros_like(beta)))
    X=R[:,None]*er;X[:,2]=z
    t=Rz[:,None]*er;t[:,2]=1
    a=Ru[:,None]*er+R[:,None]*et;T=np.stack((t,a),axis=1)
    D=np.empty((len(q),2,2,3));D[:,0,0]=Rzz[:,None]*er
    D[:,0,1]=D[:,1,0]=Rzu[:,None]*er+Rz[:,None]*et
    D[:,1,1]=(Ruu-R)[:,None]*er+2*Ru[:,None]*et
    N=np.cross(a,t);N/=np.linalg.norm(N,axis=1)[:,None]
    return dict(X=X,T=T,acc=D,N=N)


def tangents(P,z,beta,J,height,coeff,phase):
    q,p,_,u,_,_=P;R=1/q;C=(p[:,None]*J[:,:,0]+u[:,None]*J[:,:,1])
    er=np.c_[np.cos(beta),np.sin(beta)];et=np.c_[-er[:,1],er[:,0]]
    X=R[:,None]*er;T=-R[:,None,None]**2*C[:,:,None]*er[:,None,:]+R[:,None,None]*J[:,:,1,None]*et[:,None,:]
    O,B,M,_,h=height.field(height.table(z),coeff,phase);a=J[:,:,0]
    xy=phys.apply(O,phys.apply(B,T)+a[:,:,None]*phys.apply(M,X)[:,None,:])
    return np.concatenate((xy,((1+h[1])[:,None]*a)[:,:,None]),axis=2)


def first_trace_cost(P,z,beta,J,height,coeff,phase,S):
    """Pull a cotangent of the true two Cartesian material tangents back to the q, q_z, q_beta traces."""
    q,p,_,u,_,_=P;R=1/q;a=J[:,:,0];g=J[:,:,1]
    er=np.c_[np.cos(beta),np.sin(beta)];et=np.c_[-er[:,1],er[:,0]]
    O,B,M,_,_=height.field(height.table(z),coeff,phase)
    S0=phys.apply(O.transpose(0,2,1),S[:,:,:2]);ST=phys.apply(B.transpose(0,2,1),S0)
    SX=phys.apply(M.transpose(0,2,1),np.einsum('nri,nr->ni',S0,a))
    erT=np.einsum('nri,ni->nr',ST,er);etT=np.einsum('nri,ni->nr',ST,et)
    Rcost=np.sum(SX*er,axis=1)+np.einsum('ni,ni->n',etT,g)
    cotq=-R**2*Rcost+2*R**3*np.sum(erT*(p[:,None]*a+u[:,None]*g),axis=1)
    return np.c_[cotq,-R**2*np.sum(erT*a,axis=1),-R**2*np.sum(erT*g,axis=1)]
