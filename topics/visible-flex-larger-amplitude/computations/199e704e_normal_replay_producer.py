"""Regenerate boundary conditions from an authenticated developed donor and solve the two R1346-type nonlinear fields with no saved GC iterate."""
import argparse,hashlib,importlib,json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline,PPoly,make_interp_spline
from scipy.linalg import solve_banded
from c9e73f4a_axial_cartesian import Bank
ring=importlib.import_module('199e704e_normal_quarter_rings')
gc,rc,audit,install=ring.gc,ring.rc,ring.audit,ring.install
early=importlib.import_module('199e704e_normal_early_world')

class Lobatto:
    def __init__(self,g,x,targets):
        self.g=g;self.x=x;self.profile=[g.profile(v) for v in (x,(x[1:]+x[:-1])*.5)]
        self.left,self.right=targets;self.d=2*g.j+1;self.e=np.eye(self.d)[None,:,:]
    def val(self,y,profile,jac):
        g=self.g;A,r,_,p,K=profile;scale=-A/r
        n0=-np.sqrt(1-p*p)/r;n=n0*np.exp(g.Z@y[:g.j+1]);m=g.S@y[g.j+1:]
        ell=(K+m*m)/n;dm=g.Z[:,1:]@(g.k[:,None]*y[g.j+1:])
        f=scale*np.vstack((g.Pz@(dm/n+p*(ell/n-K/n0**2)),-g.k[:,None]*(g.Pz[1:]@ell)-2*p*y[g.j+1:]))
        if not jac:return f
        out=np.empty((y.shape[1],self.d,self.d));j=g.j+1
        def prod(a,w,b):
            return np.einsum('ip,px,pj->xij',a,w,b,optimize=True)
        out[:,:j,:j]=prod(g.Pz,-(2*p*ell+dm)/n,g.Z)
        out[:,:j,j:]=prod(g.Pz,1/n,g.Z[:,1:]*g.k)+prod(g.Pz,2*p*m/n**2,g.S)
        out[:,j:,:j]=prod(-g.k[:,None]*g.Pz[1:],-ell,g.Z)
        out[:,j:,j:]=prod(-g.k[:,None]*g.Pz[1:],2*m/n,g.S)-2*p[:,None,None]*np.eye(g.j)
        return f,out*scale[:,None,None]
    def residual(self,y,c,jac):
        x=self.x;h=np.diff(x);J=self.g.j+1;d=self.d
        if jac:f,V=self.val(y,self.profile[0],True)
        else:f=self.val(y,self.profile[0],False)
        mid=(y[:,:-1]+y[:,1:])/2+h*(f[:,:-1]-f[:,1:])/8
        if jac:g,W=self.val(mid,self.profile[1],True)
        else:g=self.val(mid,self.profile[1],False)
        R=(y[:,1:]-y[:,:-1]-h*(f[:,:-1]+4*g+f[:,1:])/6).T
        res=np.r_[y[:J,0]-np.r_[c,self.left],R.ravel(),y[1:J,-1]-self.right]
        if not jac:return res
        H=h[:,None,None]
        L=-self.e-H/6*(V[:-1]+4*W@(self.e/2+H*V[:-1]/8))
        U=self.e-H/6*(V[1:]+4*W@(self.e/2-H*V[1:]/8))
        lo=J+d-1;up=2*d-1-J
        ab=np.zeros((lo+up+1,len(res)))
        # Put both local blocks directly into LAPACK's diagonal-major band.
        vr=d*np.arange(len(h));cols=np.arange(d)
        for i in range(d):
            rows=vr+J+i
            for delta,block in ((0,L),(d,U)):
                cc=vr[:,None]+cols+delta
                ab[up+rows[:,None]-cc,cc]=block[:,i,:]
        R0=np.arange(J);ab[up,R0]=1.
        R1=(len(x)-1)*d+np.arange(1,J);ab[up+np.arange(len(res)-len(R1),len(res))-R1,R1]=1.
        return res,(lo,up),ab
    def newton(self,y,c):
        for i in range(14):
            R,band,A=self.residual(y,c,True);norm=np.max(abs(R))
            if norm<2e-13:return y,i,norm
            dy=solve_banded(band,A,-R,overwrite_ab=True,overwrite_b=True,check_finite=False).reshape(-1,self.d).T
            accepted=False
            for step in (1.,.5,.25,.125,.0625,.03125):
                trial=y+step*dy
                if np.max(abs(self.residual(trial,c,False)))<norm:
                    y=trial;accepted=True;break
            if not accepted:raise ArithmeticError('collocation Newton failed line search')
        raise ArithmeticError('collocation Newton iteration limit')

