"""Directed curvature and positive curvature mass for the full three-component positive spatial metric fitted on the corrected torus."""
from pathlib import Path
from math import factorial, comb
from fractions import Fraction
import numpy as np
from entire_intrinsic_density import enclose as P,add,mul,neg,inv,divide,absolute_bound as mag,down,up,TAU,exp_bound,FourierTorus
from canonical_joint_normal import report

JET=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def sub(a,b):return add(a,neg(b))
def total(v):
    out=P(0.)
    for a in v:out=add(out,a)
    return out
def scale(a,x):return mul(P(float(x)),a)
def square(x):
    lo,hi=x
    return np.maximum(0.,down(np.where((lo<=0)&(hi>=0),0.,np.minimum(lo*lo,hi*hi)))),up(np.maximum(lo*lo,hi*hi))
def get(a,i):return a[0][i],a[1][i]
def widen(a,e):return down(a[0]-e),up(a[1]+e)
def entry(a,j):return a[0][...,j],a[1][...,j]
def diff(c,axis,n):
    return scale(sub(c,(np.roll(c[0],1,axis),np.roll(c[1],1,axis))),n)
def dot(a,b):return total(mul(x,y) for x,y in zip(a,b))


class Field:
    def __init__(self,p):
        raw=np.load(p/'full-three-component-positive-comparison-tensor-on-the-corrected-eight-step-torus.npz')
        self.k=raw['frequencies'];self.cs,self.sn=np.split(raw['logdensity'],2);self.A=float(raw['area'])
        self.F=FourierTorus(self.k,self.cs,self.sn,raw['H'][0],self.A);self.Z=self.F.normalizer()
        self.n,self.m=map(int,raw['control_shape']);C=raw['deviation'].reshape(self.n,self.m,3);S=raw['S']
        def component(i,j):
            return total((mul(mul(P(S[i,0]),P(S[j,0])),add(P(1.),P(C[:,:,0]))),
                          mul(add(mul(P(S[i,0]),P(S[j,1])),mul(P(S[i,1]),P(S[j,0]))),P(C[:,:,1])),
                          mul(mul(P(S[i,1]),P(S[j,1])),add(P(1.),P(C[:,:,2])))))
        B=[component(*q) for q in ((0,0),(0,1),(1,1))]
        self.ctrl={(0,0):tuple(np.stack([a[j] for a in B],axis=-1) for j in (0,1))}
        for order in range(1,4):
            for a in range(order+1):
                b=order-a
                self.ctrl[a,b]=diff(self.ctrl[a-1,b],0,self.n) if a else diff(self.ctrl[a,b-1],1,self.m)
        self.um={};self.cache={}
        for a,b in list(self.ctrl):
            self.um[a,b]=total(mul(P(up(abs(c)+abs(s))),mul(self.factor(i,a,True),self.factor(j,b,True)))
                for (i,j),c,s in zip(self.k,self.cs,self.sn))[1]
        # The stored cap is larger than D0/10 of this actual corrected field.
        self.r=up(263486453/1e9)

    def factor(self,i,a,ab=False):
        v=mul(TAU,P(float(abs(i) if ab else i)));out=P(1.)
        for unused in range(a):out=mul(out,v)
        return out

    def cardinal(self,n,degree,N):
        key=n,degree,N
        if key in self.cache:return self.cache[key]
        x=(2*np.arange(N,dtype='int64')+1)*n
        base=x//(2*N)
        j=base[:,None]+np.arange(-2,4)[None]
        v=x[:,None]/(2*N)-j+3  # These are dyadic and fit exactly in binary64 for the prescribed N.
        ans=P(np.zeros_like(v))
        for a in range(degree+2):
            y=P(np.maximum(v-a,0.));term=P(np.ones_like(v))
            for unused in range(degree):term=mul(term,y)
            ans=add(ans,scale(term,(-1)**a*comb(degree+1,a)))
        ans=divide(ans,P(float(factorial(degree))))
        w=(np.where((v>0)&(v<degree+1),np.maximum(ans[0],0.),0.),
           np.where((v>0)&(v<degree+1),np.minimum(ans[1],1.),0.))
        self.cache[key]=j%n,w
        return self.cache[key]

    def poly(self,ix,iy,N,a,b,point):
        I,wi=self.cardinal(self.n,5-a,N);J,wj=self.cardinal(self.m,5-b,N)
        cx=self.ctrl[a,b];v=P(np.zeros((len(ix),3)))
        for i in range(6):
            for j in range(6):
                w=mul(get(wi,(ix,i)),get(wj,(iy,j)))
                d=get(cx,(I[ix,i],J[iy,j]))
                v=add(v,mul((w[0][:,None],w[1][:,None]),d))
        if not point:
            h=up(.5/N)
            supreme=up(mag(self.ctrl[a+1,b]).max(axis=(0,1))+mag(self.ctrl[a,b+1]).max(axis=(0,1)))
            v=widen(v,up(h*supreme))
        return [entry(v,i) for i in range(3)]

    def fourier(self,ix,iy,N,point):
        sin,cos=self.F.trig(2*N)
        U=[P(np.zeros(len(ix))) for _ in JET]
        for (i,j),c,s in zip(self.k,self.cs,self.sn):
            ids=((2*ix+1)*i+(2*iy+1)*j)%(2*N);co,si=get(cos,ids),get(sin,ids)
            g=add(mul(P(c),co),mul(P(s),si));dg=sub(mul(P(s),co),mul(P(c),si))
            for k,(a,b) in enumerate(JET):
                x=(g,dg,neg(g))[(a+b)]
                U[k]=add(U[k],mul(x,mul(self.factor(i,a),self.factor(j,b))))
        if not point:
            for k,(a,b) in enumerate(JET):
                U[k]=widen(U[k],up(up(.5/N)*up(self.um[a+1,b]+self.um[a,b+1])))
        return U

    def evaluate(self,ix,iy,N,point):
        g,x,y,xx,xy,yy=[self.poly(ix,iy,N,a,b,point) for a,b in JET]
        u,ux,uy,uxx,uxy,uyy=self.fourier(ix,iy,N,point)
        den=sub(mul(g[0],g[2]),square(g[1]))
        if np.any(den[0]<=0):raise ArithmeticError('unresolved determinant; start finer')
        E=[divide(g[2],den),divide(neg(g[1]),den),divide(g[0],den)]
        def apply(v):return [dot((E[0],E[1]),v),dot((E[1],E[2]),v)]
        p=[scale(x[0],.5),sub(x[1],scale(y[0],.5))]
        q=[scale(y[0],.5),scale(x[2],.5)]
        h=[sub(y[1],scale(x[2],.5)),scale(y[2],.5)]
        R=add(sub(xy[1],scale(add(yy[0],xx[2]),.5)),sub(dot(q,apply(q)),dot(p,apply(h))))
        drift=apply([dot([E[0],scale(E[1],2.),E[2]],[p[j],q[j],h[j]]) for j in (0,1)])
        lap=sub(dot([E[0],scale(E[1],2.),E[2]],[uxx,uxy,uyy]),dot(drift,[ux,uy]))
        core=sub(divide(R,den),scale(lap,.5))
        rho=divide(mul(P(self.A),exp_bound(u)),self.Z)
        k=divide(mul(square(P(self.r)),core),rho)
        area=(down(np.sqrt(den[0])),up(np.sqrt(den[1])))
        return k,mul(core,area)

    def proof(self):
        N=32;X,Y=np.indices((N,N),dtype='int64').reshape(2,-1);rows=[]
        upper=0.;mass=0.;total_leaves=0
        while len(X) and N<=4096:
            keep=[];old=len(X);example=None
            for off in range(0,old,768):
                x=X[off:off+768];y=Y[off:off+768]
                v,w=self.evaluate(x,y,N,False);passed=mag(v)<1.
                # Delay coarsely estimated positive mass until finite-cell scales can resolve its sign.
                if N<64:passed[:]=False
                if np.any(passed):
                    upper=max(upper,float(mag(v)[passed].max()));total_leaves+=int(passed.sum())
                    nums=np.maximum(0.,w[0][passed])/(N*N)
                    # Each denominator is a power of two; outward addition uses a binary summation tree.
                    from entire_intrinsic_density import sum_interval
                    mass=down(mass+sum_interval(P(nums))[0])
                bad=np.where(~passed)[0]
                if len(bad):
                    at=self.evaluate(x[bad],y[bad],N,True)[0]
                    strict=np.where((at[0]>1.)|(at[1]<-1.))[0]
                    if len(strict):
                        j=bad[strict[0]];example=[int(x[j]),int(y[j]),N,float(at[0][strict[0]]),float(at[1][strict[0]])]
                    keep.extend((off+bad).tolist())
                if example:break
            rows.append([N,old,len(keep),upper,float(mass)])
            print('all-cell full spatial metric normalized curvature',rows[-1],flush=True)
            if example:return dict(positive_mass_lower=float(mass),counterexample=example,levels=rows)
            x,y=X[keep],Y[keep]
            X=(2*x[:,None]+[0,0,1,1]).reshape(-1);Y=(2*y[:,None]+[0,1,0,1]).reshape(-1);N*=2
        return dict(positive_mass_lower=float(mass),normalized_curvature_upper_accepted=upper,
                    residual_cells=len(X),accepted=total_leaves,r=float(self.r),levels=rows)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    ans=Field(p).proof()
    report(out,'directed-curvature-and-positive-mass-of-the-actual-free-three-component-torus-metric.json',ans)
    print('whole intrinsic curvature and positive mass of the actual released tensor',ans,flush=True)


if __name__=='__main__':main()
