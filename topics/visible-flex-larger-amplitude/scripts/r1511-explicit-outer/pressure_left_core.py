"""Pressure-inverse regular left disk for the actual R1511 2/3 core.
The two elliptic-layer searches and the original right experiment are not invoked.
Every word has exactly the prescribed mode 2 and its terminal amplitude as a
mathematical definition. Numerical integration and bracketing are diagnostics.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.stats import qmc
from regular_left_core import C,aa,A,T,ex,rl,wleft,target,tr

OUT=Path("pressure_left_native")
OUT.mkdir(exist_ok=True)
G2=float(target[0,0]); PR=float(target[0,1]-4*G2)
assert PR>0

def step(z):
    z=np.asarray(z,float)
    v=np.zeros_like(z);d=np.zeros_like(z);v[z>=1]=1.
    ix=(z>0)&(z<1);t=z[ix]
    a=-1/t+1/(1-t);e=np.exp(-abs(a));s=np.where(a>0,1/(1+e),e/(1+e))
    v[ix]=s;d[ix]=s*(1-s)*(1/t**2+1/(1-t)**2)
    return v,d

def poleh(t):
    return 1+t*(.75+t*(.15+t/120)), .75+t*(.3+t/40)

def anti(y,x):
    z=cumulative_simpson(y,x=x,axis=0,initial=0.)
    return z-z[-1]

class Disk:
    def __init__(self,L,n):
        self.L=L;self.n=n
        b=np.r_[np.linspace(-L,-.012,n+1),np.linspace(-.012,0,max(38,n//4)+1)[1:]]
        x=np.empty(2*len(b)-1);x[::2]=b;x[1::2]=(b[1:]+b[:-1])/2
        self.x=x;self.r=rl*np.exp(x);self.h=np.diff(b)
        self.p0=np.log(PR)+2*x;self.d0=np.full_like(x,2.)
        i=x>-.010
        xx,v=ex.sol(x[i]);r=self.r[i]; f=np.exp(aa*xx-xx**2);fX=(aa-2*xx)*f
        fr=fX/(.6*v);rxx=.6*(2*aa*v+(xx**2-A)*r/.6)
        frr=(((aa-2*xx)**2-2)*f-fr*rxx)/(.6*v)**2
        p=r*fr-4*f
        assert np.min(p)>0
        cut,dc=step((x[i]+.010)/.007)
        dp=np.log(p)-self.p0[i]
        self.d0[i]+=cut*((r*r*frr-3*r*fr)/p-2)+dc*dp/.007
        self.p0[i]+=cut*dp
        # All controls are identically zero in the genuine locked collar.
        u=(x+L)/(L-.010)
        fade,d=step((u-.07)/.68)
        B=[1-fade];Q=[-d/(.68*(L-.010))]
        for cent,rad in [(.21,.20),(.43,.29),(.64,.26),(.82,.165),(.925,.072),(.60,.40),(.32,.315)]:
            t=(u-cent)/rad;inside=abs(t)<1
            e=np.zeros_like(x);ed=e.copy();v=1-t[inside]**2
            e[inside]=np.exp(1-1/v)
            ed[inside]=-2*t[inside]*e[inside]/(v*v*rad*(L-.010))
            B.append(e);Q.append(ed)
        self.B=np.stack(B,1);self.Q=np.stack(Q,1)

    def run(self,cc,full=False):
        c=np.atleast_2d(cc);x=self.x; r=self.r[:,None]
        lp=self.p0[:,None]+self.B@c.T;lp1=self.d0[:,None]+self.Q@c.T
        P=np.exp(lp);e4=np.exp(4*x)[:,None];f=e4*(G2+anti(P/e4,x))
        k=-(12*f/P+3+lp1);lw=np.log(wleft)+anti(k,x)
        ta=-6*f[0]/P[0]-3
        lpc=lw[0]-np.log(r[0,0])-ta
        # Stable reference curvatures from logarithmic slope at all latitudes.
        logden=np.logaddexp(0,2*lw)
        kp=np.exp(np.minimum(300,lw-.5*logden))/r
        km=k*np.exp(np.minimum(300,lw-1.5*logden))/r
        cref=np.maximum.reduce([kp.max(0),abs(km).max(0),np.exp(np.minimum(300,lpc))])
        t=ta;h,hp=poleh(t)
        v=h;vp=3*h+2*t*hp
        norm=np.hypot(v,vp);logs=np.log(norm)+3*np.log(r[0,0]);v=v/norm;vp=vp/norm
        saved=[(v.copy(),vp.copy(),logs.copy())] if full else []
        for j,dt in enumerate(self.h):
            kmid=k[2*j+1]
            a=(1-kmid)*dt*.5;d=a*a+9*kmid*dt*dt
            s=np.sqrt(abs(d));real=d>=0
            g=np.maximum(0,a+np.where(real,s,0))
            eplus=np.exp(np.minimum(0,a+np.where(real,s,0)-g))
            eminus=np.exp(np.minimum(0,a-np.where(real,s,0)-g))
            e=np.exp(np.minimum(0,a-g))
            ch=np.where(real,(eplus+eminus)*.5,e*np.cos(s))
            sh=np.where(real,(eplus-eminus)*.5,e*np.sin(s))/np.maximum(s,1e-14)
            sh=np.where(s<1e-7,e*(1+d/6),sh)
            V=ch*v+sh*(dt*vp-a*v);Vp=ch*vp+sh*(9*kmid*dt*v+a*vp)
            norm=np.hypot(V,Vp)
            v=V/norm;vp=Vp/norm;logs=logs+g+np.log(norm)
            if full:saved.append((v.copy(),vp.copy(),logs.copy()))
        sine=-tr[1,1]*v+tr[1,0]*vp
        if not full:return sine,cref,ta,lw.min(0),lw.max(0)
        assert len(c)==1
        sc=float(target[1,0]*v[0]+target[1,1]*vp[0])
        V=np.array(saved)[:,:,0];amp=sc*np.exp(np.clip(V[:,2]-logs[0],-250,250))
        F3=V[:,0]*amp;Fx3=V[:,1]*amp
        F=f[::2,0];p=P[::2,0];K=k[::2,0];R=r[::2,0];W=np.exp(np.clip(lw[::2,0],-250,250))
        F2x=4*F+p
        ra=R[0];wa=W[0];t0=t[0];A2=-P[0,0]/(2*ra**2);c0=float(np.exp(np.clip(lpc[0],-250,250)))
        rp=ra*np.linspace(.007,1,68,endpoint=False);tp=t0*(rp/ra)**2
        f2=A2*rp*rp*(1+tp/3);f2x=A2*rp*rp*(2+4*tp/3)
        polesc=sc*np.exp(np.clip(-logs[0],-250,250));hh,dh=poleh(tp)
        f3=polesc*rp**3*hh;f3x=polesc*rp**3*(3*hh+2*tp*dh)
        W=np.r_[np.exp(np.clip(lpc[0]+np.log(rp)+tp,-250,250)),W]
        K=np.r_[1+2*tp,K];R=np.r_[rp,R];F=np.c_[np.r_[f2,F],np.r_[f3,F3]]
        Fx=np.c_[np.r_[f2x,F2x],np.r_[f3x,Fx3]]
        J=np.array([2.,3.]);Fr=Fx/R[:,None];Frr=K[:,None]*(J*J*F-Fx)/R[:,None]**2
        if max(abs(lw).max(),abs(lpc[0]),abs(t0),abs(V[:,2]-logs[0]).max())>40:
            return dict(sine=float(sine[0]),Cref=float(cref[0]),highGain=True,tPole=float(t0))
        Kp=W/np.hypot(1,W)/R;Km=K*W/(1+W*W)**1.5/R
        Cref=max(abs(c0),float(np.max(abs(Kp))),float(np.max(abs(Km))))
        audit={}
        for eps in [.003,.01,.03]:
            G=0.;CS=c0+2*eps*abs(A2);amin=1.
            for q in np.linspace(0,2*np.pi,64,endpoint=False):
                co=np.cos(J*q);si=np.sin(J*q)
                a=W[:,None]*(Fx-J*J*F)/(J*J-1)
                ar=-W[:,None]*Fr;arr=-W[:,None]*Frr-(K*W/R)[:,None]*Fr
                u=np.c_[1+eps*(ar@co),-eps*(ar@(si/J)),W+eps*(Fr@co)]
                v=np.c_[-eps*(a@((J-1/J)*si)),R*np.ones_like(K),-eps*(F@(J*si))]/R[:,None]
                uu=np.c_[eps*(arr@co),-eps*(arr@(si/J)),K*W/R+eps*(Frr@co)]
                uv=np.c_[-eps*(ar@((J-1/J)*si)),np.ones_like(K),-eps*(Fr@(J*si))]/R[:,None]
                vv=np.c_[-R-eps*(a@((J*J-1)*co)),-eps*(a@((J-1/J)*si)),-eps*(F@((J*J)*co))]/R[:,None]**2
                E=(u*u).sum(1);Fmix=(u*v).sum(1);Gq=(v*v).sum(1)
                nrm=np.cross(u,v);area=np.linalg.norm(nrm,axis=1);N=nrm/area[:,None]
                l=(uu*N).sum(1);m=(uv*N).sum(1);n=(vv*N).sum(1)
                H=(Gq*l-2*Fmix*m+E*n)/(2*area**2);Ga=(l*n-m*m)/area**2
                CS=max(CS,float(np.max(abs(H)+np.sqrt(np.maximum(0,H*H-Ga)))))
                emin=E/(1+W*W)-1;f0=Fmix/np.hypot(1,W);g0=Gq-1
                G=max(G,float(np.max(.5*(abs(emin+g0)+np.hypot(emin-g0,2*f0)))))
                amin=min(amin,float(np.min(area/np.hypot(1,W))))
            audit[str(eps)]=dict(G=G,C=CS,minimumAreaRatio=amin)
        return dict(sine=float(sine[0]),Cref=Cref,tPole=float(t0),highGain=False,
                    polarC=c0,physicalF3scale=polesc,finite=audit,
                    maxF=np.max(abs(F),axis=0).tolist(),maxFr=np.max(abs(Fr),axis=0).tolist(),
                    maxFrr=np.max(abs(Frr),axis=0).tolist(),endF=F[-1].tolist(),endFr=Fr[-1].tolist())

def main():
    results=[];field={}
    for case,L in enumerate([.60,.95,1.35,2.10]):
        d=Disk(L,88);v=2*qmc.Sobol(8,scramble=True,seed=17371+case).random_base2(11)-1
        v*=np.array([3.2,1.7,2.3,2.3,1.6,.92,2.2,1.5]);C0=[];sig=[]
        for batch in np.array_split(v,8):
            s,cc,*_=d.run(batch);sig.extend(s);C0.extend(cc)
        s=np.array(sig);c=np.array(C0)
        # Bisect adjacent opposite signs in parameter space, prioritizing small reference curvature.
        pos=np.where(s>0)[0];neg=np.where(s<0)[0]
        summary=dict(L=L,coarseN=88,pool=len(v),signCounts=[len(pos),len(neg)],minPoolC=float(c.min()),
                     minPoolSine=float(abs(s).min()),bracketBudget=24,coarseBisections=32,
                     checkN=440,refineN=1320,independentN=2640,returned=[])
        if not len(pos) or not len(neg):
            summary['status']='whole original pool had one sign'
        else:
            u=pos[np.argsort(c[pos])[:120]];w=neg[np.argsort(c[neg])[:120]]
            cost=np.log1p(c[u])[:,None]+np.log1p(c[w])[None,:]+.4*np.linalg.norm(v[u,None,:]-v[w[None,:],:],axis=2)
            idx=np.argsort(cost.ravel())[:24];i,j=np.unravel_index(idx,cost.shape)
            aa=v[u[i]].copy();bb=v[w[j]].copy()
            def bracket(d,A,B,n):
                a=A.copy();b=B.copy();sa=d.run(a)[0];sb=d.run(b)[0];ok=sa*sb<=0
                for _ in range(n):
                    m=.5*(a+b);sm=d.run(m)[0];lo=sm*sa>0
                    a[lo]=m[lo];sa[lo]=sm[lo];b[~lo]=m[~lo]
                return .5*(a+b),ok
            root,ok=bracket(d,aa,bb,32)
            check=Disk(L,440);sc,cc,*_=check.run(root)
            summary['maxCoarseSine']=float(np.max(abs(d.run(root)[0])))
            summary['check440SineRange']=[float(np.min(abs(sc))),float(np.max(abs(sc)))]
            choose=np.argsort(np.log1p(cc)+20*abs(sc))[:4]
            dense=Disk(L,1320);end=Disk(L,2640)
            ans,ok=bracket(dense,aa[choose],bb[choose],38)
            for j in range(len(choose)):
                row=end.run(ans[j],True);row['denseBracketed']=bool(ok[j]);row['refineSine']=float(dense.run(ans[j])[0][0])
                summary['returned'].append(row)
                field[f'case{case}_chosen{j}']=ans[j]
            summary['status']='full 24 coarse, four refine and independent audits'
        print('TRUE_PRESSURE_INVERSE '+json.dumps(summary,allow_nan=False),flush=True);results.append(summary)
    np.savez_compressed(OUT/'physical_profile_controls.npz',**field)
    (OUT/'full_scalar.json').write_text(json.dumps(results,allow_nan=False))
if __name__=='__main__':main()
