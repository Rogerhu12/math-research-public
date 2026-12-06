"""Shoot a same-perimeter convex waist to the true center radius and slope with a single frozen meridional acceleration spline."""
import argparse,hashlib,importlib,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.interpolate import BSpline,PchipInterpolator
from scipy.optimize import linprog
from scipy.special import comb,beta
from c9e73f4a_first_gram import cut
pub=importlib.import_module('199e704e_normal_replay_producer')
rings=importlib.import_module('199e704e_normal_quarter_rings')
def extend_class():
    old=pub.gc.GC
    class WaistProfile(old):
        def profile(self,v):
            v=np.atleast_1d(v);m=self.model;ch=m.ch;A,r,Av,rv=m.newprofiles(v)
            p=[m.f.ref(np.clip(v,ch.R.t[0],1.),j)[:,0]*(v>=ch.R.t[0]) for j in range(3)]
            w,dw,ddw=cut(v,ch.flat,.91);L=ch.L;lin=ch.rho+L*(1-v);ref=ch.fixed_radius
            rb=lin+w*(ref-lin)+p[0];rbv=-L*(1-w)+dw*(ref-lin)+p[1];rbvv=ddw*(ref-lin)+2*L*dw+p[2]
            a,b,c=cut(v,ch.hard,ch.transition);rvv=c*(ref-rb)-2*b*rbv+(1-a)*rbvv
            return A,r,Av,-rv/A,-(rvv/A**2-rv*Av/A**3)/r
    return WaistProfile

