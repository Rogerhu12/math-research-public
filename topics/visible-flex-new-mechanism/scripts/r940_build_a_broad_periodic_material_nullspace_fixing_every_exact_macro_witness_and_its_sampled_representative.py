"""Global material nullspace of both representatives of the actual motion witnesses."""
from fractions import Fraction as F
import numpy as np
from scipy.linalg import qr
from flint import fmpq,fmpq_mat
from protect_tensor_peaks_and_move_actual_marked_periods import DEN,jets
from actual_integrable_bent_cylinder_torus_step import points

NX,NY=10,12
R=F(3,16)
LAMBDA=2**35
GRAD=2**12


def circ(x):return abs((x+F(1,2))%1-F(1,2))
def scalar(x,c):
    d=sum(circ(u-v)**2 for u,v in zip(x,c))
    return max(F(0),1-d/R**2)**4
def fl(v):return fmpq(v.numerator,v.denominator)
def ceilrat(x):return -((-x.numerator)//x.denominator)


class Chart:
    def __init__(self,B):
        labels=sorted({int(l) for r in B.proof['signed'] for l in r['labels']})
        self.centers=[(F(2*i+1,2*NX),F(2*j+1,2*NY)) for i in range(NX) for j in range(NY)]
        self.coords=np.array(self.centers,float);samples=points((25,29));rows=[]
        for label in labels:
            i,j=divmod(label,29);a=(F(i,25),F(j,29));b=tuple(map(F,samples[label]))
            u=[scalar(a,c) for c in self.centers];rows.append(u)
            if b!=a:
                span=max(circ(x-y) for x,y in zip(a,b))
                rows.append([(scalar(b,c)-v)/span for c,v in zip(self.centers,u)])
        float_rows=np.asarray(rows,float)
        _,_,rowids=qr(float_rows.T,mode='economic',pivoting=True)
        rank=int(np.linalg.matrix_rank(float_rows))
        _,_,cols=qr(float_rows[rowids[:rank]],mode='economic',pivoting=True)
        piv=list(map(int,cols[:rank]));free=sorted(set(range(len(self.centers)))-set(piv))
        C=fmpq_mat([[fl(x) for x in row] for row in rows])
        P=fmpq_mat([[fl(rows[i][j]) for j in piv] for i in rowids[:rank]])
        N=fmpq_mat([[fl(rows[i][j]) for j in free] for i in rowids[:rank]])
        Rmat=-(P.inv()*N);S=fmpq_mat(len(self.centers),len(free))
        for i,j in enumerate(free):S[j,i]=1
        for i,j in enumerate(piv):
            for k in range(len(free)):S[j,k]=Rmat[i,k]
        resid=C*S
        if any(resid[i,j]!=0 for i in range(len(rows)) for j in range(len(free))):
            raise ArithmeticError('rational nullspace missed a registered witness')
        exact=[[F(str(S[i,j])) for j in range(len(free))] for i in range(len(self.centers))]
        self.S=np.array(exact,float);self.Sdy=np.array([[round(LAMBDA*x) for x in row] for row in exact],dtype=object)
        self.labels=labels;self.rank=rank;self.piv=piv
        m=24;grad=[]
        for i in range(m):
            for j in range(m):
                q=(F(2*i+1,2*m),F(2*j+1,2*m));v=[]
                for c in self.centers:
                    dx=[circ(x-y) for x,y in zip(q,c)];h=F(1,2*m)
                    lo=sum(max(F(0),w-h)**2 for w in dx)
                    hi=sum(min(F(1,2),w+h) for w in dx)
                    g=min(2/R,8*hi/R**2*max(F(0),1-lo/R**2)**3)
                    v.append(ceilrat(g*GRAD))
                grad.append(v)
        self.grad=np.asarray(grad,dtype=np.int64)
    def at(self,q):
        return jets(q,self.coords,float(R))[:,:3]@self.S
    def lip(self,ticks):
        # Compute an integer majorant for every physical box. Enclose every rational coefficient before using it.
        u=ticks.astype(object);raw=self.Sdy@u
        err=np.sum(np.abs(u),axis=0)
        l1=np.sum(np.abs(raw)+err[None,:],axis=1)
        # Rescale upward to a small dyadic to avoid overflowing machine integers in the spatial bound.
        L=2**26;den=DEN*LAMBDA
        budget=np.asarray([(int(x)*L+den-1)//den for x in l1],dtype=np.int64)
        if max(budget)>1<<28:raise ArithmeticError('unbounded chart field')
        return int((self.grad@budget).max())/(GRAD*L)
    def rounded(self,u):
        ticks=np.rint(u*DEN).astype(np.int64)
        for _ in range(40):
            lip=self.lip(ticks)
            if lip<.72:return ticks,lip
            ticks=np.trunc(ticks/2).astype(np.int64)
        raise ArithmeticError('material derivative')
