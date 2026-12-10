"""A fixed graph annulus transmitting a horizontal rotation exactly to first order.
The last three metric rows and right translations are solved simultaneously
on the actual marked material annulus. Every control has both hard two-jets.
"""
import hashlib,json,os
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline,BSpline
from scipy.linalg import lstsq
from scipy.optimize import least_squares

R0,R1=1.045,1.175
RM=np.sqrt(R0*R1)
WIDTH=R1-R0
AA=np.log(R1/R0)/2
def prep(v):
    return np.asarray(v,dtype=float)
def stack(x,y,z):
    return np.stack((x,y,z),axis=-1)
def integral(f,r):
    return cumulative_simpson(f,x=r,axis=0,initial=0.)
def primitive_outer(f,r):
    p=integral(f,r)
    return p-p[-1]
def dot(a,b):
    return np.sum(a*b,axis=1)
def cheb(n):
    u=(1-np.cos(np.pi*np.arange(n+1)/n))/2
    return R0+WIDTH*u
def blend(r):
    z=np.clip((r-R0)/WIDTH,0.,1.)
    return 1-z**3*(10-15*z+6*z*z),-30*z*z*(1-z)**2/WIDTH

class Profile:
    def __init__(self):
        r=cheb(24000)
        u=np.log(r/RM)/AA
        u=np.clip(u,-1,1);y=np.maximum(1-u*u,0.)
        W=u*(1-2*u*u/3+u**4/5)
        W1=y*y/AA
        W2=-4*u*y/AA**2
        self.polynomial=CubicSpline(r,np.stack((W,W1,W2),axis=1))
        law=np.zeros(len(r));j=y>1e-12
        term=4/15*(1/y[j]-1)-2/15*np.log(y[j])+(1-y[j])/10
        log_density=-13*np.log(r[j])-2*np.log(y[j])-24*AA**2*term
        law[j]=np.exp(log_density-log_density.max())
        total=integral(law,r)[-1]
        t=-law/total
        k=primitive_outer(t,r)
        f0d=-r**3*W1/2
        f0=integral(f0d,r)
        f0dd=-r*r*(3*W1+W2)/2
        F1=r**3*(4*W+W1)
        F2=r*r*(12*W+7*W1+W2)
        B=r*r*(3*W+W1)
        hi=k+r*t
        sigma=primitive_outer(np.stack((-k*f0dd+k*F2/2+B*hi,
                                        -k*F2/2+B*hi),axis=1),r)
        self.kt=CubicSpline(r,np.stack((k,t,f0),axis=1))
        self.sigma=CubicSpline(r,sigma)
        qc=np.arange(16)*2*np.pi/16
        co=np.cos(qc);si=np.sin(qc)
        fr=f0d[:,None]+F1[:,None]*np.cos(2*qc)
        fq=-2*(r**4*W)[:,None]*np.sin(2*qc)
        fx=fr*co-fq*si/r[:,None];fy=fr*si+fq*co/r[:,None]
        sg=sigma[:,0,None]*si+sigma[:,1,None]*np.sin(3*qc)
        pr=-fx*hi[:,None]*co+sg*si
        qr=-fy*hi[:,None]*co-sg*co
        vv=primitive_outer(np.stack((pr,qr),axis=2),r)
        self.uv=CubicSpline(r,np.fft.rfft(vv,axis=1)/16)
        self.axis=float(vv[0,0,0]+f0[0]+r[0]**4*W[0])
        quants=np.array([.0005,.005,.04,.15,.35,.5,.65,.85,.96,.995,.9995])
        self.breaks=np.unique(np.r_[np.linspace(R0,R1,9),
                    np.interp(quants,1-k,r),R0,R1])
    def evaluate(self,r,q,lam):
        W,wp,wpp=self.polynomial(r).T
        k,t,f0=self.kt(r).T
        co=np.cos(q);si=np.sin(q);c2=np.cos(2*q);s2=np.sin(2*q)
        f=f0+r**4*W*c2
        fr=-r**3*wp/2+r**3*(4*W+wp)*c2
        fq=-2*r**4*W*s2
        fx=fr*co-fq*si/r;fy=fr*si+fq*co/r
        h=r*k*co;hr=(k+r*t)*co;hq=-r*k*si
        s1,s3=self.sigma(r).T;sg=s1*si+s3*np.sin(3*q)
        uv=self.uv(r)
        phase=np.exp(1j*np.arange(1,8)[None,:]*q[:,None])
        vals=uv[:,0,:].real+2*np.einsum('nkd,nk->nd',uv[:,1:8,:],phase).real
        dqv=2*np.einsum('nkd,nk->nd',uv[:,1:8,:],phase*(1j*np.arange(1,8))).real
        zeros=0*r
        X=stack(r*co,r*si,lam*f)
        Xr=stack(co,si,lam*fr);Xq=stack(-r*si,r*co,lam*fq)
        V=stack(lam*vals[:,0],lam*vals[:,1],h)
        Vr=stack(lam*(-fx*hr+sg*si),lam*(-fy*hr-sg*co),hr)
        Vq=stack(lam*(-fx*hq+sg*r*co),lam*(-fy*hq+sg*r*si),hq)
        mismatch=float(np.max(np.abs(dqv*lam-Vq[:,:2])))
        return (X,Xr,Xq),(V,Vr,Vq),mismatch

