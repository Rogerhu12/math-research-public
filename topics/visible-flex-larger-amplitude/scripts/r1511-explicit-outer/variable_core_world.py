"""Material height controls at fixed nonzero amplitudes, and a genuinely free
planar registration of the whole flat rim. The single e(r) in a trial is the
turning solution; the phase orbit always uses that one g.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.integrate import cumulative_simpson
import full_turn_disk as D
import guarded_pressure_core as G
from left_physical_state import Physical
from variable_hermite_core import install,checkcore
from pressure_left_core import poleh
J=np.array([2,3]);END=1.54
def integ(x,r):return cumulative_simpson(x,x=r,axis=0,initial=0.)
def qder(x):
    k=np.fft.fftfreq(x.shape[1])*x.shape[1];k[x.shape[1]//2]=0
    return np.fft.ifft(np.fft.fft(x,axis=1)*(1j*k)[None,:,None,None],axis=1).real
class World:
    def __init__(self,p,r0,nr,nq):
        self.p=p;self.r0=r0;self.nq=nq;self.q=q=np.arange(nq)*2*np.pi/nq
        self.r=r=np.unique(np.r_[0.,np.linspace(.002,D.rl,nr//3),np.linspace(D.rl,D.BASE,nr//3),np.linspace(D.BASE,END,nr//2),r0])
        R=np.maximum(r,1e-9);self.R=R[:,None,None]
        self.w,self.wp,F,Fr,Frr=D.fields(p,R);self.w[0]=0;self.wp[0]=p.c
        self.raw=D.Fourier(J,F,Fr,Frr,q);self.raw[:,0]=0.;self.raw[3,0]=2*p.A*np.cos(2*q)
        self.height=integ(self.w,r)
        B=[]
        for m in range(7):
            h,d,dd=D.bs(r,m,7,END)
            if m:
                # Preserve the full angular height on one actual interior latitude.
                v=(r*r-r0*r0)/.11;u=np.exp(-v*v);dv=2*r/.11
                mask=1-u;dr=2*v*dv*u;d2=2*u*(dv**2+v*2/.11-2*v*v*dv**2)
                dd=dd*mask[:,None]+2*d*dr[:,None]+h*d2[:,None]
                d=d*mask[:,None]+h*dr[:,None];h=h*mask[:,None]
            for j in range(h.shape[1]):
                # Use fixed continuous normalizers, identical for all grids.
                rr=np.linspace(0,END,901);H0,_,_=D.bs(rr,m,7,END)
                if m:H0*=1-np.exp(-((rr*rr-r0*r0)/.11)**2)[:,None]
                scale=abs(H0[:,j]).max()
                if scale<.0015:continue
                jet=D.Fourier([m],h[:,j,None],d[:,j,None],dd[:,j,None],q)/scale
                B.append(jet)
        self.B=np.stack(B,axis=-1)
        self.er=np.c_[np.cos(q),np.sin(q)][None,:,:,None]
        self.eq=np.c_[-np.sin(q),np.cos(q)][None,:,:,None]
        cw,c1,c2=D.cut2((r-D.CUT)/.19);self.chi=cw[:,None,None,None]
        self.cp=c1[:,None,None,None]/.19;self.cpp=c2[:,None,None,None]/.19**2
    def eval(self,controls,eps,truth=False):
        r,q,R=self.r,self.q,self.R;cc=np.atleast_2d(controls)
        b=self.B@cc.T
        f,d,v,dd,d1,d2=(eps*self.raw)[...,None];ev=np.exp(f);g1=ev-f;g2=ev-1
        H=np.expm1(f)-f*f/2+b[0]+self.height[:,None,None]
        dr=g1*d+b[1]+self.w[:,None,None];dq=g1*v+b[2]
        drr=g1*dd+g2*d*d+b[3]+self.wp[:,None,None]
        drq=g1*d1+g2*d*v+b[4];dqq=g1*d2+g2*v*v+b[5]
        dr[0]=0;dq[0]=0;v=dq/R;qq=dqq/R
        rawC=1-v*v;c0=np.maximum(rawC,.015)
        rawN=1+dr*qq/c0;num=np.maximum(rawN,.015)
        lo=np.max(dr*dr/c0,axis=1);hi=lo+1;emin=lo.copy()
        def turn(e):return np.mean(num/np.sqrt(np.maximum(1e-24,e[:,None,:]*c0-dr**2)),axis=1)
        for _ in range(13):
            m=turn(hi)>1;hi[m]=emin[m]+2*(hi[m]-emin[m])
        for _ in range(42 if not truth else 55):
            mid=(lo+hi)/2;m=turn(mid)>1;lo=np.where(m,mid,lo);hi=np.where(m,hi,mid)
        e=(hi+lo)[:,None,:]/2;det=np.maximum(1e-18,e*c0-dr*dr);B=np.sqrt(det/c0)
        a=-dr*v/np.sqrt(c0);omega=num/np.sqrt(det)
        Bq=-(dr*drq/c0+dr**2*v*qq/c0**2)/B
        omr=(a*omega-Bq)/(R*np.sqrt(c0));omr[0]=0
        th=q[None,:,None]+np.pi/2+integ(omr,r)
        t=np.stack([np.cos(th),np.sin(th)],axis=2);jt=np.stack([-t[:,:,1,:],t[:,:,0,:]],axis=2)
        yr=a[:,:,None,:]*t-B[:,:,None,:]*jt
        y=r[:,None,None,None]*self.er+integ(yr-self.er,r)
        # Actual optimal planar rim pose, before a single common rigid placement.
        center=y[-1].mean(0)[None,None,:,:];rel=y[-1:]-center
        cos=np.sum(rel*self.er,axis=(1,2));sin=np.sum(rel*self.eq,axis=(1,2))
        phi=np.arctan2(sin,cos).reshape((1,1,1,-1));er=self.er*np.cos(phi)+self.eq*np.sin(phi)
        diff=r[:,None,None,None]*er+center-y
        Y=y+self.chi*diff
        YR=(1-self.chi)*yr+self.chi*er+self.cp*diff
        YQ=r[:,None,None,None]*self.eq+qder(Y-r[:,None,None,None]*self.er)
        E=np.sum(YR**2,axis=2)+dr**2
        F=(np.sum(YR*YQ,axis=2)/R+dr*v)/np.sqrt(e)
        GG=np.sum(YQ**2,axis=2)/R**2+v*v
        er0=E/e-1;gr=GG-1;er0[0]=0;F[0]=0;gr[0]=0
        # Shape price is a predictor on each design iterate. Truth computes actual S.
        den=np.maximum(.06,np.sqrt(det/e));wd=det**(-1.5)
        P=drr*R*(qq+dr/e)-(drq-v)**2;DN=R*c0*num
        ar=(wd*P).sum(1)/(wd*DN).sum(1);ar[0]=0;ar=ar[:,None,:]
        k1=(drr-ar*dr)/(e*den);k2=(qq+dr/e)/(R*den);km=(drq-v)/(R*np.sqrt(e)*den)
        k1[0]=self.wp[0]+2*eps*self.p.A*np.cos(2*q)[:,None]
        k2[0]=self.wp[0]-2*eps*self.p.A*np.cos(2*q)[:,None];km[0]=0
        cp=.5*(abs(k1+k2)+np.hypot(k1-k2,2*km))
        if not truth:
            cut=lambda a:np.clip(a,-8,8)
            A=[cut(er0[1:]),cut(F[1:]),cut(gr[1:]),.14*cut(np.maximum(cp[1:]-2.55,0)),
               4*np.maximum(.15-rawN,0),4*np.maximum(.15-rawC,0)]
            return np.vstack([v.reshape((-1,len(cc))) for v in A]+[.018*cc.T])
        assert len(cc)==1
        out=dict(eps=eps,minN=float(rawN.min()),minC0=float(rawC.min()),poseTilt=float(phi.ravel()[0]),
                 center=center.ravel().tolist(),coeffNorm=float(np.linalg.norm(cc)))
        if min(rawC.min(),rawN.min())<=.015:
            out['status']='outside true turning chart';return out
        evals=.5*(abs(er0+gr)+np.hypot(er0-gr,2*F))
        vr=(drq-v)/R;aa=-drr*v/np.sqrt(c0)-dr*vr/c0**1.5
        bb=(2*ar*e-2*dr*drr/c0-2*dr**2*v*vr/c0**2)/(2*B)
        rr=(aa+B*omr)[:,:,None,:]*t+(a*omr-bb)[:,:,None,:]*jt
        YRR=(1-self.chi)*rr+2*self.cp*(er-yr)+self.cpp*diff
        U=np.dstack([YR[:,:,:,0],dr[:,:,0]]);V=np.dstack([YQ[:,:,:,0]/R,v[:,:,0]])
        S=np.dstack([YRR[:,:,:,0],drr[:,:,0]])
        T=np.dstack([qder(YR)[:,:,:,0]/R,drq[:,:,0]/R[:,:,0]])
        Q=np.dstack([qder(YQ)[:,:,:,0]/R**2,qq[:,:,0]/R[:,:,0]])
        vec=np.cross(U,V);area=np.linalg.norm(vec,axis=2);area[0]=1
        normal=vec/np.maximum(1e-20,area[:,:,None])
        l=(S*normal).sum(2);m=(T*normal).sum(2);n=(Q*normal).sum(2)
        HH=(l*(V*V).sum(2)-2*m*(U*V).sum(2)+n*(U*U).sum(2))/(2*area**2)
        K=(l*n-m*m)/area**2;Cpeak=abs(HH)+np.sqrt(np.maximum(0,HH*HH-K));pc=drr[0,:,0];p0=pc.mean();p2=2*np.mean(pc*np.exp(-2j*q));Cpeak[0]=abs(p0)+abs(p2)
        yy=(Y-center)[:,:,:,0];p1=float(phi.ravel()[0]);x0=yy[:,:,0].copy()
        yy[:,:,0]=np.cos(p1)*x0+np.sin(p1)*yy[:,:,1];yy[:,:,1]=-np.sin(p1)*x0+np.cos(p1)*yy[:,:,1]
        X=np.dstack([yy,H[-1,:,0].mean()-H[:,:,0]])
        out.update(status='developed',G=float(evals.max()),innerG=float(evals[r<=.6].max()),actualC=float(Cpeak.max()),
                   poleOffset=float(np.linalg.norm(center)),anchorZrange=float(np.ptp(H[np.argmin(abs(r-self.r0)),:,0])))
        out.update(D.hardware(X,r,q,Cpeak.max()))
        return out
    def fit(self,c,eps):
        mem={};n=len(c);dv=1e-5
        def calc(v):
            if 'v' not in mem or not np.array_equal(mem['v'],v):
                chunks=np.array_split(np.r_[v[None],v+np.eye(n)*dv],5)
                W=np.concatenate([self.eval(u,eps) for u in chunks],axis=1)
                mem.update(v=v.copy(),f=W[:,0],j=(W[:,1:]-W[:,0,None])/dv)
            return mem
        o=least_squares(lambda v:calc(v)['f'],c,jac=lambda v:calc(v)['j'],bounds=(-.60,.60),
             max_nfev=18,ftol=2e-6,xtol=3e-7,gtol=2e-7)
        return o.x,int(o.nfev)
def main():
    bank=[];checks=[]
    for T in [.60,.82,1.04]:
        for q in [.29,.42,.60,.81]:
            w=.18;g=install(T,q,w)
            if g is None:checks.append(dict(T=T,qr=q,admissible=False));continue
            check=checkcore(T,q,w,g);v=check['prices'][3]
            check['selection']=(v[1]+.5+v[2])/(.10+v[3]);checks.append(check)
            bank.append((check['selection'],T,q,w))
    print('TRUE_CHANGED_CORES '+json.dumps(checks,allow_nan=False),flush=True)
    # Preserve diversity of all three physical terminal sizes.
    pick=[min(x for x in bank if x[1]==T) for T in [.60,.82,1.04] if any(x[1]==T for x in bank)]
    pick += [x for x in sorted(bank) if x not in pick][:1]
    old=np.load('prior/all_controls.npz')
    shots=[];pairs=[];frozen={}
    for _,T,q,w in pick:
        rl,core,modes=install(T,q,w);L=1.;co=G.Guarded(L,82)
        vals=[]
        for jj,start in enumerate([old['L1_seed1_price0.12'],old['L1_seed2_price0.12']]):
            par,n=G.fit(co,start,.25)
            p=Physical(L,par);delta=p.registration['finalSine'];test=G.Guarded(L,750).snapshot(p.controls)
            score=.12*float(test[3][0])+.00025*float(test[4][0])+50*abs(delta)
            shots.append(dict(T=T,q=q,seed=jj,evals=n,C=float(test[3][0]),Frr=float(test[4][0]),line=delta,
                         registration=p.registration,selection=score))
            vals.append((score,p.controls.copy()))
        score,pc=min(vals,key=lambda e:e[0]);pairs.append((score,T,q,w,pc))
    print('TRUE_CHANGED_LEFT '+json.dumps(shots,allow_nan=False),flush=True)
    rows=[]
    for case,(score,T,q,w,cc) in enumerate(sorted(pairs,key=lambda x:x[0])[:2]):
        rl,core,modes=install(T,q,w);p=Physical.__new__(Physical);p.L=1.;p.rc=rl/np.e
        p.d=G.Guarded(1.,2100);p.prepare(cc,True);frozen[f'pressure{case}']=cc
        from scipy.optimize import brentq
        r0=brentq(lambda r:float(core(r)[0]),rl,.6)
        warm=World(p,r0,54,24);fine=World(p,r0,370,96)
        c=np.zeros(warm.B.shape[-1])
        for eps in [.025,.065,.13]:
            prior=fine.eval(c,eps,True);c,n=warm.fit(c,eps)
            after=fine.eval(c,eps,True);frozen[f'case{case}_eps{eps}']=c
            row=dict(case=case,T=T,qr=q,wL=w,r0=r0,n=len(c),nfev=n,eps=eps,before=prior,after=after)
            print('TRUE_CHANGED_WORLD '+json.dumps(row,allow_nan=False),flush=True);rows.append(row)
    dst=Path('variable_core_native');dst.mkdir(exist_ok=True)
    np.savez_compressed(dst/'full_changed_controls.npz',**frozen)
    (dst/'all_original.json').write_text(json.dumps(dict(cores=checks,shots=shots,world=rows),allow_nan=False))
if __name__=='__main__':main()
