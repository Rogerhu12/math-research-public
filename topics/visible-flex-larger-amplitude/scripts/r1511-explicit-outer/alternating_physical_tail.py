"""Physical two-plateau flat tail and a positive, wide right shoulder.

Every terminal cut and discretization is reported. A fitted right line and a
left-propagated line are kept separate, including the genuine first-cell price
of a nonzero residual. Arrays and all controls are written as runtime artifacts.
"""
import json, math
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.special import expit, polygamma
from finite_price import finite_first_field

OUT=Path('impedance_native')
OUT.mkdir(exist_ok=True)
RB=.6;RIM=1.425;T=.6;WL=.18;aa=np.sqrt(18/5);A=7/5
MODES=np.array([2,3])
WORDS=[(.42,.91,.012,.78,.78,.8,1,.27),
       (.6,.91,.012,.78,.78,.8,1,.27),
       (.42,.99,.018,.63,.68,1.2,2,.46),
       (.6,.99,.018,.63,.68,1.2,2,.46)]

def step(t):
    t=np.asarray(t,float)
    x=np.clip(t,1e-7,1-1e-7)
    e=expit(-1/x+1/(1-x))
    return np.where(t<=0,0,np.where(t>=1,1,e)), np.where((t>0)&(t<1),e*(1-e)*(x**-2+(1-x)**-2),0.)

def matric(u,v,b):
    M=np.zeros(u.shape+(2,2))
    M[...,0,1]=u;M[...,1,0]=-v
    M[...,0,0]=b;M[...,1,1]=-b
    return M

def exptr(u,v,b):
    h=b*b-u*v;act=np.sqrt(np.abs(h))
    C=np.where(h<=0,np.cos(act),np.cosh(np.minimum(act,100)))
    S=np.where(h<=0,np.sinc(act/np.pi),np.sinh(np.minimum(act,100))/np.maximum(act,1e-25))
    S=np.where(act<1e-8,1+h/6,S)
    return C[...,None,None]*np.eye(2)+S[...,None,None]*matric(u,v,b)

class Tail:
    def __init__(self,rj,c,a,b,eta,N0):
        self.rj=rj;self.c=c;self.a=a;self.b=b;self.eta=eta;self.N0=N0
        self.H=np.log(RIM/rj)/((2+3*eta)*float(polygamma(1,N0)))
    def cell(self,n,j,ng):
        m=j*j;lm=m*(m-1);h=self.H/(self.N0+n)**2
        l=(2+3*self.eta)*h
        Y=np.log(self.rj)+(2+3*self.eta)*self.H*(float(polygamma(1,self.N0))-float(polygamma(1,self.N0+n)))
        kk=[1,h/self.a,h/self.a,self.b/h,self.b/h,.5]
        s=0.;trans=np.eye(2);parts=[]
        # The embedded full-height cut is at a physical cell boundary.
        for leg,scale in enumerate([self.eta,1,self.eta,1,self.eta]):
            wid=h*scale;dt=1/ng
            t=np.arange(ng)/ng
            logs=np.log(kk[leg:leg+2]);delta=logs[1]-logs[0]
            def data(p):
                u,v=step(p);lv=logs[0]+delta*u
                return lv,delta*v/wid
            def gen(p):
                lv,_=data(p);logp=lv+(2*m-1)*(s+wid*p)
                return wid*np.exp(-logp),wid*lm*np.exp(logp)
            u1,v1=gen(t+dt*(.5-1/np.sqrt(12)));u2,v2=gen(t+dt*(.5+1/np.sqrt(12)))
            u=dt*(u1+u2)/2;v=dt*(v1+v2)/2
            bb=-np.sqrt(3)*dt**2*(u2*v1-u1*v2)/12
            blocks=exptr(u,v,bb)
            ts=np.arange(ng+1)/ng;mat=[trans.copy()]
            for B in blocks:
                trans=B@trans;mat.append(trans.copy())
            lv,ky=data(ts);yy=s+wid*ts
            parts.append((Y+yy,lv,ky,yy,np.asarray(mat),blocks))
            s+=wid
        diag=np.diag([np.exp(m*l),2*np.exp((1-m)*l)])
        return diag@trans,parts

    def stable(self,j,n,ng,keep=12):
        m=j*j;lm=m*(m-1);tr=3-2*self.a*self.b*lm
        ev=4/(tr-np.sqrt(tr*tr-8))
        v=np.array([1.,(ev-1)/self.a]);v/=np.linalg.norm(v)
        lines={};gains={};data={};errors=[]
        Binf=np.array([[1,self.a],[-2*self.b*lm,2-2*self.a*self.b*lm]])
        for i in range(n-1,-1,-1):
            B,parts=self.cell(i,j,ng)
            if i<keep:data[i]=parts
            errors.append(float(np.linalg.norm(B-Binf)/np.linalg.norm(Binf)))
            h=self.H/(self.N0+i)**2;l=(2+3*self.eta)*h
            w=v*np.array([np.exp(-m*l),.5*np.exp((m-1)*l)])
            # Backward application of each determinant-one exponential avoids
            # inverting a potentially ill-conditioned entire-cell product.
            logs=0.
            for piece in reversed(parts):
                for Q in piece[5][::-1]:
                    w=np.array([Q[1,1]*w[0]-Q[0,1]*w[1],-Q[1,0]*w[0]+Q[0,0]*w[1]])
                nn=np.linalg.norm(w);logs+=np.log(nn);w/=nn
            scale=np.exp(logs);v=w
            lines[i]=v.copy();gains[i]=1/scale
        if v[0]<0:
            for i in lines:lines[i]*=-1
        return lines,gains,data,dict(j=j,depth=n,stepsPerLeg=ng,
                entranceLogSlope=float(m+lines[0][1]/lines[0][0]),
                terminalEigenvalue=ev,lastMatrixRelative=errors[0],firstMatrixRelative=errors[-1])

    def heights(self,j,result,amplitude,actual=None,count=12):
        m=j*j;line,gain,data,_=result
        norm=amplitude;arrays=[]
        for i in range(count):
            x=norm*line[i] if actual is None else actual
            for y,lw,kap,z,P,blocks in data[i]:
                v=np.einsum('nij,j->ni',P,x)
                f=np.exp(m*z)*v[:,0]
                fy=m*f+np.exp((1-m)*z-lw)*v[:,1]
                r=np.exp(y);w=self.c*2.**-i*np.exp(lw)
                fp=fy/r;fpp=kap*(m*f-fy)/r**2
                arrays.append(np.array([r,w,kap/r,f,fp,fpp]))
            norm*=gain[i]
            if actual is not None:
                actual=np.array([f[-1],fy[-1]-m*f[-1]])
        return np.concatenate(arrays,axis=1)

