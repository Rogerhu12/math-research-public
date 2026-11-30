"""Exactly length-registered convex waist sections, with independent even/odd harmonics and two angular derivatives."""
import numpy as np

from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_actual_broad_shoulder_and_shared_closed_material import WAIST,PORT,A,step,step1
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import WholeBasis


def parameters(modes):
    j=np.array(modes,float)
    if len(j)==0 or not np.all(j>=2) or not np.all(j==np.round(j)) or not np.all(np.diff(j)>0):
        raise ValueError('waist harmonics must be increasing integers at least two')
    if 2 not in j or 3 not in j:raise ValueError('the original fixed reference section needs its two actual harmonics')
    a=np.zeros(len(j));b=np.zeros(len(j));a[j==2]=.5*PORT;a[j==3]=.25*PORT;b[j==3]=.25*PORT
    return j,a,b


def section(p,q,modes,*,gradient):
    p=np.asarray(p,float);shape=p.shape;angle=p.ravel();j,a,b=parameters(modes)
    q=np.asarray(q,float);n=len(j);count=1+2*n
    if q.shape!=(count,) or not np.isfinite(q).all():raise ValueError('invalid finite waist controls')
    factor=1-j*j;a+=q[1::2]/factor;b+=q[2::2]/factor
    u=a*factor;v=b*factor
    # Each control is a curvature-radius amplitude. The first translates the original arclength anchor.
    floor=float(WAIST-np.hypot(u,v).sum())
    if floor<=0:
        lip=float(np.sum(j*np.hypot(u,v)))
        for degree in (64,256,1024,4096):
            arg=np.linspace(0.,2*np.pi,degree,endpoint=False)[:,None]*j
            sampled=WAIST+np.cos(arg)@u+np.sin(arg)@v
            if sampled.min()<=0:raise ArithmeticError('nonpositive actual curvature radius of waist')
            floor=float(sampled.min()-np.pi*lip/degree)
            if floor>0:break
        if floor<=0:raise ArithmeticError('could not resolve positive curvature radius of waist')
    def parts(t):
        arg=t[:,None]*j
        return np.cos(arg),np.sin(arg)
    target=angle+q[0]
    # The map is a degree-one lift, and the strictly positive radius makes this bracket unique.
    width=(np.abs(u/j)+2*np.abs(v/j)).sum()/WAIST
    lo=target-width-1e-13;hi=target+width+1e-13
    for _ in range(55):
        mid=(lo+hi)/2;c,s=parts(mid)
        f=mid+(s@(u/j)+(1-c)@(v/j))/WAIST
        left=f<target;lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
    t=(lo+hi)/2;c,s=parts(t)
    N=np.column_stack([np.cos(t),np.sin(t),np.zeros_like(t)])
    T=np.column_stack([-np.sin(t),np.cos(t),np.zeros_like(t)])
    h=WAIST+c@a+s@b;hp=-s@(j*a)+c@(j*b)
    rho=WAIST+c@u+s@v;rhop=-s@(j*u)+c@(j*v)
    out=np.zeros((len(t),6,3));out[:,0]=h[:,None]*N+hp[:,None]*T
    out[:,2]=WAIST*T;out[:,5]=-WAIST**2*N/rho[:,None]
    data=dict(curvature_radius_floor=floor,positive_arc_speed=True,
              arc_error=float(np.max(np.abs(t+(s@(u/j)+(1-c)@(v/j))/WAIST-target),initial=0)),
              measured_radius_min=float(np.min(rho,initial=np.inf)),measured_radius_max=float(np.max(rho,initial=-np.inf)))
    if not gradient:return out.reshape(shape+(6,3)),data
    fixed=np.zeros((len(t),count));fixed[:,0]=1.
    fixed[:,1::2]=-s/(j*WAIST);fixed[:,2::2]=-(1-c)/(j*WAIST)
    dt=fixed*WAIST/rho[:,None]
    dh=np.zeros_like(dt);dhp=np.zeros_like(dt);dr=np.zeros_like(dt)
    dh[:,1::2]=c/factor;dh[:,2::2]=s/factor
    dhp[:,1::2]=-s*j/factor;dhp[:,2::2]=c*j/factor
    dr[:,1::2]=c;dr[:,2::2]=s
    J=np.zeros((len(t),count,6,3))
    J[:,:,0]=dh[...,None]*N[:,None]+(dhp+rho[:,None]*dt)[...,None]*T[:,None]
    J[:,:,2]=-WAIST*dt[...,None]*N[:,None]
    J[:,:,5]=WAIST**2*((dr+rhop[:,None]*dt)[...,None]*N[:,None]/rho[:,None,None]**2
                         -dt[...,None]*T[:,None]/rho[:,None,None])
    return J.reshape(shape+(count,6,3)),data


