"""Direct minimax Gram fit of the polar-to-mirror body with principal-curvature constraints.

Run python larger_tangent_spline_gram.py alongside the frozen tangent sources.
Requires Node 18+, NumPy and SciPy (HiGHS). The command regenerates all starting
samples and both spline solves in a temporary directory. The first fit uses the
unchanged radial metric. The second fit also varies a radius spline whose first
two endpoint jets vanish, selecting a new common radial metric for that design.
The final audit uses a separate 96-angle grid and includes the polar blends.
"""
import argparse
import json
import os
import subprocess
import tempfile
import warnings
from pathlib import Path
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline, CubicSpline, BPoly
from scipy.optimize import least_squares, linprog, OptimizeWarning
from scipy.signal import resample
from scipy.sparse import coo_matrix, hstack, vstack, csr_matrix

ROOT = None


def radial(seed, s):
    a0, C, S = seed['polar']
    W, A, B, E, *higher = seed['D']
    def ode(t, y):
        r, p, a = y
        u = -1 / np.sqrt(1-C*r*r)
        return (p, -r*u*u*(u*u-a*a), a*(-2*u-p*(1+u*u))/r if r>1e-8 else 0)
    cap = solve_ivp(ode, (0,S), [0,1,a0], method='DOP853', rtol=2e-13, atol=2e-14, dense_output=True)
    r, p, _ = cap.sol(np.minimum(s,S))
    r0, p0, amp = cap.y[:,-1]
    pd=ode(S,cap.y[:,-1])[1]
    t = np.maximum(0,(s-S)/W)
    U=1-t
    co=np.array([A,B,*higher])
    k=np.arange(len(co))
    def I(i):
        return np.sin(np.pi*i*t)/(np.pi*i) if i else t
    rr=r0+W*(p0*(t-t**3+t**4/2)+W*pd*(t*t/2-2*t**3/3+t**4/4)+W*E*(t**4/4-t**3/3)+sum(c*(I(i)/2-I(i+2)/4-I(abs(i-2))/4) for i,c in enumerate(co)))
    v=co@np.cos(k[:,None]*np.pi*t[None,:])
    pp=p0*(1+2*t)*U*U+W*pd*t*U*U+W*E*t*t*(t-1)+v*np.sin(np.pi*t)**2
    return np.where(s<=S,r,rr),np.where(s<=S,p,pp)

