"""R872 actual Cartesian two-source propagation and both measured end-to-interior primitives."""
import numpy as np
import feedback_sleeve_lip_flow as flow
from central_height_lip_transport import actual_physical_chart
from central_height_lip_shape import SLEEVE,L,CENTRAL


def dot(a,b):return np.sum(a*b,axis=-1)


def frame(j):
    U,P=j[...,1,:],j[...,2,:]
    speed=np.sqrt(dot(U,U))
    if np.any(speed.real<=1.e-12):raise ArithmeticError("zero actual represented radial speed")
    T=U/speed[...,None]
    a=dot(T,P);orth=P-a[...,None]*T
    v=np.sqrt(dot(orth,orth))
    if np.any(v.real<=1.e-12):raise ArithmeticError("singular actual central Cartesian tangent frame")
    E=orth/v[...,None];Upsi=j[...,4,:]
    speed_psi=dot(T,Upsi);speed_l=dot(T,j[...,3,:])
    Tl=(j[...,3,:]-speed_l[...,None]*T)/speed[...,None]
    Tq=(Upsi-speed_psi[...,None]*T)/speed[...,None]
    return speed,a,v,E,Tl,Tq,speed_psi


def fields(j,b):
    s,a,v,E,Tl,Tq,sq=frame(j)
    s0,f,w,E0,Tl0,Tq0,s0q=frame(b)
    k=dot(E,Tl);k0=dot(E0,Tl0)
    fl=w*k0+s0q
    wl=s0*dot(E0,Tq0)-f*k0
    A=w*k+sq-fl
    B=s*dot(E,Tq)-f*k-wl
    x=a-f;y=v-w;r=s/s0;off=(a-r*f)/w
    return np.stack((x,y,k,A,B,w,r*r-1,r*off,off*off+(v/w)**2-1,r),axis=-1)


def turn(angle,value):
    c,s=np.cos(angle),np.sin(angle)
    return np.stack((c*value[...,0]-s*value[...,1],s*value[...,0]+c*value[...,1]),axis=-1)


def perp(value):
    return np.stack((-value[...,1],value[...,0]),axis=-1)