class Bridge:
    def __init__(self,qr,rj,c0,peak):
        self.qr=qr;self.c=c0;self.rj=rj;self.length=np.log(rj/RB);self.peak=peak
        def ode(x,y):return [y[1],2*aa*y[1]+(x*x-A)*y[0]]
        g=solve_ivp(ode,(T,-T),[1,qr],rtol=2e-13,atol=3e-15,dense_output=True,method='DOP853')
        assert g.success
        rho,vl=g.y[:,-1];self.rl=RB*rho;self.gamma=WL*np.exp(-2*aa*T)/vl
        def radial(y,xv):
            x,v=xv;rr=np.exp(y)
            return [rr/v,(2*aa*v+(x*x-A)*rr)*rr/v]
        self.dense=solve_ivp(radial,(0,.12),[T,qr],rtol=2e-13,atol=2e-15,dense_output=True,method='DOP853')
        assert self.dense.success
        f=np.exp(aa*T-T*T);g0=np.exp(aa*T-1.5*T*T)
        self.f=np.array([f,T*g0]);self.fy=np.array([f*(aa-2*T),g0*(1+T*(aa-3*T))])/qr

    def grid(self,y):
        y=np.asarray(y,float);t=y/self.length
        w0,vv=self.dense.sol(np.minimum(y,.12));r=np.exp(np.minimum(y,.12))
        lc=np.log(self.gamma)-2*aa*w0+np.log(vv)
        kc=(w0*w0-A)*r*r/(vv*vv)
        s,d=step((y-.011)/.085);d/=.085
        base=(1-s)*lc+s*np.log(self.c)
        k=(1-s)*kc+d*(np.log(self.c)-lc)
        bump=16*t*t*(1-t)**2
        db=32*t*(1-t)*(1-2*t)/self.length
        # All added fields vanish identically on both open hard collars.
        w,wd=step((t-.035)/.12);wr,wrd=step((.965-t)/.12)
        gate=w*wr
        gd=(wd*wr-w*wrd)/(.12*self.length)
        bumpd=db*gate+bump*gd;bump=bump*gate
        h=np.log(self.peak/self.c)
        lw=base+h*bump;k=k+h*bumpd
        x=2*t-1
        cols=[];dcols=[]
        for i in range(6):
            P=np.polynomial.Legendre.basis(i);cols.append(bump*P(x))
            dcols.append(bumpd*P(x)+2*bump*P.deriv()(x)/self.length)
        return lw,k,np.stack(cols,axis=-1),np.stack(dcols,axis=-1)

    def prep(self,n):
        self.n=n;dy=self.length/n;Y=np.linspace(0,self.length,2*n+1)
        self.geo=self.grid(Y);self.r=RB*np.exp(Y);self.dy=dy

    def angles(self,c):
        lw,kg,bs,ds=self.geo;ks=kg+ds@c;jj=np.array([4.,9.])
        y=np.zeros((2,7));y[:,0]=np.arctan2(self.fy,self.f)
        def rhs(z,ix):
            th=z[:,0];v=np.cos(th);t=np.sin(th);k=ks[ix]
            coeff=jj*v*v-v*t
            tang=k*coeff+v*t-t*t
            deriv=k*(-2*jj*v*t-v*v+t*t)+v*v-t*t-2*t*v
            return np.column_stack([tang,deriv[:,None]*z[:,1:]+coeff[:,None]*ds[ix,None,:]])
        for i in range(0,2*self.n,2):
            k1=rhs(y,i);k2=rhs(y+.5*self.dy*k1,i+1);k3=rhs(y+.5*self.dy*k2,i+1)
            k4=rhs(y+self.dy*k3,i+2)
            y+=self.dy*(k1+2*k2+2*k3+k4)/6
        return y

    def actual(self,c,n):
        yy=np.linspace(0.,self.length,n)
        geo=self.grid(yy);lw,k=geo[0]+geo[2]@c,geo[1]+geo[3]@c
        # Independent fine nonautonomous solve uses dense samples of the real
        # profile and its derivative; report the double-grid change separately.
        it=CubicSpline(yy,k)
        def ode(y,z):
            kk=float(it(y));f=z[:2];v=z[2:]
            return np.r_[v,kk*np.array([4,9])*f+(1-kk)*v]
        sol=solve_ivp(ode,(0.,self.length),np.r_[self.f,self.fy],t_eval=yy,rtol=8e-11,atol=1e-12,method='DOP853',max_step=self.length/120)
        assert sol.success
        r=RB*np.exp(yy);f=sol.y[:2];fy=sol.y[2:]
        return r,np.exp(lw),k/r,f,fy/r