class Surface:
    def __init__(self, seed, j, cells, q, mult=3, from_state=None,free_radius=False):
        self.seed,self.j,self.q=seed,j,q
        self.free_radius=free_radius
        a,S=seed['inner'],seed['polar'][2]
        b=S+seed['D'][0]
        m1=max(3,round(cells*(S-a)/(b-a)))
        breaks=np.r_[np.linspace(a,S,m1+1)[:-1],np.linspace(S,b,cells-m1+1)]
        self.knots=np.r_[[a]*3,breaks,[b]*3]
        n=len(self.knots)-4
        self.spline=BSpline(self.knots,np.eye(n),3)
        x,w=np.polynomial.legendre.leggauss(mult)
        self.s=(breaks[:-1,None]+(x[None,:]+1)*np.diff(breaks)[:,None]/2).ravel()
        self.weights=np.sqrt((np.diff(breaks)[:,None]*w/2).ravel()/(b-a))
        self.r,self.p=radial(seed,self.s)
        self.B=self.spline(self.s)
        self.D=self.spline(self.s,1)
        self.sites=q//4+1
        self.angles=np.arange(q)*2*np.pi/q
        self.sn=np.sin(2*self.angles[:,None]*np.arange(1,j+1)[None,:])
        freq=np.fft.fftfreq(q,1/q)
        self.inv=np.array([1/(1j*k) if k and abs(k)<q/2 else 0 for k in freq])[None,:,None]
        controls=np.zeros((n,2*j+1+int(free_radius)))
        fit=np.linspace(a,b,5*n)
        if from_state is None:
            raw=np.asarray([np.r_[c['y'],c['c']] for c in seed['stations']])
            raw_s=np.asarray([c['s'] for c in seed['stations']])
            first=CubicSpline(raw_s,raw)(fit)
            desired=np.zeros((len(fit),controls.shape[1]))
            desired[:,:min(j,3)]=first[:,:min(j,3)]
            desired[:,j:j+min(j,3)]=first[:,3:3+min(j,3)]
            desired[:,2*j]=first[:,-1]
        else:
            old=np.load(from_state)
            oldC=old['C']; jo=int(old['j']) if 'j' in old else (oldC.shape[1]-1)//2
            vals=BSpline(old['knots'],oldC,3)(fit)
            desired=np.zeros((len(fit),controls.shape[1]))
            common=min(jo,j)
            desired[:,:common]=vals[:,:common]
            desired[:,j:j+common]=vals[:,jo:jo+common]
            desired[:,2*j]=vals[:,2*jo]
            if free_radius and oldC.shape[1]==2*jo+2:desired[:,-1]=vals[:,-1]
        controls[:]=np.linalg.lstsq(self.spline(fit),desired,rcond=None)[0]
        ang=np.asarray(seed['capAngles'])
        v=np.asarray(seed['capRates'])
        controls[0,:2*j+1]=np.r_[ang[:j],ang[12:12+j],seed['capCenter']]
        controls[1,:2*j+1]=controls[0,:2*j+1]+(breaks[1]-a)/3*np.r_[v[:j],v[12:12+j],seed['capCenterRate']]
        controls[-1]=0
        controls[-1,:min(j,3)]=seed['waist'][:min(j,3)]
        controls[-1,2*j]=seed['rimCenter']
        controls[-2]=controls[-1]
        controls[-2,2*j]-=(b-breaks[-2])/3
        controls[-3,j:2*j]=0
        controls[-3,2*j]=controls[-2,2*j]-(self.knots[n]-self.knots[n-2])/3
        active=np.ones_like(controls,dtype=bool)
        active[:2]=False;active[-2:]=False;active[-3,j:]=False
        if free_radius:controls[2,-1]=0;active[2,-1]=False;controls[-3,-1]=0
        self.controls,self.active=controls,active
        self.ids=np.full(controls.shape,-1,dtype=int)
        self.ids[active]=np.arange(active.sum())
        self.ri,self.ci=np.nonzero((np.abs(self.B)+np.abs(self.D))>1e-13)
        self.irls=np.ones((len(self.s),self.sites))
        self.last=None
    def primitive(self,x):
        return np.fft.ifft(np.fft.fft(x,axis=1)*self.inv,axis=1).real
    def calc(self,x,jac=False):
        j=self.j;C=self.controls.copy();C[self.active]=x
        Y=self.B@C;V=self.D@C
        th=self.angles+(Y[:,:j]@self.sn.T);ph=Y[:,j:2*j]@self.sn.T
        ts=V[:,:j]@self.sn.T;ps=V[:,j:2*j]@self.sn.T
        ct,st,cp,sp=np.cos(th),np.sin(th),np.cos(ph),np.sin(ph)
        T=np.stack([-st*cp,ct*cp,sp],axis=2)
        U=np.stack([-ct,-st,np.zeros_like(st)],axis=2)
        Z=np.stack([st*sp,-ct*sp,cp],axis=2)
        Tu=cp[:,:,None]*U
        Ts=Tu*ts[:,:,None]+Z*ps[:,:,None]
        r,p=self.r[:,None,None],self.p[:,None,None]
        if self.free_radius:r=r+Y[:,[-1],None];p=p+V[:,[-1],None]
        Fs=self.primitive(p*T+r*Ts)
        Fs[:,:,2]+=V[:,[2*j]]
        dot=lambda a,b:np.einsum('sqk,sqk->sq',a,b)
        e=(dot(Fs,Fs)-1)/2
        v=dot(Fs,T)
        g=np.abs(e)+np.hypot(e,v)
        if not jac:
            self.last=(np.max(g),C,g)
            return (np.stack([e[:,:self.sites],v[:,:self.sites]],2)*(self.weights[:,None]*self.irls)[:,:,None]).ravel()
        tt=-cp[:,:,None]**2*T+cp[:,:,None]*sp[:,:,None]*Z
        xz=-sp[:,:,None]*U
        nc=2*j+1+int(self.free_radius)
        W=self.weights[:,None]*self.irls
        A=np.zeros((len(self.s),self.sites,2,nc));D=np.zeros_like(A)
        for mode in range(2*j):
            sn=self.sn[:,mode%j][None,:,None]
            if mode<j:
                tvar=Tu
                svar=tt*ts[:,:,None]+xz*ps[:,:,None]
            else:
                tvar=Z
                svar=xz*ts[:,:,None]-T*ps[:,:,None]
            t0=tvar*sn
            u=self.primitive((p*tvar+r*svar)*sn)
            z=self.primitive(r*t0)
            A[:,:,0,mode]=dot(Fs,u)[:,:self.sites]*W
            A[:,:,1,mode]=(dot(T,u)+dot(Fs,t0))[:,:self.sites]*W
            D[:,:,0,mode]=dot(Fs,z)[:,:self.sites]*W
            D[:,:,1,mode]=dot(T,z)[:,:self.sites]*W
        D[:,:,0,2*j]=Fs[:,:self.sites,2]*W
        D[:,:,1,2*j]=T[:,:self.sites,2]*W
        if self.free_radius:
            u=self.primitive(Ts);z=self.primitive(T)
            A[:,:,0,-1]=dot(Fs,u)[:,:self.sites]*W;A[:,:,1,-1]=dot(T,u)[:,:self.sites]*W
            D[:,:,0,-1]=dot(Fs,z)[:,:self.sites]*W;D[:,:,1,-1]=dot(T,z)[:,:self.sites]*W
        i,k=self.ri,self.ci
        value=A[i]*self.B[i,k,None,None,None]+D[i]*self.D[i,k,None,None,None]
        rows=i[:,None,None,None]*(2*self.sites)+np.arange(2*self.sites).reshape(1,self.sites,2,1)
        cols=self.ids[k,None,None,:]
        valid=np.broadcast_to(cols>=0,value.shape)
        return coo_matrix((value[valid],(np.broadcast_to(rows,value.shape)[valid],np.broadcast_to(cols,value.shape)[valid])),shape=(len(self.s)*2*self.sites,x.size)).tocsr()