def gate(y,limit):
    x=np.asarray(y,float)/limit;k=np.clip(x,0.,1.)
    g=1-step(k);d=-step1(k)/limit;dd=-60*k*(1-k)*(1-2*k)/limit**2
    return g,d,dd


def multiply(Z,y,limit,gradient):
    g,d,dd=gate(y,limit)
    if gradient:g=g[...,None];d=d[...,None];dd=dd[...,None]
    out=Z.copy()
    out[...,0,:]=g[...,None]*Z[...,0,:];out[...,1,:]=d[...,None]*Z[...,0,:]
    out[...,2,:]=g[...,None]*Z[...,2,:];out[...,3,:]=dd[...,None]*Z[...,0,:]
    out[...,4,:]=d[...,None]*Z[...,2,:];out[...,5,:]=g[...,None]*Z[...,5,:]
    return out


class Differential:
    def __init__(self,S):
        self.S=S;self.count=S.bulk.count+len(S.port);self.description=S.description
    def jets(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));bulk=self.S.bulk.jets(y,p,beta)
        J=self.S.circle(p,beta,True)
        return np.concatenate((bulk,multiply(J,y,self.S.limit,True)),axis=-3)


class Surface:
    def __init__(self,parent,breaks,modes,limit,q):
        self.parent=parent;self.book=parent.book;self.base=parent.base;self.bulk=WholeBasis(breaks)
        self.modes=list(modes);self.limit=float(limit);self.q=np.asarray(q,float).copy()
        if not 0<self.limit<=1. or self.q.shape!=(self.bulk.count+1+2*len(modes),) or not np.isfinite(self.q).all():
            raise ValueError('invalid complete moving-waist input')
        self.port=self.q[self.bulk.count:];self.own_waist_translation=self.q[:2];self.waist_coefficient_offset=self.bulk.count
        self.description=['equal-perimeter even/odd support deformation and angular anchor',self.bulk.description,self.modes,self.limit]
        self.basis=Differential(self)
    def tag(self):return [self.description,self.parent.tag(),self.q.tolist()]
    def original(self,*args):return self.parent.original(*args)
    def circle(self,p,beta,gradient):
        p=np.asarray(p,float)
        if p.ndim>1:
            unique,scatter=np.unique(p,return_inverse=True)
            values=self.circle(unique,beta,gradient)
            return values[scatter.ravel()].reshape(p.shape+values.shape[1:])
        def read():
            if gradient:
                arr,info=section(p+beta,self.port,self.modes,gradient=True)
            else:
                arr,info=section(p+beta,self.port,self.modes,gradient=False)
                if np.any(self.port):
                    key=['true baseline length-registered waist section',self.modes,aid(p),float(beta)]
                    old=self.book.unit('original cylindrical full-circle arclength support',
                         key,lambda:section(p+beta,np.zeros_like(self.port),self.modes,gradient=False)[0])
                    arr-=old
                else:
                    arr.fill(0.)
            return rotate(arr,beta),info
        return self.book.unit('complete parametrized waist, angular acceleration and fixed-label shape derivatives',
                   [self.modes,self.port.tolist(),aid(p),float(beta),gradient],read)[0]
    def port_summary(self):
        angles=np.linspace(0.,2*np.pi,128,endpoint=False)
        return self.book.unit('signed complete-waist radii and inverse residual on 128 arclength labels',
                    [self.modes,self.port.tolist(),128],lambda:section(angles,self.port,self.modes,gradient=False)[1])
    def orbit(self,y,p,beta):
        if not np.any(self.q):return self.parent.orbit(y,p,beta)
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def read():
            bulk=self.bulk.jets(y,p,beta)
            delta=multiply(self.circle(p,beta,False),y,self.limit,False)
            return dict(six=self.parent.orbit(y,p,beta)['six']+delta+
                        np.einsum('...kij,k->...ij',bulk,self.q[:self.bulk.count]))
        return self.book.unit('actual new nonrigid-waist shoulder with fixed marked disks and unchanged tensor',
                     [self.tag(),aid(y),aid(p),float(beta)],read)
    def added_displacement(self):
        # Used only as a broad geometric guide. Actual physical gates read the whole changed shell.
        j,aa,bb=parameters(self.modes);c=np.hypot(self.port[1::2],self.port[2::2])
        radius_margin=np.sum((j*j-1)*np.hypot(aa,bb))
        phase_debt=(WAIST*abs(self.port[0])+np.sum((abs(self.port[1::2])+2*abs(self.port[2::2]))/j))/(WAIST-radius_margin)
        bound=np.sum(c*(1+j)/(j*j-1))+(WAIST+radius_margin)*phase_debt
        return self.parent.added_displacement()+np.sum(abs(self.q[:self.bulk.count]))+float(bound)


