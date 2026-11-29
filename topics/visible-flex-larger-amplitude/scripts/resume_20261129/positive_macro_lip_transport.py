"""R869 physical Cartesian height charts, integrated angular derivative and actual overlap costs."""
import numpy as np
import positive_macro_lip_flow as signed_flow


def dot(x,y):
    return np.sum(x*y,axis=-1)


def norm(x):
    return np.sqrt(dot(x,x))


def unit_jet(j):
    u=j[...,1,:];speed=norm(u);T=u/speed[...,None]
    us=j[...,3,:];Ts=(us-dot(us,T)[...,None]*T)/speed[...,None]
    return T,Ts


def base_values(b):
    T,Ts=unit_jet(b);P=b[...,2,:];Ps=b[...,4,:]
    f=dot(T,P);fs=dot(Ts,P)+dot(T,Ps)
    w2=dot(P,P)-f*f
    return f,fs,w2,dot(P,Ps)-f*fs


def choices(j,b):
    T,_=unit_jet(j);P=j[...,2,:]
    f,_,w2,_=base_values(b)
    if np.any(w2<1.e-12):raise ArithmeticError("singular physical initial angular frame in R869")
    v2=1-T*T
    # These are squared signed-root margins; choose a chart before computing its square root.
    score=v2-(P-T*f[...,None])**2/w2[...,None]
    normal=np.cross(T,P);sign=np.where(normal<0,-1.,1.)
    axis=np.argmax(score,axis=-1)
    previous=np.concatenate((axis[:1],axis[:-1]),axis=0)
    return axis,previous,sign


def chart(j,b,which,sign):
    axis=np.eye(3)[which];sg=np.take_along_axis(sign,which[...,None],axis=-1)[...,0]
    T,Ts=unit_jet(j);P=j[...,2,:];Ps=j[...,4,:]
    f,fs,w2,wds=base_values(b)
    z=dot(T,axis);zs=dot(Ts,axis);H=dot(P,axis);Hs=dot(Ps,axis)
    v2=1-z*z;w=np.sqrt(w2)
    # Mark invalid input explicitly. Dummy denominators only serve inactive
    # arithmetic. Invalid sites contribute a real domain debt and no transport observation.
    raw=v2-(H-z*f)**2/w2
    usable=(v2.real>1.e-7)&(raw.real>1.e-7)
    v=np.sqrt(np.where(usable,v2,1.))
    t=(T-z[...,None]*axis)/v[...,None];N=np.cross(axis,t)
    vs=-z*zs/v
    B=(H-z*f)/v;Bs=(Hs-zs*f-z*fs-B*vs)/v
    p=(f-z*H)/v;ps=(fs-zs*H-z*Hs-p*vs)/v
    J=sg*np.sqrt(np.where(usable,w2-B*B,1.));Js=(wds-B*Bs)/J
    phis=dot(Ts,N)/v
    target=p[...,None]*t+J[...,None]*N+H[...,None]*axis
    target_s=(ps-J*phis)[...,None]*t+(Js+p*phis)[...,None]*N+Hs[...,None]*axis
    err=(P-target)/w[...,None]
    derivative=Ps-target_s
    transport=np.stack((dot(t,derivative)/w,dot(N,derivative)/w),axis=-1)
    return raw,usable,np.where(usable[...,None],err,0.),np.where(usable[...,None],transport,0.)