def dot(a,b):return np.einsum('...i,...i->...',a,b)

class PhysicalModel:
    def __init__(self,seed,j,cells,q,mult,init,free=True):
        self.mesh=Surface(seed,j,cells,q,mult,from_state=init,free_radius=free)
        m=self.mesh;x=m.s;self.j=j;self.Q=q;self.m=m.sites;self.dd=m.spline(x,2)
        self.rrpp=(radial(seed,x+1e-6)[1]-radial(seed,x-1e-6)[1])/2e-6
        self.cc=2*np.cos(m.angles[:,None]*2*np.arange(1,j+1))*np.arange(1,j+1)
        h=2*np.pi*np.arange(q)/q;freq=np.fft.fftfreq(q,1/q)
        inv=np.array([1/(1j*k) if k and abs(k)<q/2 else 0 for k in freq])
        self.PI=np.fft.ifft(np.fft.fft(np.eye(q),axis=0)*inv[:,None],axis=0).real
        cap=json.loads((ROOT/'spline_cap_256_96.json').read_text())['rows']
        cs=np.array([row['s'] for row in cap])
        # Each tabulated polar jet supplies a quintic interpolant for this optimization grid.
        fields=np.array([[row['pts'],row['fs'],row['ass']] for row in cap])
        spline=BPoly.from_derivatives(cs,resample(fields,q,axis=2))
        lo=seed['inner'];end=lo+3*(seed['polar'][2]-lo)/seed['N']
        t=np.clip((x-lo)/(end-lo),0,1)
        self.w=(t**3*(10-15*t+6*t*t))[:,None,None]
        self.dw=(30*t*t*(1-t)**2/(end-lo))[:,None,None]
        self.ddw=(60*t*(1-t)*(1-2*t)/(end-lo)**2)[:,None,None]
        self.cap,self.capfs,self.capss=[spline(np.clip(x,cs.min(),cs.max()),d) for d in range(3)]
        ff=(1j*freq)[None,:,None];ff1=ff.copy();ff1[:,q//2]=0
        self.capq=np.fft.ifft(np.fft.fft(self.cap,axis=1)*ff1,axis=1).real
        self.capqq=np.fft.ifft(np.fft.fft(self.cap,axis=1)*ff**2,axis=1).real
        self.capsq=np.fft.ifft(np.fft.fft(self.capfs,axis=1)*ff1,axis=1).real
        self.ids=m.ids;self.colors=[]
        for i in range(4):
            for k in range(m.controls.shape[1]):
                idx=np.arange(i,len(m.controls),4)
                active=m.ids[idx,k]>=0;idx=idx[active]
                if not len(idx):continue
                ids=m.ids[idx,k]
                mask=(abs(m.B[:,idx])+abs(m.D[:,idx])+abs(self.dd[:,idx]))>1e-10
                us,vs=np.nonzero(mask)
                self.colors.append((ids,us,ids[vs]))
    def prim(self,x):
        return np.swapaxes(np.swapaxes(x,1,2)@self.PI.T,1,2)
    def fields(self,x):
        m=self.mesh;j=self.j;Yc=m.controls.astype(x.dtype,copy=True);Yc[m.active]=x
        y=m.B@Yc;v=m.D@Yc;h=self.dd@Yc
        A=y[:,:j];B=y[:,j:2*j]
        tt=m.angles+A@m.sn.T;ps=B@m.sn.T
        ts=v[:,:j]@m.sn.T;xs=v[:,j:2*j]@m.sn.T
        tss=h[:,:j]@m.sn.T;xss=h[:,j:2*j]@m.sn.T
        tq=1+A@self.cc.T;xq=B@self.cc.T
        ct,st,c,s=np.cos(tt),np.sin(tt),np.cos(ps),np.sin(ps)
        T=np.stack([-st*c,ct*c,s],axis=2);U=np.stack([-ct,-st,0*st],axis=2);V=np.stack([st*s,-ct*s,c],axis=2)
        Ts=U*(c*ts)[:,:,None]+V*xs[:,:,None];Tq=U*(c*tq)[:,:,None]+V*xq[:,:,None]
        Tss=-T*((c*ts)**2+xs**2)[:,:,None]+U*(c*tss-2*s*ts*xs)[:,:,None]+V*(xss+c*s*ts**2)[:,:,None]
        r=m.r[:,None,None];p=m.p[:,None,None];pd=self.rrpp[:,None,None]
        if m.free_radius:
            r=r+y[:,[-1],None];p=p+v[:,[-1],None];pd=pd+h[:,[-1],None]
        PT=self.prim(T);PS=self.prim(Ts)
        X=r*PT;X[:,:,2]+=y[:,[2*j]]
        F=p*PT+r*PS;F[:,:,2]+=v[:,[2*j]]
        L=pd*PT+2*p*PS+r*self.prim(Tss);L[:,:,2]+=h[:,[2*j]]
        Xq=r*T;Xqq=r*Tq;Xsq=p*T+r*Ts
        w,d,dd=self.w,self.dw,self.ddw
        delta=X-self.cap;dv=F-self.capfs
        X=self.cap+w*delta
        L=self.capss+w*(L-self.capss)+2*d*dv+dd*delta
        F=self.capfs+w*dv+d*delta
        M=(self.capsq+w*(Xsq-self.capsq)+d*(Xq-self.capq))/r
        H=(self.capqq+w*(Xqq-self.capqq))/(r*r)
        U=(self.capq+w*(Xq-self.capq))/r
        N=np.cross(U,F);area2=dot(N,N);N=N/np.sqrt(area2)[:,:,None]
        e=dot(F,F);b=dot(F,U);g=dot(U,U);l=dot(N,L);mm=dot(N,M);n=dot(N,H)
        tr=(g*l+e*n-2*b*mm)/area2;det=(l*n-mm**2)/area2
        cr=np.sqrt(tr*tr/4-det+1e-18);gr=np.sqrt(((e-g)/2)**2+b*b+1e-24)
        xc=X.copy();xc[:,:,2]-=m.seed['rimCenter']
        rad=np.sqrt(dot(xc,xc))
        return np.stack([(e+g)/2-1+gr,1-(e+g)/2+gr,tr/2+cr,-tr/2+cr,rad],axis=2)[:,:self.m]
    def jac(self,x):
        rows=[];cols=[];data=[];eps=1e-23
        chunk=self.m*5
        for ids,us,cs in self.colors:
            z=x.astype(np.complex128);z[ids]+=eps*1j
            d=self.fields(z).imag/eps
            rr=us[:,None]*chunk+np.arange(chunk)[None,:]
            rows.append(rr.ravel());cols.append(np.broadcast_to(cs[:,None],rr.shape).ravel());data.append(d[us].ravel())
        return coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(len(self.mesh.s)*chunk,len(x))).tocsr()