def fit(bridge,targets,seed,budget):
    last=[None,None,None]
    def cache(c,deriv=False):
        if last[0] is None or not np.array_equal(c,last[0]):
            z=bridge.angles(c);t=z[:,0]-targets;sc=12.
            lw,k,B,K=bridge.geo
            w=np.exp(lw+B@c);ky=k+K@c;r=bridge.r
            mult=w/np.hypot(1,w)**3/r
            cur=ky*mult
            D=mult[:,None]*(K+ky[:,None]*B*(1-2*w*w)[:,None]/(1+w*w)[:,None])
            g=abs(cur)-3.15
            res=np.r_[sc*np.sin(t),.0015*np.maximum(0,g)[::8],.00025*c]
            jac=np.vstack([sc*np.cos(t)[:,None]*z[:,1:],
                 .0015*((g>0)*np.sign(cur))[:,None][::8]*D[::8],.00025*np.eye(6)])
            last[:]=[c.copy(),res,jac]
        return last[2] if deriv else last[1]
    return least_squares(cache,seed,jac=lambda c:cache(c,True),bounds=(-6.,6.),
                         max_nfev=budget,ftol=2e-11,gtol=2e-11,xtol=2e-11)

def matching(f,fy,target):
    a=np.stack([f,fy],1);b=np.stack([np.cos(target),np.sin(target)],1)
    return (a[:,0]*b[:,1]-a[:,1]*b[:,0])/np.linalg.norm(a,axis=1)

