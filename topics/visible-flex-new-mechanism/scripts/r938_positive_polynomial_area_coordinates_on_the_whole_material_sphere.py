"""Positive polynomial area coordinates on the full round sphere, including both pole jets."""
from fractions import Fraction as Q
from math import comb,factorial
import numpy as np
from numpy.polynomial import polynomial as poly


def mean_monomial(i,j):
    if i%2 or j%2:return Q(0)
    a,b=i//2,j//2
    return Q(factorial(i)*factorial(j),4**(a+b)*factorial(a)*factorial(b)*factorial(a+b))


def solve_q(A,b):
    a=[list(row)+[v] for row,v in zip(A,b,strict=True)]
    for j in range(len(a)):
        pivot=next(i for i in range(j,len(a)) if a[i][j])
        a[j],a[pivot]=a[pivot],a[j]
        d=a[j][j];a[j]=[v/d for v in a[j]]
        for i in range(len(a)):
            if i!=j and a[i][j]:
                c=a[i][j];a[i]=[u-c*v for u,v in zip(a[i],a[j],strict=True)]
    return [row[-1] for row in a]


def polynomial_data(terms,epsilon):
    epsilon=Q(epsilon)
    if epsilon<=0:raise ValueError('the positive density floor must be strictly positive')
    S={(0,0,0):Q(epsilon)}
    pairs=[(tuple(map(int,ij)),Q(float(c))) for ij,c in terms]
    for (i,a) in pairs:
        if min(i)<0 or len(i)!=3:raise ValueError('expected three nonnegative exponents')
        for j,b in pairs:
            key=tuple(u+v for u,v in zip(i,j,strict=True));S[key]=S.get(key,Q(0))+a*b
    return positive_data(S)


