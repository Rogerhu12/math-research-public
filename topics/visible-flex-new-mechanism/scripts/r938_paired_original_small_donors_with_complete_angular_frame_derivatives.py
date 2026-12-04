"""Exact paired material evaluation through angular order three for the retained native ruling and nonround core."""
from math import factorial
import numpy as np
from scipy.special import ellipeinc
from r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels import NativeRuling
import r938_tangent_plane_foot_algebra_for_the_saved_small_support as A
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
TAU=2*np.pi

def jet(a):
    a=np.asarray(a);z=np.zeros((3,4)+a.shape,dtype=np.result_type(a,float));z[0,0]=a;return z
def mul(a,b):
    z=np.zeros_like(a+b)
    for i,j in np.ndindex(3,4):
        for k in range(i+1):
            for l in range(j+1):z[i,j]+=a[k,l]*b[i-k,j-l]
    return z
def power(a,p):
    c=a[0,0];b=a/c;b[0,0]-=1;q=jet(1+0*c);z=q.copy();f=1.
    for k in range(1,6):f*=(p-k+1)/k;q=mul(q,b);z+=f*q
    return z*c**p
def log(a):
    c=a[0,0];b=a/c;b[0,0]-=1;q=jet(1+0*c);z=jet(np.log(c))
    for k in range(1,6):q=mul(q,b);z+=(-1)**(k-1)*q/k
    return z
def exp(a):
    c=a[0,0];b=a.copy();b[0,0]=0;q=jet(1+0*c);z=q.copy()
    for k in range(1,6):q=mul(q,b)/k;z+=q
    return z*np.exp(c)
def sin(a):return exp(1j*a).imag
def cos(a):return exp(1j*a).real
def compose(v,d):
    z=jet(v[0]);q=jet(np.ones_like(v[0]))
    for k in range(1,6):q=mul(q,d);z+=q*v[k]/factorial(k)
    return z
def unpack(v):
    a=np.array([1.,1.,2.]);b=np.array([1.,1.,2.,6.])
    return v*a[:,None,None,None]*b[None,:,None,None]

def native_rectangle(native,s,u):
    s,u=np.broadcast_arrays(np.atleast_1d(s),np.atleast_1d(u))
    th=np.interp(u%TAU,np.r_[native.ugrid,native.ugrid[0]+TAU],np.r_[native.theta,TAU])+TAU*np.floor(u/TAU)
    for _ in range(12):
        v,jac=native.base_map(s,th);error=v-u
        if min(jac)<=0:raise ArithmeticError('The paired native ruling lost its local original material orientation')
        if max(abs(error))<2e-13:break
        th-=np.clip(error/jac,-.25,.25)
    v,jac=native.base_map(s,th)
    if max(abs(v-u))>3e-11:raise ArithmeticError('The paired original material root failed')
    D=native.tr.jets(th,5);dx=jet(np.zeros_like(u));S=jet(s);S[1,0]=1
    P=jet(np.zeros_like(u)+native.p0)+native.v*S;ratio=native.p0*power(P,-1)
    one=jet(np.ones_like(u));delta=mul(one-ratio,one+ratio)
    def material(d):
        b=compose(D[:,:,0],d);r=power(one+mul(mul(b,b),delta),.5)
        bb=mul(delta,power(r+ratio,-1));g=log(ratio+bb-1j*mul(b,bb)).imag
        return compose(D[:,:,10],d)+g/native.v,b,bb
    for _ in range(5):
        q,_,_=material(dx);q[0,0]=0;q[0,1]-=1;dx-=q/jac
    q,b,bb=material(dx);q[0,0]=0;q[0,1]-=1
    sigma=mul(P,bb)/native.v;world=[]
    for k in range(3):
        X,T,e=[compose(D[:,:,off+k],dx) for off in (1,4,7)]
        world.append(X+mul(sigma,T-mul(b,e)))
    return unpack(np.stack(world,axis=-1)),float(np.max(abs(q))),float(min(jac))

def elliptic(z,h):
    x=z[0,0];m=h*h;aa=1-x*x;bb=1-m*x*x;q=np.sqrt(bb/aa)
    l=x/aa-m*x/bb
    l1=(1+x*x)/aa**2-m*(1+m*x*x)/bb**2
    l2=2*x*(3+x*x)/aa**3-2*m*m*x*(3+m*x*x)/bb**3
    l3=6*(1+6*x*x+x**4)/aa**4-6*m*m*(1+6*m*x*x+m*m*x**4)/bb**4
    values=[ellipeinc(np.arcsin(x),m),q,q*l,q*(l*l+l1),q*(l**3+3*l*l1+l2),
            q*(l**4+6*l*l*l1+3*l1*l1+4*l*l2+l3)]
    d=z.copy();d[0,0]=0
    return compose(np.asarray(values),d)

def core_rectangle(par,s,u):
    s,u=np.broadcast_arrays(np.atleast_1d(s),np.atleast_1d(u))
    S,h,H,alpha=(par[k] for k in ('S','h','H','alpha'))
    a=jet(alpha-s/S);a[1,0]=-1/S;v=jet(u);v[0,1]=1
    sa,ca=sin(a),cos(a);z=mul(sa,sin(v));d=power(jet(np.ones_like(u))-mul(z,z),.5)
    ph=log(ca+1j*mul(sa,cos(v))).imag/h
    X=S*h*mul(d,sin(ph));Y=S*elliptic(z,h);Z=jet(np.zeros_like(u)+H)+S*h*(mul(d,cos(ph))-jet(np.ones_like(u)))
    return unpack(np.stack((X,Y,Z),axis=-1))

class Hard:
    def __init__(self,native,par,L,side,distance):
        self.native=native;self.par=par;self.L=L;self.side=side;self.distance=distance
        self.report=dict(maximum_formal_original_material_inverse_residual=0.,minimum_original_material_inverse_derivative=1e30)
        self.last_key=None;self.last_frame=None
    def rectangle(self,x,u):
        s=(np.asarray(x)-self.side)*self.L
        if self.side==0:
            W,error,den=native_rectangle(self.native,self.distance+s,u)
            self.report['maximum_formal_original_material_inverse_residual']=max(self.report['maximum_formal_original_material_inverse_residual'],error)
            self.report['minimum_original_material_inverse_derivative']=min(self.report['minimum_original_material_inverse_derivative'],den)
        else:W=core_rectangle(self.par,s,u)
        return W*np.array([1.,self.L,self.L**2])[:,None,None,None]
    def __call__(self,x,u):
        W=self.rectangle(x,u);return np.stack([W[i,j] for i,j in ORD])
    def frame(self,q):
        key=np.asarray(q).tobytes()
        if key==self.last_key:return self.last_frame
        W=self.rectangle(np.full(len(q),self.side,dtype=float),q)
        gamma=[W[0,j] for j in range(4)];T=[W[1,j] for j in range(3)]
        e=A.normalise(gamma[1:]);N=A.normalise(A.cross_series(e,T));E=A.cross_series(N,e)
        self.last_key=key;self.last_frame=(gamma,e,E,N);return self.last_frame