def solve(model,niter,path):
    m=model.mesh;x=m.controls[m.active].copy()
    f=model.fields(x).reshape(-1,5);ks=4.274;rs=5/ks
    dw=np.tile(np.r_[1/np.arange(1,m.j+1)**1.3,1/np.arange(1,m.j+1)**1.3,.4,*([.21] if m.free_radius else [])],(m.controls.shape[0],1))[m.active]
    def stats(f):
        vals=f.max(axis=0)
        return max(vals[:2]),max(vals[2:4]),vals[4]
    def cost(f):
        g,c,r=stats(f);return g+.23*max(0,c-ks)+2*max(0,r-rs)
    step=.012
    for it in range(niter):
        f=model.fields(x).reshape(-1,5)
        score=cost(f);initial=stats(f);print('start',it,*initial,score,flush=True)
        J=model.jac(x);dq=len(x);F=f.ravel();nt=len(F)
        bds=[(-step*d,step*d) for d in dw]+[(0,None),(0,None),(0,None)]
        kinds=np.tile(np.arange(5),len(f));limits=np.where(kinds<2,0,np.where(kinds<4,ks,rs))
        A=[];b=[];pred=f.copy();go=np.array(initial);alls=set()
        for sep in range(10):
            sel=[]
            for j in range(5):
                k=min(36,len(f));idx=np.argpartition(pred[:,j],-k)[-k:]
                threshold=go[0] if j<2 else ks+go[1] if j<4 else rs+go[2]
                if sep:idx=idx[pred[idx,j]>threshold+1.5e-7]
                sel+=list(5*idx+j)
            sel=np.array(sorted(set(sel)-alls),dtype=int)
            if not len(sel):break
            alls.update(sel)
            slack=np.zeros((len(sel),3));slack[np.arange(len(sel)),np.where(kinds[sel]<2,0,np.where(kinds[sel]<4,1,2))]=-1
            A.append(hstack([J[sel],csr_matrix(slack)],format='csr'));b.append(limits[sel]-F[sel])
            with warnings.catch_warnings():
                warnings.simplefilter('ignore',OptimizeWarning)
                sol=linprog(np.r_[np.zeros(dq),1,.23,2],A_ub=vstack(A,format='csr'),b_ub=np.concatenate(b),bounds=bds,method='highs',options={'threads':1})
            if not sol.success:raise RuntimeError(sol.message)
            dx=sol.x[:dq];go=sol.x[dq:];pred=(F+J@dx).reshape(-1,5)
        best=score;new=None
        for a in (1,.6,.35,.2,.1,.05,.025,.0125):
            trial=x+a*dx;v=model.fields(trial).reshape(-1,5);c=cost(v)
            if c<best-1e-9:new=trial;best=c
        if new is None:
            step*=.4
            if step<2e-6:break
        else:
            x=new;C=m.controls.copy();C[m.active]=x
            np.savez(path,C=C,knots=m.knots,j=m.j)
            step=np.clip(step*(1.12 if best<score-.2*max(1e-9,score-(go@[1,.23,2])) else .7),.00002,.055)
    return x