def omega(X):
    return stack(-X[:,2],0*X[:,0],X[:,0])
def turn(X,h):
    co=np.cos(h);si=np.sin(h)
    return stack(co*X[:,0]-si*X[:,2],X[:,1],si*X[:,0]+co*X[:,2])
class Grid:
    def __init__(self,profile,lam,kmax,kind):
        b=profile.breaks;nq={'train':21+2*kmax,'held-mid':40,'held-cos':60}[kind]
        frac={'train':[.17,.65], 'held-mid':[0,.25,.5,.75,1],
              'held-cos':(1-np.cos(np.arange(7)*np.pi/6))/2}[kind]
        rr=np.unique(np.r_[b[0],b[-1],np.concatenate([lo+(hi-lo)*np.asarray(frac)
                    for lo,hi in zip(b[:-1],b[1:])])])
        qq=(np.arange(nq)+(.31 if kind=='train' else .13 if kind=='held-mid' else 0))*2*np.pi/nq
        r,q=np.meshgrid(rr,qq,indexing='ij');self.rs=rr;self.qs=qq
        r=r.ravel();q=q.ravel();self.r=r;self.q=q;z=0*r
        self.X,self.V,self.mismatch=profile.evaluate(r,q,lam)
        self.pivot=np.array([0,0,lam*profile.axis])
        self.cut,self.cutp=blend(r)
        self.E=dot(self.X[1],self.X[1]);self.G=dot(self.X[2],self.X[2])
        self.M=np.sqrt(self.E*self.G)
        knots=np.r_[np.repeat(R0,3),b,np.repeat(R1,3)]
        nb=len(knots)-4
        basis=BSpline(knots,np.eye(nb),3)
        ba=basis(r);br=basis.derivative()(r)
        cols=[];rrs=[];qqs=[];ids=[]
        for i in range(3,nb-3):
            for d in range(3):
                for k in range(1 if d==1 else 0,kmax+1):
                    v=np.sin(k*q) if d==1 else np.cos(k*q)
                    vq=k*np.cos(k*q) if d==1 else -k*np.sin(k*q)
                    unit=np.eye(3)[d]
                    cols.append((ba[:,i]*v)[:,None]*unit)
                    rrs.append((br[:,i]*v)[:,None]*unit)
                    qqs.append((ba[:,i]*vq)[:,None]*unit)
                    ids.append([i,d,k])
        for d in (0,2):
            unit=np.eye(3)[d]
            cols.append(self.cut[:,None]*unit)
            rrs.append(self.cutp[:,None]*unit)
            qqs.append(z[:,None]*unit)
            ids.append(['right translation',d])
        self.ops=tuple(np.stack(v,axis=-1) for v in (cols,rrs,qqs))
        self.ids=ids; self.K=len(ids)
    def correction(self,w,i):
        return (self.ops[i].reshape(-1,self.K)@w).reshape(-1,3)
    def field(self,h,order):
        answer=[]
        for i,(xx,v) in enumerate(zip(self.X,self.V)):
            ref=xx-self.pivot if i==0 else xx
            v0=omega(ref)
            if order==2:
                delta=omega(v0)
            else:
                delta=turn(ref,h)-ref-h*v0
            out=self.cut[:,None]*delta
            if i==0:position_delta=delta
            if i==1:out+=self.cutp[:,None]*position_delta
            if order!=2:out+=h*v
            answer.append(out)
        return answer
    def strain(self,a,b):
        return np.r_[(2*dot(self.X[1],a)+dot(a,a))/self.E,
                     (dot(self.X[1],b)+dot(self.X[2],a)+dot(a,b))/self.M,
                     (2*dot(self.X[2],b)+dot(b,b))/self.G]
    def jac(self,a,b):
        er,eq=self.ops[1:]
        def mult(x,p):return np.einsum('nd,ndk->nk',x,p)
        return np.vstack((2*mult(a,er)/self.E[:,None],
             (mult(a,eq)+mult(b,er))/self.M[:,None],
             2*mult(b,eq)/self.G[:,None]))
    def second(self,w=None):
        g=self.field(0,2);vr,vq=self.V[1:]
        a,b=g[1],g[2]
        if w is not None:
            a=a+self.correction(w,1);b=b+self.correction(w,2)
        return np.r_[(2*dot(self.X[1],a)+2*dot(vr,vr))/self.E,
              (dot(self.X[2],a)+dot(self.X[1],b)+2*dot(vr,vq))/self.M,
              (2*dot(self.X[2],b)+2*dot(vq,vq))/self.G]
    def diagnostic(self,h,w):
        pp=self.field(h,1)
        a=pp[1]+self.correction(w,1);b=pp[2]+self.correction(w,2)
        strain=np.abs(self.strain(a,b).reshape(3,-1))
        loc=int(np.unravel_index(strain.argmax(),strain.shape)[1])
        ss=self.X[1]+a;qq=self.X[2]+b
        nn=np.cross(ss,qq);area=np.linalg.norm(nn,axis=1)
        normal=nn/np.maximum(area[:,None],1e-14)
        dims=(len(self.rs),len(self.qs),3)
        rr=np.gradient(ss.reshape(dims),self.rs,axis=0,edge_order=2).reshape(-1,3)
        def angular(x):
            v=x.reshape(dims);k=np.fft.fftfreq(len(self.qs))*len(self.qs)
            return np.fft.ifft(1j*k[None,:,None]*np.fft.fft(v,axis=1),axis=1).real.reshape(-1,3)
        L=dot(rr,normal);M=dot(angular(ss),normal);N=dot(angular(qq),normal)
        den=np.maximum(area**2,1e-20)
        trace=(L*dot(qq,qq)-2*M*dot(ss,qq)+N*dot(ss,ss))/den
        det=(L*N-M*M)/den
        C=(abs(trace)+np.sqrt(np.maximum(0.,trace*trace-4*det)))/2
        return dict(gram=strain.max(axis=1).tolist(),max_at=[float(self.r[loc]),float(self.q[loc])],
                    min_area=float(area.min()),sampled_max_abs_curvature=float(C.max()),
                    right_translation_xz=w[-2:].tolist())
