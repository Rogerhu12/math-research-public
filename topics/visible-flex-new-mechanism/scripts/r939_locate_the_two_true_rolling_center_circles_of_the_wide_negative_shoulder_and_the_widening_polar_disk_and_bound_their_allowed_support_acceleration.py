"""Physical center traces from the full original tangents, curvature and hard normal map."""
import numpy as np
from fractions import Fraction
from flint import arb,ctx
import r939_join_the_full_wide_shoulder_and_widening_spindles_through_ordered_horizontal_sections_with_both_material_ports as world
import r939_enclose_the_unchanged_true_waist_to_complete_polar_disk_distance_gap_of_the_five_frame_schur_world_and_both_compact_mirror_bending_ranges as proof
PER=2*np.pi

def from_jet(W,r):
    X,T,U,A,M,C=W;cross=np.cross(U,T);area=np.linalg.norm(cross,axis=1)
    N=cross/area[:,None];nh=np.linalg.norm(N[:,:2],axis=1);n=N[:,:2]/nh[:,None]
    tangent=np.column_stack((-n[:,1],n[:,0]))
    def dot(a,b):return np.sum(a*b,axis=1)
    def normalized(v):return (v-dot(v,N)[:,None]*N)/area[:,None]
    nt=normalized(np.cross(M,T)+np.cross(U,A));nu=normalized(np.cross(C,T)+np.cross(U,M))
    X=X-r*N;T=T-r*nt;U=U-r*nu
    pt,pu=[dot(tangent,d[:,:2])/nh for d in (nt,nu)]
    zt,zu=T[:,2],U[:,2];J=zt*pu-zu*pt
    if min(nh.min(),J.min())<=1e-11:raise ValueError(f'The inward center longitude/height loses rank: {nh.min()},{J.min()}')
    p=-N[:,2]/nh
    a,b=[-d[:,2]/nh+N[:,2]*dot(n,d[:,:2])/nh**2 for d in (nt,nu)]
    rho=dot((zt[:,None]*U[:,:2]-zu[:,None]*T[:,:2])/J[:,None],tangent)
    H=np.stack((dot(X[:,:2],n),p,(pu*a-pt*b)/J,dot(X[:,:2],tangent),(zt*b-zu*a)/J,rho))
    return H,Ztuple(X,zt,zu,pt,pu,J),np.arctan2(n[:,1],n[:,0])
def Ztuple(X,zt,zu,pt,pu,J):return (X[:,2],zt,zu,pt,pu,J)

class Donor:
    def __init__(self,obj,upper,r):
        self.obj,self.upper,self.r=obj,upper,r
        if upper:self.s0=obj.H-obj.b+1e-5;self.s1=obj.H-1e-5
        else:self.s0=obj.grid[0];self.s1=obj.grid[-1]
    def section(self,Z,phi):
        Z,phi=np.broadcast_arrays(np.asarray(Z,float),np.asarray(phi,float))
        if self.upper:
            s=np.clip(Z+.16,self.s0,self.s1);u=phi.copy()
        else:
            s=np.clip(Z-.015,self.s0,self.s1)
            a=self.obj.pilot_phi[0]+(phi-self.obj.pilot_phi[0])%PER
            u=np.interp(a,self.obj.pilot_phi,self.obj.pilot)
        for _ in range(40):
            H,(zz,zt,zu,at,au,J),phi0=from_jet(self.obj.raw(s,u),self.r)
            dz=zz-Z;da=np.angle(np.exp(1j*(phi0-phi)))
            if max(abs(dz).max(),abs(da).max())<3e-11:
                if min(H[5].min(),H[0].min())<=0:raise ValueError(f'Nonconvex center port: {H[5].min()}')
                return H
            ds=(au*dz-zu*da)/J;du=(zt*da-at*dz)/J
            # Respect both physical bounds and a common trust radius at each point.
            factor=np.maximum(1.,np.maximum(abs(ds)/.036,abs(du)/.22))
            s=np.clip(s-ds/factor,self.s0,self.s1);u-=du/factor
        raise ArithmeticError(f'Actual inward-center inverse did not close: dz={abs(dz).max()}, da={abs(da).max()}')

def source(archive,ring,r):
    # A second index only expands the saved radial domain of the same local quintic; the true cut is the old ring.
    wide=world.Wide(archive,2);wide.ta=archive['t'][ring]
    u=2*np.pi*np.arange(2048)/2048;W=wide.raw(np.full_like(u,wide.ta),u)
    H,(z,*_),_=from_jet(W,r)
    return wide,float(z.max()+.011),[float(z.min()),float(z.max())]

def cap_certificate():
    ctx.prec=144;a=proof.a
    r=a('.2997');S=a('1.10');h0=a('.69');q=a('.83');H=a('1.30')
    cs=q.cos();ys=[h0*h0,a(1)]
    F=[S*(x*(1-x*(1-cs**2))).sqrt()*cs/(1+x*cs*cs) for x in ys]
    assert all(x>r for x in F)
    gamma=q/h0+a('.040');d=(1-h0*h0*gamma.sin()**2).sqrt()
    E=S*(gamma-h0*h0*(gamma/4-(2*gamma).sin()/8));z=H-S*h0+S*h0*gamma.cos()
    pos=(E**2+z**2).sqrt();center=((E-r*h0*gamma.sin())**2+(z-r*d)**2).sqrt()+r
    assert pos<a('1.4985') and center<a('1.4985')
    return dict(minimum_strong_axis_threshold=[str(x.lower()) for x in F],cap_position_radius_upper=str(pos.upper()),
                inward_ball_union_radius_upper=str(center.upper()),inner_ball_halfwidth_upper=str((r+(S*h0-r)*gamma.sin()).upper()))

def support_window(L,R,span,r):
    # Sharp scalar upper and lower displacements under q_z<=1/(2r); the reversed bound uses the right trace.
    B=1/(2*r);p0=L[1];p1=R[1]
    q=p0/np.hypot(1.,p0);v=p1/np.hypot(1.,p1)
    def upper(s):
        b=s+B*span;good=b<=1
        ans=np.full_like(s,np.inf)
        ans[good]=(np.sqrt(1-s[good]**2)-np.sqrt(np.maximum(0.,1-b[good]**2)))/B
        return ans
    du=R[0]-L[0]
    high=upper(q)-du;low=upper(-v)+du;sl=B*span-(v-q)
    def m(z):return None if np.isposinf(z).all() else float(z.min())
    return dict(upper_displacement_slack=m(high),lower_displacement_slack=m(low),velocity_slack=m(sl),
                source_max_qz=float(np.max(L[2]/(1+p0*p0)**1.5)),target_max_qz=float(np.max(R[2]/(1+p1*p1)**1.5)))
