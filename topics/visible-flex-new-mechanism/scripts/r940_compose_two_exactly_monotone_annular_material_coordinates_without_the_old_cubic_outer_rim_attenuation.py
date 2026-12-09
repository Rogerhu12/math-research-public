"""Positive radial and angular material coordinates supported away from the exact circle, with directed polynomial checks."""
from fractions import Fraction as F
from math import comb
import numpy as np

def cubic(x):
    a=np.abs(x);s=np.sign(x)
    p=np.where(a<=1,(4-6*x*x+3*a**3)/6,np.maximum(0.,2-a)**3/6)
    dp=np.where(a<=1,-2*x+1.5*x*a,-s*np.maximum(0.,2-a)**2/2)
    dd=np.where(a<=1,-2+3*a,np.maximum(0.,2-a))
    return p,dp,dd

def exact_cubic(x,d):
    a=abs(x)
    if a>=2:return F(0)
    if a<=1:return (4-6*x*x+3*a**3)/6 if d==0 else -2*x+3*x*a/2
    return (2-a)**3/6 if d==0 else -(1 if x>0 else -1)*(2-a)**2/2

def inv(a):
    n=len(a);A=[list(r)+[F(int(i==j)) for j in range(n)] for i,r in enumerate(a)]
    for i in range(n):
        k=next(j for j in range(i,n) if A[j][i]);A[i],A[k]=A[k],A[i]
        v=A[i][i];A[i]=[x/v for x in A[i]]
        for j in range(n):
            if j!=i:
                v=A[j][i];A[j]=[x-v*y for x,y in zip(A[j],A[i])]
    return np.asarray([r[n:] for r in A],dtype=object)

def bez(n):
    return inv([[comb(n,k)*F(j,n)**k*(1-F(j,n))**(n-k) for k in range(n+1)] for j in range(n+1)])

class Annular:
    def __init__(self,S):
        self.J=5
        top=min(.979,1-1.25*.06/S)
        # Store binary rational centers/widths and use these same numbers in every proof.
        centers=[(c,.069) for c in np.arange(.255,top-.138+1.e-9,.062)]
        centers += [(c,.025) for c in np.arange(.78,top-.05+1.e-9,.021)]
        centers += [(top-2*.013,.013),(top-3.33*.013,.013)]
        self.ch=np.round(np.asarray(centers)*32768)/32768;self.n=len(self.ch)
        if max(self.ch[:,0]+2*self.ch[:,1])>=1-.06/S:raise ArithmeticError("chart would reach the exact collar")
        self.nr=self.n*(self.J+1);self.nt=self.n*self.J;self.size=self.nr+self.nt
    def basis(self,r,t,axis,second=False):
        c,h=self.ch.T
        B,Bp,Bpp=cubic((r[:,None]-c)/h);Bp=Bp/h;Bpp=Bpp/(h*h)
        k=2*np.arange(0 if axis==0 else 1,self.J+1);kt=t[:,None]*k
        f,ft=(np.cos(kt),-k*np.sin(kt)) if axis==0 else (np.sin(kt),k*np.cos(kt))
        def prod(a,b):return np.einsum("ni,nj->nij",a,b).reshape(len(r),-1)
        p=(prod(B,f),prod(Bp,f),prod(B,ft))
        return p+(prod(Bpp,f),prod(Bp,ft)) if second else p

class Proof:
    def __init__(self,layer):
        ch=[[F(float(x)) for x in q] for q in layer.ch];J=layer.J
        cuts=sorted({F(0),F(1),*[c+j*w for c,w in ch for j in (-2,-1,0,1,2)]})
        self.r=[];self.a=[];self.matrix=[]
        V=bez(3);U=bez(J)
        for ax in (0,1):
            rs=[];aa=[]
            for lo,hi in zip(cuts,cuts[1:]):
                Z=np.asarray([[exact_cubic((lo+(hi-lo)*F(k,3)-c)/h,1-ax)/(h if ax==0 else 1)
                               for c,h in ch] for k in range(4)],dtype=object)
                rs.append(V@Z)
            for s in range(10):
                pts=[-1+F(2,10)*(s+F(i,J)) for i in range(J+1)]
                ys=[]
                for y in pts:
                    T=[F(1),y]
                    for k in range(2,J+1):T.append(2*y*T[-1]-T[-2])
                    ys.append(T if ax==0 else [2*k*T[k] for k in range(1,J+1)])
                aa.append(U@np.asarray(ys,dtype=object))
            R=np.vstack(rs);A=np.vstack(aa);self.r.append(R);self.a.append(A)
            self.matrix.append(np.einsum("ik,jl->ijkl",np.asarray(R,float),np.asarray(A,float)).reshape(R.shape[0]*A.shape[0],-1))
        self.layer=layer
    def split(self,q):return q[:self.layer.nr],q[self.layer.nr:]
    def numerical(self,q):return [float(np.min(1+M@x)) for M,x in zip(self.matrix,self.split(q))]
    def directed(self,q):
        out=[]
        for R,A,x in zip(self.r,self.a,self.split(q)):
            C=np.asarray([F(float(v)) for v in x],dtype=object).reshape(R.shape[1],A.shape[1])
            low=min((1+R@C@A.T).reshape(-1));z=float(low)
            if F(z)>low:z=np.nextafter(z,-np.inf)
            if F(float(z))>low:raise ArithmeticError("failed directed derivative export")
            out.append(float(z))
        return out
    def rows(self,q,lim,floor):
        rows=[];bounds=[];k=self.layer.nr
        for a,(M,x,l) in enumerate(zip(self.matrix,self.split(q),self.split(lim))):
            v=1+M@x;keep=v-abs(M)@l<floor+.002
            m=np.zeros((np.count_nonzero(keep),len(q)))
            m[:,slice(0,k) if a==0 else slice(k,None)]=-M[keep]
            rows.append(m);bounds.append(v[keep]-floor)
        return np.vstack(rows),np.concatenate(bounds)
