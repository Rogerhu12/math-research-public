"""Blend the actual inclined upper rigid motion with the folded disk across the full free shoulder."""
import numpy as np
from r859_material_two_jets_with_variations import variable
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import (
    layout,RAD,MAXANGLE,MUMIN,START,WALLRAD,EXT,integral,profile,ORD,field)
from r938_true_generator_frames_and_two_short_rigid_sectors_at_the_lower_rim import (
    DirectorMesh,coordinates,smooth,section,derivatives,six_product)
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import product,rotation_differential,time_basis
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import Mesh

def S5(x):
    v=x.where(x.value>0.,0.).where(x.value<1.,1.)
    return v**3*(10+v*(-15+6*v))

def folded_world(s,p,t):
    if t==0:return field(s,p,0.).reshape(-1,6,3)
    a,u,v,z=coordinates(s,p);k0,k1,k2,k3,_=layout()
    y=k3-a;rho,H=integral(y,WALLRAD,np.pi/2,1.)
    h=H.where((a.value>=k2)&(a.value<=k3),1+z)
    c0,j0,ct0,sn0=section(u,MUMIN);mu=MUMIN+(1-MUMIN)*t;c,j,ct,sn=section(u,mu)
    # Subtract the initial generator without cancellation of two order-one heights near the rim.
    one_chi=S5(h/.72);initial_height=h-(1-one_chi)*j0
    dx=S5(initial_height/.72)*(u-c0);dz=h+one_chi*j0
    along=ct0*dx-sn0*dz;normal=sn0*dx+ct0*dz
    short=(y.value>0.)&(y.value<.16);den=rho.where(short,1.)
    ell=profile(RAD,MAXANGLE,MUMIN)[0]
    window=S5((u-START+den)/den)*S5((START+ell+den-u)/den)
    cutoff=1-S5((y-1/64)/(.16-1/64))
    sigma=1+(MUMIN/mu-1)*(window*cutoff).where(short,0.)
    xx=c+ct*along+sn*sigma*normal;zz=-1-j-sn*along+ct*sigma*normal
    value=np.stack([derivatives(xx,s,p),derivatives(v,s,p),derivatives(zz,s,p)],axis=2)
    ring=np.repeat(s>=k3,len(p));hard=field(s[s>=k3],p,t).reshape(-1,6,3)
    value[ring]=hard
    return value

class LargePoseMesh(DirectorMesh):
    def __init__(self,*args,**kw):
        import r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk as basem
        previous=basem.lift_nodes
        def ensure(nr,na):
            s,p=previous(nr,na);k2,k3=layout()[2:4]
            return (np.unique(np.r_[s,k3-1/4096,k3-1/8192,k3-1/64,k2,1.6781911155844507,1.7772140993574417]),
                    np.unique(np.r_[p,0.,np.pi,.966643893412244,4.994326782629927,5.155434098198635]))
        basem.lift_nodes=ensure
        try:super().__init__(*args,**kw)
        finally:basem.lift_nodes=previous
        k0,k1,k2,k3,_=layout();a=variable(self.s,(1,0,0))
        w=1-smooth((a-(EXT+.015))/(k3-1/64-(EXT+.015)))
        self.weights=tuple(np.repeat(w.at(i,0),self.na) for i in range(3))
        self.lower={};self.pose_signatures.clear()
        h=S5((k3-a-1/256)/(.095-1/256))
        hf=np.stack([np.repeat(h.at(i,0) if j==0 else np.zeros_like(self.s),self.na) for i,j in ORD],axis=1)
        self.b=six_product(hf,self.b)
        # An additional whole-ring elevation and its first three angular harmonics.
        a=variable(self.s[:,None],(1,0,0));p=variable(self.p[None,:],(0,1,0))
        profile_r=S5((a-(EXT+.02))/(k2-EXT-.02))*S5((k3-1/64-a)/(k3-1/64-k2))
        angles=[p*0+1]
        for k in (1,2,3):angles.extend((k*p).sincos())
        self.b=np.concatenate((self.b,np.stack([derivatives(profile_r*f,self.s,self.p) for f in angles],axis=2)),axis=2)
        self.nvar=self.b.shape[-1]
    def sample(self,q,t,tau=.28):
        w=time_basis(t);v=np.tensordot(w,q[:,-2:],axes=1)
        xyz=q[:2,:-2].copy()
        if t:xyz[0]+=np.tensordot(w[2:]/t,q[2:,:-2],axes=1)
        base=self.reference(t);poles=self.poles[t];Q,J=rotation_differential(v[0]);b=v[1]
        if t not in self.lower:self.lower[t]=folded_world(self.s,self.p,t)
        low=self.lower[t];upper=self.fixed@Q.T;upper[:,0]+=b
        sig=v.tobytes()
        if self.pose_signatures.get(t)!=sig:
            self.cached.pop(t,None);self.pose_signatures[t]=sig
            # Rotation acts on the position before the additive translation.
            d=np.cross(J.T[None,None,:,:],(self.fixed@Q.T)[:,:,None,:])
            tr=np.zeros(low.shape[:2]);tr[:,0]=1.
            self.pose_columns[t]=(product(self.weights,d),product(self.weights,tr))
            self.pole_differentials[t]=np.cross(J.T,Q@self.poles[0.][1][0])
        top=poles[0].copy();top[0]=Q@self.poles[0.][0][0]+b
        normals=poles[1].copy();normals[0]=Q@self.poles[0.][1][0]
        self.poles[t]=(top,normals);self.raw[t]=low+product(self.weights,upper-low)
        try:return Mesh.sample(self,xyz,t,tau)
        finally:self.poles[t]=poles;self.raw[t]=base
