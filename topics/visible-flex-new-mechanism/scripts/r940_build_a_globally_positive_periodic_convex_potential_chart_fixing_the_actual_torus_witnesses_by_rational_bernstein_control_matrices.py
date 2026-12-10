"""Periodic gradient charts with exact fixed marks and positive Bernstein Hessians."""
from fractions import Fraction as F
from math import comb, factorial, lcm, floor
import sys
import numpy as np
from scipy.linalg import qr
from flint import fmpq, fmpq_mat
from protect_tensor_peaks_and_move_actual_marked_periods import DEN
from actual_integrable_bent_cylinder_torus_step import points

NX, NY = 10, 12
QUANT = 2**42
ORDERS = [(1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]


def axis_coefficients(size):
    coefficients = np.empty((3, 6, 6), dtype=object)
    for derivative in range(3):
        order = 5-derivative
        for offset in range(6):
            powers = []
            for k in range(order+1):
                numerator = sum((-1)**j*comb(6,j)*comb(order,k)*(offset-j)**(order-k)
                                for j in range(offset+1))
                powers.append(F(size**derivative*numerator, factorial(order)))
            for i in range(6):
                coefficients[derivative,i,offset] = sum(powers[k]*F(comb(i,k),comb(5,k))
                                                        for k in range(min(i,order)+1))
    for k in range(3):
        if any(sum(coefficients[k,i])!=int(k==0) for i in range(6)):
            raise ArithmeticError('cardinal Bernstein partition or differentiated partition')
    return coefficients


def bernstein(t):
    return [(1-t)**(5-i)*t**i*comb(5,i) for i in range(6)]


def rational_gradient(q, coefficients):
    row = [[F(0) for _ in range(NX*NY)] for _ in range(2)]
    coeff = []
    ids = []
    for x,n,A in zip(q,(NX,NY),coefficients):
        z=(x%1)*n
        cell=floor(z)
        ids.append([(cell-i)%n for i in range(6)])
        coeff.append(np.asarray(bernstein(z-cell),object)@A)
    for i,x in enumerate(ids[0]):
        for j,y in enumerate(ids[1]):
            for k,(a,b) in enumerate(ORDERS[:2]):
                row[k][x*NY+y]=coeff[0][a,i]*coeff[1][b,j]
    return row


def exact_nullspace(rows):
    def matrix(items):
        return fmpq_mat([[fmpq(x.numerator,x.denominator) for x in row] for row in items])
    A=np.array(rows,float)
    C=matrix(rows)
    rank=C.rank()
    def rref_pivots(matrix):
        reduced=matrix.rref()[0]
        return [next(j for j in range(reduced.ncols()) if reduced[i,j])
                for i in range(reduced.nrows()) if any(reduced[i,j] for j in range(reduced.ncols()))]
    _,_,row_order=qr(A.T,mode='economic',pivoting=True)
    row_ids=list(map(int,row_order[:rank]))
    if matrix([rows[i] for i in row_ids]).rank()!=rank:
        row_ids=rref_pivots(C.transpose())
    _,_,order=qr(A[row_ids],mode='economic',pivoting=True)
    piv=list(map(int,order[:rank]))
    selected=[rows[i] for i in row_ids]
    if matrix([[row[j] for j in piv] for row in selected]).rank()!=rank:
        piv=rref_pivots(matrix(selected))
    columns=sorted(set(range(A.shape[1]))-set(piv))
    R=-(matrix([[row[j] for j in piv] for row in selected]).inv()*
        matrix([[row[j] for j in columns] for row in selected]))
    S=fmpq_mat(A.shape[1],len(columns))
    for j,k in enumerate(columns):S[k,j]=1
    for i,k in enumerate(piv):
        for j in range(len(columns)):S[k,j]=R[i,j]
    test=C*S
    if any(test[i,j] for i in range(len(rows)) for j in range(len(columns))):
        raise ArithmeticError('inexact witness annihilation')
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    values=[[F(str(S[i,j])) for j in range(len(columns))] for i in range(A.shape[1])]
    scale=[max(F(1),*(abs(row[j]) for row in values)) for j in range(len(columns))]
    return [[x/scale[j] for j,x in enumerate(row)] for row in values],piv


class Potential:
    def __init__(self,B):
        ab=[axis_coefficients(n) for n in (NX,NY)]
        self.ab=[np.asarray(z,float) for z in ab]
        self.labels=sorted({int(l) for r in B.proof['signed'] for l in r['labels']})
        sample=points((25,29))
        rows=[]
        for label in self.labels:
            x,y=divmod(label,29)
            q=(F(x,25),F(y,29)); f=tuple(map(F,sample[label]))
            a=rational_gradient(q,ab)
            rows.extend(a)
            if f!=q:
                h=max(abs(f[i]-q[i]) for i in range(2))
                b=rational_gradient(f,ab)
                rows.extend([[(v-u)/h for v,u in zip(vs,us)] for vs,us in zip(b,a)])
        # The gradient annihilates constants. Set a single potential coefficient to zero.
        rows.append([F(int(i==0)) for i in range(NX*NY)])
        exact,self.pivots=exact_nullspace(rows)
        self.S=np.asarray(exact,float)
        self.dyadic=np.array([[round(x*QUANT) for x in r] for r in exact],object)
        self.cells=np.array([[(i-a)%NX*NY+(j-b)%NY for a in range(6) for b in range(6)]
                             for i in range(NX) for j in range(NY)])
        co=np.array([[[ab[0][a,i,dx]*ab[1][b,j,dy] for dx in range(6) for dy in range(6)]
                      for a,b in ORDERS[2:]] for i in range(6) for j in range(6)],object)
        self.den=lcm(*(a.denominator for a in co.flat))
        self.intcoef=np.array([[list(map(int,v*self.den)) for v in r] for r in co],object)
        self.err=np.abs(self.intcoef).sum(axis=2)
        self.hulls=np.einsum('iam,cmk->ciak',np.array(co,float),self.S[self.cells]).reshape(-1,3,self.S.shape[1])

    def at(self,q,coeff=None):
        raw=self.S if coeff is None else (self.S@coeff).reshape(-1,1)
        result=[]
        for k in range(0,len(q),400):
            block=q[k:k+400]%1
            vals=[];ids=[]
            for axis,(n,A) in enumerate(zip((NX,NY),self.ab)):
                z=block[:,axis]*n
                i=np.floor(z).astype(int);u=z-i
                vals.append(np.einsum('ps,asj->paj',np.stack(bernstein(u),axis=1),A))
                ids.append((i[:,None]-np.arange(6)[None,:])%n)
            coords=(ids[0][:,:,None]*NY+ids[1][:,None,:]).reshape(-1,36)
            xx=raw[coords]
            ans=[]
            for a,b in ORDERS:
                w=(vals[0][:,a,:,None]*vals[1][:,b,None,:]).reshape(-1,36)
                ans.append(np.einsum('pm,pmk->pk',w,xx))
            result.append(np.stack(ans,axis=1))
        return np.concatenate(result) if coeff is None else np.concatenate(result)[:,:,0]

    def floor(self,c):
        v=self.hulls@c
        lo=(v[:,0]+v[:,2]-np.hypot(v[:,0]-v[:,2],2*v[:,1]))/2.
        return 1.+float(lo.min())

    def certificate(self,ticks,den=16):
        # Dphi-I is a convex combination of these exact rational 2x2 control matrices per cell.
        u=self.dyadic@np.asarray(ticks,object)
        raw=u[self.cells]
        radius=sum(abs(int(x)) for x in ticks)
        e=self.err*radius
        h=np.stack([raw@self.intcoef[:,i,:].T for i in range(3)],axis=-1)
        D=self.den*DEN*QUANT
        a=den*(h[:,:,0]-e[None,:,0])+(den-1)*D
        b=den*(np.abs(h[:,:,1])+e[None,:,1])
        c=den*(h[:,:,2]-e[None,:,2])+(den-1)*D
        return bool(np.all(a>0) and np.all(c>0) and np.all(a*c>b*b))
