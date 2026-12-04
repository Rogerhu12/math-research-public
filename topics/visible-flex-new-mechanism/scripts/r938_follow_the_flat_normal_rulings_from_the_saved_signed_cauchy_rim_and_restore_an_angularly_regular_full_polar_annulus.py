"""Use the normal ruling equation on actual zero-weight intervals and attach native spatial jets to one polar annulus."""
import numpy as np
from scipy.interpolate import CubicSpline
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as G


def flat_extent(M,start):
    i=int(np.argmin(abs(M.rk-start)))
    assert abs(M.rk[i]-start)<2e-11
    spans=[]
    for a,b in zip(M.rk[i:-1],M.rk[i+1:]):
        k=np.searchsorted(M.wk,(a+b)/2,'right')-1
        k=int(np.clip(k,0,len(M.ws)-2))
        spans.append(dict(x=[float(a),float(b)],weights=[float(M.ws[k]),float(M.ws[k+1])],
                          K=[float(M.p(t)[2]/M.p(t)[0]) for t in (a,(a+b)/2,b)]))
    end=start
    for row in spans:
        if any(t!=0. for t in row['weights']):break
        end=row['x'][1]
    return end,spans


class Periodic:
    def __init__(self,u,f):
        self.start=u[0]
        self.f=CubicSpline(np.r_[u,u[0]+2*np.pi],np.concatenate([f,f[:1]]),axis=0,bc_type='periodic')
    def read(self,a):
        p=self.start+np.mod(a.a[0]-self.start,2*np.pi)
        return a.chain(self.f(p),self.f(p,1),self.f(p,2))


class Ruling:
    def __init__(self,M,ck):
        self.M=M;self.x0=ck.history[-1];self.L=M.L
        self.P,self.v,_=M.p(self.x0)
        self.u=ck.u;Q=ck.state
        ell=Q[:,0]/self.P;m=Q[:,1]/self.P**2
        self.beta=Periodic(self.u,m/ell);self.N=Q[:,11:14].copy()
        self.N/=np.linalg.norm(self.N,axis=1)[:,None]
        W=ck.evaluate(np.full(len(self.u),self.x0),self.u)
        self.X=[Periodic(self.u,a) for a in W[0].T]
        D=W[1]/M.L-(m/ell)[:,None]*W[2]/self.P
        self.D=[Periodic(self.u,a) for a in D.T]
    def mapping(self,x,a):
        s=(x-self.x0)*self.L
        p=self.P+self.v*s
        ratio=G.Jet(np.zeros_like(s.a[0])+self.P)/p
        beta=self.beta.read(a)
        D=1+beta.power(2)*(1-ratio.power(2));z=D.a[0]
        if z.min()<=0:raise ValueError('A ruling reaches the polar turning locus')
        root=D.chain(np.sqrt(z),.5/np.sqrt(z),-.25/z**1.5)
        sigma=s*(p+self.P)/(p*root+self.P)
        if abs(self.v)<1e-14:
            return a-beta*s/self.P,sigma
        turn=self.v*sigma/p
        return a+((-1*beta*turn)/(ratio+turn)).atan()/self.v,sigma

    def scan(self,x,r):
        xx=G.Jet(np.full(len(self.u),x),1,0);a=G.Jet(self.u,0,1)
        U,_=self.mapping(xx,a)
        lifted=U.a[0];cs=[]
        for k in [1,2,4,8,16,32,64]:
            ds=np.roll(lifted,-k)-lifted;ds[-k:]+=2*np.pi
            dn=np.linalg.norm(np.roll(self.N,-k,axis=0)-self.N,axis=1)
            exc=dn-r**-1*self.M.p(x)[0]*ds
            idx=int(np.argmax(exc));cs.append([float(exc[idx]),int(k),idx,float(ds[idx]),float(dn[idx])])
        j=int(np.argmin(U.a[2]));best=max(cs,key=lambda row:row[0])
        return dict(x=float(x),min_jac=float(U.a[2,j]),native_u=float(self.u[j]),two_normal_excess=best)

    def evaluate(self,x,u):
        alpha=u.copy();xx=G.Jet(x,1,0)
        for _ in range(12):
            z,_=self.mapping(xx,G.Jet(alpha,0,1));err=z.a[0]-u
            if max(abs(err))<3e-13:break
            if min(z.a[2])<=0:raise ValueError('The native ruling inverse lost orientation')
            alpha-=err/z.a[2]
        v,_=self.mapping(xx,G.Jet(alpha,0,1));_,s,a,ss,sa,aa=v.a
        if max(abs(v.a[0]-u))>3e-10 or min(a)<=0:raise ValueError('The native ruling inverse did not converge')
        ax=-s/a;au=1/a
        A=G.Jet(alpha,ax,au,-(ss+2*sa*ax+aa*ax**2)/a,-(sa+aa*ax)*au/a,-aa*au**2/a)
        _,sigma=self.mapping(xx,A)
        return np.stack([(b.read(A)+sigma*d.read(A)).a for b,d in zip(self.X,self.D)],axis=-1)


