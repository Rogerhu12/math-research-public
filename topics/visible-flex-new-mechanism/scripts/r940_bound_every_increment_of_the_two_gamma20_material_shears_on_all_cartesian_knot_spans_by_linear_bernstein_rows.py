"""Spanwise Bernstein rows for both globally monotone material shears, linear in every free control."""
from fractions import Fraction as F
from math import comb, nextafter, inf
import numpy as np

def cubic(U,a,b,parity):
    mid=(a+b)/2;dx=b-a
    cur=[[F(int(U[i]<=mid<U[i+1]))] for i in range(len(U)-1)]
    for p in range(1,4):
        nxt=[]
        for i in range(len(cur)-1):
            q=[F(0)]*(p+1)
            l=U[i+p]-U[i];r=U[i+p+1]-U[i+1]
            if l:
                for j,x in enumerate(cur[i]):
                    q[j]+=(a-U[i])*x/l;q[j+1]+=dx*x/l
            if r:
                for j,x in enumerate(cur[i+1]):
                    q[j]+=(U[i+p+1]-a)*x/r;q[j+1]-=dx*x/r
            nxt.append(q)
        cur=nxt
    M=len(cur);A=np.asarray(cur,dtype=object);A=A[:M//2]+parity*A[::-1][:M//2]
    bez=np.asarray([[sum(A[i,j]*F(comb(k,j),comb(3,j)) for j in range(k+1)) for i in range(M//2)] for k in range(4)],dtype=object)
    return bez
def times(a,b):
    c={}
    for (i,j),v in a.items():
        for (k,m),w in b.items():c[i+k,j+m]=c.get((i+k,j+m),F(0))+v*w
    return c
def gate(x,y):
    u,v=x[0],y[0];h=x[1]-u;l=y[1]-v
    a={(0,0):1-u*u-v*v,(1,0):-2*u*h,(2,0):-h*h,(0,1):-2*v*l,(0,2):-l*l}
    power=times(times(a,a),a)
    return [[sum(w*F(comb(i,k),comb(6,k))*F(comb(j,m),comb(6,m))
                 for (k,m),w in power.items() if k<=i and m<=j) for j in range(7)] for i in range(7)]
def elevation(i,j):
    return F(comb(3,i)*comb(6,j),comb(9,i+j))
def lower(v):
    f=float(v)
    if F.from_float(f)>v:f=nextafter(f,-inf)
    if F.from_float(f)>v:raise ArithmeticError("Bernstein export")
    return f
class Coefficients:
    def __init__(self,shear):
        U=[F(float(x)) for x in shear.B.t];self.k=shear.k
        cut=sorted({F(0),*[x for x in U if x>=0]})
        spans=list(zip(cut[:-1],cut[1:]));self.cells=[[],[]];self.rows=[[],[]]
        for a in spans:
            for b in spans:
                if a[0]**2+b[0]**2>=1:continue
                g=gate(a,b)
                # Linear multiplication P(3,3)*gate(6,6) to degree (9,9).
                mult=np.full((10,10,4,4),F(0),dtype=object)
                for i in range(4):
                    for j in range(4):
                        for h in range(7):
                            for l in range(7):mult[i+h,j+l,i,j]=elevation(i,h)*elevation(j,l)*g[h][l]
                for ax in range(2):
                    X=cubic(U,*a,-1 if ax==0 else 1);Y=cubic(U,*b,-1 if ax==1 else 1)
                    D=np.diff(mult,axis=ax)*F(9)/(a[1]-a[0] if ax==0 else b[1]-b[0])
                    D=D.reshape(-1,16);self.cells[ax].append((X,Y,D))
                    # Full q is row-major over the independent mirror basis.
                    Z=(np.asarray(X,float)[:,None,:,None]*np.asarray(Y,float)[None,:,None,:]).reshape(16,self.k**2)
                    self.rows[ax].append(np.asarray(D,float)@Z)
        self.rows=[np.vstack(a) for a in self.rows]
    def numerical(self,q):
        return [float((1+R@x).min()) for R,x in zip(self.rows,np.split(q,2))]
    def directed(self,q):
        ans=[]
        for cells,flat in zip(self.cells,np.split(q,2)):
            C=np.asarray([F.from_float(float(v)) for v in flat],dtype=object).reshape(self.k,self.k)
            low=F(1)
            for X,Y,D in cells:
                signed=1+D@(X@C@Y.T).reshape(-1)
                low=min(low,min(signed))
            ans.append(lower(low))
        return ans
    def rows_at(self,q,trust,marg=.12):
        # Retain every coefficient that can cross marg anywhere in this coordinate trust box.
        R=[];b=[];n=len(q)//2
        for k,(d,x) in enumerate(zip(self.rows,np.split(q,2))):
            cur=1+d@x;keep=cur-np.abs(d).sum(axis=1)*trust<marg+1.e-6
            a=np.zeros((keep.sum(),2*n));a[:,k*n:(k+1)*n]=-d[keep]
            R.append(a);b.append(cur[keep]-marg)
        return np.vstack(R),np.concatenate(b)
