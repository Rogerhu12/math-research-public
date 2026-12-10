"""Flat ruled disk, exterior rim Darboux data, and directed signed mark bounds."""
from pathlib import Path
from fractions import Fraction
import hashlib,json,sys
import numpy as np
from flint import arb,ctx,fmpq

def step(t):
    x=np.clip(t,0.,1.);return x**3*(10+x*(-15+6*x))
def primitive(t):
    x=np.clip(t,0.,1.);return x**4*(2.5+x*(-3+x))+np.maximum(0.,t-1)
class Source:
    def __init__(self,cfg):
        self.l=float(cfg['l']);self.r=float(cfg['r']);self.k=np.asarray(cfg['k'],float)
        self.C=self.l;self.q=1.;self.e=float(cfg['half_smoothing'])
        self.br=np.linspace(-self.l,self.l,len(self.k)+1)[1:-1];self.dk=np.diff(self.k)
        self.offset=self._original(0.)
        self.knots=np.unique(np.r_[-self.l,0.,self.l,self.br-self.e,self.br+self.e])
        u,w=np.polynomial.legendre.leggauss(16);self.nodes=(1+u)/2;self.w=w/2
        X=np.vstack((np.zeros(2),np.cumsum(self._integrate(self.knots[:-1],self.knots[1:]),axis=0)))
        self.prefix=X-X[np.argmin(abs(self.knots))]
    def _original(self,x):
        x=np.asarray(x)
        return self.k[0]*(x+self.l)+2*self.e*(primitive((x[...,None]-self.br+self.e)/(2*self.e))@self.dk)
    def _integrate(self,a,b):
        ang=self._original(a[...,None]+(b-a)[...,None]*self.nodes)-self.offset
        return (b-a)[...,None]*np.stack((np.cos(ang)@self.w,np.sin(ang)@self.w),axis=-1)
    def disk(self,s,theta):
        s,theta=np.broadcast_arrays(np.asarray(s,float),np.asarray(theta,float))
        cu=np.cos(theta);su=np.sin(theta);x=s*cu;theta0=self._original(x)-self.offset
        j=np.clip(np.searchsorted(self.knots,x,side='right')-1,0,len(self.knots)-1)
        g=self.prefix[j]+self._integrate(self.knots[j],x);co=np.cos(theta0);si=np.sin(theta0)
        K=self.k[0]+step((x[...,None]-self.br+self.e)/(2*self.e))@self.dk
        vector=lambda *xs:np.stack(xs,axis=-1)
        X=vector(g[...,0],s*su,g[...,1]);N=vector(si,np.zeros_like(x),-co)
        T=vector(-co*su,cu,-si*su);V=vector(co*cu,su,si*cu)
        k=K*su**2;m=-K*su*cu;n=K*cu**2
        return dict(X=X,T=T,V=V,N=N,k=k,m=m,n=n,Fs=V,Fu=s[...,None]*T,
                    Fss=-n[...,None]*N,Fsu=T-(s*m)[...,None]*N,Fuu=-s[...,None]*V-(s*s*k)[...,None]*N)
    def at(self,u):
        u=np.asarray(u,float);a=self.disk(np.full_like(u,self.l),u)
        return dict(a,theta=u,C=self.C,q=self.q,a=self.C*a['k'])

def ar(x):
    a=Fraction(str(x));return arb(fmpq(a.numerator,a.denominator))
def det(A):
    return sum(A[0][i]*(A[1][(i+1)%3]*A[2][(i+2)%3]-A[1][(i+2)%3]*A[2][(i+1)%3]) for i in range(3))
def multiply(A,B):
    return [[sum(a*b for a,b in zip(x,y)) for y in zip(*B)] for x in A]
def pd(A):
    return A[0][0]>0 and A[0][0]*A[1][1]>A[0][1]*A[1][0] and det(A)>0
