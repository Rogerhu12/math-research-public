"""Develop the complete terminal two-jet and its true waist variations before filling the polar disk."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.special import eval_legendre, eval_jacobi

import r940_protect_the_entire_developed_chiral_shoulder_in_a_global_material_clock_and_reduce_both_metric_eigenvalues as previous

gc=previous.gc
j=gc.j
PI=np.pi
L=.282
DOWN=np.array([0.,0.,1.])
U0=PI/2-1-.01
U1=PI-1+.01
GAP=PI-U1+U0
NCONTROL=8


def basis(u):
    # Coefficients give actual tangent-angle changes. Every one vanishes on the moving seat.
    s=np.mod(u-U1,PI)/GAP; t=np.clip(s,0,1)
    a=1024*(t*(1-t))**5
    ap=5120*(t*(1-t))**4*(1-2*t)/GAP
    B=[];D=[]
    for k in range(NCONTROL):
        v=eval_legendre(k,2*t-1)
        vy=(k+1)*eval_jacobi(k-1,1,1,2*t-1) if k else 0.
        B.append(a*v);D.append(ap*v+a*vy/GAP)
    return np.stack(B,axis=-1),np.stack(D,axis=-1)


def trace(u,control):
    T,k=j.model.exact_waist(u)
    B,D=basis(u)
    a=B[...,0]*2**-14+np.einsum('...i,i->...',B,control)
    da=D[...,0]*2**-14+np.einsum('...i,i->...',D,control)
    Tj=np.stack((-T[...,1],T[...,0]),axis=-1)
    return T*np.cos(a)[...,None]+Tj*np.sin(a)[...,None],k+da


class Waist:
    def __init__(self,control,degree=36):
        self.control=control
        self.kn=np.array(sorted({0.,.05,.35,j.model.LENGTH-.02,j.model.LENGTH+.02,
                                PI/2,PI-j.model.LENGTH-.02,PI-j.model.LENGTH+.02,U0,U1,PI}))
        self.ab,self.w=leggauss(degree)
        self.start=np.zeros((len(self.kn),2),dtype=np.result_type(control,float))
        for i in range(len(self.kn)-1):
            self.start[i+1]=self.start[i]+self.seg(self.kn[i],self.kn[i+1])

    def seg(self,left,right):
        h=(right-left)/2; mid=(right+left)/2
        nodes=np.asarray(mid)[...,None]+np.asarray(h)[...,None]*self.ab
        t=trace(nodes,self.control)[0]
        return np.asarray(h)[...,None]*np.einsum('...uc,u->...c',t,self.w)

    def jets(self,u):
        turn=np.floor(u/PI).astype(int);v=u-turn*PI
        index=np.clip(np.searchsorted(self.kn,v,side="right")-1,0,len(self.kn)-2)
        x=(((-1.)**turn)[:,None])*(self.start[index]+self.seg(self.kn[index],v)-self.start[-1]/2)
        t,k=trace(u,self.control)
        return x,t,k


def du(x,order=1):
    if np.iscomplexobj(x):
        return du(x.real,order)+1j*du(x.imag,order)
    n=len(x);fr=(1j*np.arange(n//2+1))**order
    if order%2:fr[-1]=0
    return np.fft.irfft(np.fft.rfft(x,axis=0)*fr.reshape((len(fr),)+(1,)*(x.ndim-1)),n=n,axis=0)


def curvature(ell):
    d=-.7*np.expm1(-125*ell)
    return d,87.5*np.exp(-125*ell)


def profile():
    return solve_ivp(lambda l,y:[y[1],curvature(l)[0]**2*y[0]],(0,L),(1.,0.),method="DOP853",
                     rtol=3e-14,atol=2e-15,dense_output=True).sol


class Developed:
    def __init__(self,n,steps,depths,control):
        self.n=n;self.nr=depths;self.dz=L/depths;self.du=2*PI/n;self.control=control
        self.waist=Waist(control);self.u=2*PI*np.arange(n)/n;self.rad=profile()
        x,t,k=self.waist.jets(self.u)
        self.x=np.column_stack((x,0*k));self.t0=np.column_stack((t,0*k));self.k0=k
        self.n0=np.c_[-t[:,1],t[:,0],0*k]
        state=np.zeros((n,14),dtype=np.result_type(control,float))
        state[:,0]=1/k;state[:,5:8]=self.t0;state[:,8:11]=DOWN;state[:,11:]=self.n0
        self.rows=[];h=L/steps
        if steps%depths:raise ValueError("depth stride")
        ellgrid=np.linspace(0,L,2*steps+1)
        J,Jp=self.rad(ellgrid);d,dp=curvature(ellgrid)
        table=np.stack((d,dp,J,Jp),axis=1)
        for it in range(steps):
            if it%(steps//depths)==0:self.cache(state,ellgrid[2*it],table[2*it],False)
            a=self.rhs(state,table[2*it]);b=self.rhs(state+h*a/2,table[2*it+1])
            c=self.rhs(state+h*b/2,table[2*it+1]);e=self.rhs(state+h*c,table[2*it+2])
            state+=h*(a+2*b+2*c+e)/6
        self.cache(state,L,table[-1],True)
        self.rows=np.array(self.rows)

    @staticmethod
    def rhs(s,par):
        d,dp,J,Jp=par;p,v=s[:,0],s[:,1];pu,vu=du(s[:,:2]).T
        T,V,N=s[:,5:8],s[:,8:11],s[:,11:14];m=d*v/p;n=-d*d*(p*p-v*v)/p
        f=np.empty_like(s);pr=d*d*(p*p-v*v)
        f[:,0]=d/J*(v*pu-p*vu)+Jp/J*p*(1+pr)
        f[:,1]=d/J*(v*vu-p*pu)+Jp/J*v*(pr-1)
        if d:f[:,1]-=dp/d*v
        f[:,2:5]=V-DOWN;f[:,5:8]=m[:,None]*N
        f[:,8:11]=n[:,None]*N;f[:,11:14]=-m[:,None]*T-n[:,None]*V
        return f

    def cache(self,s,ell,par,last):
        d,dp,J,Jp=par;p,v=s[:,0],s[:,1];T,V,N=s[:,5:8],s[:,8:11],s[:,11:14]
        k=1/p;m=d*v/p;n=-d*d*(p*p-v*v)/p
        pack=np.empty((self.n,3,3,3),dtype=s.dtype)
        for i,B in enumerate((s[:,2:5],V-DOWN,n[:,None]*N)):
            pack[:,i,0]=B;pack[:,i,1]=du(B);pack[:,i,2]=du(B,2)
        self.rows.append(pack)
        if last:
            X=self.x+s[:,2:5]+(.025+ell)*DOWN
            Xu=self.t0+pack[:,0,1]
            Xuu=self.k0[:,None]*self.n0+pack[:,0,2]
            self.six=np.stack((X,V,Xu,n[:,None]*N,pack[:,1,1],Xuu),axis=1)
            self.frame=np.stack((T,V,N),axis=1);self.II=np.c_[k,m,n]
            self.compat=np.array([abs(Xu-J*T).max(),abs(Xuu-(J**2*k[:,None]*N-J*Jp*V)).max(),
                                  abs(pack[:,1,1]-(Jp*T+J*m[:,None]*N)).max()])
            if not np.isfinite(self.six).all():raise ArithmeticError("nonfinite development")

    interpolate=gc.Developed.interpolate


class ClosedSeed:
    def __init__(self,dev,old,b,end):
        self.dev=dev;self.old=old;self.b=b;self.end=end

    def developed(self,t,u):
        y=np.cos(t);ell=y*L/self.b
        zt=-np.sin(t)*L/self.b;ztt=-ell
        # Extend the terminal location by its genuine meridian two-jet. All angular
        # derivatives are from the same position-defined piecewise polynomial.
        def val(k,i):
            p=self.dev.interpolate(np.minimum(ell,L),u,k,i)
            w=np.maximum(ell-L,0)
            if k<2:p=p+w[:,None]*self.dev.interpolate(np.full(len(u),L),u,k+1,i)
            if k==0:p=p+.5*w[:,None]**2*self.dev.interpolate(np.full(len(u),L),u,2,i)
            return p
        F=val(0,0);Fl=val(1,0);Fu=val(0,1);Fll=val(2,0);Flu=val(1,1);Fuu=val(0,2)
        x,T,k=self.dev.waist.jets(u)
        F[:,:2]+=x;Fu[:,:2]+=T;Fuu[:,:2]+=k[:,None]*np.c_[-T[:,1],T[:,0]]
        F[:,2]+=.025+ell;Fl[:,2]+=1
        return np.stack((F,Fl*zt[:,None],Fu,Fll*zt[:,None]**2+Fl*ztt[:,None],Flu*zt[:,None],Fuu))

    def jets(self,t,u,prior=None):
        old=self.old.jets(t,u) if prior is None else prior.copy()
        y=np.cos(t);on=y<self.end
        if not np.any(on):return old
        os=t[on];w=self.end-self.b
        x,dx,ddx=j.installed.step((y[on]-self.b)/w)
        c=1-x;ct=dx*np.sin(os)/w;ctt=dx*np.cos(os)/w-ddx*np.sin(os)**2/w**2
        diff=self.developed(os,u[on])-old[:,on]
        correction=diff*c[None,:,None]
        correction[1]+=diff[0]*ct[:,None];correction[3]+=2*diff[1]*ct[:,None]+diff[0]*ctt[:,None]
        correction[4]+=diff[2]*ct[:,None];old[:,on]+=correction
        return old


def prices(F,shape,rho):
    rk,_,D,_,G=j.installed.geometry(F,rho);X,xt,xu=F[:3]
    N=np.cross(xt,xu);N/=np.linalg.norm(N,axis=1)[:,None]
    S=np.einsum('ni,ni->n',N*np.array([1,1,.01]),X-rho*N)
    n,m=shape
    H=G.reshape(n,m,2,2).mean(axis=1);W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),m,axis=0)
    e=np.linalg.eigvalsh(W@G@W.swapaxes(1,2))
    return dict(gram=float(abs(e-1).max()),rms=float(np.sqrt(np.mean((e-1)**2))),D=float(D.max()),
                focal=float(rk.max()),support=float(S.min()),focal_index=int(rk.argmax()))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());f=next(Path(sys.argv[2]).rglob("chiral-closed-cap-with-a-developed-periodic-negative-strip.npz"))
    if hashlib.sha256(f.read_bytes()).hexdigest()!=cfg["parent_member"]:raise ArithmeticError("parent identity")
    data=np.load(f);old=previous.World(data,cfg)
    c=np.zeros(NCONTROL)
    coarse=Developed(*cfg["coarse_terminal"],c);fine=Developed(*cfg["fine_terminal"],c)
    if fine.n%coarse.n:raise ValueError("nested grids")
    stride=fine.n//coarse.n
    errs=abs(fine.six[::stride]-coarse.six).max(axis=(0,2))
    terminal=[];frame_der=[];ii_der=[]
    eps=1e-19
    for i in range(NCONTROL):
        q=c.astype(complex);q[i]=1j*eps
        d=Developed(coarse.n,cfg["coarse_terminal"][1],1,q)
        terminal.append(d.six.imag/eps);frame_der.append(d.frame.imag/eps);ii_der.append(d.II.imag/eps)
    test=np.array([1,.1,-.25,.2,.4,-.1,.2,.25])
    d=2e-7;plus=Developed(coarse.n,cfg["coarse_terminal"][1],1,c+d*test)
    minus=Developed(coarse.n,cfg["coarse_terminal"][1],1,c-d*test)
    direct=(plus.six-minus.six)/(2*d)
    expected=np.einsum('i,iuab->uab',test,np.array(terminal))
    variation=abs(direct-expected).max(axis=(0,2))/np.maximum(1,abs(expected).max(axis=(0,2)))
    nr,nu=cfg["world_grid"];t=(np.arange(nr)+.41)*PI/(2*nr);u=(np.arange(nu)+.283)*2*PI/nu
    tt=np.repeat(t,nu);uu=np.tile(u,nr);origin=old.jets(tt,uu)
    trials=[]
    for b,end in cfg["extensions"]:
        shape=ClosedSeed(fine,old,b,end);F=shape.jets(tt,uu,origin)
        report=prices(F,(nr,nu),cfg["radius"]);report.update(b=b,end=end,foot=tt[report["focal_index"]])
        trials.append(report)
    best=min(range(len(trials)),key=lambda i:max(trials[i]["focal"]-1,(.01-trials[i]["support"])*4,
                (trials[i]["D"]-2.84)*3)+.04*trials[i]["gram"])
    # An independent nonmatching grid tests both the hard collar and the new whole assembly.
    tr=trials[best];shape=ClosedSeed(fine,old,tr["b"],tr["end"])
    nr,nu=cfg["independent_world"];t=(np.arange(nr)+.733)*PI/(2*nr);u=(np.arange(nu)+.491)*2*PI/nu
    tt=np.repeat(t,nu);uu=np.tile(u,nr);F=shape.jets(tt,uu)
    actual=prices(F,(nr,nu),cfg["radius"])
    a=F[1];b=F[2];mask=np.cos(tt)<=tr["b"]
    J,Jp=fine.rad(np.cos(tt[mask])*L/tr["b"]);U=np.stack((a[mask]/(-np.sin(tt[mask])*L/tr["b"])[:,None],b[mask]/J[:,None]),axis=1)
    hard=float(abs(np.linalg.eigvalsh(U@U.swapaxes(1,2))-1).max())
    x0=np.cos(tt[actual["focal_index"]]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    report=dict(source_member=cfg["parent_member"],coarse_fine_terminal_six=errs.tolist(),fine_integrability=fine.compat.tolist(),
       coarse_integrability=coarse.compat.tolist(),waist_variation_direction_check=variation.tolist(),terminal_radial=fine.rad(L).tolist(),
       hard_gram=hard,whole=actual,whole_worst_y=x0,extensions=trials,chosen=best)
    np.savez_compressed(out/"actual-long-negative-chiral-terminal-and-its-free-waist-response.npz",
       ell=np.linspace(0,L,fine.nr+1),u=fine.u,terminal_six=fine.six,terminal_frame=fine.frame,
       terminal_II=fine.II,shared_deviation_jet=fine.rows,control_coefficients=c,control_u=coarse.u,
       dterminal_six=np.array(terminal),dterminal_frame=np.array(frame_der),dterminal_II=np.array(ii_der),
       chosen_blend=np.array([tr["b"],tr["end"]]),terminal_radial=fine.rad(L),parent=cfg["parent_member"])
    (out/"true-terminal-jet-and-complete-cap-initialization.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report),flush=True)


if __name__=="__main__":main()
