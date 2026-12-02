"""Space-time positions with two deforming constant-speed cuffs and one full material metric."""
import argparse
import hashlib
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator,lsmr
from two_primary_cuffs import Family,forms

def angular(u,modes):
    desc=[(0,i,0) for i in range(3)]+[(3*m,i,p) for m in range(1,modes+1) for i in range(3) for p in (0,1)]
    a=[]
    for k in range(3):
        out=np.zeros((len(u),3,len(desc)))
        for j,(m,i,p) in enumerate(desc):
            phase=m*u+k*np.pi/2
            out[:,i,j]=m**k*(np.sin(phase) if p else np.cos(phase))
        a.append(out)
    def J(w):
        return np.stack((-w[:,1],w[:,0],0*w[:,2]),axis=1)
    return [a[0].reshape(-1,len(desc)),(a[1]+J(a[0])).reshape(-1,len(desc)),
            (a[2]+2*J(a[1])+J(J(a[0]))).reshape(-1,len(desc))]

def splines(x,spans,k,clamp_l,clamp_r):
    knots=np.r_[np.zeros(k+1),np.arange(1,spans)/spans,np.ones(k+1)]
    sp=BSpline(knots,np.eye(len(knots)-k-1),k)
    return [sp(x,nu=j)[:,clamp_l:-clamp_r if clamp_r else None] for j in range(3)]

def dot(a,b):
    return np.sum(a*b,axis=-1)

