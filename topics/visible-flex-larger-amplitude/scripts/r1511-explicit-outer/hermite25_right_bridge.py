"""Join the unscaled Hermite 2/5 core to a complete positive flat end.

A fixed terminal entrance amplitude and a natural Cauchy direction are
targeted for each actual height. The finite Cartesian first fields, tube
curvature necessities and connector derivatives are independently audited.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.special import polygamma
from alternating_physical_tail import exptr, step

OUT = Path("hermite25_native")
OUT.mkdir(exist_ok=True)
ORDER = np.array([2., 5.])
M = ORDER**2
AA = np.sqrt(10/21)
A = 13/21
T = .75
WL = 1/np.sqrt(15.)
WORDS = [
    (1.52, 2.22, .035, 4., .10, 1.25, 4),
    (1.74, 2.65, .048, 5., .08, 1.15, 4),
    (1.60, 2.55, .030, 3., .145, 1.60, 5),
    (2.02, 3.05, .065, 6., .075, 1.35, 5),
]

def radius_ode(x, u):
    return [u[1], 2*AA*u[1]+(x*x-A)*u[0]]

def integ(fun, a, b, u, **kwargs):
    ans=solve_ivp(fun,(a,b),u,method='DOP853',rtol=4e-12,atol=2e-14,**kwargs)
    if not ans.success:
        raise RuntimeError(ans.message)
    return ans

class Core:
    def __init__(self):
        minus=integ(radius_ode,0.,-T,[1.,1.],dense_output=True)
        plus=integ(radius_ode,0.,T+.45,[1.,1.],dense_output=True)
        self.minus=minus.sol
        self.plus=plus.sol
        self.scale=1/self.plus(T)[0]
        self.gamma=WL*np.exp(-2*AA*T)/self.minus(-T)[1]
        self.join=self.data(np.array([T]))

    def data(self, x):
        x=np.asarray(x)
        r,v=self.plus(np.maximum(x,0.))
        if np.any(x<0):
            r[x<0],v[x<0]=self.minus(x[x<0])
        w=self.gamma*np.exp(-2*AA*x)*v
        k=(x*x-A)*r/(v*v*self.scale)
        f2=np.exp(AA*x-x*x)
        e5=np.exp(AA*x-2.5*x*x)
        f=np.stack([f2,x*e5])
        fp=np.stack([f2*(AA-2*x),e5*(1+x*(AA-5*x))])/(self.scale*v)
        return self.scale*r,w,k,f,fp

class End:
    def __init__(self, word):
        self.rj,self.rim,self.c,self.a,self.b,self.eta,self.power=word
        self.h0=np.log(self.rim/self.rj)/((2+3*self.eta)*float(polygamma(1,1)))
        self.cache={}

    def tr(self, n, j, count):
        key=(n,j,count)
        if key in self.cache:
            return self.cache[key]
        m=j*j
        lm=m*(m-1)
        h=self.h0/(1+n)**2
        ratio=.5*((1+n)/(2+n))**self.power
        start=np.log(self.rim)-(2+3*self.eta)*self.h0*float(polygamma(1,1+n))
        levels=[1.,h/self.a,h/self.a,self.b/h,self.b/h,ratio]
        scale=self.c*2.**-n*(1+n)**(-self.power)
        out=[]
        s=0.
        for i,frac in enumerate([self.eta,1.,self.eta,1.,self.eta]):
            width=h*frac
            loglow=np.log(levels[i])
            delta=np.log(levels[i+1])-loglow
            u=np.arange(count)/count
            def sample(t):
                q,dq=step(t)
                return loglow+delta*q,delta*dq/width
            def gen(t):
                v,_=sample(t)
                p=np.exp(v+(2*m-1)*(s+width*t))
                return width/p, lm*width*p
            u1,v1=gen(u+(.5-1/np.sqrt(12))/count)
            u2,v2=gen(u+(.5+1/np.sqrt(12))/count)
            coef=-np.sqrt(3)*(u2*v1-u1*v2)/(12*count**2)
            B=exptr((u1+u2)/(2*count),(v1+v2)/(2*count),coef)
            pts=np.arange(count+1)/count
            l,ky=sample(pts);z=s+width*pts;r=np.exp(start+z)
            out.append((B,r,scale*np.exp(l),ky/r,l,z))
            s+=width
        self.cache[key]=(out,s,ratio)
        return self.cache[key]

    def stable(self,j,depth,steps):
        m=j*j
        trace=3.-2*self.a*self.b*m*(m-1)
        ev=4/(trace-np.sqrt(trace**2-8))
        v=np.array([1.,(ev-1)/self.a])
        v/=np.linalg.norm(v)
        lines=[None]*depth
        gains=np.zeros(depth)
        for n in reversed(range(depth)):
            parts,s,ratio=self.tr(n,j,steps)
            w=v*np.array([np.exp(-m*s),ratio*np.exp((m-1)*s)])
            lg=0.
            for leg in reversed(parts):
                for B in leg[0][::-1]:
                    w=np.array([B[1,1]*w[0]-B[0,1]*w[1],B[0,0]*w[1]-B[1,0]*w[0]])
                norm=np.linalg.norm(w);w/=norm;lg+=np.log(norm)
            lines[n]=w.copy();gains[n]=np.exp(-lg);v=w
        if v[0]<0:
            lines=[-p for p in lines]
        return lines,gains

    def field(self,j,mode,amplitude,steps,cells,real=None):
        lines,gains=mode;m=j*j;res=[]
        for n in range(cells):
            v=amplitude*lines[n] if real is None else real.copy()
            parts,s,ratio=self.tr(n,j,steps)
            for B,r,w,k,lv,z in parts:
                states=[v.copy()]
                for b in B:
                    v=b@v;states.append(v.copy())
                states=np.asarray(states)
                f=np.exp(m*z)*states[:,0]
                fy=m*f+np.exp((1-m)*z-lv)*states[:,1]
                res.append(np.stack([r,w,k,f,fy/r]))
            amplitude*=gains[n]
            if real is not None:
                real=v*np.array([np.exp(m*s),np.exp((1-m)*s)/ratio])
        return np.concatenate(res,axis=1)

def groups(a,b):
    return (*a[:3],np.stack([a[3],b[3]]),np.stack([a[4],b[4]]))

class Bridge:
    def __init__(self,core,end):
        self.ncoef=10
        self.length=np.log(end.rj)
        self.core=core;self.end=end
        r,w,k,f,fp=core.join
        self.f=f[:,0];self.fy=fp[:,0]
        self.z0=np.stack([self.f,self.fy],axis=-1)
        self.rad=integ(lambda y,u:[np.exp(y)/(core.scale*u[1]),
            (2*AA*u[1]+(u[0]**2-A)*np.exp(y)/core.scale)*np.exp(y)/(core.scale*u[1])],
            0.,.11,[T,core.plus(T)[1]],dense_output=True).sol

    def profile(self,y):
        y=np.asarray(y)
        yy=np.minimum(y,.108)
        x,v=self.rad(yy)
        r=np.exp(yy)
        lc=np.log(self.core.gamma)-2*AA*x+np.log(v)
        kc=(x*x-A)*r*r/(self.core.scale*v)**2
        t=y/self.length
        zz,dz=step((t-.04)/.07)
        dz/=.07*self.length
        base=(1-zz)*lc+zz*np.log(self.end.c)
        kk=(1-zz)*kc+dz*(np.log(self.end.c)-lc)
        left,dl=step((t-.025)/.12)
        right,dr=step((.975-t)/.12)
        win=left*right
        wd=(dl*right-left*dr)/(.12*self.length)
        b=[];db=[]
        for j in range(self.ncoef):
            p=np.polynomial.Chebyshev.basis(j)
            b.append(win*p(2*t-1))
            db.append(wd*p(2*t-1)+win*p.deriv()(2*t-1)*2/self.length)
        return base,kk,np.stack(b,axis=-1),np.stack(db,axis=-1)

    def outward(self,co,n=1601):
        ys=np.linspace(0,self.length,n)
        base,kk,b,db=self.profile(ys)
        w=np.exp(base+b@co);k=kk+db@co;ki=CubicSpline(ys,k)
        def ode(y,x):
            h=ki(y)
            return np.r_[x[2:],M*h*x[:2]+(1-h)*x[2:]]
        sol=integ(ode,0.,self.length,np.r_[self.f,self.fy],t_eval=ys,max_step=self.length/100)
        r=np.exp(ys)
        return r,w,k/r,sol.y[:2],sol.y[2:]/r

    def prepare(self,n):
        self.n=n
        self.geo=self.profile(np.linspace(0,self.length,4*n+1))

    def march(self,c,start,backwards):
        n=self.n;h=self.length/(2*n)*(-1 if backwards else 1)
        base,kk,b,db=self.geo
        k=kk+db@c
        # z columns are angle, log Euclidean state norm and their derivatives.
        z=np.zeros((2,2,self.ncoef+1))
        z[:,0,0]=np.arctan2(start[:,1],start[:,0])
        z[:,1,0]=np.log(np.linalg.norm(start,axis=1))
        def rhs(z,i):
            th=z[:,0,0];a=np.cos(th);v=np.sin(th);kv=k[i]
            g=M*a*a-v*a
            ga=-2*M*a*v-a*a+v*v
            gg=M*a*v-v*v
            gga=M*(a*a-v*v)-2*a*v
            rate=kv*g+a*v-v*v
            dth=kv*ga+a*a-v*v-2*a*v
            lrate=kv*gg+a*v+v*v
            dlth=kv*gga+a*a-v*v+2*a*v
            out=np.empty_like(z)
            out[:,0,0]=rate;out[:,1,0]=lrate
            out[:,0,1:]=dth[:,None]*z[:,0,1:]+g[:,None]*db[i]
            out[:,1,1:]=dlth[:,None]*z[:,0,1:]+gg[:,None]*db[i]
            return out
        i=4*n if backwards else 0;stepi=-1 if backwards else 1
        for ix in range(n):
            a=rhs(z,i);b1=rhs(z+h*a/2,i+stepi)
            c1=rhs(z+h*b1/2,i+stepi);d=rhs(z+h*c1,i+2*stepi)
            z+=h*(a+2*b1+2*c1+d)/6;i+=2*stepi
        return z

    def fit(self,start,target,budget):
        saved={}
        def calc(c):
            if np.array_equal(c,saved.get('c')):
                return saved['val']
            a=self.march(c,self.z0,False)
            b=self.march(c,target,True)
            z=a-b
            ang=z[:,0,0];log=z[:,1,0]
            re=np.r_[np.sin(ang),.35*log,.006*c]
            ja=np.vstack([np.cos(ang)[:,None]*z[:,0,1:],.35*z[:,1,1:],.006*np.eye(self.ncoef)])
            saved.update(c=c.copy(),val=(re,ja))
            return re,ja
        return least_squares(lambda c:calc(c)[0],start,jac=lambda c:calc(c)[1],
               bounds=(-2.8,2.8),max_nfev=budget,ftol=1e-10,xtol=1e-10,gtol=1e-10)

def price(data,epsilon,weights,nq=60):
    r,w,k,f,fp=data
    q=2*np.pi*np.arange(nq)/nq
    er=np.stack([np.cos(q),np.sin(q),np.zeros(nq)],axis=-1)[None]
    et=np.stack([-np.sin(q),np.cos(q),np.zeros(nq)],axis=-1)[None]
    ez=np.array([0.,0.,1.])
    shape=(len(r),nq,3)
    xr=np.broadcast_to(er,shape).copy()+w[:,None,None]*ez
    xq=r[:,None,None]*et
    xrr=w[:,None,None]*k[:,None,None]*ez+np.zeros(shape)
    xrq=np.broadcast_to(et,shape).copy()
    xqq=-r[:,None,None]*er
    delta=np.zeros(shape)
    for i,j in enumerate(ORDER):
        a=w*(r*fp[i]-j*j*f[i])/(j*j-1)
        ap=-w*fp[i];fpp=k*(j*j*f[i]/r-fp[i])
        app=-w*k*fp[i]-w*fpp
        sc=epsilon*weights[i]
        co=sc*np.cos(j*q-(np.pi/2 if i else 0))[None,:,None]
        si=sc*np.sin(j*q-(np.pi/2 if i else 0))[None,:,None]
        def col(arr):
            return arr[:,None,None]
        delta+=col(a)*co*er-col(a)*si*et/j+col(f[i])*co*ez
        xr+=col(ap)*co*er-col(ap)*si*et/j+col(fp[i])*co*ez
        xq-=col((j-1/j)*a)*si*er+col(j*f[i])*si*ez
        xrr+=col(app)*co*er-col(app)*si*et/j+col(fpp)*co*ez
        xrq-=col((j-1/j)*ap)*si*er+col(j*fp[i])*si*ez
        xqq-=col((j*j-1)*a)*co*er+col((j-1/j)*a)*si*et+col(j*j*f[i])*co*ez
    def dot(a,b):
        return np.einsum('ijk,ijk->ij',a,b)
    E=dot(xr,xr);F=dot(xr,xq);G=dot(xq,xq)
    normal=np.cross(xr,xq);area=np.linalg.norm(normal,axis=-1);normal/=area[...,None]
    e=dot(normal,xrr);b=dot(normal,xrq);g=dot(normal,xqq)
    tr=(G*e-2*F*b+E*g)/area**2
    K=(e*g-b*b)/area**2
    cur=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*K)))
    ini=1+w*w;gram=[float(np.max(abs(E/ini[:,None]-1))),
         float(np.max(abs(F/(r*np.sqrt(ini))[:,None]))),float(np.max(abs(G/(r*r)[:,None]-1)))]
    return dict(epsilon=epsilon,weights=list(weights),gram=gram,C=float(cur.max()),
                areaMin=float(area.min()),maxAbsMaterialDisplacement=float(np.linalg.norm(delta,axis=-1).max()))

def measure(data):
    r,w,k,f,fp=data
    psi=k*(M[:,None]*f/r-fp)
    cref=np.maximum(abs(w*k)/(1+w*w)**1.5,w/(r*np.hypot(1,w)))
    return dict(maxHeight=np.max(abs(f),axis=1).tolist(),maxSlope=np.max(abs(fp),axis=1).tolist(),
          maxSecond=np.max(abs(psi),axis=1).tolist(),referenceC=float(cref.max()),
          finite=[price(data,e,mul) for e,mul in [(0.,(1,1)),(.025,(1,0)),(.025,(0,1)),
                    (.025,(1,1)),(-.025,(1,1)),(.08,(1,1)),(-.08,(1,1))]])

def metrics(v,target):
    a=np.arctan2(v[:,1],v[:,0])
    b=np.arctan2(target[:,1],target[:,0])
    return np.r_[np.sin(a-b),np.log(np.linalg.norm(v,axis=1)/np.linalg.norm(target,axis=1))]

def main():
    core=Core()
    coredata=core.data(np.linspace(-T,T,801))
    rows=[]
    for idx,word in enumerate(WORDS):
        end=End(word);bridge=Bridge(core,end);bridge.prepare(90)
        cuts=[];modes=[]
        for j in ORDER.astype(int):
            for depth,steps in [(12,28),(24,44),(48,72)]:
                md=end.stable(j,depth,steps)
                cuts.append([int(j),depth,steps,float(j*j+md[0][0][1]/md[0][0][0])])
            modes.append(md)
        unit=[]
        for j,md in zip(ORDER.astype(int),modes):
            unit.append(end.field(j,md,1.,72,12))
        # Exact two independent budgets are allocated to the physical height
        # Hessian. The entrance scale comes from its whole twelve-cell price.
        amps=[]
        for j,v in zip(ORDER,unit):
            psi=v[2]*(j*j*v[3]/v[0]-v[4])
            bound=max(np.max(abs(psi)),np.max(abs(v[4]/v[0])),np.max(abs(j*j*v[3]/v[0]**2)))
            amps.append(4./bound)
        target=np.stack([amp*np.array([line[0][0][0],j*j*line[0][0][0]+line[0][0][1]])
                         for amp,line,j in zip(amps,modes,ORDER)])
        seeds=[np.zeros(10),np.array([.8,-1.,1.0,-.42,.26,-.16,.04,.12,-.12,.12]),
               np.array([-.6,.44,-.26,1.1,-.72,.60,-.27,.2,-.31,.22])]
        fits=[];coefs=[]
        for seed in seeds:
            fit=bridge.fit(seed,target,40)
            coefs.append(fit.x.copy())
            dat=bridge.outward(fit.x)
            v=np.column_stack([dat[3][:,-1],dat[0][-1]*dat[4][:,-1]])
            g=metrics(v,target)
            fits.append(dict(nfev=fit.nfev,status=fit.status,actualResidual=g.tolist(),
                        maxScaledResidual=float(max(abs(g)*np.array([1.,1.,.35,.35])))))
        ii=min(range(len(fits)),key=lambda i:fits[i]['maxScaledResidual'])
        ctrl=coefs[ii].copy();hist=[]
        def eval4(x):
            d=bridge.outward(x,2101)
            return metrics(np.column_stack([d[3][:,-1],d[0][-1]*d[4][:,-1]]),target)
        wt=np.array([1.,1.,.35,.35])
        for it in range(8):
            g=eval4(ctrl);hist.append(g.tolist())
            if it==7:break
            h=8e-5;J=np.stack([(eval4(ctrl+e)-eval4(ctrl-e))/(2*h) for e in np.eye(10)*h],axis=1)
            inc=np.linalg.lstsq(wt[:,None]*J,-wt*g,rcond=2e-7)[0]
            inc*=min(1.,.4/max(1e-14,np.max(abs(inc))))
            best=np.linalg.norm(wt*g)
            for alpha in [1.,.5,.25,.125,.0625]:
                cand=ctrl+alpha*inc
                if max(abs(cand))<=3. and np.linalg.norm(wt*eval4(cand))<best:
                    ctrl=cand;break
        dat=bridge.outward(ctrl,4101)
        v=np.column_stack([dat[3][:,-1],dat[0][-1]*dat[4][:,-1]])
        real=[];natural=[]
        for i,j in enumerate(ORDER.astype(int)):
            x=v[i].copy();x[1]-=j*j*x[0]
            md=modes[i]
            real.append(end.field(j,md,float(x@md[0][0]),72,1,real=x))
            natural.append(end.field(j,md,float(x@md[0][0]),72,12))
        row=dict(case=idx,word=list(word),core=measure(coredata),coreInitialState=bridge.z0.tolist(),
            leftRadius=float(coredata[0][0]),leftSlope=float(coredata[1][0]),targetAmp=amps,
            targetState=target.tolist(),terminalCutDirections=cuts,fit=fits,chosen=ii,
            polish=hist,fine4101=metrics(v,target).tolist(),bridge=measure(dat),
            genuineFirstCell=measure(groups(*real)),projectedTwelve=measure(groups(*natural)))
        rows.append(row)
        np.savez_compressed(OUT/f'case{idx}.npz',controls=ctrl,allSeedControls=coefs,coreR=coredata[0],
            coreF=coredata[3],coreFr=coredata[4],r=dat[0],w=dat[1],f=dat[3],fp=dat[4],
            first=np.stack(real),projected=np.stack(natural))
        (OUT/'complete.json').write_text(json.dumps(rows,allow_nan=False))
        print('HERMITE25_JOIN '+json.dumps(row,allow_nan=False),flush=True)
    print('FULL_BUDGET_END '+str(len(rows)),flush=True)

if __name__=='__main__':
    main()
