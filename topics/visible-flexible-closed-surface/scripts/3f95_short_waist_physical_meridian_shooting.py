"""Fit the physical transverse velocity and parallel metric throughout a free-waist complement."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,CubicSpline,BPoly
from scipy.sparse.linalg import LinearOperator,lsmr

sp=importlib.util.spec_from_file_location('fixed',Path(__file__).with_name('3f95_short_waist_fixed_annulus_complement.py'))
F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
sh=importlib.util.spec_from_file_location('transport',Path(__file__).with_name('3f95_short_waist_meridian_holonomy.py'))
T=importlib.util.module_from_spec(sh);sh.loader.exec_module(T)


class Shooting:
    def __init__(self,body,front,forms,panels,angles,modes,spans,pose):
        self.arc=F.W.Arc(body);self.body=body;self.pose=pose
        self.d=modes;self.u=np.arange(angles)*2*np.pi/angles
        self.k=np.fft.fftfreq(angles)*angles;self.k[angles//2]=0
        self.K=3*np.arange(1,modes+1);self.co=np.column_stack((np.ones(angles),np.cos(np.outer(self.u,self.K))))
        self.si=np.sin(np.outer(self.u,self.K))
        with np.load(front,allow_pickle=False) as f:
            c=f['coef'][0];self.v0=f['v'][0];self.front_degree=c.shape[1]-1
        v=self.v0
        self.first=[F.angular(c[a],self.u,b) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1))]
        e=self.first[1].copy();e/=np.linalg.norm(e,axis=1)[:,None];n=np.cross(e,self.first[2]);n/=np.linalg.norm(n,axis=1)[:,None]
        self.start=np.zeros((angles,4,4))
        self.start[:,:3]=np.stack((e,np.cross(n,e),n,self.first[0]),axis=-1);self.start[:,3,3]=1
        with np.load(forms,allow_pickle=False) as f:
            source=f['x'];vals=f['shape'];degree=int(f['modes'])
        self.axes=[];self.q=[];self.f=[];half=[];nodes=[]
        ak=3*np.arange(1,degree+1);co=np.column_stack((np.ones(angles),np.cos(np.outer(self.u,ak))));si=np.sin(np.outer(self.u,ak))
        for j in (5,4,3):
            mark=(source>=j-3)&(source<=j-2)
            interp=CubicSpline(source[mark]-(j-3),vals[mark])
            t=np.linspace(v if j==5 else 1.,0.,panels+1);mid=(t[:-1]+t[1:])/2;P=interp(mid)
            half.append(np.stack((P[:,2*degree+1:]@co.T,P[:,degree+1:2*degree+1]@si.T),axis=-1))
            nd=interp(t);ll=nd[:,2*degree+1:]@co.T
            if j!=5:ll=ll[1:];t=t[1:]
            self.axes.extend([(j,float(ti)) for ti in t]);self.q.extend(self.arc.at(j,t));self.f.extend(F.H.metric(body,j,t)[1]);nodes.extend(ll)
        self.q=np.array(self.q);self.f=np.array(self.f);self.h=np.diff(self.q);self.base=np.concatenate(half);self.lnodes=np.array(nodes)
        # A short physical endpoint correction keeps the chosen acceleration at the whole outer edge.
        a,fo,*_=F.H.metric(body,5,[v]);lf=(self.first[3]*n).sum(axis=1)/a**2;mf=(self.first[4]*n).sum(axis=1)/(a*fo)
        gaps=np.stack((lf-self.lnodes[0],mf-(vals[-1,degree+1:2*degree+1]@si.T)),axis=-1)
        wb=lambda s:np.clip(1-(self.q[0]-s)/.025,0.,1.)**2
        self.base+=wb((self.q[:-1]+self.q[1:])/2)[:,None,None]*gaps[None]
        self.lnodes+=wb(self.q)[:,None]*gaps[None,:,0]
        self.qn=self.q[0];self.ns=spans
        knots=np.r_[np.zeros(3),np.linspace(0,1,spans+1),np.ones(3)]
        bs=BSpline(knots,np.eye(len(knots)-4),3)
        b=(self.q[:-1]+self.q[1:])/(2*self.qn);self.B=bs(b)[:,:-1];self.Bn=bs(self.q/self.qn)[:,:-1]
        self.nc=self.B.shape[1];self.sh=(self.nc,2*modes+1);self.size=self.nc*(2*modes+1)+modes
        self.inner=F.W.Whole.equator
        self.fi=F.H.metric(body,3,[0])[1][0]
        self.cn0=np.zeros(modes+1);take=min(modes,degree)
        self.cn0[:take+1]=vals[0,:take+1]
        self.model=type('End',(),dict(d=modes,ks=self.K,fi=self.fi))()
        self.contact=T.Contact.__new__(T.Contact);self.contact.model=self.model;self.contact.count=angles
        self.contact.u=self.u;self.contact.orders=self.K
        t,w=np.polynomial.legendre.leggauss(max(64,8*modes));self.contact.quad=(t+1)/2;self.contact.w=w/2
        self.dl=np.zeros((len(self.h),1,4,4));self.dm=self.dl.copy();self.dx=self.dl.copy()
        self.dl[:,:,2,0]=self.h[:,None];self.dl[:,:,0,2]=-self.h[:,None]
        self.dm[:,:,2,1]=self.h[:,None];self.dm[:,:,1,2]=-self.h[:,None];self.dx[:,:,0,3]=self.h[:,None]

    def dif(self,z):
        return np.fft.ifft(np.fft.fft(z,axis=-2)*(1j*self.k)[:,None],axis=-2).real

    def params(self,p):
        x=p[:-self.d].reshape(self.sh);return x,p[-self.d:]

    def controls(self,x):
        q=self.B@x
        return q[:,:self.d+1]@self.co.T,q[:,self.d+1:]@self.si.T

    def fields(self,p):
        x,n0=self.params(p);l,m=self.controls(x)
        E,L,M=T.product(self.dx+(self.base[:,:,0]+l)[:,:,None,None]*self.dl+(self.base[:,:,1]+m)[:,:,None,None]*self.dm,
                        self.dl,self.dm)
        P=[self.start]
        for e in E:P.append(P[-1]@e)
        P=np.array(P)
        target,td=self.contact.initial(np.array([self.cn0+np.r_[0,n0]]))
        return E,P[:-1]@L,P[:-1]@M,P,target,td

    def jets(self,p):
        E,L,M,S,target,td=self.fields(p)
        X=S[:,:,:3,3];V=S[:,:,:3,0];N=S[:,:,:3,2]
        U=self.dif(X)/self.f[:,None,None]
        x,_=self.params(p);lc=self.Bn@x[:,:self.d+1]@self.co.T+self.lnodes
        A=lc[:,:,None]*N;B=self.dif(V)/self.f[:,None,None];D=self.dif(U)/self.f[:,None,None]
        dot=lambda p,q:(p*q).sum(axis=-1)
        a=dot(V,V)-1;b=dot(V,U);g=dot(U,U)-1
        G=np.stack((np.sqrt(2)*b,g),axis=-1)
        op=(abs(a+g)+np.hypot(a-g,2*b))/2
        n=np.cross(V,U);area=np.linalg.norm(n,axis=-1);n/=area[:,:,None]
        la,mu,k=dot(A,n),dot(B,n),dot(D,n);tr=((1+g)*la-2*b*mu+(1+a)*k)/area**2
        cur=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(la*k-mu*mu)/area**2)))/2
        end=(S[-1]-target)[:,:3,:]
        info=dict(gram=float(op.max()),curvature=float(cur.max()),position=float(np.linalg.norm(end[:,:,3],axis=-1).max()),
                  velocity=float(np.linalg.norm(end[:,:,0],axis=-1).max()),parallel=float(np.linalg.norm(end[:,:,1],axis=-1).max()))
        return G,end,info,(E,L,M,S,target,td,U,V),A

    def direction(self,p,iters,ridge):
        G,end,info,field,A=self.jets(p);E,L,M,S,target,td,U,V=field
        w=np.sqrt(1+2*np.linalg.norm(G,axis=-1)/max(1e-12,np.linalg.norm(G,axis=-1).max()))[:,:,None]
        endw=np.array([.7,.7,.25,1.])*self.pose*np.sqrt(len(self.q))
        ny=G.size;nr,nu=S.shape[:2]
        def mv(z):
            x,n0=self.params(z);l,m=self.controls(x);states=[np.zeros_like(S[0])]
            for i,(a,b) in enumerate(zip(l,m)):
                states.append(states[-1]@E[i]+L[i]*a[:,None,None]+M[i]*b[:,None,None])
            states=np.array(states);dv=states[:,:,:3,0];du=self.dif(states[:,:,:3,3])/self.f[:,None,None]
            f=np.sqrt(2)*((dv*U).sum(axis=-1)+(V*du).sum(axis=-1));g=2*(U*du).sum(axis=-1)
            dc=np.einsum('udij,d->uij',td,n0)
            return np.r_[(np.stack((f,g),axis=-1)*w).ravel(),((states[-1]-dc)[:,:3,:]*endw).ravel()]
        def rmv(z):
            y=z[:ny].reshape(G.shape)*w;f,g=y[:,:,0],y[:,:,1]
            a=np.zeros_like(S);a[:,:,:3,0]=np.sqrt(2)*f[:,:,None]*U
            a[:,:,:3,3]=-self.dif((np.sqrt(2)*f[:,:,None]*V+2*g[:,:,None]*U)/self.f[:,None,None])
            ep=z[ny:].reshape(end.shape)*endw;a[-1,:,:3]+=ep
            ni=-np.einsum('uij,udij->d',ep,td[:,:,:3])
            l=np.empty(self.base.shape[:2]);m=np.empty_like(l)
            for i in reversed(range(len(self.h))):
                l[i]=np.einsum('uij,uij->u',a[i+1],L[i]);m[i]=np.einsum('uij,uij->u',a[i+1],M[i])
                a[i]+=a[i+1]@E[i].swapaxes(-1,-2)
            x=self.B.T@np.hstack((l@self.co,m@self.si))
            return np.r_[x.ravel(),ni]
        y=np.r_[(G*w).ravel(),(end*endw).ravel()]
        if not hasattr(self,'checked'):
            rng=np.random.default_rng(13);d=rng.normal(size=self.size);z=rng.normal(size=y.size);h=1e-7
            g,e,*_=self.jets(p+h*d);gg,ee,*_=self.jets(p-h*d)
            fd=np.r_[((g-gg)*w).ravel(),((e-ee)*endw).ravel()]/(2*h)
            print('checks',np.linalg.norm(fd-mv(d))/np.linalg.norm(fd),abs(z@mv(d)-d@rmv(z))/(1+abs(z@mv(d))),flush=True);self.checked=True
        op=LinearOperator((y.size,self.size),matvec=mv,rmatvec=rmv)
        sol=lsmr(op,-y,damp=ridge,maxiter=iters,atol=1e-7,btol=1e-7)
        print('lsmr',sol[1],sol[2],sol[3],flush=True)
        return sol[0]

    def score(self,p):
        G,end,d,*_=self.jets(p)
        obj=np.mean(G**2)+self.pose**2*np.mean((end*np.array([.7,.7,.25,1.]))**2)
        return obj,d


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('parent','front','forms','out'):p.add_argument(name,type=Path)
    p.add_argument('--panels',type=int,default=17);p.add_argument('--angles',type=int,default=60)
    p.add_argument('--modes',type=int,default=6);p.add_argument('--spans',type=int,default=9)
    p.add_argument('--iterations',type=int,default=55);p.add_argument('--steps',type=int,default=5)
    p.add_argument('--ridge',type=float,default=.4);p.add_argument('--pose',type=float,default=1.5)
    p.add_argument('--expected',required=True);p.add_argument('--restart',type=Path)
    o=p.parse_args()
    with np.load(o.parent,allow_pickle=False) as a:
        co=a['c'].copy()
        if F.H.C.F.R.sha(co)!=o.expected:raise ValueError('wrong parent')
        body=F.H.C.F.Outer(int(a['spans']),co)
    s=Shooting(body,o.front,o.forms,o.panels,o.angles,o.modes,o.spans,o.pose)
    src=(F.digest(o.front),F.digest(o.forms),o.expected,o.modes,o.spans)
    x=np.zeros(s.size)
    if o.restart:
        with np.load(o.restart,allow_pickle=False) as f:
            if str(f['src'])!=str(src):raise ValueError('wrong physical controls')
            x=f['p'].copy()
    print('initial',s.score(x),flush=True)
    for step in range(o.steps):
        old,d0=s.score(x);d=s.direction(x,o.iterations,o.ridge);options=[]
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            y,diag=s.score(x+a*d)
            if y<old and diag['curvature']<max(d0['curvature']+.001,2.70):
                options.append((y,a,diag))
        if not options:print('no passing ray',flush=True);break
        y,a,diag=min(options,key=lambda row:row[0]);x+=a*d
        print('accepted',step+1,a,y,diag,flush=True);np.savez(o.out,p=x,src=str(src),panels=o.panels,angles=o.angles)