class Ring:
    """Three radial boundary fields have one common decaying primitive for every Fourier mode."""
    def __init__(self,E,x,n,sg,gamma,L,p):
        self.x=x;self.k=np.arange(n//2+1);self.sg=sg
        u=2*np.pi*np.arange(n)/n
        Y=E(np.full(n,x),u)
        F=np.fft.rfft(Y[[0,1,3]],axis=1)/n
        F[:,1:-1]*=2;self.rate=gamma*L/p*self.k
        t=self.rate[:,None]
        self.poly=np.stack((F[0],sg*F[1]+t*F[0],.5*(F[2]+2*t*sg*F[1]+t*t*F[0])))
        self.raw=F
    def evaluate(self,x,u,plain=False):
        distance=self.sg*(x-self.x);n=len(x);out=np.empty((6,n,3));k=self.k
        for t in np.unique(distance):
            idx=np.where(distance==t)[0];wave=np.exp(1j*u[idx,None]*k)
            if plain:
                f,g,h=self.raw
                Q=[f+self.sg*t*g+t*t*h/2,g+self.sg*t*h,h]
            else:
                a,b,c=self.poly;z=self.rate[:,None]
                p=a+t*b+t*t*c;p1=b+2*t*c;p2=2*c;e=np.exp(-z*t)
                Q=[e*p,self.sg*e*(p1-z*p),e*(p2-2*z*p1+z*z*p)]
            for j,(rx,ra) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
                out[j,idx]=(wave@(((1j*k)**ra)[:,None]*Q[rx])).real
        return out


def mix(a,b,x,l,r):
    t=np.clip((x-l)/(r-l),0,1);v=t**3*(10+t*(-15+6*t));d=30*t*t*(1-t)**2/(r-l);dd=60*t*(1-t)*(1-2*t)/(r-l)**2
    W=(1-v)[None,:,None]*a+v[None,:,None]*b;D=b-a
    W[1]+=d[:,None]*D[0];W[3]+=2*d[:,None]*D[1]+dd[:,None]*D[0];W[4]+=d[:,None]*D[2]
    return W


class Full:
    def __init__(self,C,M,rule,safe,parent,coef,right,gamma,n):
        self.collar=C;self.rule=rule;self.previous=parent;self.coef=coef;self.M=M;self.x0=C.history[-1]
        self.ruled=safe>self.x0+2e-6
        self.left=self.x0+.64*(safe-self.x0) if self.ruled else self.x0*.67
        self.right=right;self.cwidth=min(.14*(self.right-self.left),.32*(safe-self.left)) if self.ruled else min(.00028,.25*self.left)
        self.rwidth=.006
        self.lo=Ring(self.left_values,self.left,n,1.,gamma,M.L,M.p(self.left)[0])
        self.hi=Ring(self.previous_values,self.right,n,-1.,gamma,M.L,M.p(self.right)[0])
    def previous_values(self,x,u):return self.previous.material(x,u,self.coef)[0]
    def left_values(self,x,u):
        W=self.collar.evaluate(x,u)
        if not self.ruled:return W
        a=self.x0*.53;b=self.x0
        ix=np.where(x>a)[0]
        if len(ix):W[:,ix]=mix(W[:,ix],self.rule.evaluate(x[ix],u[ix]),x[ix],a,b)
        return W
    def evaluate(self,x,u):
        W=np.empty((6,len(x),3));i=np.where(x<=self.left)[0];j=np.where(x>=self.right)[0]
        if len(i):W[:,i]=self.left_values(x[i],u[i])
        if len(j):W[:,j]=self.previous_values(x[j],u[j])
        ids=np.where((x>self.left)&(x<self.right))[0]
        if not len(ids):return W
        p=x[ids];u0=u[ids]
        A=self.lo.evaluate(p,u0);B=self.hi.evaluate(p,u0)
        Y=mix(A,B,p,self.left,self.right)
        # Short exact remainders use all the original angular labels on their open boundary collars.
        # Subtract the Taylor jets of exactly the spectrum added at each end, including the real Nyquist mode.
        l=np.where(p<self.left+self.cwidth)[0];h=np.where(p>self.right-self.rwidth)[0]
        if len(l):
            err=self.left_values(p[l],u0[l])-self.lo.evaluate(p[l],u0[l],True)
            Y[:,l]+=mix(err,np.zeros_like(err),p[l],self.left,self.left+self.cwidth)
        if len(h):
            err=self.previous_values(p[h],u0[h])-self.hi.evaluate(p[h],u0[h],True)
            Y[:,h]+=mix(np.zeros_like(err),err,p[h],self.right-self.rwidth,self.right)
        W[:,ids]=Y
        return W


def continue_negative_touch(c,end,options):
    """Restart past an isolated K=0 point only on the same nonpositive branch."""
    x=float(c.history[-1]);Q=c.state.copy();xs=list(c.history);acc=list(c.acc)
    records=[];steps=0
    for target in np.linspace(x,end,37)[1:]:
        if c.M.p((x+target)/2)[2]>1e-12 or c.M.p(target)[2]>1e-12:break
        risk=False
        while x<target-1e-14:
            f,speed=c.rhs(x,Q)
            dx=min(target-x,options['cfl']*2*np.pi/(len(c.u)*c.L*max(speed,.05)),options['max_dx'])
            if dx<1e-11 or steps>=options['step_limit']:risk=True;break
            try:
                g,_=c.rhs(x+.5*dx,Q+.5*dx*c.L*f);v,_=c.rhs(x+.5*dx,Q+.5*dx*c.L*g)
                m,_=c.rhs(x+dx,Q+dx*c.L*v);q=Q+dx*c.L*(f+2*g+2*v+m)/6
                if not np.isfinite(q).all() or min(abs(q[:,0]))<.02 or max(abs(q[:,:2]).ravel())>50:risk=True;break
            except ArithmeticError:risk=True;break
            Q=q;x+=dx;steps+=1
        if risk:break
        p,_,mu=c.M.p(x)
        ell=Q[:,0]/p;m=Q[:,1]/p**2;n=(mu/p+m*m)/ell
        xs.append(float(x));acc.append(c.L**2*n[:,None]*Q[:,11:14]);c.state=Q.copy()
        records.append(dict(x=float(x),K=float(mu/p),min_abs_ell=float(abs(ell).min()),nmax=float(abs(n).max())))
    c.history=np.array(xs);c.acc=np.array(acc);c.finish()
    return dict(steps=steps,stations=records)
