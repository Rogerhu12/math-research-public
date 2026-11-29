"""Complete original U meridian with its prescribed Gauss determinant, curvature budget and true endpoint frame."""
import numpy as np
from scipy.special import expit

import r760_meridian_moments as meridian
import r775_true_annulus_data as material
import r791_true_spatial_meridian as trace


LIMIT=10.35
EPS=.001
BASIC=((.104,.035),(.161,.035),(.230,.053),(.309,.055),(.405,.058),(.493,.046),
       (.567,.044),(.631,.035),(.682,.034),(.726,.023),(.754,.016),(.412,.289))
DETAIL=((.068,.014),(.132,.021),(.188,.021),(.271,.028),(.349,.026),(.454,.033),
        (.524,.029),(.591,.020),(.654,.022),(.704,.018),(.742,.014),(.766,.009))


MOMENTS=tuple(('end_moment',j) for j in range(3))


def labels(degree):return BASIC+(DETAIL if degree==5 else ())+MOMENTS


def uplift(q,source_degree,target_degree):
    old=dict(zip(labels(source_degree),np.asarray(q).reshape(-1,2),strict=True))
    return np.asarray([old.get(label,np.zeros(2)) for label in labels(target_degree)]).ravel()


def field_data(build,ell,degree):
    s=2.+.5*build.ring.LU
    ring=build.ring.jets(np.array([s/build.ring.length]))
    omega=-ring[3][0]
    theta,cur=meridian.original(build,ell-meridian.START)
    u=build.profile.read(build.radius_at(ell))[1]
    h=1-omega*u
    h0=omega*np.maximum(np.cos(theta),0.)/h
    h0=np.where(ell>=material.FREE,0.,h0)
    if np.min(h)<=0 or np.max(np.maximum(abs(cur),h0))>=LIMIT:raise ValueError('original source exceeds eigenvalue budget')
    low=.5*np.log((h0+EPS)/(LIMIT+EPS))
    high=.5*np.log((LIMIT+EPS)/(abs(cur)+EPS))
    cutoff=material.scaled_step(ell,trace.START,.063)[0]*(1-material.scaled_step(ell,.759,material.FREE)[0])
    x=np.clip((ell-.188)/.276,0.,1.)
    envelope=64*(x*(1.-x))**3
    shape=np.column_stack([envelope*(2*x-1.)**w if c=='end_moment' else
                           np.exp(-((ell-c)/w)**2)*cutoff for c,w in labels(degree)])
    return dict(ell=ell,h=h,L0=cur,N0=h0,K=cur*h0,low=low,high=high,phi=shape,
                logit=np.log(-low/high))


def coefficients(data,q,derivative=False):
    shape=data['phi'];u_control=shape@q[::2];angle=shape@q[1::2]
    a=expit(data['logit']+u_control);span=data['high']-data['low']
    # Compensated departure from exactly u=0 at the original state.
    a0=-data['low']/span
    u=span*(a-a0)
    u=np.where(u_control==0.,0.,u)
    l=data['L0']*np.exp(2*u);n=data['N0']*np.exp(-2*u)
    c,s=np.cos(angle),np.sin(angle)
    L=l*c*c+n*s*s;M=(n-l)*c*s;N=l*s*s+n*c*c
    if not derivative:return L,M,N
    aq=(span*a*(1-a))[:,None]*shape
    J=np.empty((len(l),2,len(q)))
    J[:,0,::2]=(2*(l*c*c-n*s*s))[:,None]*aq
    J[:,0,1::2]=(2*M)[:,None]*shape
    J[:,1,::2]=(-2*(n+l)*c*s)[:,None]*aq
    J[:,1,1::2]=((n-l)*(c*c-s*s))[:,None]*shape
    return L,M,N,J


