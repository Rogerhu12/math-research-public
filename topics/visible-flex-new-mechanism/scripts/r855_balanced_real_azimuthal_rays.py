"""Angle-resolved physical arclength fillets between the true Enneper edge and the true outer material."""
from functools import lru_cache
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BPoly
from scipy.optimize import brentq
from r855_outer_positive_meridian_material import T0,RB,RATE_END,radial_data

T=.75
INITIAL_RATE=.60
RADIUS=.083
RAMP=.05
WIDTH=.037
S=Polynomial([0,0,0,10,-15,6])
H=(1-S).integ()
H1=(Polynomial([0,1])*(1-S)).integ()
@lru_cache(None)
def rule(order):
    return leggauss(order)

def ramp(x):
    x=np.asarray(x);u=np.clip(x,0.,1.)
    return S(u)
def envelope(x):
    return ramp(x/RAMP)*ramp((1-x)/RAMP)
def angle_integral(x):
    x=np.asarray(x);u=np.minimum(x,1-x)
    part=np.where(u<RAMP,RAMP*S.integ()(np.clip(u/RAMP,0.,1.)),u-RAMP/2)
    return np.where(x>.5,1-RAMP-part,part)/(1-RAMP)
def start_shape(x):
    v=np.clip(x/RAMP,0.,1.)
    return x*(1-ramp(v)),1-ramp(v)-x*S.deriv()(v)/RAMP
def curve_angle(x,a,b,k0,k1,ell):
    b0,d0=start_shape(x);b1,d1=start_shape(1-x)
    theta=a+(b-a)*angle_integral(x)+ell*(k0*b0-k1*b1)
    k=(b-a)*envelope(x)/((1-RAMP)*ell)+k0*d0+k1*d1
    return theta,k
def unit(a):return np.stack((np.cos(a),np.sin(a)),axis=-1)
def quarter(v):return np.stack((-v[...,1],v[...,0]),axis=-1)
def integral(x,a,b,k0,k1,ell,order):
    if x<=0:return np.zeros(2)
    cuts=np.unique(np.r_[0.,x,[u for u in (RAMP,1-RAMP) if u<x]])
    h=np.diff(cuts)[:,None]/2
    l,w=rule(order)
    theta,_=curve_angle(cuts[:-1,None]+h*(1+l),a,b,k0,k1,ell)
    return ell*np.sum(h[...,None]*w[None,:,None]*unit(theta),axis=(0,1))
def inner_edge(s):
    e=np.exp(1j*s);f=np.exp(-3j*s)
    u=T*e-T**3*f/3;v=e-T*T*f;w=-2*T*f
    rho=abs(u);p=np.real(v*np.conj(u))/rho
    pp=(abs(v)**2+np.real(w*np.conj(u))-p*p)/rho
    c=np.cos(2*s)
    pos=np.array([rho,T*T*c]);v=np.array([p,2*T*c]);a=np.array([pp,2*c])
    speed=np.linalg.norm(v)
    return pos,np.arctan2(v[1],v[0]),(v[0]*a[1]-v[1]*a[0])/speed**3,INITIAL_RATE*speed,INITIAL_RATE**2*(a@v)/speed

