"""Pull back the same physical annulus by two clamped material-coordinate functions and read its hard ends."""
import numpy as np
import r938_construct_nonconvex_wide_meridians_at_one_common_physical_length_from_the_two_true_hard_graphs as M
from r938_fit_the_complete_nonround_wide_world_by_physical_height_sections_and_measure_every_registered_chain_again import paid

def controls(a,b,length):
    p=length*a[1];q=length*b[1];u=2*length**2*a[2];v=2*length**2*b[2]
    return np.stack((a[0],a[0]+p/5,a[0]+2*p/5+u/20,b[0]-2*q/5+v/20,b[0]-q/5,b[0]))

def bivariate(value,a):
    return np.stack([value[0],value[1]*a[1],value[1]*a[2],
        2*value[2]*a[1]**2+value[1]*a[3],2*value[2]*a[1]*a[2]+value[1]*a[4],
        2*value[2]*a[2]**2+value[1]*a[5]])

def evaluate(base,t,u):
    l,r=base.P.t,base.Q.t
    if np.any(t<l-1e-10) or np.any(t>r+1e-10):raise ValueError('Requested an exterior material coordinate')
    A,Z=base.P.material(u);B,W=base.Q.material(u)
    v=(t-l)/(r-l)
    def state(a,b):
        c=controls(a,b,r-l)
        rows=[]
        for i,j,fac in [(0,0,1),(1,0,1),(0,1,1),(2,0,1),(1,1,1),(0,2,2)]:
            rows.append(fac*np.einsum('ni,in->n',M.basis(v,5,i)/(r-l)**i,c[:,j]))
        return np.stack(rows)
    p=state(A,B);z=state(Z,W);d=base.data(p[0]);src=bivariate(d['Z'],p);gap=bivariate(d['D'],p)
    x=(z[0]-src[0])/gap[0];xt=(z[1]-src[1]-x*gap[1])/gap[0];xu=(z[2]-src[2]-x*gap[2])/gap[0]
    xj=np.stack((x,xt,xu,(z[3]-src[3]-x*gap[3]-2*xt*gap[1])/gap[0],
        (z[4]-src[4]-x*gap[4]-xt*gap[2]-xu*gap[1])/gap[0],(z[5]-src[5]-x*gap[5]-2*xu*gap[2])/gap[0]))
    J=xt*p[2]-xu*p[1]
    if x.min() < -1e-9 or x.max()>1+1e-9:raise ValueError('Material clock escaped the physical annulus')
    x=np.clip(x,0.,1.);co=d['co'];a=d['amp'];T=[]
    for i in range(3):
        T.append(np.einsum('ni,ijn->jn',base.base(x,i),co)+base.B(x,i)*a)
    R,V,K=T
    radial=np.stack((R[0],V[0]*xt+R[1]*p[1],V[0]*xu+R[1]*p[2],
        K[0]*xt**2+2*V[1]*xt*p[1]+2*R[2]*p[1]**2+V[0]*xj[3]+R[1]*p[3],
        K[0]*xt*xu+V[1]*(xt*p[2]+xu*p[1])+2*R[2]*p[1]*p[2]+V[0]*xj[4]+R[1]*p[4],
        K[0]*xu**2+2*V[1]*xu*p[2]+2*R[2]*p[2]**2+V[0]*xj[5]+R[1]*p[5]))
    e=np.stack((np.cos(p[0]),np.sin(p[0]),np.zeros_like(x)),axis=1);eu=np.stack((-e[:,1],e[:,0],e[:,2]),axis=1);ez=np.array([0.,0.,1.])
    f=[radial[0,:,None]*e+z[0,:,None]*ez]
    for i in (1,2):f.append(radial[i,:,None]*e+(radial[0]*p[i])[:,None]*eu+z[i,:,None]*ez)
    for v,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        f.append((radial[v]-radial[0]*p[i]*p[j])[:,None]*e+(radial[i]*p[j]+radial[j]*p[i]+radial[0]*p[v])[:,None]*eu+z[v,:,None]*ez)
    return np.stack(f),dict(minimum_material_jacobian=float(J.min()),minimum_phi_u=float(p[2].min()),minimum_radius=float(radial[0].min()))

def lengths(base,phi,order):
    d=base.data(phi);nodes,w=np.polynomial.legendre.leggauss(order);br=np.unique(np.r_[base.B.knots,base.end_width,1-base.end_width,.125,.365,.636,.875])
    dx=np.diff(br);x=(br[:-1,None]+dx[:,None]*(1+nodes)/2).ravel();w=(dx[:,None]*w/2).ravel()
    g=np.einsum('xi,in->xn',base.base(x,1),d['co'][:,0])+base.B(x,1)[:,None]*d['amp'][0]
    return d['edge_lengths']+w@np.hypot(d['D'][0],g)

def measures(f,x,u,r,n):
    return paid.old.stats(f,np.asarray(x),np.asarray(u),r,n)
