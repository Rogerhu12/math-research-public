"""R872 moment-preserving C1 scalar and vector densities and their true physical radial jets."""
import numpy as np
import central_height_lip_shape as shape


def trace_data(s, theta):
    """Real interval coordinate and differentiable yaw; no absolute value of a complex yaw."""
    p, ps, eta, es = shape.central_angles(s, theta)
    first, last = s <= .38, s >= .62
    middle = ~(first | last)
    t = np.clip(np.where(first, s/.38, (1-s)/.38), 0., 1.)
    pss = np.where(first | last, np.where(first, 1., -1.) * (np.pi/2)*72/.38**2
                   * (1-t)**6*(1-8*t), 0.)
    psss = np.where(first | last, (np.pi/2)*72/.38**3*(1-t)**5*(56*t-14), 0.)
    z = np.clip((s-.38)/.24, 0., 1.)
    k = z*(1-z)
    ess = np.where(middle, -2*theta*72072/.24**2*k**5*(1-2*z), 0.)
    esss = np.where(middle, -2*theta*72072/.24**3*(5*k**4*(1-2*z)**2-2*k**5), 0.)
    cp, sp, ce, se = np.cos(p), np.sin(p), np.cos(eta), np.sin(eta)
    def vector(*items):
        return np.stack(np.broadcast_arrays(*items), axis=-1)
    u = vector(cp, sp*ce, sp*se)
    up = vector(-sp, cp*ce, cp*se)
    ue = vector(0*cp, -sp*se, sp*ce)
    us = ps[...,None]*up + es[...,None]*ue
    # On the middle arc phi=pi/2. On the two meridional arcs eta is constant.
    uss = pss[...,None]*up + ess[...,None]*ue - (ps*ps+es*es)[...,None]*u
    rr = shape.R
    return u, us, uss, rr*np.where(middle,-es,ps), rr*np.where(middle,-ess,pss), rr*np.where(middle,-esss,psss)


def smooth_slopes(derivative, positive, steps):
    size = np.maximum(np.r_[steps[:1],steps], np.r_[steps,steps[-1:]])[:,None]
    if np.any(positive.real <= 0) or not np.all(np.isfinite(positive.real)):
        raise ArithmeticError("The represented positive residual density has no finite positive node.")
    # Scaling by a real reference cancels exactly in the harmonic expression.
    # Form the ratios before squaring to keep small positive roots usable.
    ref=positive.real.copy()
    ref[1:]=np.minimum(ref[1:],positive[:-1].real)
    ref[:-1]=np.minimum(ref[:-1],positive[1:].real)
    total=ref/positive
    total[1:]+=ref[1:]/positive[:-1]
    total[:-1]+=ref[:-1]/positive[1:]
    relative=(derivative/ ref[...,None])*(8*size*total)[...,None]
    scale=np.maximum(1.,np.max(abs(relative.real),axis=-1))
    normalized=relative/scale[...,None]
    return (derivative/scale[...,None])/np.sqrt(1/scale**2+np.sum(normalized*normalized,axis=-1))[...,None]


def polynomial(t):
    h=t*t*(3-2*t); hp=6*t*(1-t); hpp=6-12*t
    a=t*(1-t)**2; b=-t*t*(1-t)
    u=2.5*t*t*(1-t)**2
    up=5*t*(1-t)*(1-2*t)
    upp=5*(1-6*t+6*t*t)
    hi=t**3-t**4/2
    ui=2.5*(t**3/3-t**4/2+t**5/5)
    return ((1-h,h,a-u,b+u),(-hp,hp,1-4*t+3*t*t-up,-2*t+3*t*t+up),
            (-hpp,hpp,-4+6*t-upp,-2+6*t+upp),
            (t-hi,hi,t*t/2-2*t**3/3+t**4/4-ui,-t**3/3+t**4/4+ui))


