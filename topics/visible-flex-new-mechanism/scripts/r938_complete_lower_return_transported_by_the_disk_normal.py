"""Transport the complete lower return in the moving disk's inward normal coordinates, keeping the actual initial tensor."""
import numpy as np
from r859_material_two_jets_with_variations import variable
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import (
    base,field,integral,compose,profile,flat_weight,EXT,START,RAD,MAXANGLE,MUMIN,ORD,layout)
from r938_intrinsic_upper_material_phase_and_time_interpolation import PhaseMesh

def section(x,mu):
    j=x-START
    c,d=integral(j,RAD,MAXANGLE,mu);ell,pol=profile(RAD,MAXANGLE,mu)
    z=j.value;u=np.clip(z,0.,ell);active=(0<z)&(z<ell);velocity=[]
    for q,start,stop in zip(pol,(1.,0.),(np.cos(mu*MAXANGLE),np.sin(mu*MAXANGLE)),strict=True):
        v=np.where(z<=0,start,np.where(z>=ell,stop,q.derivative()(u)))
        a=np.where(active,q.derivative(2)(u),0.);b=np.where(active,q.derivative(3)(u),0.)
        velocity.append(compose(j,v,a,b))
    c1,d1=velocity;length=(c1*c1+d1*d1).sqrt()
    return START+c,d,c1/length,d1/length

def six_delta(s,p,time):
    if time==0:return np.zeros((len(s)*len(p),6,3))
    sa=variable(s[:,None],(1,0,0));pa=variable(p[None,:],(0,1,0));x,y,z=base(sa,pa);h=1+z
    ns=layout()[3]
    left=EXT+.08;right=layout()[1];v=(sa-left)/(right-left)
    cut=(v**4*(35+v*(-84+v*(70-20*v)))).where(sa.value>left,0.)
    cut=cut.where(sa.value<right,1.)
    def delta(mu):
        c,j,ct,sn=section(x,mu)
        zz=z-flat_weight(z)*j;xx=x+flat_weight(zz)*(c-x)
        return c+h*sn-xx,-1-j+h*ct-zz
    dx,dz=delta(MUMIN+(1-MUMIN)*time);ax,az=delta(MUMIN)
    # At the ruled disk seam the true h,h_s and h_ss all vanish. Keep the shared hard six exactly.
    X=(cut*(dx-ax)).where(sa.value<ns,0.);Z=(cut*(dz-az)).where(sa.value<ns,0.)
    shape=(len(s),len(p));zero=np.zeros(shape)
    return np.stack([np.stack((np.broadcast_to(X.at(i,j),shape),zero,np.broadcast_to(Z.at(i,j),shape)),axis=-1)
                     for i,j in ORD],axis=2).reshape(-1,6,3)

class TransportMesh(PhaseMesh):
    def __init__(self,*args,**kw):
        super().__init__(*args,**kw);self.normal_fields={};self.gains={};self.gain_tokens={}
    def sample(self,q,t,tau=.28):
        g=float(self.gains.get(t,0.))
        if self.gain_tokens.get(t)!=g:
            self.cached.pop(t,None);self.pose_signatures.pop(t,None);self.gain_tokens[t]=g
        if not g:return super().sample(q,t,tau)
        if t not in self.normal_fields:self.normal_fields[t]=six_delta(self.s,self.p,t)
        b=self.reference(t);self.raw[t]=b+g*self.normal_fields[t]
        try:return super().sample(q,t,tau)
        finally:self.raw[t]=b
