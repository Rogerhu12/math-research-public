"""Transport complete physical center surfaces through a changed terminal height and restore the true polar support throughout time."""
from types import SimpleNamespace
import numpy as np
import r939_continue_the_whole_registered_rolling_surface_in_physical_time_while_rebuilding_the_true_polar_port_and_both_zero_acceleration_moments as old

def axial_weight(x,lock,ramp):
    """Integral of a positive cutoff density, constant on the two genuine open collars."""
    def rise(x):
        y=np.clip((x-lock)/ramp,0.,1.)
        value=ramp*(2.5*y**4-3*y**5+y**6)+np.maximum(0.,x-lock-ramp)
        slope=y**3*(10-15*y+6*y*y)
        second=30*y*y*(1-y)**2/ramp
        return value,slope,second
    a,b,c=rise(x);ar,br,cr=rise(1-x)
    # Through the midpoint rise is linear and the two formulas agree on an open interval.
    total=1-2*lock-ramp;left=x<=.5
    return np.where(left,a/total,1-ar/total),np.where(left,b/total,br/total),np.where(left,c/total,-cr/total)

def compose(Y,speed,acc):
    Z=Y.copy();Z[1]=Y[1]*speed;Z[2]=Y[2]*speed**2+Y[1]*acc;Z[4]=Y[4]*speed
    return Z

class Bridge(old.change.recover.Bridge):
    def __init__(self,parents,weights,body,right,z0,z1,widths,shape):
        self.parents=parents;self.weights=weights;self.body=body;self.right=right;self.left=parents[0].left
        self.r=parents[0].r;self.widths=widths;self.shape=shape
        self.B=SimpleNamespace(z0=z0,z1=z1,span=z1-z0,t=parents[0].B.t)
        room=1-2*shape['lock']-shape['ramp']
        self.floor=min(1+min(0.,src.B.z1-z1)/((z1-z0)*room) for src in parents)
        if self.floor<=0:raise ArithmeticError('Axial warp lost its all-height positive Jacobian')
    def center(self,z,t):
        z=np.asarray(z);t=np.asarray(t);B=self.B;V=np.empty((6,len(z)))
        low=z<=B.z0;high=z>=B.z1;mid=~(low|high)
        if low.any():V[:,low]=self.left.section(z[low],t[low])
        if high.any():V[:,high]=self.right.section(z[high],t[high])
        if not mid.any():return V
        p=z[mid];u=t[mid];x=(p-B.z0)/B.span
        f,df,d2f=axial_weight(x,self.shape['lock'],self.shape['ramp']);df/=B.span;d2f/=B.span**2
        vals=np.zeros((6,len(p)))
        for w,src in zip(self.weights,self.parents):
            d=src.B.z1-B.z1
            vals+=w*compose(src.center(p+d*f,u),1+d*df,d*d2f)
        if len(self.parents)>1:
            # Equal z-depth is a translation in the upper collars; all genuine polar sources
            # are evaluated there. Beyond that collar, prolong the difference at stopped depth.
            active=f>0
            if active.any():
                pa=p[active];ua=u[active];s,ds,dds=old.w.stopped(B.z1-pa,self.shape['depth'])
                delta=self.right.section(B.z1-s,ua)
                for w,src in zip(self.weights,self.parents):
                    delta-=w*src.right.section(src.B.z1-s,ua)
                delta=compose(delta,ds,-dds)
                f0,f1,f2=f[active],df[active],d2f[active]
                vals[:,active]+=f0*delta
                vals[1,active]+=f1*delta[0];vals[2,active]+=2*f1*delta[1]+f2*delta[0];vals[4,active]+=f1*delta[3]
        V[:,mid]=vals;return V

class Family:
    def __init__(self,native,ring,nets,acc,settings,amplitude,schedule):
        self.old=old.Family(native,ring,nets,acc,settings,amplitude);self.wide=self.old.wide;self.r=self.old.r
        self.label_margin=self.old.label_margin;self.schedule=schedule
        self.nodes=[self.old.field(i/4)[:2] for i in range(5)]
    def field(self,t):
        j,v=old.time_weights(t);nodes=self.nodes[j:j+2];phase=(j+v)/4;weights=(1-v,v)
        b=old.w.Body(self.wide,phase,1.68);b.h=sum(w*a.body.h for w,(a,l) in zip(weights,nodes))
        b.H=self.schedule['initial_H']+(self.schedule['terminal_H']-self.schedule['initial_H'])*(b.h-.69)/.31
        b.cap.h=b.h;d=old.w.previous.donor;b.cap.cp=d.source.Cap([b.S,b.H,b.q,b.h,0,1],[0.,0.,0.],[0.,0.,0.,0.],d.Identity(),0.,0.,0.)
        b.sp=old.w.Spindle(b.S,b.h,b.H,b.q);right=old.p.SpindleCenter(b.sp,self.r)
        hi=b.H-b.S*b.h+(b.S*b.h-self.r)*np.cos(b.q/b.h+.012)
        parents=[a for w,(a,l) in zip(weights,nodes) if w>0];wt=[w for w in weights if w>0]
        br=Bridge(parents,wt,b,right,self.old.z0,hi,parents[0].widths,self.schedule)
        lab=sum(w*l for w,(a,l) in zip(weights,nodes))
        return br,lab,dict(interval=j,weight=v,registered_waist_phase=float(b.beta),actual_h=b.h,actual_pole=b.H,
                           positive_axial_reparameterization_lower=br.floor,positive_material_bound=self.label_margin)
