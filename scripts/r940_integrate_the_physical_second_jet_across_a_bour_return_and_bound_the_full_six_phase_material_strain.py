"""Evaluate the whole torus return, its clamped exact Bour annulus and every physical two-jet."""
from pathlib import Path
from math import comb
import numpy as np, json
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
from scipy.special import expit
from scipy.spatial import cKDTree
P=np.array([9646528,3285036,-28732,332244,11825182,-2717264,-716508,-3530708,-263739,3132862,342478,63901,-117955,-147459,-113085])/1e7
R=P[9];scale=.25
class Jet:
    __array_priority__=100
    def __init__(self,v,u=0,q=0,uu=0,uq=0,qq=0):self.a=(v,u,q,uu,uq,qq)
    def __add__(x,y):
        y=jet(y);return Jet(*(a+b for a,b in zip(x.a,y.a)))
    __radd__=__add__
    def __neg__(x):return Jet(*[-a for a in x.a])
    def __sub__(x,y):return x+-jet(y)
    def __rsub__(x,y):return jet(y)+-x
    def __mul__(x,y):
        a,b,c,d,e,f=x.a;z,U,Q,A,B,C=jet(y).a
        return Jet(a*z,b*z+a*U,c*z+a*Q,d*z+2*b*U+a*A,e*z+b*Q+c*U+a*B,f*z+2*c*Q+a*C)
    __rmul__=__mul__
    def __truediv__(x,y):
        t=jet(y);s=t.a[0];return x*chain(t,1/s,-1/s**2,2/s**3)
    def __rtruediv__(x,y):return jet(y)/x
def jet(x):return x if isinstance(x,Jet) else Jet(x)
def chain(x,y,d,h):
    a,b,c,e,f,g=x.a;return Jet(y,d*b,d*c,d*e+h*b*b,d*f+h*b*c,d*g+h*c*c)
def sn(x):
    t=x.a[0];return chain(x,np.sin(t),np.cos(t),-np.sin(t))
def cs(x):
    t=x.a[0];return chain(x,np.cos(t),-np.sin(t),-np.cos(t))
def ex(x):
    t=np.exp(x.a[0]);return chain(x,t,t,t)
def spline(x):
    return CubicSpline(np.linspace(0,2*np.pi,len(x)+1),np.concatenate([x,x[:1]]),axis=0,bc_type='periodic')
def compose(f,x,k=None):
    t=x.a[0]%(2*np.pi);vv=[f(t,nu=i) for i in range(3)]
    if k is not None:vv=[j[...,k] for j in vv]
    return chain(x,*vv)
def norm(x):return np.linalg.norm(x,axis=-1)
def numericalperiodic(f):
    a=np.fft.fft(f);n=len(a);k=np.fft.fftfreq(n,d=1/n);a[0]=0;a[1:]/=1j*k[1:];s=np.fft.ifft(a).real;return s-s[0]
def dat(u):
    F,b,c,h,ka,k2,k3,k4,k5,R,k6,k7,k8,k9,k10=P
    s=np.sin;c0=np.cos;r=F+b*s(2*u)+c*s(4*u);dp=2*b*c0(2*u)+4*c*c0(4*u);zp=-s(u)-3*h*s(3*u);m=np.hypot(dp,zp)
    gauge=ka*s(u)+k2*s(2*u)+k3*s(3*u)+k4*c0(u)+k5*c0(2*u)+k6*c0(3*u)+k7*s(4*u)+k8*c0(4*u)+k9*s(5*u)+k10*c0(5*u)
    return r,dp,zp,m,gauge