def solve_ray(s,outer,order):
    p,a,k0,V0,A0=inner_edge(s)
    end=np.array([outer[0],outer[1]]);target=end-p
    V1=np.hypot(RATE_END,outer[2]);A1=outer[2]*outer[3]/V1
    end_t=np.arctan2(outer[2],RATE_END);k1=RATE_END*outer[3]/V1**3
    def parameters(theta):
        left=RADIUS*np.hypot(theta-a,.04);right=RADIUS*np.hypot(end_t-theta,.04)
        d1=integral(1.,a,theta,k0,0.,left,order)
        d2=integral(1.,theta,end_t,0.,k1,right,order)
        return left,right,d1,d2
    def cross(theta):
        _,_,d1,d2=parameters(theta)
        return (target-d1-d2)@quarter(unit(theta))
    angles=np.linspace(-2.52,1.55,49)
    values=[cross(v) for v in angles];solutions=[]
    for i in range(len(angles)-1):
        if values[i]*values[i+1]>0:continue
        theta=brentq(cross,angles[i],angles[i+1],xtol=1.e-14)
        left,right,d1,d2=parameters(theta);middle=(target-d1-d2)@unit(theta)
        if middle>=0:solutions.append((left+right+middle,theta,left,right,d1,middle))
    if not solutions:raise ValueError('no positive tangent segment for true shoulder ray '+repr(float(s)))
    length,theta,left,right,d1,middle=min(solutions,key=lambda x:x[0])
    # The two hard collar speeds and their radial derivatives are material data, not guesses.
    j0=WIDTH*H(1.);j1=WIDTH**2*H1(1.)
    mid=(length-j0*(V0+V1)-j1*(A0-A1))/(T0-2*j0)
    if min(V0,V1,mid)<=WIDTH*max(abs(A0),abs(A1)): # check each endpoint profile exactly
        x=Polynomial([0.,1.]);v0=mid+(V0-mid)*(1-S)+A0*WIDTH*x*(1-S)
        v1=mid+(V1-mid)*(1-S)-A1*WIDTH*x*(1-S)
        for v in (v0,v1):
            crit=[r.real for r in v.deriv().roots() if abs(r.imag)<1e-9 and 0<r.real<1]
            if min(v(q) for q in [0.,1.,*crit])<=0:raise ValueError('physical arclength traversal folds')
    def eval_t(t):
        def primitive(x):
            v=np.clip(x/WIDTH,0.,1.)
            return WIDTH*H(v),WIDTH**2*H1(v)
        h,i=primitive(t);hr,ir=primitive(T0-t)
        d=mid*t+(V0-mid)*h+A0*i+(V1-mid)*(j0-hr)-A1*(j1-ir)
        x=np.clip(t/WIDTH,0.,1.);y=np.clip((T0-t)/WIDTH,0.,1.)
        A=1-S(x);B=1-S(y)
        velocity=mid+(V0-mid+A0*t)*A+(V1-mid-A1*(T0-t))*B
        acceleration=A0*A-(V0-mid+A0*t)*S.deriv()(x)/WIDTH+A1*B+(V1-mid-A1*(T0-t))*S.deriv()(y)/WIDTH
        if d<left:
            u=np.clip(d/left,0.,1.);origin=p
            angle,k=curve_angle(u,a,theta,k0,0.,left)
            pos=origin+integral(u,a,theta,k0,0.,left,order)
        elif d<=left+middle:
            angle=theta;k=0.;pos=p+d1+(d-left)*unit(theta)
        else:
            u=np.clip((d-left-middle)/right,0.,1.)
            angle,k=curve_angle(u,theta,end_t,0.,k1,right)
            pos=p+d1+middle*unit(theta)+integral(u,theta,end_t,0.,k1,right,order)
        tangent=unit(angle)
        return np.stack((pos,velocity*tangent,acceleration*tangent+velocity**2*k*quarter(tangent)))
    return eval_t,dict(angle=theta,initial_angle=a,terminal_angle=end_t,first_arc=left,second_arc=right,
                        straight=middle,total=length,min_reference_speed=min(V0,V1,mid))

def correction(net,t,s):
    x=net['points'];raw=np.asarray(t);u=np.clip(raw,0.,T0);c=net['coefficients']
    shape=(len(u),s.shape[-1]);ang=s if s.ndim==2 else np.broadcast_to(s,shape)
    k=np.arange(c.shape[0]);E=np.exp(1j*ang[...,None]*k);weight=np.full(len(k),2.);weight[0]=1.
    p=BPoly(np.moveaxis(c,0,2),x)
    fields=[]
    for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1)):
        val=p.derivative(a)(u)
        out=np.einsum('tsk,tkd,k->tsd',E,val,weight*(1j*k)**b,optimize=True).real
        out[raw>=T0]=0.
        fields.append(out)
    return tuple(tuple(out[...,i] for out in fields) for i in range(2))

