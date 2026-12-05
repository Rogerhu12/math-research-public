"""Stretch the true elbow spine and vary the full transverse closed section while fixing area."""
import json
import sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline
from scipy.optimize import brentq, minimize
from scipy.spatial.distance import pdist
from scipy.spatial import cKDTree
import r938_roll_two_rigid_capped_elbows_about_their_common_axis_and_measure_the_entire_connecting_annulus as el

A0=[1.005,2.04,2.14,.012,.30]
P=el.geometry_budget(*A0)
el.prepare(P)
A=P['a']; TH=P['turn']; L=P['length']; D=P['d']; CUT=P['cut']; RAD=P['poles']; EPS=el.E
XC=EPS/2+(1-EPS)*np.pi/(2*TH)
WIDTH=.41
LX,LW=leggauss(18)
XX=(LX+1)/2; WW=LW/2


def deposit(x):
    x=np.asarray(x)
    y=np.clip((x-XC)/WIDTH+.5,0,1)
    val=140*y**3*(1-y)**3/WIDTH
    der=420*y**2*(1-y)**2*(1-2*y)/WIDTH**2
    return val,der


def width_fn(x):
    x=np.clip(x,0,1);y=x*(1-x)
    return 64*y**3,192*y*y*(1-2*x),384*y*((1-2*x)**2-y)


def bell_parts(x):
    g=np.exp(1j*TH*el.profiles.cdf(x,EPS));return g.imag,g.real


def center_shift(x):
    lo=XC-WIDTH/2
    z=np.clip((x-lo)/WIDTH,0,1)
    xs=lo+z[:,None]*WIDTH*XX
    vx,vy=bell_parts(xs)
    w=deposit(xs)[0]*WW
    return np.column_stack([np.sum(vx*w,axis=1),np.sum(vy*w,axis=1)])*(z*WIDTH)[:,None]


def convex_section(u,eps):
    co=np.cos(u);si=np.sin(u);h=np.sqrt(eps*eps+si*si)
    q=h-eps;q1=si*co/h
    P0=eps**2*co/h-eps*co
    Q0=(1+eps**2)*si/h-eps*si
    K=eps**2*(1+eps**2)/h**3-eps
    K1=-3*eps**2*(1+eps**2)*si*co/h**5
    return q,q1,P0,Q0,K,K1


def quad(pieces,n=16):
    x,w=leggauss(n);X=[];W=[]
    for a,b in zip(pieces[:-1],pieces[1:]):
        X.extend((a+b)/2+(b-a)*x/2);W.extend(w*(b-a)/2)
    return np.array(X),np.array(W)


def weights(eps):
    x,dx=quad(np.unique([0,EPS,XC-WIDTH/2,XC+WIDTH/2,1-EPS,1]),22)
    ang=np.unique(np.clip(np.r_[np.arange(17)*np.pi/8,
             (np.pi*np.arange(3)[:,None]+np.array([-4*eps,-eps,eps,4*eps])[None,:]).ravel()],0,2*np.pi))
    u,du=quad(ang,18)
    fn,wx,_=width_fn(x);chi=deposit(x)[0];bt=TH*el.profiles.density(x,EPS)
    q,_,h,_,k,_=convex_section(u,eps)
    return x,fn,wx,chi,bt,u,q,h,k,dx[:,None]*du[None,:]


def elbow_area(data,ext,w):
    x,fn,fp,chi,bt,u,q,h,k,wt=data
    width=w*fn[:,None]
    axial=(L+ext*chi)[:,None]-(A*np.cos(u)+width*h)*bt[:,None]
    return np.sum(wt*(A+width*k)*np.hypot(axial,w*fp[:,None]*q))