def odd_width_seed(modes,q,axis,required,limit,mesh=128):
    """One entire waist odd-support direction, fixing all even widths and a certified-in-angle safety margin."""
    from scipy.optimize import linprog
    j,a,b=parameters(modes);first=np.asarray(q,float);u=a*(1-j*j)+first[1::2];v=b*(1-j*j)+first[2::2]
    odd=np.flatnonzero(j%2==1);k=j[odd]
    if not len(k):return None,dict(reason='no odd support')
    t=np.arange(mesh)*2*np.pi/mesh;C=np.cos(t[:,None]*j);S=np.sin(t[:,None]*j)
    initial=WAIST+C@u+S@v
    H=np.concatenate((C[:,odd],S[:,odd]),axis=1);freq=np.r_[k,k];n=len(freq)
    h=np.pi/mesh;d0=np.sum(j*np.hypot(u,v))
    # By the mean value estimate every true angle is within pi/mesh of a measured row.
    guard=np.hstack((-H,np.broadcast_to(h*freq,(mesh,n))))
    scales=np.vstack((np.hstack((np.eye(n),-np.eye(n))),np.hstack((-np.eye(n),-np.eye(n)))))
    co=2.*np.r_[np.cos(k*axis)/(1-k*k),np.sin(k*axis)/(1-k*k)]
    res=linprog(np.r_[-co,np.zeros(n)],A_ub=np.vstack((guard,scales)),
        b_ub=np.r_[initial-required-h*d0,np.zeros(2*n)],bounds=[(-limit,limit)]*n+[(0.,limit)]*n,method='highs')
    meta=dict(success=bool(res.success),axis=float(axis),target_radius=float(required),rows=mesh,
              fixed_even_widths=True,finite_float_coefficients_with_roundoff_unenclosed=True)
    if not res.success:return None,dict(meta,status=int(res.status),reason=res.message)
    dx=np.zeros_like(first);dx[1+2*odd]=res.x[:len(k)];dx[2+2*odd]=res.x[len(k):n]
    lower=float((initial+H@res.x[:n]).min()-h*(d0+freq@abs(res.x[:n])))
    return dx,dict(meta,angle_lipschitz_lower=lower,half_turn_support_increase=float(co@res.x[:n]))
