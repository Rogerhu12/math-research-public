"""Release physical fields right up to the first curved latitude of the fixed reference."""
import numpy as np
from r940_solve_the_double_lid_complete_world_and_radial_tensor_with_its_own_diameter_and_two_cap_clearance import Caps
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core


def smooth_switch(r,lower,upper):
    x=np.clip((r-lower)/(upper-lower),0.,1.);width=upper-lower
    f=x**3*(10-15*x+6*x*x)
    fr=30*x*x*(1-x)**2/width
    frr=60*x*(1-x)*(1-2*x)/(width*width)
    return f,fr,frr


def radial_product(w,jet):
    f,fr,frr=w
    out=f[:,None,None]*jet
    out[:,1]+=fr[:,None]*jet[:,0]
    out[:,3]+=2*fr[:,None]*jet[:,1]+frr[:,None]*jet[:,0]
    out[:,4]+=fr[:,None]*jet[:,2]
    return out


def reference(ref,r,t):
    sn,cs=np.sin(t),np.cos(t)
    j=np.zeros((len(r),6,3))
    j[:,0]=np.stack((r*cs,ref.h(r),r*sn),axis=1)
    j[:,1]=np.stack((cs,ref.dh(r),sn),axis=1)
    j[:,2,0]=-r*sn;j[:,2,2]=r*cs
    j[:,3,1]=ref.ddh(r)
    j[:,4,0]=-sn;j[:,4,2]=cs
    j[:,5,0]=-r*cs;j[:,5,2]=-r*sn
    return j


def multiply(a,b):
    f,g,h=a;s,t,u=b
    return f*s,g*s+f*t,h*s+2*g*t+f*u


class ReleasedBirth(Caps):
    def __init__(self,ref,r,t,cfg,base,chart):
        super().__init__(ref,r,t,cfg,base,chart)
        opt=cfg['release_curved_birth'];outer=opt['outer']
        self.q=smooth_switch(r,*opt['base_switch'])
        self.refjet=reference(ref,r,t)
        self.seed_width=len(self.soft)
        ix=np.flatnonzero((r>opt['controls'][0])&(r<outer))
        rs=r[ix];th=t[ix]
        window=smooth_switch(rs,*opt['controls'])
        f,fr,frr=multiply((ref.h(rs),ref.dh(rs),ref.ddh(rs)),window)
        width=outer-opt['controls'][0];u=(outer-rs)/width
        pol=(np.ones(len(rs)),np.zeros(len(rs)),np.zeros(len(rs)))
        for degree in range(opt['radial_degree']+1):
            a,b,c=multiply((f,fr,frr),pol)
            for mode in range(cfg['angular_modes']+1):
                co=np.cos(mode*th);si=np.sin(mode*th)
                for axis in range(3):
                    if axis==2 and not mode:continue
                    v,dv=(si,mode*co) if axis==2 else (co,-mode*si)
                    vals=np.stack((a*v,b*v,a*dv,c*v,b*dv,-mode*mode*a*v),axis=1)
                    self.soft.append((ix,axis,vals))
            pol=multiply(pol,(u,np.full(len(rs),-1/width),np.zeros(len(rs))))

    def evaluate(self,pose,co):
        if len(co)!=len(self.soft):raise ValueError('wrong physical birth-field dimension')
        old=super().evaluate(pose,co)
        correction=self.refjet-core.bending(self.ref,self.r,self.t,pose[0],pose[1])
        return old+radial_product(self.q,correction)

    def columns(self,pose):
        for i,col in enumerate(super().columns(pose)):
            if i<2:
                a,d=pose[:2].astype(complex)
                if i==0:a+=1.e-20j
                else:d+=1.e-20j
                variation=core.bending(self.ref,self.r,self.t,a,d).imag*1.e20
                col=col-radial_product(self.q,variation)
            yield col