class Profile:
    def __init__(self,s,positive,log_slope,tilt_axis,theta):
        self.s=s;self.theta=theta;self.steps=np.diff(s)
        u,us,_,_,_,_=trace_data(s[:,None],theta)
        ps=positive*(log_slope+np.sum(us*tilt_axis[None,:,:],axis=-1))
        vec=positive[...,None]*u
        vecs=ps[...,None]*u+positive[...,None]*us
        scalar=smooth_slopes(ps[...,None],positive,self.steps)
        vector=smooth_slopes(vecs,positive,self.steps)
        self.y=np.concatenate((positive[...,None],vec),axis=-1)
        self.dy=np.concatenate((scalar,vector),axis=-1)
        seg=.5*self.steps[:,None,None]*(self.y[:-1]+self.y[1:])
        self.prefix=np.concatenate((0*self.y[:1],np.cumsum(seg,axis=0)),axis=0)
        self.q=np.arange(positive.shape[1])[None,:]

    def elements(self,index,t,only_mass=False):
        q=self.q;step=self.steps[index]
        data=(self.y[index,q],self.y[index+1,q],step[...,None]*self.dy[index,q],
              step[...,None]*self.dy[index+1,q])
        weights=polynomial(t)
        if only_mass:
            mass=(self.prefix[index,q,0]+step*sum(w*a[...,0] for w,a in zip(weights[3],data)))
            density=sum(w*a[...,0] for w,a in zip(weights[0],data))
            return mass,density
        def combine(w):
            return sum(v[...,None]*a for v,a in zip(w,data))
        return (self.prefix[index,q]+step[...,None]*combine(weights[3]),combine(weights[0]),
                combine(weights[1])/step[...,None],combine(weights[2])/step[...,None]**2)

    def invert(self,physical):
        planned=shape.primitive(self.s[:,None],self.theta)[0]+self.prefix[...,0]
        goal=physical[:,None]
        idx=np.stack([np.searchsorted(planned[:,k],physical,side="right")-1
                      for k in range(planned.shape[1])],axis=1)
        idx=np.clip(idx,0,len(self.s)-2);q=self.q
        lo=0.*idx;hi=lo+1.;step=self.steps[idx]
        t=np.clip((goal-planned[idx,q])/(planned[idx+1,q]-planned[idx,q]),0.,1.)
        for _ in range(42):
            node=self.s[idx]+step*t
            p,dp=self.elements(idx,t,True)
            raw=p+shape.primitive(node,self.theta)[0]-goal
            if np.max(abs(raw))<3.e-14:break
            speed=trace_data(node,self.theta)[3]+dp
            lo=np.where(raw<0,t,lo);hi=np.where(raw>0,t,hi)
            new=t-raw/(step*speed)
            t=np.where(abs(raw)<1.e-14,t,np.where((new>lo)&(new<hi),new,.5*(lo+hi)))
        return idx,t

    def packet(self,idx,t):
        node=self.s[idx]+self.steps[idx]*t
        integrated,val,first,second=self.elements(idx,t)
        mt,pt=shape.primitive(node,self.theta)
        u,us,uss,pre,pre_s,pre_ss=trace_data(node,self.theta)
        length=mt+integrated[...,0];pos=pt+integrated[...,1:]
        mass=pre+val[...,0];mass_s=pre_s+first[...,0];mass_ss=pre_ss+second[...,0]
        vel=pre[...,None]*u+val[...,1:]
        vel_s=pre_s[...,None]*u+pre[...,None]*us+first[...,1:]
        vel_ss=pre_ss[...,None]*u+2*pre_s[...,None]*us+pre[...,None]*uss+second[...,1:]
        tan=vel/mass[...,None];tan_s=(vel_s-mass_s[...,None]*tan)/mass[...,None]
        accel=tan_s/mass[...,None]
        tan_ss=(vel_ss-mass_ss[...,None]*tan-2*mass_s[...,None]*tan_s)/mass[...,None]
        accel_s=(tan_ss-mass_s[...,None]*accel)/mass[...,None]
        return length,pos,tan,accel,mass,vel,tan_s,accel_s,u