def geom(p,s,u,t,ext,w,eps,labels=True):
    s,u=np.broadcast_arrays(s,u);s=s.ravel();u=u.ravel()
    if labels:
        def ramp(x,H):
            val,first,second=el.smoother((x+H)/(2*H))
            return val,first*(abs(x)<H)/(2*H),second*(abs(x)<H)/(2*H)**2
        f,fp,fpp=ramp(s,CUT-.015);m,mp,mpp=ramp(s,D/2)
        U=u+np.pi*t*(f-m);us=np.pi*t*(fp-mp);uss=np.pi*t*(fpp-mpp)
    else:
        U=u;us=0*s;uss=us
    orig=el.jets(p,s,U,t);X,Ys,Yu,Yss,Ysu,Yuu=[a.copy() for a in orig]
    b=abs(s)>D/2;sg=np.sign(s[b]);x=np.clip((abs(s[b])-D/2)/L,0,1)
    inside=x<1;xi=x;H,Hx,Hxx=width_fn(xi)
    w0=w*H;w1=w*Hx/L;w2=w*Hxx/L**2
    beta=TH*el.profiles.cdf(xi,EPS);bx=TH*el.profiles.density(xi,EPS)/L
    z=np.clip(np.minimum(xi,1-xi)/EPS,0,1)
    bxx=TH*np.where(xi<.5,1,-1)*30*z*z*(1-z)**2/(EPS*(1-EPS)*L**2)
    gam=np.where(s[b]<0,np.pi*(1-t),0.);u0=U[b]-np.where(s[b]<0,np.pi,0.)
    er=np.column_stack([np.cos(gam),np.sin(gam),np.zeros_like(gam)])
    ey=np.column_stack([-np.sin(gam),np.cos(gam),np.zeros_like(gam)])
    ez=sg[:,None]*el.Z_AXIS
    T=er*np.sin(beta)[:,None]+ez*np.cos(beta)[:,None]
    B=er*np.cos(beta)[:,None]-ez*np.sin(beta)[:,None]
    h,h1,g0,j0,k,k1=convex_section(u0,eps)
    co=np.cos(u0);si=np.sin(u0)
    R=g0[:,None]*B+j0[:,None]*ey
    V=-si[:,None]*B+co[:,None]*ey
    N=co[:,None]*B+si[:,None]*ey
    dvel,dvelp=deposit(xi);v=ext*dvel/L;vp=ext*dvelp/L**2
    base=center_shift(xi)
    c=lambda q:q[:,None]
    X[b]+=ext*(c(base[:,0])*er+c(base[:,1])*ez)+c(w0)*R
    Ys[b]+=c(sg)*(c(v-w0*g0*bx)*T+c(w1)*R)
    Yu[b]+=c(w0*k)*V
    Yss[b]+=c(vp-2*w1*g0*bx-w0*g0*bxx)*T+c((v-w0*g0*bx)*bx)*B+c(w2)*R
    Ysu[b]+=c(sg)*(c(w0*k*si*bx)*T+c(w1*k)*V)
    Yuu[b]+=c(w0)*(c(k1)*V-c(k)*N)
    return X,Ys+c(us)*Yu,Yu,Yss+c(2*us)*Ysu+c(us*us)*Yuu+c(uss)*Yu,Ysu+c(us)*Yuu,Yuu


def components(s,phi,phase,ext,w,eps):
    m=np.abs(s);sg=np.sign(s)
    x=np.clip((m-D/2)/L,0,1);v=phi-np.where(s<0,phase,0.)
    H,Hx,_=width_fn(x);bx=TH*el.profiles.density(x,EPS)/L
    dvel=ext*deposit(x)[0]/L
    h,h1,P0,Q0,k,_=convex_section(v,eps);w0=w*H;ws=w*Hx/L*sg
    axial=1+dvel-(A*np.cos(v)+w0*P0)*bx
    circ=A+w0*k
    return axial*axial+ws*ws*(P0*P0+Q0*Q0),circ*ws*h1,circ*circ