def longitudinal_schur(A,B,C,sites,cap_count=50):
    """Best sampled tensor with each ring's positive longitudinal entry free.

    This changes only the comparison metric. It is not a smooth h(s), a new
    physical surface, or a continuous bound. The present candidates have
    error below one half; report explicitly if that diagnostic bracket fails.
    """
    lower_error=np.max(abs(C-1),axis=1)
    upper_error=np.full_like(lower_error,.5)
    def interval(eps):
        ee=eps[:,None]
        # A zero off-diagonal entry also permits the semidefinite boundary.
        # Nonzero entries at a zero denominator correctly give infinity.
        with np.errstate(divide="ignore",invalid="ignore"):
            plus=np.divide(B*B,np.maximum(1+ee-C,0),out=np.zeros_like(B),where=B!=0)
            minus=np.divide(B*B,np.maximum(C-1+ee,0),out=np.zeros_like(B),where=B!=0)
        low=np.max((A+plus)/(1+ee),axis=1)
        high=np.min((A-minus)/(1-ee),axis=1)
        return low,high
    lo,hi=interval(upper_error)
    if np.any(lower_error>=upper_error) or np.any(lo>hi) or np.any(hi<=0):
        return dict(bracketPassed=False)
    for _ in range(60):
        mid=(lower_error+upper_error)/2
        lo,hi=interval(mid)
        ok=(lo<=hi)&(hi>0)
        upper_error=np.where(ok,mid,upper_error)
        lower_error=np.where(ok,lower_error,mid)
    lo,hi=interval(upper_error+1e-14)
    h=np.sqrt((lo+hi)/2)
    at=int(np.argmax(upper_error))
    return dict(bracketPassed=True,bestSampledError=float(upper_error[at]),
                maximumAtS=float(sites[at]),hMinimum=float(h.min()),
                hMaximum=float(h.max()),crossEntryMaximum=float(abs(B).max()),
                angularDiagonalMaximum=float(abs(C-1).max()),
                innerCapBestSampledError=float(upper_error[:cap_count].max()))