def main():
    name=os.environ['SCIENCE_INPUT']
    lam,kmax={'low-curvature':(.00032,4),'more-curvature':(.0012,4),
              'expanded':(.0012,6)}[name]
    profile=Profile()
    train=Grid(profile,lam,kmax,'train')
    held=[Grid(profile,lam,kmax,s) for s in ('held-mid','held-cos')]
    vr,vq=train.V[1:];a,b=train.X[1:]
    first=np.max(np.abs(np.r_[dot(a,vr),dot(a,vq)+dot(b,vr),dot(b,vq)]))
    assert first<3e-9 and max(g.mismatch for g in [train]+held)<3e-7
    inner=train.r==R0
    match=np.max(np.abs(train.V[0][inner]-omega(train.X[0][inner]-train.pivot)))
    assert match<3e-8
    A=train.jac(a,b);forced=train.second()
    sol,_,rank,_=lstsq(A,-forced,cond=2e-10,lapack_driver='gelsy')
    report=dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),name=name,
       lambda_graph=lam,kmax=kmax,breaks=profile.breaks.tolist(),pivot=train.pivot.tolist(),
       first_gram=float(first),position_q_error=max(g.mismatch for g in [train]+held),
       inner_rigid_error=float(match),rank=int(rank),unknowns=train.K,
       forced_second=dict(raw=float(np.max(abs(forced))),train=float(np.max(abs(train.second(sol)))),
       held=[float(np.max(abs(g.second(sol)))) for g in held],norm=float(np.linalg.norm(sol)),
       coeff=sol.tolist()),results=[])
    prev=sol/2
    for h in [.0001,.001,.01,.06,.20,.55,1.]:
        pp=train.field(h,1);sc=h*h
        def rows(v):
            return train.strain(pp[1]+sc*train.correction(v,1),
                                pp[2]+sc*train.correction(v,2))/sc
        def jac(v):
            return train.jac(a+pp[1]+sc*train.correction(v,1),
                             b+pp[2]+sc*train.correction(v,2))
        fits=least_squares(rows,prev,jac=jac,method='trf',tr_solver='lsmr',
                  tr_options=dict(atol=2e-8,btol=2e-8,maxiter=220),max_nfev=22,
                  ftol=2e-8,xtol=2e-8,gtol=2e-8)
        prev=fits.x
        item=dict(theta=h,nfev=int(fits.nfev),status=int(fits.status),
                  train=list(np.max(abs(rows(prev).reshape(3,-1)),axis=1)*sc),
                  held=[g.diagnostic(h,sc*prev) for g in held],coeff=(sc*prev).tolist())
        report['results'].append(item)
        print('ACTIVE_HINGE',name,h,item['train'],item['held'],flush=True)
    Path('hinge-return.json').write_text(json.dumps(report,separators=(',',':'),allow_nan=False)+'\n')
if __name__=='__main__':main()