def wave_shapes(t,s):
    """Outward traversal at the crest keeps the radial tangent free to turn at finite radius."""
    x=np.asarray(t)/T0;h=np.pi/T0;v=np.sin(np.pi*x);w=np.cos(np.pi*x)
    f=v**3;fp=3*h*v**2*w;fpp=3*h*h*(2*v*w*w-v**3)
    a=np.sin(2*np.pi*x);b=np.cos(2*np.pi*x)
    # A sector-dependent crest lift is smooth in the original reflection angle.
    k=.51+.06*np.cos(4*s)
    return np.stack((np.stack((-k*f*a,f),axis=-1),
                     np.stack((-k*(fp*a+2*h*f*b),fp),axis=-1),
                     np.stack((-k*(fpp*a+4*h*fp*b-4*h*h*f*a),fpp),axis=-1)),axis=-2)
def angle_rate(t,s):
    t=np.asarray(t);u=np.clip(t/.025,0.,1.)
    r=T+INITIAL_RATE*t*(1-S(u));rt=INITIAL_RATE*(1-S(u)-t*S.deriv()(u)/.025)
    c=np.exp(-4j*s)
    return np.imag(-(2*r*rt/3)*c/(1-r*r*c/3))
def control_net(azimuths,meridian_nodes,order,depth,outer,unit_call):
    if azimuths%2!=1:raise ValueError('odd true angle control net')
    sample=2*np.pi*np.arange(azimuths)/azimuths
    r=np.unique(np.r_[np.linspace(0.,T0,meridian_nodes),WIDTH,T0-WIDTH,.025])
    x,w=rule(10);h=np.diff(r)/2
    nodes=(r[:-1,None]+h[:,None]*(1+x)).ravel()
    weights=(h[:,None]*w).ravel();identity=[azimuths,meridian_nodes,order,depth]
    data=[]
    for ix,s in enumerate(sample):
        def base(s=s):
            ev,rec=solve_ray(s,outer,order)
            raw=np.array([ev(t) for t in r]);points=np.array([ev(t) for t in nodes])
            yaw=angle_rate(nodes,s)
            A=np.column_stack((points[:,1,:],points[:,0,0]*yaw))
            wave=wave_shapes(nodes,s)
            B=np.column_stack((wave[:,1,:],wave[:,0,0]*yaw))
            return dict(raw=raw,A=A,B=B,record=rec,zero_length=float(weights@np.linalg.norm(A,axis=1)))
        data.append(unit_call('deep_wall_unbalanced_world_ray_and_length_samples',identity+[ix],base))
    target=unit_call('actual_common_seed_length',identity,lambda:max(1.18,.026+max(z['zero_length'] for z in data)))
    records=[];fields=[]
    for ix,s in enumerate(sample):
        def balanced(ix=ix,s=s):
            z=data[ix];A=z['A'];B=z['B']
            def length(a):return float(weights@np.linalg.norm(A+a*B,axis=1))
            hi=.08
            while hi<=2 and length(hi)<target:hi*=2
            if length(hi)<target:raise ValueError('finite arclength bracket not found')
            amp=brentq(lambda a:length(a)-target,0.,hi,xtol=1e-14)
            U=A+amp*B;v=np.linalg.norm(U,axis=1)
            if v.min()<=1e-8:raise ValueError('balanced reference ray has a vanishing sampled tangent')
            dot=(U*B).sum(axis=1);slope=float(weights@(dot/v))
            curvature=float(weights@((np.sum(B*B,axis=1)*v*v-dot*dot)/v**3))
            if slope<=1e-5:raise ValueError('positive arclength branch changed sign')
            rows=z['raw']+amp*wave_shapes(r,s)
            ref=BPoly.from_derivatives([0.,T0],[rows[0],rows[-1]])
            delta=rows-np.stack([ref.derivative(j)(r) for j in range(3)],axis=1);delta[[0,-1]]=0
            record=dict(z['record'],unbalanced_length=z['zero_length'],amplitude=amp,
                        actual_world_ray_length=length(amp),length_slope=slope,length_second=curvature,
                        min_traversal_speed=float(v.min()))
            return BPoly.from_derivatives(r,delta).c,record
        c,rec=unit_call('true_euclidean_ray_positive_length_root_and_controls',identity+[ix,target],balanced)
        fields.append(c);records.append(rec)
    return unit_call('balanced_complete_deep_wall_shoulder',identity+[target],lambda:dict(
           points=r,coefficients=np.fft.rfft(np.stack(fields),axis=0)/azimuths,rays=records,
           sample_azimuths=sample,outer_material=outer[None,:],reference_length=target))