class Nodes:
    def __init__(self,fam,t,y,u,spans,modes,ts):
        self.t,self.y,self.u=t,y,u
        self.T=splines(t,ts,3,1,0)[0]
        self.B=splines(y,spans,5,3,3)
        self.A=angular(u,modes)
        self.shape=(len(self.T.T),len(self.B[0].T),len(self.A[0].T))
        self.env=[]
        g0w=fam.windows(u,0.)
        raw=np.array([forms(fam.jets(yy,u,0.,g0w))[0] for yy in y])
        E,F,G=raw[:,0],raw[:,1],raw[:,2]
        self.tilt=(F/E)[None,:,:,None];self.a=np.sqrt(E)[None,:,:,None]
        self.b=np.sqrt(G-F*F/E)[None,:,:,None]
        for v in t:
            native=u+v*np.pi/3
            w=fam.windows(native,v*np.pi)
            self.env.append([fam.jets(yy,native,v*np.pi,w) for yy in y])
        self.env=np.asarray(self.env).transpose(2,0,1,3,4).copy()
    def change(self,coeff,dy,du):
        nt,ny,nu=len(self.t),len(self.y),len(self.u)
        tc=(self.T@coeff.reshape(self.shape[0],-1)).reshape(nt,*self.shape[1:])
        bc=self.B[dy]@tc
        return (bc.reshape(nt*ny,-1)@self.A[du].T).reshape(nt,ny,nu,3)
    def transpose(self,r,dy,du):
        nt,ny=len(self.t),len(self.y)
        va=(r.reshape(nt*ny,-1)@self.A[du]).reshape(nt,ny,-1)
        vb=self.B[dy].T@va
        return (self.T.T@vb.reshape(nt,-1)).reshape(self.shape)
    def normalize(self,v,w):
        return v/self.a,(w-self.tilt*v)/self.b
    def state(self,c):
        v=self.env[1]+self.change(c,1,0)
        w=self.env[2]+self.change(c,0,1)
        p,q=self.normalize(v,w)
        e,f,g=dot(p,p)-1,dot(p,q),dot(q,q)-1
        peak=np.abs(e+g)/2+np.hypot((e-g)/2,f)
        r=np.stack((e,np.sqrt(2)*f,g),axis=-1)
        return p,q,r,peak
    def geometry(self,c):
        x,a,b,aa,ab,bb=[b+self.change(c,i,j) for b,(i,j) in zip(self.env,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])]
        E,F,G=dot(a,a),dot(a,b),dot(b,b)
        det=E*G-F*F
        N=np.cross(a,b)/np.sqrt(det)[...,None]
        l,m,n=[dot(N,j) for j in (aa,ab,bb)]
        tr=(G*l+E*n-2*F*m)/det
        cur=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(l*n-m*m)/det)))/2
        return float(cur.max()),float(2*np.linalg.norm(x,axis=-1).max()),float(np.sqrt(det).min())
    def jac(self,c):
        p,q,r,peak=self.state(c)
        wt=(1+(peak/max(.30*peak.max(),1e-12))**2)[...,None]
        wt/=np.sqrt(np.mean(wt**2))
        def fwd(dx):
            c=dx.reshape(self.shape)
            dp,dq=self.normalize(self.change(c,1,0),self.change(c,0,1))
            return (wt*np.stack((2*dot(p,dp),np.sqrt(2)*(dot(q,dp)+dot(p,dq)),2*dot(q,dq)),axis=-1)).ravel()
        def adj(d):
            a,b,c=np.moveaxis(d.reshape(r.shape)*wt,-1,0)
            vp=2*a[...,None]*p+np.sqrt(2)*b[...,None]*q
            vq=np.sqrt(2)*b[...,None]*p+2*c[...,None]*q
            qv=vq/self.b
            return (self.transpose(vp/self.a-self.tilt*qv,1,0)+self.transpose(qv,0,1)).ravel()
        return LinearOperator((r.size,np.prod(self.shape)),matvec=fwd,rmatvec=adj,dtype=float),(wt*r).ravel()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--spans',type=int,default=24);p.add_argument('--modes',type=int,default=6)
    p.add_argument('--time',type=int,default=6);p.add_argument('--steps',type=int,default=8)
    p.add_argument('--lsmr',type=int,default=100);p.add_argument('--output')
    opt=p.parse_args()
    fam=Family()
    def grid(t,ny,nu,sy,su):
        y=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.35,.5,.70,1.])
        u=2*np.pi/3*(np.arange(nu)+su)/nu
        return Nodes(fam,np.asarray(t),y,u,opt.spans,opt.modes,opt.time)
    train=grid(np.unique(np.r_[(np.arange(13)+.37)/13,.25,.5,.75,1.]),53,23,.37,.13)
    check=grid(np.unique(np.r_[(np.arange(11)+.81)/11,0,.125,.25,.5,.75,1.]),79,31,.61,.417)
    extra=grid(np.unique(np.r_[(np.arange(9)+.19)/9,.25,.5,.75,1.]),101,37,.223,.711)
    c=np.zeros(train.shape)
    def metrics(co):
        allrows=[];cur=0.
        for g in (train,check,extra):
            peaks=g.state(co)[3]
            ii=np.unravel_index(peaks.argmax(),peaks.shape)
            geom=g.geometry(co);cur=max(cur,geom[0])
            allrows.append((float(peaks.max()),geom,(g.t[ii[0]],g.y[ii[1]],g.u[ii[2]])))
        return allrows,max(x[0] for x in allrows),cur
    rows,peak,cur=metrics(c)
    for step in range(opt.steps+1):
        sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest()
        print('space-time',step,'controls',c.size,sha,'three complete checks',rows,flush=True)
        if step==opt.steps:break
        a,r=train.jac(c)
        if step==0:
            rng=np.random.default_rng(1743)
            v=rng.normal(size=c.size);w=rng.normal(size=len(r))
            av=a@v;atw=a.rmatvec(w)
            adj=abs(av@w-v@atw)/max(1,abs(av@w),abs(v@atw))
            assert adj<1e-11,adj
            print('adjoint relative',adj,flush=True)
        accepted=False
        for damp in (.8,5.,20.):
            dx=lsmr(a,-r,damp=damp,atol=2e-7,btol=2e-7,maxiter=opt.lsmr)[0].reshape(c.shape)
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                nrows,npeak,ncur=metrics(c+alpha*dx)
                if npeak<peak*(1-1e-7) and ncur<=max(7.55,cur+.001):
                    c+=alpha*dx;rows,peak,cur=nrows,npeak,ncur
                    print('accepted',alpha,damp,flush=True);accepted=True;break
            if accepted:break
        if not accepted:break
    if opt.output:np.savez(opt.output,coeff=c,spans=opt.spans,modes=opt.modes,time=opt.time)
    fractions=np.array([0,.125,.25,.5,.75,1.])
    audit=grid(fractions,167,47,.719,.223)
    vals=audit.state(c)[3].max(axis=(1,2))
    print('final independent time series',fractions,vals,'own geometry',audit.geometry(c),flush=True)

if __name__=='__main__':
    main()