def analyze(v,D,A,r,p,K,damp,blend,sgn=-1.,N=1024):
    q=2*np.pi*np.arange(N)/N;h=np.fft.rfft(D,axis=0)/len(D);kk=np.arange(len(h));h*=np.exp(-(kk/damp)**4)[:,None]
    # Blend only if the actually filtered physical curve has insufficient curvature.
    circ=np.zeros_like(h);circ[0,0]=h[0,0];circ[1,1]=1j*r/2;circ[1,2]=r/2;h=h+blend*(circ-h)
    def diff(j):return np.fft.irfft(h*(1j*kk[:,None])**j,n=N,axis=0)*N
    x,V,U,J=[diff(j) for j in range(4)];S=np.linalg.norm(V,axis=1);mean=S.mean()
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    C=np.cross(V,U);D2=dot(C,C);hn=mean*np.sqrt(D2)/S**3
    dd=(hn*mean/S)*(dot(C,np.cross(V,J))/D2-3*dot(V,U)/S**2)
    tau=mean*dot(C,J)/D2
    disc=hn*hn-p*p;T=V/S[:,None]
    plan=D.copy();q0=2*np.pi*np.arange(len(D))/len(D)
    # Use normalized arclength Q and rigidly choose the same mean axial gauge.
    c0=np.fft.rfft(S)/N;c0[0]=0;w=np.arange(len(c0));Q=q+np.fft.irfft(np.r_[0j,c0[1:]/(1j*w[1:])],n=N)*N/mean
    Q-=Q[0];xp=(x-x.mean(0))*(r/mean)+D.mean(0)
    fit=np.stack([np.interp(q0,np.r_[Q,2*np.pi],np.r_[xp[:,j],xp[0,j]]) for j in range(3)],axis=1)
    err=np.linalg.norm(fit-D,axis=1)
    info=dict(damp=damp,blend=blend,v=v,move=float(err.max()),rms=float(np.sqrt(np.mean(err**2))),true_length=2*np.pi*mean,
              min_discriminant=disc.min(),max_discriminant=disc.max())
    if disc.min()<=0:return info,None
    nn=sgn*np.sqrt(disc)/r;mv=-(tau-p*dd/(hn*sgn*np.sqrt(disc)))/r
    ell=(K+mv*mv)/nn
    cur=np.abs((ell+nn)/2)+np.hypot((ell-nn)/2,mv)
    info.update(curvature=cur.max(),nmin=nn.min(),nmax=nn.max(),mmax=abs(mv).max())
    return info,(Q,fit,nn,mv)