def audit(file,Q=96,S=256):
    seed=json.loads((ROOT/'spline_seed.json').read_text())
    cap=json.loads((ROOT/f'spline_cap_{S}_{Q}.json').read_text())['rows']
    data=np.load(file);C=data['C'];j=int(data['j']) if 'j' in data else (C.shape[1]-1)//2; free=C.shape[1]==2*j+2
    spline=BSpline(data['knots'],C,3)
    lo=seed['inner'];mid=seed['polar'][2];hi=mid+seed['D'][0]
    ax=np.linspace(lo,hi,S+1)
    Y,V,H=(spline(ax,order) for order in (0,1,2))
    q=np.arange(Q)*2*np.pi/Q
    sn=np.sin(2*q[:,None]*np.arange(1,j+1))
    angle=q+Y[:,:j]@sn.T
    psi=Y[:,j:2*j]@sn.T
    ts=V[:,:j]@sn.T
    ps=V[:,j:2*j]@sn.T
    tss=H[:,:j]@sn.T
    pss=H[:,j:2*j]@sn.T
    ct,st,cp,sp=np.cos(angle),np.sin(angle),np.cos(psi),np.sin(psi)
    T=np.stack([-st*cp,ct*cp,sp],axis=2)
    U=np.stack([-ct,-st,np.zeros_like(st)],axis=2)
    Z=np.stack([st*sp,-ct*sp,cp],axis=2)
    Ts=U*(cp*ts)[:,:,None]+Z*ps[:,:,None]
    Tss=-T*((cp*ts)**2+ps**2)[:,:,None]+U*(cp*tss-2*sp*ts*ps)[:,:,None]+Z*(pss+cp*sp*ts**2)[:,:,None]
    r,p=radial(seed,ax)
    eps=1e-6
    pprime=(radial(seed,ax+eps)[1]-radial(seed,ax-eps)[1])/(2*eps)
    freq=np.fft.fftfreq(Q,1/Q)
    inv=np.array([1/(1j*k) if k and abs(k)<Q/2 else 0 for k in freq])[None,:,None]
    diff=(1j*freq)[None,:,None];diff1=diff.copy();diff1[:,Q//2]=0
    def Fourier(x,f):return np.fft.ifft(np.fft.fft(x,axis=1)*f,axis=1).real
    if free:r=r+Y[:,-1];p=p+V[:,-1];pprime=pprime+H[:,-1]
    r3=r[:,None,None];p3=p[:,None,None];pd3=pprime[:,None,None]
    pts=r3*Fourier(T,inv);pts[:,:,2]+=Y[:,[2*j]]
    fs=Fourier(p3*T+r3*Ts,inv);fs[:,:,2]+=V[:,[2*j]]
    ass=Fourier(pd3*T+2*p3*Ts+r3*Tss,inv);ass[:,:,2]+=H[:,[2*j]]
    blend=lo+3*(mid-lo)/seed['N']
    for i,row in enumerate(cap[50:]):
        tt=(ax[i]-lo)/(blend-lo);B=tt**3*(10-15*tt+6*tt**2);b=30*tt**2*(1-tt)**2/(blend-lo);d=60*tt*(1-tt)*(1-2*tt)/(blend-lo)**2
        P=np.asarray(row['pts']);V0=np.asarray(row['fs']);A=np.asarray(row['ass']);jump=pts[i]-P;dv=fs[i]-V0
        ass[i]=A+B*(ass[i]-A)+2*b*dv+d*jump;fs[i]=V0+B*dv+b*jump;pts[i]=P+B*jump
    xx=np.r_[[row['s'] for row in cap[:50]],ax];rr=np.r_[[row['r'] for row in cap[:50]],r][:,None,None]
    pts=np.concatenate([[row['pts'] for row in cap[:50]],pts]);fs=np.concatenate([[row['fs'] for row in cap[:50]],fs]);ass=np.concatenate([[row['ass'] for row in cap[:50]],ass])
    T=Fourier(pts,diff1)/rr;qq=Fourier(pts,diff**2)/rr**2;sq=Fourier(fs,diff1)/rr
    normal=np.cross(T,fs)
    area=np.linalg.norm(normal,axis=2);normal/=area[:,:,None]
    dot=lambda a,b:np.einsum('sqk,sqk->sq',a,b)
    E=dot(fs,fs);F=dot(fs,T);G=dot(T,T);l=dot(normal,ass);m=dot(normal,sq);n=dot(normal,qq)
    tr=(G*l+E*n-2*F*m)/(area**2);det=(l*n-m*m)/(area**2)
    cur=np.abs(tr/2)+np.sqrt(np.maximum(0,tr*tr/4-det))
    gram=np.abs((E+G-2)/2)+np.hypot((E-G)/2,F)
    center=Y[-1,2*j];u=pts.copy();u[:,:,2]-=center
    D=2*np.max(np.linalg.norm(u,axis=2));pair=np.roll(u,-Q//4,axis=1)
    gap=np.sqrt(np.maximum(0,(u[:,:,0]**2+u[:,:,1]**2+pair[:,:,0]**2+pair[:,:,1]**2-2*np.abs(u[:,:,0]*pair[:,:,1]-u[:,:,1]*pair[:,:,0]))+(np.abs(u[:,:,2])-np.abs(pair[:,:,2]))**2))
    im,iq=np.unravel_index(np.argmax(cur),cur.shape);gm,gq=np.unravel_index(np.argmax(gram),gram.shape)
    return dict(ratio=gap.max()/D,CD=cur.max()*D,D=D,G=gram.max(),minArea=area.min(),peak=(xx[im],int(iq)),gramAt=(xx[gm],int(gq)),center=center,waistNormalSecond=abs(ass[-1,:,2]).max(),longitudinalMetricDiagnostic=longitudinal_schur(E,F,G,xx))



def run(directory):
    global ROOT
    ROOT=Path(directory)
    subprocess.run(["node",str(Path(__file__).with_name("larger_tangent_spline_seed.js")),str(ROOT)],check=True)
    seed=json.loads((ROOT/"spline_seed.json").read_text())
    baseline=Surface(seed,3,18,64)
    x=baseline.controls[baseline.active].copy()
    start=ROOT/"starter.npz"
    for _ in range(2):
        out=least_squares(baseline.calc,x,jac=lambda y:baseline.calc(y,True),x_scale="jac",
            tr_solver="lsmr",tr_options={"atol":1e-10,"btol":1e-10,"maxiter":700},
            max_nfev=40,ftol=1e-10,xtol=1e-10,gtol=1e-11)
        x=out.x
        baseline.calc(x)
        peak,controls,gram=baseline.last
        np.savez(start,C=controls,knots=baseline.knots,j=3)
        baseline.irls=np.clip((gram[:,:baseline.sites]/max(peak,1e-12))**.65,.08,1)
    first=audit(start)
    problem=PhysicalModel(seed,5,20,64,4,start,True)
    path=ROOT/"corrected.npz"
    solve(problem,28,path)
    final=audit(path)
    fields=[final[key] for key in ("ratio","CD","G","minArea")]
    if not np.all(np.isfinite(fields)):
        raise ArithmeticError("Nonfinite independent Cartesian audit")
    return {"fixed_original_radius":first,"selected_new_radius":final}

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir",help="Keep regenerated inputs and solver states outside Git")
    args=parser.parse_args()
    if args.output_dir:
        Path(args.output_dir).mkdir(parents=True,exist_ok=True)
        print(json.dumps(run(args.output_dir),indent=2))
    else:
        with tempfile.TemporaryDirectory() as directory:
            print(json.dumps(run(directory),indent=2))