class Transport:
    def __init__(self,j,b,l,weight,derivatives):
        self.rows=np.flatnonzero((l>=SLEEVE-3.e-10)&(l<=L-SLEEVE+3.e-10))
        self.l=np.asarray(l)[self.rows];self.full=j.shape[:2];self.weight=weight
        if (len(self.l)<2 or abs(self.l[0]-SLEEVE)>1.e-8 or abs(self.l[-1]-(L-SLEEVE))>1.e-8
                or np.any(np.diff(self.l)<=0)):
            raise ArithmeticError("both true physical central rims and increasing meridian intervals are required")
        j,b=j[self.rows],b[self.rows]
        self.inputs=(j,b) if derivatives else None;self.grad=None
        self.val=fields(j,b)
        r,internal=self.render(self.val)
        self.phase,self.rotated,self.cum,self.left,self.right=internal
        self.r=self.embed(r*weight)
        w=self.val[...,5];z=self.val[...,:2];source=self.val[...,3:5]
        def mag(v):return np.sqrt(dot(v,v))
        left=turn(-self.phase,self.left);right=turn(-self.phase,self.right)
        error=.5*(abs(self.val[...,6]+self.val[...,8])+
               np.sqrt((self.val[...,6]-self.val[...,8])**2+4*self.val[...,7]**2))
        rho=mag(z)/w
        actual_speed,unused_a,unused_v,unused_E,actual_Tl,unused_Tq,unused_sq=frame(j)
        ambient=mag(actual_Tl)/actual_speed
        radial_index,angle_index=np.unravel_index(np.argmax(error),error.shape)
        self.facts=dict(actual_central_max_gram_at_radial_l=float(self.l[radial_index]),
             actual_central_max_gram_at_angular_index=int(angle_index),
             minimum_represented_radial_speed=float(actual_speed.min()),
             maximum_represented_radial_speed=float(actual_speed.max()),
             maximum_represented_meridian_ambient_curvature=float(ambient.max()),
             central_point_count=int(w.size),least_initial_transverse_width=float(w.min()),
             minimum_actual_speed_ratio=float(self.val[...,9].min()),maximum_actual_speed_ratio=float(self.val[...,9].max()),
             maximum_true_nonunit_relative_gram=float(np.max(error)),maximum_relative_defect=float(np.max(rho)),
             maximum_two_actual_sources=np.max(abs(source),axis=(0,1)).tolist(),
             maximum_source_norm=float(np.max(mag(source))),maximum_absolute_rotation_rate=float(np.max(abs(self.val[...,2]))),
             both_actual_end_defect_norm=[float(np.max(mag(z[index]))) for index in (0,-1)],
             maximum_left_right_partial_over_width=[float(np.max(mag(a)/w)) for a in (left,right)],
             maximum_left_right_quadrature_defect=[float(np.max(mag(z-a)/w)) for a in (left,right)],
             maximum_end_to_end_consistency=float(np.max(mag(self.left[-1]-turn(self.phase[-1],z[-1])))),
             maximum_two_ended_sampled_source_integral_over_width=float(np.max(
                np.minimum(mag(z[0])+self.integral(mag(source)),mag(z[-1])+self.integral(mag(source))[-1]-self.integral(mag(source)))/w)))

    def integral(self,v):
        h=np.diff(self.l).reshape((-1,)+(1,)*(v.ndim-1))
        return np.concatenate((0*v[:1],np.cumsum(.5*h*(v[1:]+v[:-1]),axis=0)),axis=0)

    def adj_integral(self,v):
        h=np.diff(self.l).reshape((-1,)+(1,)*(v.ndim-1))
        back=.5*h*np.cumsum(v[:0:-1],axis=0)[::-1]
        out=np.zeros_like(v);out[:-1]+=back;out[1:]+=back
        return out

    def render(self,z):
        phase=self.integral(z[...,2]);rot=turn(phase,z[...,3:5]);cum=self.integral(rot)
        left=z[0,:,:2]+cum
        right=turn(phase[-1],z[-1,:,:2])+cum-cum[-1]
        width=z[...,5,None]
        result=np.concatenate((.22*CENTRAL*z[...,3:5]/width,.70*left/width,.70*right/width,.65*z[...,6:9]),axis=-1)
        return result,(phase,rot,cum,left,right)

    def embed(self,v):
        out=np.zeros(self.full+(v.shape[-1],),dtype=v.dtype);out[self.rows]=v;return out

    def linearize(self):
        if self.grad is not None:return
        j,b=self.inputs;self.grad=np.empty(self.val.shape+(2,4,3))
        for side in range(2):
            src=(j if side==0 else b).astype(complex)
            for a in range(4):
                for c in range(3):
                    src[...,a+1,c]+=1.e-24j
                    val=fields(src,b) if side==0 else fields(j,src)
                    self.grad[...,side,a,c]=val.imag/1.e-24
                    src[...,a+1,c]-=1.e-24j

    def jvp(self,j,b):
        self.linearize()
        direction=np.stack((j[self.rows,...,1:5,:],b[self.rows,...,1:5,:]),axis=-3)
        d=np.sum(self.grad*direction[...,None,:,:,:],axis=(-3,-2,-1))
        return self.embed(self.weight*self.render(self.val+1.e-24j*d)[0].imag/1.e-24)

    def vjp(self,y):
        self.linearize()
        y=y[self.rows]*self.weight;v=self.val;w=v[...,5];out=np.zeros_like(v)
        a=.22*CENTRAL*y[...,:2]/w[...,None]
        left=.70*y[...,2:4]/w[...,None];right=.70*y[...,4:6]/w[...,None]
        out[...,5]-=(dot(a,v[...,3:5])+dot(left,self.left)+dot(right,self.right))/w
        out[...,6:9]+=.65*y[...,6:9]
        adjC=left+right;rr=np.sum(right,axis=0);adjC[-1]-=rr
        out[0,:,:2]+=np.sum(left,axis=0)
        out[-1,:,:2]+=turn(-self.phase[-1],rr)
        tangent=turn(self.phase[-1],v[-1,:,:2])
        ds=self.adj_integral(adjC)
        dphase=dot(ds,perp(self.rotated));dphase[-1]+=dot(rr,perp(tangent))
        out[...,2]+=self.adj_integral(dphase)
        out[...,3:5]+=a+turn(-self.phase,ds)
        terms=np.sum(self.grad*out[...,None,None,None],axis=-4)
        j=np.zeros(self.full+(6,3));b=np.zeros_like(j)
        j[self.rows,...,1:5,:]=terms[...,0,:,:];b[self.rows,...,1:5,:]=terms[...,1,:,:]
        return j,b


class Local(flow.Local):
    def __init__(self,j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight,physical_l,central_weight):
        super().__init__(j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight)
        self.pre_cols=self.r.shape[-1]
        self.transport=Transport(j,b,physical_l,scale*central_weight,True)
        self.r=np.concatenate((self.r,self.transport.r),axis=-1)

    def jvp(self,j,b):
        return np.concatenate((super().jvp(j,b),self.transport.jvp(j,b)),axis=-1)

    def vjp(self,y):
        j,b=super().vjp(y[...,:self.pre_cols])
        u,v=self.transport.vjp(y[...,self.pre_cols:])
        return j+u,b+v