def rule(build,degree,spacing):
    fixed=np.array([x for x in build.integration_ell_breaks if trace.START<x<trace.END])
    cuts=np.unique(np.r_[trace.START,.063,.189,.463,.602,.759,material.FREE,trace.END,fixed])
    dense=[np.linspace(a,b,max(1,int(np.ceil((b-a)/spacing)))+1) for a,b in zip(cuts[:-1],cuts[1:])]
    cuts=np.unique(np.concatenate(dense))
    w=np.diff(cuts);mid=(cuts[1:]+cuts[:-1])/2
    nodes=(mid[:,None]+w[:,None]*np.array([-1,1])[None,:]/np.sqrt(12.)).ravel()
    return dict(cuts=cuts,width=w,source=field_data(build,nodes,degree))


def kernel(L,M,h):
    # Exact homogeneous exponential, including body translation, for one constant body field.
    L,M,h=np.broadcast_arrays(L,M,h);d=len(L)
    W=np.zeros((d,3,3),dtype=np.result_type(L,M,h))
    W[:,2,0]=L;W[:,0,2]=-L;W[:,2,1]=M;W[:,1,2]=-M
    Z=W*h[:,None,None];Z2=Z@Z;t=(L*L+M*M)*h*h
    a=np.ones_like(t);b=np.full_like(t,.5);c=np.full_like(t,1/6.)
    # Steps have |rotation| < 0.06; the following entire series includes its value and derivatives at zero.
    ca=1.;cb=.5;cc=1./6
    for j in range(1,9):
        ca=-ca/((2*j)*(2*j+1));cb=-cb/((2*j+1)*(2*j+2));cc=-cc/((2*j+2)*(2*j+3))
        a+=ca*t**j;b+=cb*t**j;c+=cc*t**j
    out=np.zeros((d,4,4),dtype=W.dtype);out[:,3,3]=1.
    out[:,:3,:3]=np.eye(3)[None]+a[:,None,None]*Z+b[:,None,None]*Z2
    out[:,:3,3]=h[:,None]*(trace.EX+b[:,None]*Z[:,:,0]+c[:,None]*Z2[:,:,0])
    return out


def evaluate(rule,ends,q,columns=False,trajectory=False):
    shape=coefficients(rule['source'],q,columns)
    L,M,N=shape[:3];w=rule['width'];der=shape[3] if columns else None
    plus=.5+np.sqrt(3)/3;minus=1-plus
    def stages(v):
        e=v[::2];l=v[1::2]
        return np.stack((plus*e+minus*l,minus*e+plus*l),axis=1).reshape((2*len(e),)+e.shape[1:])
    X,Y=stages(L),stages(M);step=np.repeat(w/2,2)
    H=kernel(X,Y,step)
    # Left and right products contract all complete variations without redoing the trajectory per column.
    n=len(H);end=np.eye(4);end[:3,:3]=ends['frame0'];end[:3,3]=ends['point0']
    left=np.empty((n+1,4,4));left[0]=end
    for i in range(n):left[i+1]=left[i]@H[i]
    def read(a):
        return np.concatenate((a[..., :3,3]/.20,a[..., :3,:3].reshape(a.shape[:-2]+(9,))),axis=-1)
    goal=np.eye(4);goal[:3,:3]=ends['frame1'];goal[:3,3]=ends['point1']
    residual=read(left[-1]-goal)
    result=dict(residual=residual,peak=float(np.max(abs(residual))),end=left[-1],
                orthogonality=float(np.max(abs(left[-1,:3,:3].T@left[-1,:3,:3]-np.eye(3)))),
                maximum_sampled_Gauss_error=float(np.max(abs(L*N-M*M-rule['source']['K']))))
    if trajectory:
        result.update(actual_grid=rule['cuts'],all_endpoint_frames=left[::2],
                      ell=rule['source']['ell'],orthonormal_second_form=np.stack((L,M,N),axis=1))
    if columns:
        dt=stages(der)
        right=np.empty_like(left);right[-1]=np.eye(4)
        for i in reversed(range(n)):right[i]=H[i]@right[i+1]
        dL=np.imag(kernel(X+1.e-25j,Y,step))*1.e25
        dM=np.imag(kernel(X,Y+1.e-25j,step))*1.e25
        J=read(left[:-1]@dL@right[1:]).T@dt[:,0]+read(left[:-1]@dM@right[1:]).T@dt[:,1]
        result.update(J=J,all_columns=len(q))
    return result