def main():
    summaries=[]
    for case,(qr,rj,c0,a,b,eta,N0,peak) in enumerate(WORDS):
        tail=Tail(rj,c0,a,b,eta,N0);bridge=Bridge(qr,rj,c0,peak)
        cuts=[];ref={}
        for depth,ng in [(12,12),(24,24),(48,48)]:
            for j in (2,3,4,6):
                result=tail.stable(j,depth,ng,keep=8 if depth==48 and j<=3 else 0)
                cuts.append(result[3])
                if depth==48 and j<=3:ref[j]=result
        targets=np.array([np.arctan(ref[j][3]['entranceLogSlope']) for j in (2,3)])
        bridge.prep(152)
        seeds=[np.zeros(6),np.array([0.,2.2,-1.2,1.1,-.5,.7]),
               np.array([.6,-2.1,.7,-1.2,.8,-.6]),np.array([1.2,1.8,1.5,-.6,.6,-.4])]
        attempts=[]
        for seed in seeds:
            fit1=fit(bridge,targets,seed,22)
            r,w,k,f,fp=bridge.actual(fit1.x,801)
            mis=matching(f[:,-1],r[-1]*fp[:,-1],targets)
            attempts.append((fit1.x,dict(nfev=int(fit1.nfev),status=int(fit1.status),
             actualSeamSin=mis.tolist(),referenceC=float(np.max(np.maximum(w/r/np.hypot(1,w),abs(k)*w/np.hypot(1,w)**3))))))
        chosen=min(range(len(seeds)),key=lambda i:(max(abs(v) for v in attempts[i][1]['actualSeamSin']),attempts[i][1]['referenceC']))
        co=attempts[chosen][0];r,w,k,ff,dff=bridge.actual(co,1801)
        # Keep the actual unaltered broad bridge controls. Use a separately
        # measured Jacobian correction to impose both projective lines.
        checks=[]
        for it in range(7):
            f0=ff[:,-1];fy0=dff[:,-1]*r[-1];mis=matching(f0,fy0,targets)
            checks.append(mis.tolist())
            if it==6:break
            step=2e-4;diff=[]
            for dc in np.eye(6)*step:
                A0=bridge.actual(co+dc,1801);A1=bridge.actual(co-dc,1801)
                diff.append((matching(A0[3][:,-1],r[-1]*A0[4][:,-1],targets)
                        -matching(A1[3][:,-1],r[-1]*A1[4][:,-1],targets))/(2*step))
            J=np.array(diff).T
            stepv=np.linalg.lstsq(J,-mis,rcond=1e-9)[0]
            stepv*=min(1.,.5/max(np.max(abs(stepv)),1e-14))
            for frac in (1.,.5,.25,.125,.0625,0.):
                test=co+frac*stepv
                cand=bridge.actual(test,1801)
                rm=matching(cand[3][:,-1],r[-1]*cand[4][:,-1],targets)
                if np.linalg.norm(rm)<=np.linalg.norm(mis)*(1+1e-13):
                    co=test;r,w,k,ff,dff=cand;break
        r,w,k,ff,dff=bridge.actual(co,3601)
        realvec=np.stack([ff[:,-1],r[-1]*dff[:,-1]-MODES**2*ff[:,-1]],axis=1)
        stable=[];direct=[]
        for i,j in enumerate([2,3]):
            mode=ref[j];amp=float(realvec[i]@mode[0][0])
            stable.append(tail.heights(j,mode,amp,count=8))
            direct.append(tail.heights(j,mode,amp,actual=realvec[i],count=1))
        def combine(arr):
            return arr[0][0],arr[0][1],arr[0][2],np.stack([x[3] for x in arr]),np.stack([x[4] for x in arr])
        rS,wS,kS,fs,fps=combine(stable);rF,wF,kF,fd,fpd=combine(direct)
        def measurements(r,w,k,f,fp):
            fs=k[None,:]*(MODES[:,None]**2*f/r[None,:]-fp)
            return dict(maxHeight=np.max(abs(f),axis=1).tolist(),maxFirst=np.max(abs(fp),axis=1).tolist(),
               maxSecond=np.max(abs(fs),axis=1).tolist(),
               referenceC=float(np.max(np.maximum(w/r/np.hypot(1,w),abs(k)*w/np.hypot(1,w)**3))),
               finite=[finite_first_field(r,w,k,f,fp,eps,nq=40) for eps in [-.11,-.035,.012,.035,.11]])
        z=dict(case=case,parameters=list(WORDS[case]),initialLeftRadius=bridge.rl,
          allTailCuts=cuts,fit=[x[1] for x in attempts],bestSeed=chosen,
          independentNewtonSeams=checks,independent3601Seam=matching(ff[:,-1],r[-1]*dff[:,-1],targets).tolist(),
          bridge=measurements(r,w,k,ff,dff),genuineFirstCell=measurements(rF,wF,kF,fd,fpd),
          projectedEightNaturalCells=measurements(rS,wS,kS,fs,fps))
        summaries.append(z)
        np.savez_compressed(OUT/('impedance_%d.npz'%case),controls=co,seedControls=np.array([x[0] for x in attempts]),
             bridgeRadius=r,bridgeSlope=w,bridgeHeight=ff,bridgeFirst=dff,
             tailRadius=rS,tailSlope=wS,tailHeight=fs,tailFirst=fps,
             firstRealRadius=rF,firstRealHeight=fd,firstRealFirst=fpd)
        (OUT/'complete.json').write_text(json.dumps(summaries,indent=2))
        print('IMPEDANCE_END '+json.dumps(z),flush=True)
    print('COMPLETE_IMPEDANCE_BUDGET '+str(len(summaries)),flush=True)
if __name__=='__main__':main()
