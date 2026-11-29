"""Unrestricted horizontal Grassmann coordinates and proper pose for one registered material annulus."""
from copy import copy
import numpy as np
from scipy.interpolate import BSpline
from r785_saved_bridge_rows import RHO,B,LEFT
from r792_fourier_body_and_anchored_pose import spline,Grid as PreviousGrid,rotation,chain
from r799_general_spatial_stiefel_ring import projected_rows,cayley,hopf,material,mul,mp


def apply_pose(m,v):
    return np.einsum('rij,rj->ri',m,v)


class Design:
    def __init__(self,options):
        self.spans=options['spans'];self.k=options['half_frequency_pairs']
        self.nu=np.arange(-self.k,self.k)+.5;self.free=np.abs(self.nu)!=.5
        self.bs,self.n=spline(self.spans)
        self.size=4+self.n*(6+4*(len(self.nu)-2))

    def split(self,x):
        if np.shape(x)!=(self.size,):raise ValueError('Incomplete real design vector.')
        i=4+6*self.n
        return x[:4],x[4:i].reshape(self.n,6),x[i:].reshape(self.n,len(self.nu)-2,2,2)

    def expand(self,prev,x):
        p,h,y=prev.split(x);out=np.zeros(self.size);pn,hn,yn=self.split(out);pn[:]=p
        def insert(raw):
            c=np.zeros((len(prev.bs.c),)+raw.shape[1:]);c[3:-3]=raw
            spl=BSpline(prev.bs.t,c,5)
            for v in self.bs.t[6:-6]:
                if not np.any(abs(spl.t-v)<2e-15):spl=spl.insert_knot(v)
            if len(spl.c)!=len(self.bs.c) or np.max(abs(spl.t-self.bs.t))>2e-15:raise ValueError('Non-nested true radial spline knots.')
            return spl.c[3:-3]
        ids=np.searchsorted(self.nu[self.free],prev.nu[prev.free])
        if not np.array_equal(self.nu[self.free][ids],prev.nu[prev.free]):raise ValueError('Missing an older angular direction.')
        hn[:]=insert(h);yn[:,ids]=insert(y)
        return out


class Grid:
    def __init__(self,old_data,prior_design,prior_x,theta,master,design,extra):
        old=PreviousGrid(old_data,prior_design,0)
        self.r=old.r;self.E=old.E;self.Ep=old.Ep;self.g0=old.theta0
        self.length=old.length;self.zerr=old.zerr;self.D=design;self.theta=theta
        self.prior_scalar=prior_design.split(prior_x)[0][0]
        _,self.prior_pose=old.inputs(prior_x,theta)
        self.orig=old_data['origin'];self.endpoint_c=old.seed[0,:,0]-self.orig
        self.b=np.nan_to_num(np.stack([design.bs(self.r,nu=i) for i in range(3)]));self.w=old.w
        self.x0,self.cent,self.gram=master.eval(self.r,design.nu)
        # The fixed complement's projected columns are independent iff this two-by-two minor is nonsingular.
        minor=self.x0[0][:,~design.free,:];self.chart=np.linalg.svd(minor,compute_uv=False)[:,-1]
        if np.any(self.chart<=2e-8):raise FloatingPointError('Fixed complementary coordinate minor reached the chart boundary.')
        self.N=4*(len(design.nu)-1)+1+2*extra;self.phi=2*np.pi*np.arange(self.N)/self.N
        self.caps=(self.r==float(RHO[-1]*B))|(self.r==float(B))
        self.anchors=self.caps|(self.r==float(RHO[-1]*(B+LEFT)))|(self.r==float(B-LEFT))

    def subset(self,ids):
        g=copy(self)
        for k in ('r','E','Ep','gram','chart','caps','anchors','endpoint_c'):setattr(g,k,getattr(self,k)[ids])
        g.x0=tuple(v[ids] for v in self.x0);g.cent=tuple(v[ids] for v in self.cent);g.prior_pose=tuple(v[ids] for v in self.prior_pose)
        g.b=self.b[:,ids,:];g.w=self.w[:,ids]
        return g

    def physical(self,x,phase=None):
        s,h,y=self.D.split(x);pose=np.einsum('drb,bv->drv',self.b,h)
        y=y[...,0]+1j*y[...,1];free=np.zeros_like(np.array(self.x0))
        free[:,:,self.D.free,:]=np.einsum('drb,bfc->drfc',self.b,y)
        X=cayley(self.x0,projected_rows(self.x0,free));st=hopf(X,self.D.nu,self.N)
        q=pose[:,:,:3].copy();q[:,:,2]+=s[0]*self.w
        A=chain(rotation(*q[:,:,0],0),chain(rotation(*q[:,:,1],1),rotation(*q[:,:,2],2)))
        # Conjugation puts an inner spin in the actual cap's body axis despite the donor's old tilt.
        rot=chain(self.prior_pose[:3],chain(rotation(*(self.g0*self.w),1),chain(A,rotation(*(-self.g0*self.w),1))))
        tr=np.array(self.prior_pose[3:])+pose[:,:,3:]+self.w[:,:,None]*s[None,None,1:]
        c=tuple(v.copy() for v in self.cent);phi=self.phi
        # At the two isolated material boundary circles the native true cap is exactly a
        # rigid circle. Do not replace it by a truncated lift of a tilted tangent.
        for i in np.flatnonzero(self.caps):
            ang=self.g0 if self.r[i]<.1 else 0.;co=np.cos(ang);si=np.sin(ang)
            er=np.stack((co*np.cos(phi),np.sin(phi),-si*np.cos(phi)),axis=1)
            et=np.stack((-co*np.sin(phi),np.cos(phi),si*np.sin(phi)),axis=1)
            for d in range(3):
                st['P'][d][i]=er if d==0 else 0.;st['V'][d][i]=et if d==0 else 0.
                st['J'][d][i]=float(d==0);st['Phi'][d][i]=phi if d==0 else 0.
                c[d][i]=self.endpoint_c[i] if d==0 else 0.
        C=tuple(t+z for t,z in zip(tr,mul(rot,c,apply_pose)))
        o=material(self.r,st,rot,C,self.E)
        k=o['optimal_rate'].copy();kr=o['optimal_rate_r'].copy();k[self.anchors]=0.;kr[self.anchors]=0.
        if phase is not None:k,kr=phase(self.r),phase(self.r,nu=1)
        result=material(self.r,st,rot,C,self.E,(k,kr))
        return result,st,rot,C