def donor_file(a):
    if a.seed is None and a.state is None:
        model=importlib.import_module('199e704e_construction_counterroll').CounterRoll(Path('continuation-inputs'))
        world=SimpleNamespace(model=model,physical=model.newphysical,basis=SimpleNamespace(cuts=[]))
        identity=dict(donor_world='485a0a576fb118964a9dbb5f9eb4332d26d20c4a9111db78b84ff184eba73cc1')
    elif a.seed is not None and a.state is not None:
        world=early.EarlyWorld(Path('continuation-inputs'),a.seed,a.state,opposite=True)
        identity=dict(physical_seed=sha(a.seed),physical_state=sha(a.state))
    else:raise ValueError('both physical child states are required for the R1330 donor')
    f=world.model.f;g=world.model.g;u=np.linspace(0,np.pi/2,97);q=np.arange(384)*2*np.pi/384
    t=np.unique(np.r_[np.linspace(0.,1.,1251),np.linspace(.988,1.,97),g.base.ends,g.sp.t,g.conformal_breaks,world.basis.cuts]);t=t[np.r_[True,np.diff(t)>2e-9]];t=t[(t>.012)&(t<.72)]
    samples=[]
    for k in range(0,len(t),4):
        tt=t[k:k+4];X,W=world.physical(tt,u);z=Bank(f.g,f.ch,tt,u,f.ax,f.h).fields(f.c)
        v,vt,_,p,pt,_=[i.reshape(len(tt),len(u)) for i in z];B=-(X[1]*W[...,0,0,None]+X[2]*W[...,1,0,None])
        samples.append(np.concatenate((v[...,None],vt[...,None],p[...,None],pt[...,None],X[0],X[1],B),axis=-1))
    S=np.concatenate(samples);stations=np.array([.224,.44,.184,.51,.169,.449]);curves=[]
    if np.diff(S[...,0],axis=0).min() < -2e-10:raise ArithmeticError('nonmonotone donor native line')
    def herm(a,b,da,db,h,x):
        c=h*da;d=h*db;P=3*(b-a)-2*c-d;Q=2*(a-b)+c+d
        return a+x*(c+x*(P+x*Q)),c+x*(2*P+3*x*Q)
    def at(target):
        ii=np.array([np.searchsorted(S[:,j,0],target)-1 for j in range(len(u))]);j=np.arange(len(u))
        if ii.min()<0 or ii.max()>=len(t)-1:raise ValueError('donor bracket')
        l,r=S[ii,j],S[ii+1,j];h=t[ii+1]-t[ii];x=(target-l[:,0])/(r[:,0]-l[:,0])
        for _ in range(4):
            pos,rate=herm(l[:,0],r[:,0],l[:,1],r[:,1],h,x);x-=(pos-target)/rate
        if x.min()< -2e-9 or x.max()>1+2e-9:raise ArithmeticError('donor inversion')
        p,_=herm(l[:,2],r[:,2],l[:,3],r[:,3],h,x);X,_=herm(l[:,4:7],r[:,4:7],l[:,7:10],r[:,7:10],h[:,None],x[:,None])
        if max(abs(p[0]),abs(p[-1]-np.pi/2),abs(X[0,1]),abs(X[-1,2]))>1e-8:raise ValueError('donor mirror')
        p[0]=0;p[-1]=np.pi/2;X[0,1]=X[-1,2]=0
        pp=np.r_[p,np.pi-p[-2::-1],np.pi+p[1:],2*np.pi-p[-2::-1]]
        XX=np.concatenate((X,X[-2::-1]*[1,1,-1],X[1:]*[1,-1,-1],X[-2::-1]*[1,-1,1]))
        return make_interp_spline(pp,XX,k=5,bc_type='periodic',axis=0)(q)
    for z in stations:curves.append(at(z))
    # Only positions enter either nonlinear boundary specification or the shared axial gauge.
    np.savez_compressed(a.out,v=stations,q=q,jets=np.asarray(curves)[:,None])
    print(json.dumps(dict(donor=sha(a.out),**identity)),flush=True)