def raw(v,n):
    u=2*np.pi*np.arange(n)/n;f,d,z0,m,g=dat(u)
    def speed(u):
        f,d,_,m,g=dat(u);return abs(d)*f/(m*np.sqrt(f*f-v*v))
    centered=u[:n//2]-np.pi/2;i=np.argmax(speed(centered));res=minimize_scalar(lambda z:-speed(z),bounds=(centered[i]-np.pi*3/n,centered[i]+np.pi*3/n),method='bounded',options={'xatol':1e-15})
    root=0. if v==0 else res.x;om=1. if v==0 else speed(root)
    r=np.sqrt(f*f-v*v)/om;dr=f*d/(om*om*r);h=-z0 if v==0 else np.sign(np.sin(u-root))*np.sqrt(np.maximum(0.,m*m-dr*dr))
    pu=v*h/(f*r);zu=-om*r*h/f;pa=numericalperiodic(pu);z=numericalperiodic(zu);ang=pa+om*g;co=np.cos(ang);si=np.sin(ang)
    C=np.column_stack([r*co,r*si,z+v*g]);nr=(om*r*zu-v*r*pu)/(f*m);na=v*dr/(f*m);nz=-om*r*dr/(f*m)
    normal=np.column_stack([nr*co-na*si,nr*si+na*co,nz]);gamma=C+R*normal;nvec=-normal;G=spline(gamma);T=G(u,1);T/=norm(T)[:,None]
    B=np.cross(T,nvec);B/=norm(B)[:,None];Cu=spline(C)(u,1);S=scale*np.column_stack([-om*r*si,om*r*co,np.full(n,v)])
    a=(S*T).sum(-1)/(Cu*T).sum(-1);b=((S-a[:,None]*Cu)*B).sum(-1)/R
    if max(b)<0:b=-b;B=-B
    if min(b)<=0 or np.max(abs((T*nvec).sum(-1)))>1e-4:raise ValueError(('contact-frame',v,b.min(),b.max()))
    alpha=spline(a/b);nu=.12/max(1.,max(abs(alpha(u,1))))
    return dict(v=v,root=root,om=om,rad=spline(r),ang=spline(ang),z=spline(z+v*g),G=G,N=spline(nvec),B=spline(B),alpha=alpha,b=spline(b),nu=nu,C=C,spine=gamma)
def pieces(model,us,qs):
    U=Jet(us,1,0);Q=Jet(qs,0,1);b=compose(model['b'],U)
    order=64
    mean=comb(2*order,order)/4**order
    if b.a[0].min()<=0 or mean*b.a[0].max()>=1:raise ValueError('circle registration loses its derivative')
    c=np.cos(qs/2);s=np.sin(qs/2)
    h=c**(2*order);hp=-order*s*c**(2*order-1)
    primitive=sum((2*comb(2*order,order-j)/4**order/j)*np.sin(j*qs) for j in range(1,order+1))
    w=Q+(b-1)*chain(Q,primitive,h-mean,hp)/(1-mean)
    cw=cs(w);sw=sn(w)
    ua=U+compose(model['alpha'],U)*sw*ex((cw-1)/model['nu']**2)
    radial_soft=compose(model['rad'],ua);angle_soft=compose(model['ang'],ua)
    contact=[radial_soft*cs(angle_soft),radial_soft*sn(angle_soft),compose(model['z'],ua)]
    soft=[contact[k]+R*((cw-1)*compose(model['N'],ua,k)+sw*compose(model['B'],ua,k)) for k in range(3)]
    rad=compose(model['rad'],U);ang=compose(model['ang'],U)+model['om']*scale*Q
    hard=[rad*cs(ang),rad*sn(ang),compose(model['z'],U)+model['v']*scale*Q]
    return soft,hard

def cutoff(x):
    t=np.asarray(x);a=np.clip(t,1e-8,1-1e-8)
    z=expit(1/(1-a)-1/a)
    z=np.where(t<=0,0,np.where(t>=1,1,z))
    hp=1/a**2+1/(1-a)**2
    hpp=2/(1-a)**3-2/a**3
    first=z*(1-z)*hp
    second=z*(1-z)*((1-2*z)*hp**2+hpp)
    return 1-z,-first,-second

def ramp(us,qs,inner,outer):
    from scipy.integrate import quad
    absolute=np.abs(qs);t=np.clip(absolute/inner-1,0,1)
    first=np.zeros_like(qs);moment=first.copy()
    for val in np.unique(t):
        if val==0:continue
        if val==1:
            ff=.5
        else:
            ff=quad(lambda x:float(cutoff(x)[0]),0,float(val),epsabs=1e-14)[0]
        mm=quad(lambda x:x*float(cutoff(x)[0]),0,float(val),epsabs=1e-14)[0]
        first[t==val]=ff;moment[t==val]=mm
    slope=inner*(1+first)
    value=inner**2/2+inner*(absolute-inner)+inner**2*(t*first-moment)+np.maximum(absolute-2*inner,0)*inner*first
    slope=np.where(absolute<inner,absolute,slope)
    value=np.where(absolute<inner,absolute**2/2,value)
    h,dh,ddh=cutoff(absolute/inner-1)
    inner_cut=Jet(h,0,dh*np.sign(qs)/inner,0,0,ddh/inner**2)
    r=Jet(value,0,np.sign(qs)*slope,0,0,h)
    z,z1,z2=cutoff((absolute-outer/2)/(outer/2))
    outer_cut=Jet(z,0,z1*np.sign(qs)/(outer/2),0,0,z2/(outer/2)**2)
    return inner_cut,r*outer_cut

def field(model,us,qs,inner=.00008,outer=.4):
    soft,hard=pieces(model,us,qs)
    if 'second_contact' not in model:
        n=len(model['C']);u=2*np.pi*np.arange(n)/n
        y,x=pieces(model,u,np.zeros_like(u))
        model['second_contact']=spline(np.stack([a.a[5]-b.a[5] for a,b in zip(x,y)],axis=-1))
    c,r=ramp(us,qs,inner,outer);U=Jet(us,1,0);Q=Jet(qs,0,1)
    W=[]
    for i,(h,b) in enumerate(zip(hard,soft)):
        d=compose(model['second_contact'],U,i)
        W.append(b+c*(h-b-.5*d*Q*Q)+d*r)
    return np.stack([np.stack([w.a[i]+np.zeros_like(us) for w in W],axis=-1) for i in range(6)],axis=-2)

def geometry(W):
    T=W[...,1:3,:];N=np.cross(T[...,0,:],T[...,1,:]);nn=norm(N);N=N/nn[...,None];G=T@T.swapaxes(-1,-2);v,V=np.linalg.eigh(G);A=(V/np.sqrt(v)[...,None,:])@V.swapaxes(-1,-2);H=(W[...,3:,:]*N[...,None,:]).sum(-1)[...,[0,1,1,2]].reshape(G.shape);k=np.linalg.eigvalsh(A@H@A);return G,N,float(np.abs(k).max()),float(nn.min())
def main():
    out=Path('world');out.mkdir(exist_ok=True);summ=[];times=[0.,-.02,-.05,-.09,-.135,-.18]
    for n,nu,nq in [(2048,128,128),(4096,256,192)]:
        u=np.linspace(0,2*np.pi,nu,endpoint=False);q=np.unique(np.r_[np.linspace(-np.pi,np.pi,nq,endpoint=False),0.,np.geomspace(1.8e-5,.43,45),-np.geomspace(1.8e-5,.43,45),np.linspace(.00008,.00016,17),np.linspace(-.00016,-.00008,17)])
        U,Q=np.meshgrid(u,q,indexing='ij');Gs=[];Xs=[];rows=[]
        for phase in times:
            m=raw(phase,n);W=field(m,U,Q);G,N,k,area=geometry(W);Gs.append(G);X=W[...,0,:];Xs.append(X)
            xx=X.reshape(-1,3);nt=N.reshape(-1,3);r=.295;t=cKDTree(xx);balls=[float(t.query(xx+sign*r*nt)[0].min()-r) for sign in [-1,1]]
            opp=float(cKDTree(xx+r*nt).query(xx-r*nt)[0].min()-2*r)
            row=dict(v=phase,omega=m['om'],root=m['root'],actual_k=k,min_area=area,contact_stretch=[float(m['b'](u).min()),float(m['b'](u).max())],ball=balls,opposite=opp);rows.append(row)
            if n==4096:
                np.savez_compressed(out/f'whole-physical-torus-{phase}.npz',u=u,q=q,W=W.astype(np.float32),G=G.astype(np.float32),N=N.astype(np.float32),spine=m['spine'],v=phase)
        worst=0.;hard=0.;hilabel=None;hs=np.abs(q)<.000079
        for i in range(len(times)):
            v,V=np.linalg.eigh(Gs[i]);A=(V/np.sqrt(v)[...,None,:])@V.swapaxes(-1,-2)
            for j in range(i):
                E=np.linalg.eigvalsh(A@Gs[j]@A);s=np.max(abs(np.log(E)),axis=-1);e=s.max()
                if e>worst:
                    idx=np.unravel_index(np.argmax(s),s.shape);worst=float(e);hilabel=(times[i],times[j],float(u[idx[0]]),float(q[idx[1]]))
                hard=max(hard,float(s[:,hs].max()))
        # Fix the same material labels in every phase and bound displacement from their pairwise chord change.
        gu=np.arange(0,len(u),max(1,len(u)//48));gq=np.unique(np.r_[np.argmin(abs(q)),np.linspace(0,len(q)-1,20).astype(int)])
        P=Xs[0][np.ix_(gu,gq)].reshape(-1,3);D=np.linalg.norm(P[:,None]-P[None],axis=-1)
        marked=max(float(abs(np.linalg.norm(X[np.ix_(gu,gq)].reshape(-1,3)[:,None]-X[np.ix_(gu,gq)].reshape(-1,3)[None],axis=-1)-D).max()/2) for X in Xs)
        obj=dict(n=n,nu=nu,nq=len(q),rows=rows,all_time_pairs_log=worst,hard_pairs_log=hard,worst_label=hilabel,marked_chord_lower=marked)
        print('whole_return_actual',json.dumps(obj),flush=True);summ.append(obj)
    (out/'all-six-physical-closed-tori.json').write_text(json.dumps(summ,indent=1))
if __name__=='__main__':main()