class Paths:
    def __init__(self,n,ng):
        breaks=np.linspace(-CUT,CUT,n-2)
        kn=np.r_[[-CUT]*3,breaks,[CUT]*3]
        Q=BSpline(kn,np.eye(n),3,extrapolate=False)
        sections=np.unique(np.r_[breaks,0.,D/2,-D/2,
            (D/2+L*np.array([EPS,XC-WIDTH/2,XC+WIDTH/2,1-EPS,1])),
            -(D/2+L*np.array([EPS,XC-WIDTH/2,XC+WIDTH/2,1-EPS,1]))])
        self.s,self.d=quad(sections,ng)
        self.B=Q(self.s);self.Bp=Q(self.s,1)
        self.nodes=np.linspace(-CUT,CUT,n);self.n=n
    def best(self,phase,ext,w,eps,seed=None):
        def fun(c):
            phi=self.B@c;dp=self.Bp@c
            E,F,G=components(self.s,phi,phase,ext,w,eps)
            val=np.sqrt(E+2*F*dp+G*dp**2)
            # Complex step differentiates only the angular section at real arclength.
            ec,fc,gc=components(self.s,phi+1e-21j,phase,ext,w,eps)
            ph=(ec.imag+2*fc.imag*dp+gc.imag*dp**2)/(2e-21*val)
            derivative=self.B.T@(self.d*ph)+self.Bp.T@(self.d*(F+G*dp)/val)
            return self.d@val,derivative
        starts=[.5*phase*(1-np.tanh(self.nodes/(.26*CUT)))]
        if seed is not None and len(seed)==self.n:starts.append(seed)
        ans=min((minimize(fun,c,jac=True,method='L-BFGS-B',options={'ftol':1e-13,'gtol':1e-9,'maxiter':180}) for c in starts),key=lambda z:z.fun)
        return float(ans.fun+2*(RAD-CUT)),ans.x


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);paths=Paths(*cfg['screen_path'])
    choices=[]
    for eps in cfg['section_eps']:
        wt=weights(eps)
        for w0 in cfg['initial_widths']:
            area=elbow_area(wt,0,w0)
            initial,v0=paths.best(np.pi,0,w0,eps)
            ext1=.5*(initial-2*(RAD-CUT)-2*(L+P['extension']-A*TH)-D)
            if ext1<=0 or elbow_area(wt,ext1,0)>area:continue
            wend=brentq(lambda w:elbow_area(wt,ext1,w)-area,0,w0)
            choices.append(dict(eps=eps,w0=w0,area=area,initial_path_upper=initial,
                                endpoint_extension=ext1,wend=wend))
    print('WIDTH_RESERVE',json.dumps(choices),flush=True)
    if not choices:raise ValueError('no positive section-width reserve for the measured pole path')
    choices.sort(key=lambda q:(abs(q['wend']-.07),q['w0']))
    worlds=[]
    for q in choices[:cfg['retained']]:
        eps=q['eps'];w0=q['w0'];target=q['initial_path_upper'];area=q['area'];max_ext=q['endpoint_extension'];wt=weights(eps)
        fine=Paths(*cfg['held_path']);measurements=[];ref=[]
        for t in np.linspace(0,1,cfg['times']):
            phase=np.pi*(1-t)
            def w_for(ext):
                if ext==0:return w0
                return brentq(lambda w:elbow_area(wt,ext,w)-area,0,w0,xtol=4e-13)
            def mismatch(ext):
                w=w_for(ext)
                return paths.best(phase,ext,w,eps)[0]-target
            lo=mismatch(0);hi=mismatch(max_ext)
            if lo>=0:ext=0.
            elif hi<=0:ext=max_ext
            else:ext=brentq(mismatch,0,max_ext,xtol=2e-7)
            w=w_for(ext);pfin,cfin=fine.best(phase,ext,w,eps)
            # This independent comparison uses new actual paths and profiles on each sampled frame.
            ns,nu=cfg['spatial']
            ars=np.unique(np.r_[(np.arange(ns)+.5)*2*RAD/ns-RAD,0.,D/2,-D/2,
                         D/2+np.array([.25,.5,.75])*EPS*L,D/2+L*(1-np.array([.25,.5,.75])*EPS)])
            uu=np.unique(np.r_[(np.arange(nu)+.07)*2*np.pi/nu,np.arange(2*np.pi,step=np.pi/4)])
            s,u=np.meshgrid(ars,uu,indexing='ij')
            jets=geom(P,s,u,t,ext,w,eps);X,ys,yu,ss,su,uu=jets
            dot=lambda a,b:np.einsum('ni,ni->n',a,b)
            N=np.cross(ys,yu);N/=np.linalg.norm(N,axis=1)[:,None]
            I=np.array([dot(ys,ys),dot(ys,yu),dot(yu,yu)]).T
            II=np.array([dot(N,ss),dot(N,su),dot(N,uu)]).T
            kr=el.profiles.eigen(II,I)
            r=.1*P['D0_upper'];bal=[];tr=cKDTree(X)
            for sg in [-1,1]:
                dv,ind=tr.query(X+sg*r*N,k=2)
                bal.append(float(r-np.min(np.where(ind[:,0]==np.arange(len(X)),dv[:,1],dv[:,0]))))
            sample=X[::max(1,len(X)//2500)]
            poles=geom(P,np.array([-RAD,RAD]),np.zeros(2),t,ext,w,eps)[0]
            diam=np.max(pdist(np.vstack([sample,poles])))
            mu=elbow_area(wt,ext,w)-area
            measurements.append(dict(t=t,w=w,delta_spine=ext,area_residual=mu,
                 radial_path_upper=pfin,path_error_to_first=pfin-target,distance_fit_bounds=[lo,hi],kmax=max(abs(kr[0]).max(),abs(kr[1]).max()),
                 Dlower=diam,balls=bal,pole_chord=np.linalg.norm(poles[1]-poles[0])))
            ref.append(I)
        G=np.mean(np.stack(ref)[::2],axis=0)
        for I,row in zip(ref,measurements):
            ev=el.profiles.eigen(I,G)
            row['one_fixed_metric_error']=max(abs(ev[0]-1).max(),abs(ev[1]-1).max())
        worlds.append(dict(input=q,read=measurements))
        print('TRANSVERSE_AREA_AND_POLE_LENGTHS',json.dumps(worlds[-1]),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(choices=choices,worlds=worlds),indent=2)+'\n')
    np.savez_compressed(out/'transverse_radius_and_spine_deposits.npz',frames=np.array([[m['t'],m['w'],m['delta_spine']] for m in worlds[0]['read']]),base=A0,
                        section_eps=worlds[0]['input']['eps'])
if __name__=='__main__':main()