def meridian(a):
    d=np.load(a.fields);f=PPoly(d['coeff'],d['knots']);j=int(d['j'])
    model=gc.base.Collar(Path('continuation-inputs'));g=install(a.correction,1.)(model,j,int(d['spectral']),np.ones(1))
    if d['target'].item()!=g.target_key:raise ValueError('input field / metric identity')
    knots=d['knots'];v0,v1=knots[[0,-1]];q=np.linspace(0,np.pi/2,a.angular//4+1);k=g.k
    left=f(v0);aa,rr,_,pp,K=[t[0] for t in g.profile([v0])]
    n0=-np.sqrt(1-pp**2)/rr;eye=np.eye(3)
    def ring(x,y):
        n=n0*np.exp(left[0]+np.cos(k*x)@left[1:j+1]);m=np.sin(k*x)@left[j+1:]
        B,T,N=y[3:].reshape(3,3)
        return np.r_[rr*T,pp*T+rr*m*N,-pp*B+rr*n*N,-rr*m*B-rr*n*T]
    ini=solve_ivp(ring,(0,np.pi/2),np.r_[np.zeros(3),eye.ravel()],t_eval=q,method='DOP853',rtol=2e-12,atol=5e-14)
    X,B,T,N=ini.y.T.reshape(-1,4,3).transpose(1,0,2);ey=-T[0]
    ez=-T[-1].copy();ez-=np.dot(ez,ey)*ey;ez/=np.linalg.norm(ez);ex=np.cross(ey,ez)
    orient=np.stack((ex,ey,ez),axis=1);all0=np.stack((X,B,T,N))@orient
    all0[0,:,1]-=all0[0,0,1];all0[0,:,2]-=all0[0,-1,2]
    cosq=np.cos(q[:,None]*k);sinq=np.sin(q[:,None]*k)
    def rhs(v,y):
        A,r,_,p,K=[z[0] for z in g.profile([v])];co=f(v)
        n=-np.sqrt(1-p*p)/r*np.exp(co[0]+cosq@co[1:j+1]);m=sinq@co[j+1:]
        ell=(K+m*m)/n;X,B,T,N=y.reshape(4,len(q),3);M=m[:,None];L=ell[:,None]
        return (-A*np.stack((B,L*N,M*N,-L*B-M*T))).ravel()
    # Solve within a union of exact radial profiles, with independent affine refinement in each span.
    edges=np.unique(np.r_[knots[[0,-1]],g.extra_knots,model.ch.R.t,np.array([float(x) for x in rc.EDGES])])
    edges=edges[(edges>=v0)&(edges<=v1)]
    vv=np.concatenate([np.linspace(x,y,max(2,int(np.ceil((y-x)/a.step))+1))[:-1] for x,y in zip(edges[:-1],edges[1:])]+[edges[-1:]])
    v=vv[np.r_[True,np.diff(vv)>5e-12]]
    mer=solve_ivp(rhs,(v0,v1),all0.ravel(),t_eval=v,method='DOP853',rtol=a.rtol,atol=a.rtol*.03,max_step=a.step*3)
    if not mer.success:raise ArithmeticError(mer.message)
    X,B,T,N=mer.y.T.reshape(len(v),4,len(q),3).transpose(1,0,2,3)
    ports=np.load(a.donor);idx=[np.argmin(abs(ports['v']-w)) for w in (v0,v1)];true=ports['jets'][idx,0];p=ports['p'] if 'p' in ports else ports['q']
    if np.max(abs(ports['v'][idx]-[v0,v1]))>1e-9:raise ValueError('missing actual donor port latitude')
    xx=np.stack([np.interp(q,p,s[:,0]) for s in true])
    shift=(xx-X[[0,-1],:,0]).mean();X[:,:,0]+=shift
    A,r,Av,p,K=g.profile(v);cs=f(v).T
    n=-np.sqrt(1-p**2)/r*np.exp(cs[0]+cosq@cs[1:j+1]);m=sinq@cs[j+1:];ell=((K+m*m)/n).T
    V=np.stack((X,-A[:,None,None]*B,-Av[:,None,None]*B+(A*A)[:,None,None]*ell[...,None]*N),axis=1)
    mirror=max(np.max(np.abs(V[:,:,0,1])),np.max(np.abs(V[:,:,-1,2])))
    V[:,:,0,1]=V[:,:,-1,2]=0
    full=np.concatenate((V,V[:,:,-2:0:-1]*[1,1,-1],V[:,:,0:-1]*[1,-1,-1],V[:,:,-1:0:-1]*[1,-1,1]),axis=2)
    h=np.fft.rfft(full,axis=2)/a.angular
    out=dict(knots=v,jet_coefficients=h,initial_fourier=np.zeros_like(h[0,0]),target=g.target_key,clock_modes=0)
    dest=a.out;np.savez_compressed(dest,**out)
    print(json.dumps(dict(target=g.target_key,state=hashlib.sha256(dest.read_bytes()).hexdigest(),path=str(dest),nfev=mer.nfev,radial=len(v),angular=a.angular,mirror=mirror,shift=shift)),flush=True)
    for n,o,t in ((175,.293,.31),(241,.411,.62)):audit(out,g,n,o,t)



def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def fit(a):
    D=np.load(a.donor);limits,cuts,active,last,gridcount=(np.array([.224,.44]),[12,15],10,26,176) if a.kind=='center' else (np.array([.184,.51]),[10,18],6,20,152)
    arch=install(a.metric,1.);model=gc.base.Collar(Path('continuation-inputs'));warm=None;prev=0;c=0.
    for j in (7,14,last):
        g=arch(model,j,gridcount,np.ones(1));A,r,_,p,K=g.profile(limits);rows=[]
        for ix,v in enumerate(limits):
            idx=np.argmin(abs(D['v']-v));assert abs(D['v'][idx]-v)<1e-12
            for blend in (0.,.01,.025,.05,.1,.2,.35,.5,.75,1.):
                port,pack=analyze(v,D['jets'][idx,0],A[ix],r[ix],p[ix],K[ix],cuts[ix],blend,N=1024 if a.kind=='center' else 768)
                if pack is not None and port['min_discriminant']>1e-6:break
            else:raise ArithmeticError('real donor normal')
            if j==7:print(json.dumps(dict(boundary_condition=port)),flush=True)
            q,X,n,m=pack;uni=np.arange(512)*2*np.pi/512;cn=np.log(np.interp(uni,np.r_[q,2*np.pi],np.r_[-n,-n[0]])*r[ix]/np.sqrt(1-p[ix]**2));z=2*np.cos(g.k[:,None]*uni)@cn/len(uni);z[active:]=0;rows.append(z)
        target=np.stack(rows)
        if np.max(abs(target))<1e-5:raise ArithmeticError('vanishing noncircular boundary forcing')
        lo,hi=limits;edges=np.unique(np.r_[lo,hi,g.extra_knots,model.ch.R.t,np.asarray([float(v) for v in rc.EDGES])]);edges=edges[(edges>=lo)&(edges<=hi)];edges=edges[np.r_[True,np.diff(edges)>1e-11]]
        step=.001 if a.kind=='center' else .0013
        x=np.r_[np.concatenate([np.linspace(l,r0,int(np.ceil((r0-l)/step))+1)[:-1] for l,r0 in zip(edges[:-1],edges[1:])]),hi]
        y=np.zeros((2*j+1,len(x)));alphas=(0.,.2,.4,.6,.8,1.) if warm is None else (1.,)
        if warm is not None:
            tmp=warm(x).T;y[:prev+1]=tmp[:prev+1];y[j+1:j+prev+1]=tmp[prev+1:]
        for alpha in alphas:
            L=Lobatto(g,x,target*alpha);history=None
            for outer in range(10):
                y,it,res=L.newton(y,c);left=y[:,0].copy();left[0]+=np.log(np.sqrt(1-p[0]**2)/r[0])
                hole=g.holonomy(lo,left,quarter=True)
                if abs(hole)<2e-11:break
                nxt=c+5e-5 if history is None else c-hole*(c-history[0])/(hole-history[1]);history=c,hole;c=nxt
            if abs(hole)>=2e-11:raise ArithmeticError('quarter closure')
            print(json.dumps(dict(kind=a.kind,modes=j,alpha=alpha,residual=res,quarter=hole,radial=len(x))),flush=True)
        warm=CubicHermiteSpline(x,y.T,L.val(y,L.profile[0],False).T);prev=j
    np.savez_compressed(a.out,knots=x,coeff=warm.c,clock=np.ones(1),j=j,spectral=g.n,left=np.r_[c,target[0]],right=np.r_[0.,target[1]],relative=True,target=g.target_key)
    print(json.dumps(dict(field=sha(a.out),metric=g.target_key,donor=sha(a.donor))),flush=True)
def radius(a):
    d=json.loads(a.parameters.read_text())
    if d['parent']!=rc.KEY or d['spans']!=90 or len(d['coefficients'])!=93:raise ValueError('fixed 61e definition')
    knot=np.r_[[.224]*3,np.linspace(.224,.44,91),[.44]*3]
    np.savez_compressed(a.out,knots=knot,c=np.array(d['coefficients'],dtype=np.float64),parent=d['parent'])
    if install(a.out,1.).target_key!='61eac05bf02afe9bf64999cec839fff548cf632ce9ee84c29c2f928cf94d6511':raise ValueError('fixed radius reconstruction')
    print(json.dumps(dict(frozen_radius=sha(a.out))),flush=True)
def main():
    p=argparse.ArgumentParser();s=p.add_subparsers(dest='task',required=True)
    t=s.add_parser('radius');t.add_argument('parameters',type=Path);t.add_argument('out',type=Path)
    t=s.add_parser('donor');t.add_argument('out',type=Path);t.add_argument('--seed',type=Path);t.add_argument('--state',type=Path)
    t=s.add_parser('field');t.add_argument('kind',choices=('center','wide'));t.add_argument('metric',type=Path);t.add_argument('donor',type=Path);t.add_argument('out',type=Path)
    t=s.add_parser('meridian');t.add_argument('fields',type=Path);t.add_argument('correction',type=Path);t.add_argument('donor',type=Path);t.add_argument('out',type=Path);t.add_argument('--step',type=float,default=.0005);t.add_argument('--angular',type=int,default=256);t.add_argument('--rtol',type=float,default=4e-12)
    a=p.parse_args();{'radius':radius,'donor':donor_file,'field':fit,'meridian':meridian}[a.task](a)
if __name__=='__main__':main()