def positive_data(S,exact=False):
    groups={}
    for (i,j,k),coef in S.items():
        m=i+j;groups.setdefault((m,k),[Q(0)]*(m+1))[i]+=coef
    degree=max(m+k for m,k in groups);mean=[Q(0)]*(degree+1);primitive={}
    for (m,k),vec in groups.items():
        invariant=[Q(comb(m//2,i//2)) if not m%2 and not i%2 else Q(0) for i in range(m+1)]
        avg=[mean_monomial(i,m-i) for i in range(m+1)]
        value=sum(a*b for a,b in zip(avg,vec,strict=True))
        for j in range(m//2+1):
            mean[k+2*j]+=value*(-1)**j*comb(m//2,j)
        # The rotation generator plus its zero-mode projection is invertible.
        mat=[[invariant[i]*avg[j] for j in range(m+1)] for i in range(m+1)]
        for j in range(m+1):
            if j:mat[j-1][j]-=j
            if j<m:mat[j+1][j]+=m-j
        u=solve_q(mat,[x-value*y for x,y in zip(vec,invariant,strict=True)])
        primitive.update({(j,m-j,k):a for j,a in enumerate(u) if a})
    mass=sum(x/Q(i+1) for i,x in enumerate(mean) if i%2==0)
    if mass<=0:raise ArithmeticError('positive spherical mass expected')
    Z=[Q(0)]+[c/(mass*(j+1)) for j,c in enumerate(mean)]
    Z[0]=-1-sum(c*(-1)**j for j,c in enumerate(Z))
    if sum(Z)!=1:raise ArithmeticError('polar endpoint sum')
    def quotient(sign):
        # (1+sign Z)/(1+sign z), with exactly cancelled endpoint zero.
        P=[sign*x for x in Z];P[0]+=1
        out=[P[0]]
        for c in P[1:-1]:out.append(c-sign*out[-1])
        if P[-1]!=sign*out[-1]:raise ArithmeticError('polar division failed')
        return out
    output=(mean,Z,quotient(-1),quotient(1),mass,primitive)
    if exact:return output
    asfloat=lambda xs:np.array([float(x) for x in xs],dtype=float)
    return (*[asfloat(v) for v in output[:4]],float(mass),{k:float(v) for k,v in primitive.items()})


def derivative_table(data):
    def derivative(d,j):
        result={}
        for key,c in d.items():
            if key[j]:
                p=list(key);p[j]-=1;result[tuple(p)]=key[j]*c
        return result
    first=[derivative(data,i) for i in range(3)]
    return data,first,[[derivative(first[i],j) for j in range(3)] for i in range(3)]


def univar(c,x,order=2):
    return tuple(poly.polyval(x,poly.polyder(c,i)) for i in range(order+1))


def rot(P,s):
    c=np.cos(s);v=np.sin(s)
    return np.column_stack((c*P[:,0]-v*P[:,1],v*P[:,0]+c*P[:,1]))


def perp(P):return np.column_stack((-P[:,1],P[:,0]))


class AreaProfile:
    def __init__(self,terms,epsilon):
        self.mean,self.Z,self.left,self.right,self.mass,U=polynomial_data(terms,epsilon)
        self.U=derivative_table(U);self.degree=max([0]+[max(key) for key in U])

    def scale(self,z,amount):
        L,L1,L2=univar(self.left,z);R,R1,R2=univar(self.right,z)
        L=(1.-amount)+amount*L;R=(1.-amount)+amount*R
        L1=amount*L1;L2=amount*L2;R1=amount*R1;R2=amount*R2
        k=np.sqrt(L*R);d=(L1*R+L*R1)/(2*k)
        dd=(L2*R+2*L1*R1+L*R2-2*d*d)/(2*k)
        return k,d,dd

    def primitive(self,P,amount,jets):
        x,y,z=P.T
        powers=[np.power(v[:,None],np.arange(self.degree+1)[None]) for v in (x,y,z)]
        def evaluate(d):
            v=np.zeros(len(P))
            for (i,j,k),a in d.items():v+=a*powers[0][:,i]*powers[1][:,j]*powers[2][:,k]
            return v
        b,b1,b2=univar(self.mean,z);b=amount*b+(1-amount)*self.mass
        inv=1./b;v=evaluate(self.U[0]);u=amount*v*inv
        if not jets:return u
        ez=np.array([0.,0.,1.])
        grad=np.column_stack([evaluate(d) for d in self.U[1]])
        H=np.stack([np.column_stack([evaluate(d) for d in row]) for row in self.U[2]],axis=1)
        inv1=-amount*b1*inv**2;inv2=2*(amount*b1)**2*inv**3-amount*b2*inv**2
        du=amount*(grad*inv[:,None]+(v*inv1)[:,None]*ez)
        H=amount*(H*inv[:,None,None]+inv1[:,None,None]*(grad[:,:,None]*ez[None,None,:]+ez[None,:,None]*grad[:,None,:])
                  +(v*inv2)[:,None,None]*np.outer(ez,ez))
        return u,du,H

    def field(self,P,amount):
        if not 0<=amount<=1:raise ValueError('positive density interpolation is defined on the unit interval')
        z=P[:,2];p=P[:,:2];n=len(P);znew,z1,z2=univar(self.Z,z)
        k,k1,k2=self.scale(z,amount);u,du,dd=self.primitive(P,amount,True)
        rp=rot(p,u);jp=perp(rp);out=np.column_stack((k[:,None]*rp,(1-amount)*z+amount*znew))
        J=np.zeros((n,3,3));H=np.zeros((n,3,3,3))
        e=[np.broadcast_to(v,(n,2)) for v in ((1.,0.),(0.,1.),(0.,0.))]
        dr=[rot(v,u)+jp*du[:,i,None] for i,v in enumerate(e)]
        for i in range(3):
            J[:,:2,i]=k[:,None]*dr[i]+(i==2)*k1[:,None]*rp
            for j in range(3):
                ddr=(perp(rot(e[i],u))*du[:,j,None]+perp(rot(e[j],u))*du[:,i,None]+jp*dd[:,i,j,None]
                     -rp*(du[:,i]*du[:,j])[:,None])
                H[:,:2,i,j]=k[:,None]*ddr+k1[:,None]*((i==2)*dr[j]+(j==2)*dr[i])+(i==2 and j==2)*k2[:,None]*rp
        J[:,2,2]=(1-amount)+amount*z1;H[:,2,2,2]=amount*z2
        return out,J,H

    def inverse_value(self,Y,amount):
        target=Y[:,2];lo=np.full(len(Y),-1.);hi=-lo
        for _ in range(54):
            z=(lo+hi)/2;v=(1-amount)*z+amount*poly.polyval(z,self.Z)
            lo=np.where(v<target,z,lo);hi=np.where(v<target,hi,z)
        z=np.where(target<=-1.,-1.,np.where(target>=1.,1.,(lo+hi)/2))
        k=self.scale(z,amount)[0];h=Y[:,:2]/k[:,None]
        lo=np.full(len(Y),-7.);hi=-lo
        for _ in range(55):
            s=(lo+hi)/2;P=np.column_stack((rot(h,-s),z));v=s-self.primitive(P,amount,False)
            lo=np.where(v<0.,s,lo);hi=np.where(v<0.,hi,s)
        return np.column_stack((rot(h,-(lo+hi)/2),z))

    def six(self,Y,amount,inverse=False):
        if amount==0:return Y.copy()
        if inverse:
            P=self.inverse_value(Y[:,0],amount);_,J,H=self.field(P,amount)
            first=np.linalg.solve(J,Y[:,1:3].transpose(0,2,1)).transpose(0,2,1)
            second=[]
            for (i,j),k in zip(((0,0),(0,1),(1,1)),(3,4,5),strict=True):
                rem=Y[:,k]-np.einsum('nxab,na,nb->nx',H,first[:,i],first[:,j])
                second.append(np.linalg.solve(J,rem[:,:,None])[:,:,0])
        else:
            P,J,H=self.field(Y[:,0],amount)
            first=np.einsum('nxa,nia->nix',J,Y[:,1:3])
            second=[np.einsum('nxa,na->nx',J,Y[:,k])+np.einsum('nxab,na,nb->nx',H,Y[:,i+1],Y[:,j+1])
                    for (i,j),k in zip(((0,0),(0,1),(1,1)),(3,4,5),strict=True)]
        return np.concatenate((P[:,None],first,np.stack(second,axis=1)),axis=1)
