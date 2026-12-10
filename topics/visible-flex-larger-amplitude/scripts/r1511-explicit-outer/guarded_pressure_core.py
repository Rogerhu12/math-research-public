"""Physically extend the actual core slope before inverting pressure deeper in
the left disk. Use the reference curvatures and actual normalized derivatives
in the solve. Every candidate keeps a complete open core collar.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from scipy.stats import qmc
from regular_left_core import A,ex,rl,wleft,target,tr
import pressure_left_core as I
from pressure_left_core import step,anti,poleh
OUT=Path("guarded_pressure_native");OUT.mkdir(exist_ok=True)
def kappa(x):
    z=np.atleast_1d(x).astype(float);ans=np.zeros_like(z)
    m=z>=-.01
    if m.any():
        xx,v=ex.sol(z[m]);r=rl*np.exp(z[m])/.6
        kw=(xx**2-A)*r*r/(v*v)
        cut,_=step((z[m]+.010)/.007)
        ans[m]=cut*kw
    return ans
def anchor(x,y):
    k=kappa(x)[0]
    return [y[1],y[1]+k*(4*y[0]-y[1])]
class Guarded(I.Disk):
    def __init__(self,L,n):
        super().__init__(L,n);x=self.x
        raw=solve_ivp(anchor,(0,-.012),target[0],method="DOP853",rtol=2e-13,atol=2e-15,max_step=.0003,dense_output=True)
        assert raw.success
        f=np.empty_like(x);fx=f.copy()
        m=x>=-.012
        f[m],fx[m]=raw.sol(x[m])
        v,dx=raw.y[:,-1]
        fx[~m]=dx*np.exp(x[~m]+.012);f[~m]=v-dx+fx[~m]
        p=fx-4*f
        assert p.min()>0
        pb=np.log(p); dp=-3*fx/p-kappa(x)
        # Exact continuation from a physically constrained curvature germ.
        # The shallowest control is supported outside the fixed final collar.
        u=(x+L)/(.93*L)
        sw,ds=step((u-.08)/.77);ds/=(.77*.93*L)
        line=pb[0]+2*(x+L)-.7
        self.p0=(1-sw)*line+sw*pb
        self.d0=(1-sw)*2+sw*dp+ds*(pb-line)
        cross,cd=step((u-.08)/.65);B=[1-cross];Q=[-cd/(.65*.93*L)]
        for cent,rad in [(.20,.198),(.45,.31),(.66,.265),(.82,.175),(.52,.47),(.31,.30),(.78,.21)]:
            t=(u-cent)/rad;ix=abs(t)<1;v=1-t[ix]**2
            e=np.zeros_like(x);ed=e.copy();e[ix]=np.exp(1-1/v)
            ed[ix]=-2*t[ix]*e[ix]/(rad*.93*L*v*v)
            B.append(e);Q.append(ed)
        self.B=np.stack(B,1);self.Q=np.stack(Q,1)
    def snapshot(self,cc):
        c=np.atleast_2d(cc);x=self.x;r=self.r[:,None];h=self.h
        p=np.exp(self.p0[:,None]+self.B@c.T);dp=self.d0[:,None]+self.Q@c.T
        e4=np.exp(4*x)[:,None];f=e4*(I.G2+anti(p/e4,x))
        k=-(12*f/p+3+dp);lw=np.log(wleft)+anti(k,x)
        ta=-6*f[0]/p[0]-3;lpc=lw[0]-np.log(r[0,0])-ta
        sn=np.exp(lw-.5*np.logaddexp(0,2*lw))
        Kp=sn/r;Km=Kp*k*np.exp(-np.logaddexp(0,2*lw));C0=np.exp(np.clip(lpc,-100,100))
        Fpp2=-k*p/r**2;A2=-p[0]/(2*r[0,0]**2)
        # Exact analytic inner disk in the true independent variable r.
        rat=np.linspace(0.002,1,36,endpoint=False)[:,None]
        tp=rat*rat*ta;wp=lpc[None,:]+np.log(r[0,0]*rat)+tp
        nd=np.logaddexp(0,2*wp);Kp0=np.exp(wp-.5*nd)/(r[0,0]*rat)
        Km0=Kp0*(1+2*tp)*np.exp(-nd)
        pF2=2*A2*(1+2*tp)
        H,Hp=poleh(ta);v=H;vp=3*H+2*ta*Hp
        norm=np.hypot(v,vp);logs=np.log(norm)+3*np.log(r[0,0]);v=v/norm;vp=vp/norm
        vv=[v.copy()];vvx=[vp.copy()];ll=[logs.copy()]
        for j,hh in enumerate(h):
            ka,ke=k[2*j],k[2*j+2];km=(ka+4*k[2*j+1]+ke)/6;c4=hh*hh*(ke-ka)/12
            z=hh*(1-km)/2;d0=-9*c4-z;lo=9*hh*km-9*c4;up=hh+c4
            d=d0*d0+lo*up;s=np.sqrt(abs(d));re=d>=0
            g=np.maximum(0,z+np.where(re,s,0))
            ep=np.exp(np.minimum(0,z+np.where(re,s,0)-g));em=np.exp(np.minimum(0,z-np.where(re,s,0)-g));e=np.exp(np.minimum(0,z-g))
            ch=np.where(re,(ep+em)/2,e*np.cos(s))
            sh=np.where(re,(ep-em)/2,e*np.sin(s))/np.maximum(s,1e-14)
            sh=np.where(s<1e-7,e*(1+d/6),sh)
            V=ch*v+sh*(d0*v+up*vp);P=ch*vp+sh*(lo*v-d0*vp)
            norm=np.hypot(V,P);v=V/norm;vp=P/norm;logs=logs+g+np.log(norm)
            vv.append(v.copy());vvx.append(vp.copy());ll.append(logs.copy())
        sig=-tr[1,1]*v+tr[1,0]*vp
        end=target[1,0]*v+target[1,1]*vp
        V=np.array(vv);Vx=np.array(vvx);g=np.array(ll)-logs
        eamp=end*np.exp(np.clip(g,-38,38))
        Fpp3=eamp*k[::2]*(9*V-Vx)/r[::2]**2
        H,Hp=poleh(tp);sp=end*np.exp(np.clip(-logs,-38,38))
        Fpp30=sp*(r[0,0]*rat)*(1+2*tp)*(6*H-2*tp*Hp)
        ids=np.linspace(0,len(h),42,dtype=int);pids=np.arange(0,36,3)
        sr=np.r_[Kp0[pids],Kp[2*ids],Km0[pids],Km[2*ids],C0[None,:]]
        jet=np.r_[pF2[pids],Fpp2[2*ids],Fpp30[pids],Fpp3[ids]]
        cmax=np.maximum.reduce([C0,np.max(abs(Kp),axis=0),np.max(abs(Km),axis=0),
                                np.max(abs(Kp0),axis=0),np.max(abs(Km0),axis=0)])
        fmax=np.maximum.reduce([abs(2*A2),np.max(abs(Fpp2),axis=0),np.max(abs(Fpp3),axis=0),
                                np.max(abs(Fpp30),axis=0),np.max(abs(pF2),axis=0)])
        return sig,sr,jet,cmax,fmax
def rfun(d,c,price):
    pp=np.atleast_2d(c)
    ss,curv,jet,cm,fm=d.snapshot(pp)
    # Signed hinge controls all sampled meridian and parallel principal curvatures.
    hinges=lambda v,b:np.sign(v)*np.maximum(abs(v)-b,0)
    return np.vstack([8*ss,.16*hinges(curv,2.25),price*.0008*hinges(jet,120),.00015*pp.T])
def fit(d,cc,price):
    mem={}
    def eval(c):
        if 'c' not in mem or not np.array_equal(mem['c'],c):
            delta=2e-5;I8=np.eye(len(c))*delta
            mat=rfun(d,np.r_[c[None,:],c+I8,c-I8],price)
            mem.update(c=c.copy(),res=mat[:,0],jac=(mat[:,1:9]-mat[:,9:])/2/delta)
        return mem
    opt=least_squares(lambda c:eval(c)['res'],cc,jac=lambda c:eval(c)['jac'],bounds=(-5.5,5.5),max_nfev=38,
                      gtol=3e-9,xtol=3e-10,ftol=3e-10)
    return opt.x,int(opt.nfev)
def main():
    allrows=[];fields={}
    for case,L in enumerate([.65,1.0,1.55]):
        train=Guarded(L,84);coarse=Guarded(L,230);fine=Guarded(L,1100);truth=Guarded(L,3000)
        v=2*qmc.Sobol(8,scramble=True,seed=3794+case).random_base2(9)-1
        v*=np.array([2.4,1.1,1.6,1.8,1.5,1.3,1.3,1.1]);scores=[]
        for vv in np.array_split(v,8):
            ss,_,_,cm,fm=train.snapshot(vv);scores.extend(4*abs(ss)+.3*np.log1p(cm)+.045*np.log1p(fm))
        ids=[np.argmin(scores),np.argsort(scores)[12]]
        seeds=[np.zeros(8),v[ids[0]],v[ids[1]]]
        rows=[]
        for j,c0 in enumerate(seeds):
            for price in [.12,.50]:
                c,nfit=fit(train,c0,price)
                # Polish ONLY the actual mode-three transfer using resolved fourth-order propagation.
                pol=[]
                for _ in range(6):
                    h=1e-5;mat=np.r_[c[None,:],c+np.eye(8)*h,c-np.eye(8)*h]
                    sig=fine.snapshot(mat)[0];g=(sig[1:9]-sig[9:])/(2*h);err=sig[0]
                    pol.append(float(err))
                    if abs(err)<2e-12 or g@g<1e-17:break
                    dc=-err*g/(g@g);c+=dc/max(1,abs(dc).max()/.08)
                out=truth.snapshot(c)
                # The independently coded second-order propagator supplies an actual finite XYZ audit.
                physical=truth.run(c,full=True)
                row=dict(L=L,seed=j,jetWeight=price,nfev=nfit,polish=pol,sineFourth=float(out[0][0]),
                         CrefFull=float(out[3][0]),maxFrrBoth=float(out[4][0]),independentPhysical=physical)
                rows.append(row);fields[f'L{case}_seed{j}_price{price}']=c
        rec=dict(L=L,originalPool=len(v),originalFits=6,fitLimit=38,bulkGrids=[84,1100,3000],rows=rows)
        print('GUARDED_PRESSURE '+json.dumps(rec,allow_nan=False),flush=True);allrows.append(rec)
    np.savez_compressed(OUT/'all_controls.npz',**fields)
    (OUT/'all_returns.json').write_text(json.dumps(allrows,allow_nan=False))
if __name__=='__main__':main()