class Directed:
    def __init__(self,cfg):
        self.l=ar(cfg['l']);self.r=ar(cfg['r']);self.k=list(map(ar,cfg['k']));self.w=2*self.l/len(self.k)
        self.ph=ar(cfg['phase']);self.err=(4*len(self.k)*ar(cfg['half_smoothing'])**2).upper()
    def at(self,x,smooth=True):
        th=arb(0);X=arb(0);Z=arb(0)
        for i,k in enumerate(self.k):
            d=x+self.l-i*self.w
            if i>0:
                if d<0:d=arb(0)
                elif not d>0:d=d.union(arb(0))
            if i+1<len(self.k):
                if d>self.w:d=self.w
                elif not d<self.w:d=d.union(self.w)
            if k==0:
                X+=d*th.cos();Z+=d*th.sin()
            else:
                X+=((th+k*d).sin()-th.sin())/k
                Z+=(th.cos()-(th+k*d).cos())/k
            th+=k*d
        err=arb(0,self.err) if smooth else arb(0)
        return [X+err,Z+err],th
    def point(self,s,u):
        g,_=self.at(self.l*s*u.cos(),False);return [g[0],self.l*s*u.sin(),g[1]]
    def edge(self,extra):
        P=[];T=[];angle=[]
        for j in [-1,1]:
            g,t=self.at(j*(self.l+extra));P.append([g[0]-self.r*t.sin(),g[1]+self.r*t.cos()])
            T.append([t.cos(),t.sin()]);angle.append(t)
        d=[a-b for a,b in zip(*P)];cross=lambda a,b:a[0]*b[1]-a[1]*b[0]
        a=cross(T[1],d);b=cross(d,T[0]);v=angle[1]-angle[0]
        assert a>0 and b>0 and arb.pi()<v and v<2*arb.pi()
        return list(map(str,[a.lower(),b.lower(),v]))
    def mark(self,st,sgn):
        w=[ar(q) for _,_,q in st];total=sum(w);w=[v/total for v in w]
        def centered(off):
            a=[self.point(ar(r),ar(t)+off) for r,t,_ in st]
            m=[sum(p[i]*v for p,v in zip(a,w)) for i in range(3)]
            return [[p[i]-m[i] for i in range(3)] for p in a]
        A=centered(0);B=centered(self.ph)
        C=[[sum(a[i]*b[j]*q for a,b,q in zip(A,B,w)) for j in range(3)] for i in range(3)]
        E=sum(q*sum(x*x for x in a+b) for a,b,q in zip(A,B,w))
        M=np.asarray([[float(c.mid()) for c in row] for row in C])
        _,sv,V=np.linalg.svd(M);Q=V.T@np.diag(sv+1e-8)@V
        P=[[ar(format(float((Q[i,j]+Q[j,i])/2),'.16g')) for j in range(3)] for i in range(3)]
        assert pd(P)
        inv=[[((P[(j+1)%3][(i+1)%3]*P[(j+2)%3][(i+2)%3]-P[(j+1)%3][(i+2)%3]*P[(j+2)%3][(i+1)%3])/det(P)) for j in range(3)] for i in range(3)]
        G=multiply(list(zip(*C)),C);tr=lambda B:sum(B[j][j] for j in range(3))
        upper=(tr(P)+tr(multiply(inv,G)))/2
        if sgn*det(C)<0:
            a=ar(format(float(sv[-1]*(1-1e-6)),'.16g'))
            assert pd([[G[i][j]-(a*a if i==j else 0) for j in range(3)] for i in range(3)])
            upper-=2*a
        return ((E-2*upper).sqrt()-2*ar(2).sqrt()*self.err).lower()
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    ctx.prec=192
    for name,p in cfg['waists'].items():
        src=Source(p);proof=Directed(p)
        rims=src.at(2*np.pi*np.arange(8192)/8192);ff=out/(name+'-full-material-rim.npz')
        np.savez_compressed(ff,**rims)
        D=2*(proof.l+ar(p['sphere_pad'])+proof.r)
        pos=proof.mark(p['positive'],1);neg=proof.mark(p['negative'],-1)
        res=dict(core_turn_and_chord=proof.edge(ar(p['extra_arc'])),D_upper=str(D.upper()),
                 reach_lower=str(proof.r),signed_lower=[str(pos),str(neg)],
                 complete_bare_budget=bool(proof.r>D/10 and pos>.3*D and neg>.3*D),
                 member_sha256=hashlib.sha256(ff.read_bytes()).hexdigest())
        print(json.dumps({name:res}),flush=True)
        (out/(name+'-continuous-initial-geometry-and-marks.json')).write_text(json.dumps(res))
if __name__=='__main__':main()