def oval(r,j,n,gap):
    k=np.arange(n+1)
    norm=comb(2*k,k)*comb(2*(n-k),n-k)/4.**n
    sinmom=.5*comb(n,k)*beta(k+.5,n-k+1);cosmom=.5*comb(n,k)*beta(k+1,n-k+.5)
    A=np.c_[np.eye(n+1),-np.ones(n+1)];sol=linprog(np.r_[np.zeros(n+1),1.],A_ub=A,b_ub=np.zeros(n+1),A_eq=np.c_[np.stack((norm,sinmom-cosmom)),np.zeros(2)],b_eq=[r,gap],bounds=[(.27,None)]*(n+1)+[(0,None)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    b=sol.x[:-1];a=sinmom@b;h=cosmom@b
    def rho(x):return (comb(n,k)*x[:,None]**k*(1-x[:,None])**(n-k))@b
    P=2*np.pi*np.arange(2048)/2048;rad=rho(np.cos(P)**2)
    deriv=np.stack((-rad*np.cos(P),-rad*np.sin(P)),axis=1);d=np.fft.rfft(deriv,axis=0)/len(P);K=np.arange(len(d));dc=np.zeros_like(d);dc[1:]=d[1:]/(1j*K[1:,None])
    def frame(phi):
        z=np.exp(1j*phi[:,None]*K[:n*2+3]);z[:,1:]*=2;yz=(z@dc[:z.shape[1]]).real;X=np.c_[np.zeros(len(phi)),yz];B=np.tile([-1.,0.,0.],(len(phi),1))
        T=np.c_[np.zeros(len(phi)),-np.cos(phi),-np.sin(phi)];N=np.cross(B,T);rr=rho(np.cos(phi)**2)
        return X,B,T,N,-1/rr,rr/r
    grid=np.linspace(0.,2*np.pi,32769);arc=cumulative_simpson(rho(np.cos(grid)**2),x=grid,initial=0.)/r
    inv=PchipInterpolator(arc*2*np.pi/arc[-1],grid)
    print(json.dumps(dict(oval_degree=n,waist_axes=[a,h],difference=a-h,whole_kappa_enclosure=[1/max(b),1/min(b)],r=r)),flush=True)
    return frame,inv,b
def radial(metric,end,spans,delta,stretch):
    m=pub.gc.base.Collar(Path('continuation-inputs'));saved=rings.gc.GC
    try:rings.gc.GC=extend_class();g=rings.install(metric,1.)(m,3,32,np.ones(1))
    finally:rings.gc.GC=saved
    e=np.unique(np.r_[0.,end,m.ch.hard,m.ch.transition,m.ch.flat,m.ch.R.t,g.extra_knots,[float(t) for t in rings.rc.EDGES]]);e=e[(e>=0)&(e<=end)];xx,ww=np.polynomial.legendre.leggauss(12)
    sv=np.r_[0.,np.cumsum(np.diff(e)/2*np.sum(ww*g.profile(((e[:-1,None]+e[1:,None]+np.diff(e)[:,None]*xx)/2).ravel())[0].reshape(-1,len(xx)),axis=1))]
    original=sv[-1];start=float(sv[np.argmin(abs(e-m.ch.hard))]);L=(original-start)*stretch
    aa,r,_,p,K=g.profile(np.array([0.,end]));r0,r1=r[0],r[1];p1=-p[1];w1=-K[1]*r1
    ed=np.linspace(0,1,spans+1);k=np.r_[[0.]*3,ed,[1.]*3];sp=BSpline(k,np.eye(len(k)-4),3);q=sp.antiderivative();qq=q.antiderivative();b1=q(1.)-q(0.);b2=qq(1.)-qq(0.)-q(0.)
    n=len(k)-4;D=np.diff(np.eye(n),axis=0);A=np.vstack((np.c_[np.eye(n),-np.ones(n)],np.c_[D,np.zeros(n-1)],np.c_[-D,np.zeros(n-1)]));ub=np.r_[np.zeros(n),np.full(2*(n-1),delta)]
    sol=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=ub,A_eq=np.c_[np.stack((b1*L,b2*L*L)),np.zeros(2)],b_eq=[p1,r1-r0],bounds=[(0,0)]+[(min(0,w1),None)]*(n-2)+[(w1,w1),(0,None)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    c=sol.x[:-1];f=BSpline(k,c,3);ff=f.antiderivative();fff=ff.antiderivative()
    def prof(s):
        t=np.clip((np.asarray(s)-start)/L,0,1);dr=L*(ff(t)-ff(0.));value=r0+L**2*(fff(t)-fff(0.)-ff(0.)*t)
        return value,-dr,-f(t)/value
    print(json.dumps(dict(end=end,distance=L+start,matched_r_p_K=[z[-1] for z in prof([0.,L+start])],old=[r1,-p1,K[1]],acc=[min(c),max(c)])),flush=True)
    return r0,L+start,prof,dict(radius_knots=k,radius_accel=c,arc_start=start,arc_end=L+start,material_end=end,old_arc_end=original,stretch=stretch)
def run(a):
    r0,L,profile,meta=radial(a.metric,a.end,a.spans,a.accel_jump,a.stretch);j=a.modes;ng=8*j+8;frame,inv,b=oval(r0,ng,a.oval,a.gap)
    P=np.arange(ng)*2*np.pi/ng;freq=2*np.arange(1,j+1);Z=np.c_[np.ones(ng),np.cos(P[:,None]*freq)];S=np.sin(P[:,None]*freq);Pz=Z.T*2/ng;Pz[0]*=.5;Pm=S.T*2/ng;q=np.linspace(0,np.pi/2,a.cartesian//4+1);phi=inv(q);zq=np.c_[np.ones(len(q)),np.cos(phi[:,None]*freq)];sq=np.sin(phi[:,None]*freq)
    X,B,T,N,_,_=frame(phi);n0,w=frame(P)[-2:];d=2*j+1
    ini=np.r_[Pz@n0,np.zeros(j),np.stack((X,B,T,N)).ravel()];alt=np.arange(ng//2+1)
    def terms(t,y):
        r,p,K=profile(t);n=Z@y[:j+1];m=S@y[j+1:d];l=(K+m*m)/n
        return r,p,K,n,m,l
    def rhs(t,y):
        r,p,K,n,m,l=terms(t,y);mn=Z[:,1:]@(freq*y[j+1:d])/w;ln=np.fft.irfft((1j*alt)*np.fft.rfft(l),n=ng)/w
        dn=-(Pz@(mn+p*(l-n)))/r;dm=-(Pm@(ln-2*p*m))/r;X,B,T,N=y[d:].reshape(4,len(q),3);nq=zq@y[:j+1];mq=sq@y[j+1:d];lq=(K+mq**2)/nq
        return np.r_[dn,dm,np.stack((-B,-lq[:,None]*N,-mq[:,None]*N,lq[:,None]*B+mq[:,None]*T)).ravel()]
    def stop(t,y):
        *_,n,m,l=terms(t,y);return min(a.stop-np.max(abs((n+l)/2)+np.hypot((n-l)/2,m)),abs(n).min()-.025)
    stop.terminal=True;v=np.linspace(0,L,int(np.ceil(L/a.step))+1);sol=solve_ivp(rhs,(0,L),ini,t_eval=v,events=stop,method='DOP853',rtol=2e-10,atol=2e-12,max_step=.0012)
    H=[];rows=[]
    for ss,y in zip(sol.t,sol.y.T):
        r,p,K,n,m,l=terms(ss,y);X,B,T,N=y[d:].reshape(4,len(q),3);nq=zq@y[:j+1];mq=sq@y[j+1:d];lq=(K+mq**2)/nq;V=np.stack((X,-B,lq[:,None]*N));V[:,0,1]=V[:,-1,2]=0.
        full=np.concatenate((V,V[:,-2:0:-1]*[1,1,-1],V[:,0:-1]*[1,-1,-1],V[:,-1:0:-1]*[1,-1,1]),axis=1);H.append(np.fft.rfft(full,axis=1)/a.cartesian)
        rows.append((r,p,K,n.min(),n.max(),np.max(abs((n+l)/2)+np.hypot((n-l)/2,m)),np.linalg.norm(X,axis=1).max()))
    v=sol.t;rows=np.array(rows);out=dict(knots=v,jet_coefficients=np.asarray(H),fields=sol.y[:d].T,rows=rows,clock_angular='material-arclength',waist_rho_bernstein=b,waist_perimeter_radius=r0,old_center=rings.install(a.metric,1.).target_key,**meta)
    np.savez_compressed(a.out,**out);print(json.dumps(dict(file=hashlib.sha256(a.out.read_bytes()).hexdigest(),reached=v[-1],fraction=v[-1]/L,max_curvature=rows[:,5].max(),first_C389=v[rows[:,5]>3.89].tolist()[:1],last=rows[-1].tolist(),solver=sol.message)),flush=True)
    class Ref:
        def profile(self,s):
            r,p,K=profile(s);return np.ones_like(s),r,np.zeros_like(s),p,K
    if a.stream:return
    for frac in (.2,.5,1.):
        take=v<=v[-1]*frac
        if take.sum()>2:rings.audit(dict(knots=v[take],jet_coefficients=out['jet_coefficients'][take]),Ref(),173,.31,.48)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('metric',type=Path);p.add_argument('out',type=Path)
    for k,v in (('modes',40),('oval',24),('spans',40),('cartesian',512)):p.add_argument('--'+k,type=int,default=v)
    for k,v in (('gap',.52),('stretch',1.22),('end',.224),('step',.00055),('accel-jump',.80),('stop',8.)):p.add_argument('--'+k,type=float,default=v)
    p.add_argument('--stream',action='store_true');run(p.parse_args())

