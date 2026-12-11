"""Fit a common radial metric on two mirrored shoulders of exact saddle disks."""
import json
import os
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as P
from scipy.optimize import minimize


R = .60
TAU = .173
ETA = 2.5
DELTA = .045
HERMITE = [
    P([1,0,0,-10,15,-6]), P([0,1,0,-6,8,-3]), P([0,0,.5,-1.5,1.5,-.5]),
    P([0,0,0,10,-15,6]), P([0,0,0,-4,7,-3]), P([0,0,0,.5,-1,.5]),
]
AXIS = np.array([1.,1.,ETA])


def hard_values(a, H, W, nq):
    # All q derivatives are evaluated from one analytic physical rim map.
    # The dense reference grid contains every tested material angle.
    n=3072
    if n%nq:
        raise ValueError('evaluation grid is not a subset of the physical rim grid')
    q=2*np.pi*np.arange(n)/n
    c,s=np.cos(q),np.sin(q)
    b=-1/a
    x,y=R*c,R*s
    def coordinate(x,k):
        t=np.sqrt(1+k*k)
        u=np.sqrt(1-(t*x)**2)
        return .5*(x*u+np.arcsin(t*x)/t),u
    X,sx=coordinate(x,a)
    Y,sy=coordinate(y,b)
    v=np.array([np.stack([X,Y,H+(a*x*x+b*y*y)/2],axis=-1),
                W*np.stack([sx*c,sy*s,R*(a*c*c+b*s*s)],axis=-1),
                W*W*np.stack([-(1+a*a)*x*c*c/sx,-(1+b*b)*y*s*s/sy,a*c*c+b*s*s],axis=-1)])
    freq=np.fft.fftfreq(n,d=1/n)[None,:,None]
    spec=np.fft.fft(v,axis=1)
    return [np.fft.ifft(spec*(1j*freq)**j,axis=1).real[:,::n//nq,:] for j in range(3)]


def frame(key,j,q):
    n=2*j
    eq=np.stack([-np.sin(q),np.cos(q),np.zeros_like(q)],axis=-1)
    er=np.stack([np.cos(q),np.sin(q),np.zeros_like(q)],axis=-1)
    ez=np.zeros_like(er)
    ez[:,2]=1
    if key=='z':
        return [ez*(n**d*np.cos(n*q+d*np.pi/2))[:,None] for d in range(3)]
    isr=key=='r'
    e,ep=(er,eq) if isr else (eq,-er)
    scalar=np.cos(n*q) if isr else np.sin(n*q)
    sp=-n*np.sin(n*q) if isr else n*np.cos(n*q)
    return [e*scalar[:,None], e*sp[:,None]+ep*scalar[:,None],
            -(1+n*n)*e*scalar[:,None]+2*ep*sp[:,None]]


DIFF=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]


class Shoulder:
    def __init__(self,H,W,Req,vel,nj,nb,ns,nq,times):
        self.H,self.W,self.Req,self.vel=H,W,Req,vel
        self.times=np.asarray(times)
        self.clock=np.column_stack([np.ones_like(self.times),self.times,
                                    self.times*(1-self.times)])[:,:min(3,len(times))]
        self.ns,self.nq=ns,nq
        s=np.linspace(0,1,ns)
        q=2*np.pi*np.arange(nq)/nq
        self.radial=np.broadcast_to(s[:,None],(ns,nq)).reshape(-1)
        self.nxy=ns*nq
        self.base=[]
        tip=[Req*frame('r',0,q)[d] for d in range(3)]
        ztip=np.zeros((nq,3))
        ztip[:,2]=-vel
        for tt in times:
            rim=hard_values(np.exp(DELTA*tt),H,W,nq)
            out=[]
            for ds,dq in DIFF:
                hj=np.array([p.deriv(ds)(s) for p in HERMITE])
                v=np.einsum('is,iqc->sqc',hj[:3],rim[dq])
                v+=hj[3,:,None,None]*tip[dq][None]
                v+=hj[5,:,None,None]*(-vel*vel/Req**2)*tip[dq][None]
                if dq==0:
                    v+=hj[4,:,None,None]*ztip[None]
                out.append(v.reshape(-1,3))
            self.base.append(out)
        self.base=np.swapaxes(np.asarray(self.base),0,1)
        self.keys=[]
        blocks=[[] for _ in DIFF]
        X=P([0,1])
        bubble=64*X**3*(1-X)**3
        cheb=[P([1]),2*X-1]
        for _ in range(2,nb):
            cheb.append(2*(2*X-1)*cheb[-1]-cheb[-2])
        for component in ('r','t','z'):
            polynomials=[('bubble'+str(i),bubble*cheb[i]) for i in range(nb)]
            if component=='z':
                polynomials.append(('eqSlope',2*HERMITE[4]))
            else:
                polynomials.extend([('eqValue',HERMITE[3]),('eqSecond',4*HERMITE[5])])
            for j in range(int(component=='t'),nj+1):
                f=frame(component,j,q)
                for label,poly in polynomials:
                    self.keys.append((component,j,label))
                    for k,(ds,dq) in enumerate(DIFF):
                        blocks[k].append((poly.deriv(ds)(s)[:,None,None]*f[dq][None]).reshape(-1,3))
        self.B=[np.ascontiguousarray(np.stack(b,axis=-1).reshape(3*self.nxy,-1)) for b in blocks]
        self.nvar=len(self.keys)
        self.reg=np.array([(1+.035*(2*j)**2) for component,j,label in self.keys])

    def positions(self,c):
        c=self.clock@c
        return [v+(c@b.T).reshape(len(c),self.nxy,3) for v,b in zip(self.base,self.B)]

    def deviations(self,v):
        v=v.reshape(-1,self.ns,self.nq)
        return (v-v.mean(axis=(0,2),keepdims=True)).reshape(-1,self.nxy)

    def loss(self,coef,guard,regular,report=False):
        c=coef.reshape(self.clock.shape[1],self.nvar)
        X,S,T,SS,ST,TT=self.positions(c)
        dot=lambda a,b:np.sum(a*b,axis=-1)
        num=S.shape[0]*self.nxy
        E=dot(S,S)/self.W**2
        F=dot(S,T)/(self.W*R)
        G=dot(T,T)/R**2
        e,f,g=self.deviations(E),F,self.deviations(G)
        sumloss=0.
        def cost(x,weight=1.):
            nonlocal sumloss
            sumloss+=weight*np.sum(x*x)
            return 2*weight*x
        de=self.deviations(cost(e))/self.W**2
        df=cost(f,2)/(self.W*R)
        dg=self.deviations(cost(g))/R**2
        gs=2*de[:,:,None]*S+df[:,:,None]*T
        gt=2*dg[:,:,None]*T+df[:,:,None]*S
        gx=np.zeros_like(X)
        gss=np.zeros_like(X)
        gst=np.zeros_like(X)
        gtt=np.zeros_like(X)
        cr=np.cross(S,T)
        area=np.sqrt(dot(cr,cr))
        den=np.maximum(1e-14,area)
        N=cr/den[:,:,None]
        gn=np.zeros_like(N)
        rr=dot(X,X)
        d=cost(np.maximum(0,rr-.885**2),3*guard)
        gx+=2*d[:,:,None]*X
        d=cost(np.maximum(0,.025*(1-self.radial)[None]-X[:,:,2]),3*guard)
        gx[:,:,2]-=d
        support=dot(X,N*AXIS)-TAU*dot(N,N*AXIS)
        d=cost(np.maximum(-support,0.),3*guard)
        gx-=d[:,:,None]*(N*AXIS)
        gn+=d[:,:,None]*((2*TAU*N-X)*AXIS)
        curvature_dirs=8 if report else 4
        directional=0.
        for angle in np.pi*np.arange(curvature_dirs)/curvature_dirs:
            u,v=np.cos(angle)/self.W,np.sin(angle)/R
            tangent=u*S+v*T
            second=u*u*SS+2*u*v*ST+v*v*TT
            b=dot(second,N)
            metric=dot(tangent,tangent)
            directional=max(directional,float(np.max(abs(b)/np.maximum(metric,1e-14))))
            d=cost(np.maximum(0,abs(b)-5.62*metric),.022*guard/curvature_dirs)
            h=(d*np.sign(b))[:,:,None]
            gn+=h*second
            gss+=u*u*h*N
            gst+=2*u*v*h*N
            gtt+=v*v*h*N
            gs-=11.24*u*d[:,:,None]*tangent
            gt-=11.24*v*d[:,:,None]*tangent
        gc=(gn-dot(gn,N)[:,:,None]*N)/den[:,:,None]
        d=cost(np.maximum(0,.48-area/(self.W*R)),.45*guard)/(self.W*R)
        gc-=d[:,:,None]*N
        gs+=np.cross(T,gc)
        gt+=np.cross(gc,S)
        grad_t=np.zeros((len(X),self.nvar))
        for delta,basis in zip((gx,gs,gt,gss,gst,gtt),self.B):
            grad_t+=delta.reshape(len(X),-1)@basis
        grad=(self.clock.T@grad_t)/num+2*regular*c*self.reg**2
        val=sumloss/num+regular*np.sum((c*self.reg)**2)
        if not report:
            return val,grad.reshape(-1)
        Etarget=E.reshape(-1,self.ns,self.nq).mean(axis=(0,2))
        Gtarget=G.reshape(-1,self.ns,self.nq).mean(axis=(0,2))
        sr=lambda z:z.reshape(-1,self.ns,self.nq)
        metric_err=np.maximum.reduce([abs(sr(e))/np.maximum(Etarget[None,:,None],1e-10),
               abs(sr(g))/np.maximum(Gtarget[None,:,None],1e-10),
               abs(sr(f))/np.maximum(np.sqrt(Etarget*Gtarget)[None,:,None],1e-10)])
        # Compare every sampled physical phase to the actual initial map,
        # including its residual angular dependence at the same material label.
        fixed_peak=0.
        if len(X)>1:
            angles=np.linspace(0,np.pi/2,len(X))
            if not np.allclose(self.times,np.sin(2*angles)**2):
                raise ValueError('physical pose clock and Fourier angles differ')
            EE,FF,GG=map(sr,(E,F,G))
            for it,theta in enumerate(angles):
                qshift=int(round(theta*self.nq/(2*np.pi)))
                if abs(qshift-theta*self.nq/(2*np.pi))>1e-8:
                    raise ValueError('material phase requires exact angular shift')
                errors=(abs(np.roll(EE[it],-qshift,axis=1)-EE[0])/np.maximum(EE[0],1e-12),
                        abs(np.roll(GG[it],-qshift,axis=1)-GG[0])/np.maximum(GG[0],1e-12),
                        abs(np.roll(FF[it],-qshift,axis=1)-FF[0])/np.sqrt(np.maximum(EE[0]*GG[0],1e-12)))
                fixed_peak=max(fixed_peak,max(float(v.max()) for v in errors))
        b11,b12,b22=[dot(z,N) for z in (SS,ST,TT)]
        H=(b11*dot(T,T)-2*b12*dot(S,T)+b22*dot(S,S))/(2*den**2)
        K=(b11*b22-b12*b12)/den**2
        principal=abs(H)+np.sqrt(np.maximum(0,H*H-K))
        return dict(value=float(val),actual_initial_gram_on_phase_grid=fixed_peak,gram=float(metric_err.max()),gram_rms=float(np.sqrt(np.mean(metric_err**2))),
                    principal=float(principal.max()),directional=directional,
                    support=float(support.min()),area_ratio=float(np.min(area/(self.W*R))),
                    shoulder_diameter=float(2*np.sqrt(rr.max())),waist_radius_min=float(np.min(np.linalg.norm(X.reshape(len(X),self.ns,self.nq,3)[:,-1,:,:2],axis=-1))),
                    upper_min=float(X[:,:,2].min()),grid=[len(X),self.ns,self.nq],coefficient_max=float(abs(c).max()))


def resized(old,model,nclock):
    c=np.zeros((nclock,model.nvar))
    for j,key in enumerate(model.keys):
        if key in old:
            v=old[key]
            c[:min(len(v),nclock),j]=v[:nclock]
    return c


def main():
    configs={'broad':(.425,.39,.765,.55),'steep':(.455,.34,.745,.60),'low':(.395,.40,.78,.52)}
    name=os.environ['SADDLE_INPUT']
    args=configs[name]
    old={}
    records=[]
    for nj,nb,ns,nq,times,guard,reg,budget in (
        (4,2,15,48,[0.],.05,8e-5,175),
        (6,3,20,64,[0.,.5,1.],.13,1.2e-5,325),
        (8,4,26,96,[0.,.25,.5,.75,1.],.23,2e-6,380)):
        m=Shoulder(*args,nj,nb,ns,nq,times)
        f=lambda x:m.loss(x,guard,reg)
        c=resized(old,m,m.clock.shape[1])
        fit=minimize(f,c.ravel(),jac=True,method='L-BFGS-B',
              options={'maxiter':budget,'maxls':35,'maxcor':28,'ftol':1e-14,'gtol':2e-9})
        c=fit.x.reshape(c.shape)
        old=dict(zip(m.keys,c.T))
        fine=Shoulder(*args,nj,nb,2*ns-1,192,[0.] if len(times)==1 else np.sin(2*np.linspace(0,np.pi/2,17))**2)
        raw=fine.loss(c.ravel(),guard,reg,True)
        raw.update(nj=nj,nb=nb,it=int(fit.nit),nfev=int(fit.nfev),message=str(fit.message))
        records.append(raw)
        print('SADDLE_SHELL',json.dumps(raw,allow_nan=False),flush=True)
        np.savez('saddle_shell.npz',coefficients=c,keys=np.array([str(k) for k in m.keys]),
                 H=args[0],W=args[1],Req=args[2],vel=args[3],delta=DELTA,radius=R)
    Path('saddle_shell.json').write_text(json.dumps(dict(word=name,inputs=args,stages=records),allow_nan=False)+'\n')


if __name__=='__main__':
    main()
