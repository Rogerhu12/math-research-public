"""Move the original scale-four position in the true generator frame, with two rigid lower return sectors."""
import numpy as np
from r859_material_two_jets_with_variations import variable
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import (
    base,flat_weight,layout,EXT,ORD,MUMIN,START,RAD,MAXANGLE,profile)
from r938_complete_lower_return_transported_by_the_disk_normal import section
from r938_intrinsic_upper_material_phase_and_time_interpolation import PhaseMesh
from r938_material_connection_and_compact_spatial_patches_for_the_scale_four_return import bump

def smooth(v):
    a=v.where(v.value>0.,0.).where(v.value<1.,1.)
    return a**4*(35+a*(-84+a*(70-20*a)))

def coordinates(s,p):
    a=variable(s[:,None],(1,0,0));b=variable(p[None,:],(0,1,0))
    x,y,z=base(a,b)
    return a,x,y,z

def derivatives(j,s,p):
    return np.stack([np.broadcast_to(j.at(a,b),(len(s),len(p))) for a,b in ORD],axis=2).reshape(-1,6)

def opening(s,p):
    a,x,_,_=coordinates(s,p);k0,k1,k2,k3,_=layout()
    # The two constant-frame sectors are locked only for the first 1/32 next to the disk.
    gate=smooth((a-(k3-.25))/(.25-1/32))
    ell=profile(RAD,MAXANGLE,MUMIN)[0];v=(x-START)/ell
    y=v.where(v.value>0.,0.).where(v.value<1.,1.)
    strip=64*y**3*(1-y)**3
    return derivatives(1-gate*(1-strip),s,p)

def six_product(h,b):
    h=h[:,:,None];v,vs,vp,vss,vsp,vpp=np.moveaxis(b,1,0)
    w,ws,wp,wss,wsp,wpp=np.moveaxis(h,1,0)
    return np.stack((w*v,ws*v+w*vs,wp*v+w*vp,wss*v+2*ws*vs+w*vss,
                     wsp*v+ws*vp+wp*vs+w*vsp,wpp*v+2*wp*vp+w*vpp),axis=1)

def transported_delta(s,p,t):
    if t==0.:return np.zeros((len(s)*len(p),6,3))
    a,x,y,z=coordinates(s,p);k0,k1,k2,k3,_=layout()
    mu=MUMIN+(1-MUMIN)*t
    c0,j0,ct0,sn0=section(x,MUMIN);c,j,ct,sn=section(x,mu)
    def original(cx,jx):
        low=z-flat_weight(z)*jx
        return x+flat_weight(low)*(cx-x),low
    X0,Z0=original(c0,j0);X,Z=original(c,j)
    dx=X0-c0;dz=Z0+1+j0
    along=ct0*dx-sn0*dz;normal=sn0*dx+ct0*dz
    dX=c+along*ct+normal*sn-X;dZ=-1-j-along*sn+normal*ct-Z
    # Above k1 the original upper field is retained. The weight and its first two derivatives
    # are exactly 1,0,0 from k2 through the actual lower turn.
    g=smooth((a-k1)/(k2-k1))
    dX=(g*dX).where(a.value<k3,0.);dZ=(g*dZ).where(a.value<k3,0.)
    xjet=derivatives(dX,s,p);zjet=derivatives(dZ,s,p)
    return np.stack((xjet,np.zeros_like(xjet),zjet),axis=2)

class DirectorMesh(PhaseMesh):
    def __init__(self,*args,**kwargs):
        import r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk as base_module
        old=base_module.lift_nodes
        def incident(nr,na):
            s,p=old(nr,na);e=layout()[3]
            return (np.unique(np.r_[s,1.0643931435048084,1.1237862870096171,1.3019657175240429,1.3613588610288516,
                                    e-1/64,e-1/32,e-1/16,e-.25]),
                    np.unique(np.r_[p,1.1277512089809514,4.994326782629927,5.155434098198635]))
        base_module.lift_nodes=incident
        try:super().__init__(*args,**kwargs)
        finally:base_module.lift_nodes=old
        windows=[]
        for center,width in ((1.0643931435048084,.21),(1.1237862870096171,.24),(1.3019657175240429,.28),
                             (1.3613588610288516,.27),(1.65,.32),(1.95,.23),(2.16,.18)):
            rad=[v/width**k for k,v in enumerate(bump((self.s-center)/width))]
            for phi,angle_width in ((0.,.77),(1.1277512089809514,.81),(np.pi/2,.78),(np.pi,.93),
                                    (4.994326782629927,.80),(5.155434098198635,.62)):
                angle=[v/angle_width**k for k,v in enumerate(bump(((self.p-phi+np.pi)%(2*np.pi)-np.pi)/angle_width))]
                windows.append(np.stack([(rad[i][:,None]*angle[j]).ravel() for i,j in ORD],axis=1))
        self.b=six_product(opening(self.s,self.p),np.concatenate([self.b,np.stack(windows,axis=2)],axis=2))
        self.nvar=self.b.shape[-1]
        self.transported={}
        # Pose freedom stops at the short locked collar. The full outer lower rim stays free.
        edge=layout()[3]-1/32;r=variable(self.s,(1,0,0));g=1-smooth((r-EXT)/(edge-EXT))
        self.weights=tuple(np.repeat(g.at(i,0),self.na) for i in range(3))
    def sample(self,q,t,tau=.28):
        if t not in self.transported:self.transported[t]=transported_delta(self.s,self.p,t)
        b=self.reference(t);self.raw[t]=b+self.transported[t]
        try:return super().sample(q,t,tau)
        finally:self.raw[t]=b
