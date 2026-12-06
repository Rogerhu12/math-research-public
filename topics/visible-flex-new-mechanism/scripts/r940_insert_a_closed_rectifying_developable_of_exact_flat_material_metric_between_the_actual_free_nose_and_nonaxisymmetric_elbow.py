"""Insert an exactly isometric complete periodic strip, using the actual two boundary curves as fitting data."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
import entire
import joint


def trig(c,t,degree=0):
    m=np.arange(1,len(c));e=np.exp(1j*t[...,None]*m)
    A=np.real(e@((2*(1j*m)**degree)[:,None]*c[1:]))
    if degree==0:A+=c[0].real
    return A


class Strip:
    def __init__(self,samples,rad,n,keep):
        c=np.fft.rfft(samples,axis=0)/len(samples);c[keep+1:]=0.;c=c[:keep+1].copy()
        self.rad=rad;self.n=n;self.tt=2*np.pi*np.arange(n)/n
        speed=np.linalg.norm(trig(c,self.tt,1),axis=1)
        self.raw_length=2*np.pi*speed.mean()
        c[1:]*=rad/speed.mean();self.c=c
        # The smooth exact definition uses the integral of speed. This
        # trigonometric primitive is its numerical evaluation on this layout.
        speed=np.linalg.norm(trig(c,self.tt,1),axis=1)
        vs=np.fft.rfft(speed)/n
        # Only retained significant harmonics contribute to this quadrature.
        ix=np.flatnonzero(abs(vs)>max(speed)*3e-16)
        end=max(2,min(n//2,int(ix[-1])+1))
        self.area=np.zeros((end,1),complex)
        self.area[1:,0]=vs[1:end]/(1j*np.arange(1,end))
        self.area[0,0]=-2*self.area[1:,0].real.sum()
        self.tab=self.integral(self.tt)
        self.tg=self.read(self.tt);self.Q=self.tg[5];self.Qp=self.tg[6]
        self.min_curv=float(self.tg[4].min())

    def integral(self,t):
        return self.rad*t+trig(self.area,t)[...,0]

    def read(self,t):
        Y,V,A,J,K=[trig(self.c,t,j) for j in range(5)]
        speed=np.linalg.norm(V,axis=-1);W=np.cross(V,A);norm=np.linalg.norm(W,axis=-1)
        T=V/speed[...,None];B=W/norm[...,None];N=np.cross(B,T)
        curv=norm/speed**3;triple=np.sum(W*J,axis=-1);q=triple*speed**3/norm**3
        wp=np.cross(V,J)
        qv=(np.sum(W*K,axis=-1)*speed**3/norm**3+3*q*(np.sum(V*A,axis=-1)/speed**2-np.sum(W*wp,axis=-1)/norm**2))/speed
        return Y,T,B,N,curv,q,qv,speed

    def guard(self,ss):
        T=min(float(np.min(1+s*self.Qp)) for s in ss)
        if T<=0:return T,np.inf
        return T,max(float(np.max(self.tg[4]*(1+self.Q*self.Q)/(1+s*self.Qp))) for s in ss)

    def jets(self,s,u):
        # v is the arclength on the chosen closed space curve. Keep the
        # same material angular origin for both rims through x=v+s q(v).
        s=np.asarray(s).reshape(-1);u=np.asarray(u).reshape(-1)
        tt=[];right=2*np.pi;period=right*self.rad
        for ss in s:
            grid=self.tab+ss*self.Q
            J=1+ss*self.Qp
            if J.min()<=0:raise ValueError('crossing rulings')
            target=np.mod(self.rad*u-grid[0],period)+grid[0]
            theta=np.interp(target,np.r_[grid,grid[0]+period],np.r_[self.tt,right])
            for _ in range(3):
                data=self.read(theta)
                move=(self.integral(theta)+ss*data[5]-target)/(data[-1]*(1+ss*data[6]))
                theta-=move
            tt.append(theta)
        th=np.array(tt);Y,T,B,N,k,q,qp,_=self.read(th);ss=s[:,None,None]
        fac=k/(1+s[:,None]*qp);a=self.rad
        return np.stack([Y+ss*(B+q[...,None]*T),B,a*T,(fac*q*q)[...,None]*N,
                         (-a*fac*q)[...,None]*N,(a*a*fac)[...,None]*N],axis=2)


def proper(X,Y,U,V):
    x=X.mean(0);y=Y.mean(0)
    M=(X-x).T@(Y-y)+U.T@V
    A,_,B=np.linalg.svd(M);sign=np.sign(np.linalg.det(A@B));rot=(A*[1.,1.,sign])@B
    return rot,y-x@rot


def pose(J,R,b):
    Z=J@R;Z[:,:,0]+=b;return Z


def use(j,origin,strip,R,b,x,u,x0,x1,w0,w1):
    out=j.copy();ii=np.flatnonzero((x>x0-w0)&(x<x1+w1))
    if not len(ii):return out
    s=x[ii]-x0;new=pose(strip.jets(s,u),R,b)
    st=np.ones(len(ii));df=np.zeros(len(ii));dd=np.zeros(len(ii))
    for mask,bound,w,sign in [(s<0,x0-w0,w0,1.),(s>x1-x0,x1+w1,w1,-1.)]:
        var=sign*(x[ii][mask]-bound)/w
        t,f,ff=entire.quintic(var);st[mask]=t;df[mask]=sign*f/w;dd[mask]=ff/w**2
    delta=new-j[ii]
    out[ii]+=st[:,None,None,None]*delta
    out[ii,:,1]+=df[:,None,None]*delta[:,:,0]
    out[ii,:,3]+=2*df[:,None,None]*delta[:,:,1]+dd[:,None,None]*delta[:,:,0]
    out[ii,:,4]+=df[:,None,None]*delta[:,:,2]
    return out


def geom(a,h,p,static,r):
    shape=a.shape;y=a.reshape(-1,6,3);Y,P,Q,XX,XU,UU=y.transpose(1,0,2)
    E=(P*P).sum(1);F=(P*Q).sum(1);G=(Q*Q).sum(1)
    vals=(E/h**2-1,G/p**2-1,F/(h*p));rel=(np.abs(vals[0]+vals[1])+np.hypot(vals[0]-vals[1],2*vals[2]))/2
    # The two principal curvatures are generalized eigenvalues in the original material chart.
    N=np.cross(Q,P);det=np.maximum(np.einsum('ij,ij->i',N,N),1.e-38);N/=np.sqrt(det)[:,None]
    l=(XX*N).sum(1);m=(XU*N).sum(1);n=(UU*N).sum(1)
    tr=(l*G+n*E-2*m*F)/det;K=(l*n-m*m)/det
    curv=(abs(tr)+np.sqrt(np.maximum(tr*tr-4*K,0.)))/2
    if static is None:return float(rel.max()),float(curv.max()),0.
    yc=np.vstack([Y,static[0]]);nc=np.vstack([N,static[1]]);tree=cKDTree(yc)
    dis=min(float(tree.query(yc+sg*r*nc)[0].min()) for sg in [-1.,1.])
    return float(rel.max()),float(curv.max()),float(1-dis/r)


def run(cfg,prior,out):
    out.mkdir(parents=True,exist_ok=True)
    start=entire.Body(cfg['joint']['old']);opt=entire.Body(dict(cfg['joint']['old'],modes=cfg['joint']['modes'],radial_knots=cfg['joint']['radial_knots']))
    r=cfg['joint']['old']['ball_radius'];L=start.lengths[4];x0,x1=start.edges[4:6]
    stat=entire.complements(start,cfg['angles']);u=2*np.pi*np.arange(cfg['angles'])/cfg['angles']
    ss=np.array([x0,x1]);em=entire.Mesh(start,ss,u);cm=entire.Mesh(opt,ss,u)
    base=em.raw.reshape(2,len(u),6,3);results=[]
    for time in cfg['joint']['times']:
        f=np.load(next(prior.rglob(f'joint-curvature-metric-two-mark-frame-{time:.8f}.npz')))
        coeff=f['old_coeff'];add=f['coeff'];boundary=em.evaluate(coeff).reshape(base.shape)+np.stack([b@add for b in cm.B],axis=1).reshape(base.shape)
        R,B=proper(base[:,:,0].reshape(-1,3),boundary[:,:,0].reshape(-1,3),
                   np.empty((0,3)),np.empty((0,3)))
        circular=base[0,:,0]@R+B
        observed=(boundary[0,:,0]+boundary[1,:,0]-L*(entire.EX@R))/2
        candidates=[];angles=cfg['angles'];extension=[-max(cfg['left']),L+max(cfg['right'])]
        for keep in cfg['modes']:
            for amp in cfg['mix']:
                curve=Strip(circular+amp*(observed-circular),start.a,cfg['quadrature'],keep)
                den,k=curve.guard(extension)
                if den<=cfg['min_jac'] or k>cfg['max_curve']:continue
                rim=curve.jets([0.,L],u)
                R,B=proper(rim[:,:,0].reshape(-1,3),boundary[:,:,0].reshape(-1,3),
                           .3*rim[:,:,1:3].reshape(-1,3),.3*boundary[:,:,1:3].reshape(-1,3))
                rim=pose(rim,R,B)
                dist=np.sqrt(np.mean(np.sum((rim[:,:,0]-boundary[:,:,0])**2,axis=-1)))
                til=np.sqrt(np.mean(np.sum((rim[:,:,1:3]-boundary[:,:,1:3])**2,axis=-1)))
                cand=(float(dist+.16*til),float(amp),keep,curve,R,B,k,den)
                candidates.append(cand)
        # Include the purely round strip and the best truly nonplanar strips.
        order=sorted(candidates,key=lambda v:v[0])
        nonlinear=[c for c in order if c[1]>0 and np.max(abs(c[3].Q))>1e-8]
        chosen=nonlinear[:cfg['accepted_curves']] if nonlinear else order[:1]
        if not chosen:raise ValueError('round strip should be available')
        work=f['actual0'].reshape(len(f['x0']),len(f['u0']),6,3);held=f['actual1'].reshape(len(f['x1']),len(f['u1']),6,3)
        hp=[]
        for x,au in [(f['x0'],f['u0']),(f['x1'],f['u1'])]:
            raw=start.sample(x,au).reshape(-1,6,3);hp.append((np.linalg.norm(raw[:,1],axis=1),np.linalg.norm(raw[:,2],axis=1)))
        original=[geom(work,*hp[0],stat,r),geom(held,*hp[1],stat,r)];best=None
        for fit,amp,keep,curve,R,B,k,den in chosen:
            for wl in cfg['left']:
                for wr in cfg['right']:
                    Y=use(work,None,curve,R,B,f['x0'],f['u0'],x0,x1,wl,wr)
                    val=geom(Y,*hp[0],None,r)
                    key=val[0]/max(original[0][0],1e-8)+val[1]/original[0][1]
                    if best is None or key<best[0]:best=(key,fit,amp,keep,curve,R,B,k,den,wl,wr)
        key,fit,amp,keep,curve,R,B,k,den,wl,wr=best
        new=[];values=[];inside=[]
        for j,(before,xx,uu) in enumerate([(work,f['x0'],f['u0']),(held,f['x1'],f['u1'])]):
            Y=use(before,None,curve,R,B,xx,uu,x0,x1,wl,wr)
            values.append(geom(Y,*hp[j],stat,r));new.append(Y)
            ix=(xx>=x0)&(xx<=x1)
            H,P=[v.reshape(len(xx),len(uu))[ix].ravel() for v in hp[j]]
            inside.append(geom(Y[ix],H,P,None,r))
        cs=curve.c;rc=curve.tg[0];B0=curve.tg[2];kap=curve.tg[4];q=curve.Q
        weight=curve.tg[-1]/(start.a*curve.n)
        cmean=(weight[:,None]*rc).sum(0)
        predict=cmean+L*(weight[:,None]*B0).sum(0)+.5*L**2*((weight*kap*q*q)[:,None]*curve.tg[3]).sum(0)
        actual=curve.jets([L],2*np.pi*np.arange(curve.n)/curve.n)[0,:,0].mean(0)
        row=dict(time=time,candidates=len(candidates),shape=amp,modes=keep,left=wl,right=wr,
             full_before=original,full_after=values,exact_strip_reads=inside,extended_min_jac=den,
             extended_peak=k,twist=float(np.max(abs(q))),spatial_svd=np.linalg.svd(rc-rc.mean(0),compute_uv=False).tolist(),
             mean_formula_difference=float(np.max(abs(actual-predict))),boundary_fit=fit)
        print('ACTUAL_WHOLE_RECTIFYING_STRIP',json.dumps(row),flush=True);results.append(row)
        np.savez_compressed(out/f'true-isometric-flat-band-and-its-two-real-sleeves-{time:.8f}.npz',
               old=coeff,previous=add,b=cs,R=R,B=B,widths=[wl,wr],x0=f['x0'],u0=f['u0'],x1=f['x1'],u1=f['u1'],
               actual0=new[0],actual1=new[1])
        (out/'true-closed-space-geodesic-and-its-material-flare-endpoints.json').write_text(json.dumps(results,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