class Transport:
    def __init__(self,j,b,physical_l,weight,derivatives,edge):
        self.axis,self.previous,self.sign=choices(j,b)
        self.mask=np.broadcast_to(((physical_l>edge-1e-10)&(physical_l<.96-edge+1e-10))[:,None],self.axis.shape)
        self.switch=(self.axis!=self.previous)&self.mask
        self.weight=weight
        out,raw,good,err,flow,prev_raw,prev_good,gap=self.value(j,b)
        self.r=out
        valid=good&self.mask;crossing=self.switch&good&prev_good
        def maximum(arr,mask):
            if not np.any(mask):return None
            return float(np.max(arr[mask]))
        self.facts=dict(central_points=int(np.sum(self.mask)),
             axis_uses=[int(np.sum(self.mask&(self.axis==i))) for i in range(3)],
             unavailable_primary=int(np.sum(self.mask&~good)),minimum_signed_squared_chart_margin=float(np.min(raw[self.mask])),
             actual_height_chart_changes=int(np.sum(self.switch)),unavailable_previous_at_change=int(np.sum(self.switch&~prev_good)),
             maximum_normalized_actual_angular_vector_error=maximum(norm(err),valid),
             maximum_normalized_longitudinal_transport_components=[maximum(abs(flow[...,k]),valid) for k in range(2)],
             maximum_normalized_target_jump_at_chart_change=maximum(norm(gap),crossing),
             minimum_previous_squared_margin_at_change=float(np.min(prev_raw[self.switch])) if np.any(self.switch) else None)
        self.inputs=(j,b) if derivatives else None
        self.grads=None

    def linearize(self):
        if self.grads is not None:return
        j,b=self.inputs
        self.grads=np.empty(self.r.shape+(2,4,3))
        for side in range(2):
            src=(j if side==0 else b).astype(complex)
            for a in range(4):
                for c in range(3):
                    src[...,a+1,c]+=1.e-24j
                    val=self.value(src,b)[0] if side==0 else self.value(j,src)[0]
                    self.grads[...,side,a,c]=val.imag/1.e-24
                    src[...,a+1,c]-=1.e-24j

    def value(self,j,b):
        raw,good,err,flow=chart(j,b,self.axis,self.sign)
        prv,ok,other,_=chart(j,b,self.previous,self.sign)
        gap=np.where((self.switch&good&ok)[...,None],err-other,0.)
        domain=np.where(raw.real<.04,.04-raw,0.)
        back=np.where(self.switch&(prv.real<.003),.003-prv,0.)
        values=np.concatenate((domain[...,None],.16*flow,.45*err,back[...,None],gap),axis=-1)
        return self.weight*values*self.mask[...,None],raw,good,err,flow,prv,ok,gap

    def jvp(self,j,b):
        self.linearize()
        vec=np.stack((j[...,1:5,:],b[...,1:5,:]),axis=-3)
        return np.sum(self.grads*vec[...,None,:,:,:],axis=(-3,-2,-1))

    def vjp(self,y):
        self.linearize()
        vals=np.sum(self.grads*y[...,None,None,None],axis=-4)
        shape=y.shape[:-1]+(6,3)
        j=np.zeros(shape);b=np.zeros(shape)
        j[...,1:5,:]=vals[...,0,:,:];b[...,1:5,:]=vals[...,1,:,:]
        return j,b


class Local(signed_flow.Local):
    def __init__(self,j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight,physical_l,central_weight,edge):
        super().__init__(j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight)
        self.pre_cols=self.r.shape[-1]
        self.transport=Transport(j,b,physical_l,scale*central_weight,True,edge)
        self.r=np.concatenate((self.r,self.transport.r),axis=-1)

    def jvp(self,j,b):
        return np.concatenate((super().jvp(j,b),self.transport.jvp(j,b)),axis=-1)

    def vjp(self,y):
        j,b=super().vjp(y[...,:self.pre_cols])
        u,v=self.transport.vjp(y[...,self.pre_cols:])
        return j+u,b+v


def actual_physical_chart(j,part,x):
    import positive_macro_lip_shape as shape
    t=x if part==1 else 1-x
    l,lp,lpp=shape.clock(t)
    lp=lp if part==1 else -lp
    z=j.copy()
    z[...,1,:]=j[...,1,:]/lp[:,None,None]
    z[...,3,:]=(j[...,3,:]-lpp[:,None,None]*z[...,1,:])/lp[:,None,None]**2
    z[...,4,:]=j[...,4,:]/lp[:,None,None]
    return (z,l) if part==1 else (z[::-1],l[::-1])
