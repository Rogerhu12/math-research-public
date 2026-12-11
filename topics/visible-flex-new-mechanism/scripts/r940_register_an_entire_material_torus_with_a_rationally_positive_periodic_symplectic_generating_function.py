"""A doubly periodic, anchored Hamiltonian generating function with exact full-cell positivity."""
from fractions import Fraction
from math import comb,factorial,lcm
import numpy as np


def edge_map(h,n,exact=False):
    """Endpoint derivative coordinates to degree-seven Bernstein controls on one cell."""
    T=np.zeros((8,8),dtype=object if exact else float)
    for k in range(4):
        for d in range(k+1):
            v=Fraction(comb(k,d)*factorial(7-d),factorial(7))
            if not exact:v=float(v)
            a=v*(h*n)**d
            T[k,d]=a;T[7-k,4+d]=(-1)**d*a
    return T


def derivative_integer(h,n):
    A=edge_map(h,n,True)
    D=7*(A[1:]-A[:-1])/h
    den=lcm(*(Fraction(v).denominator for v in D.flat))
    return np.array([[int(v*den) for v in row] for row in D],dtype=object),den


def corner(U,i,j):
    n,m=U.shape[:2]
    return np.block([[U[i,j],U[i,(j+1)%m]],
                     [U[(i+1)%n,j],U[(i+1)%n,(j+1)%m]]])


def widths(nodes,exact=False):
    k=[Fraction(float(x)) if exact else float(x) for x in nodes]
    if k[0]!=0 or any(z<=a for a,z in zip(k,k[1:])) or k[-1]>=1:raise ArithmeticError('periodic material nodes')
    return [t-s for s,t in zip(k,k[1:]+[1])]


def jacobian_lower(integer,den,x,y,anchored=(),drift=(0,0)):
    if den<=0 or integer.shape!=(len(x),len(y),4,4) or integer.dtype.kind not in 'iu':raise ArithmeticError('integer septic controls')
    for i,j in anchored:
        if len(x)*int(integer[i,j,1,0])+int(drift[0]) or len(y)*int(integer[i,j,0,1])+int(drift[1]):raise ArithmeticError('moving material landmark')
    X=[derivative_integer(h,len(x)) for h in widths(x,True)]
    Y=[derivative_integer(h,len(y)) for h in widths(y,True)]
    lo=None;where=None
    for i,(A,da) in enumerate(X):
        for j,(B,db) in enumerate(Y):
            t=A@corner(integer,i,j).astype(object)@B.T
            k=int(np.argmin(t));d=da*db*int(den);s=Fraction(d+int(t.flat[k]),d)
            if lo is None or s<lo:lo=s;where=(i,j,k//7,k%7)
    return lo,where


class Generator:
    def __init__(self,U,x,y,drift=(0,0)):
        self.x=np.asarray(x,float);self.y=np.asarray(y,float)
        self.drift=np.asarray(drift,float)
        hx=widths(x);hy=widths(y);self.hx=np.array(hx);self.hy=np.array(hy)
        X=[edge_map(h,len(x)) for h in hx];Y=[edge_map(h,len(y)) for h in hy]
        b=np.empty((len(x),len(y),8,8))
        for i,a in enumerate(X):
            for j,c in enumerate(Y):b[i,j]=a@corner(U,i,j)@c.T
        self.co={(0,0):b}
        for total in range(1,4):
            for i in range(total+1):
                j=total-i
                if i:self.co[i,j]=(8-i)*np.diff(self.co[i-1,j],axis=2)/self.hx[:,None,None,None]
                else:self.co[i,j]=(8-j)*np.diff(self.co[i,j-1],axis=3)/self.hy[None,:,None,None]

    @staticmethod
    def weights(z,d):
        return np.stack([comb(d,k)*z**k*(1-z)**(d-k) for k in range(d+1)],axis=1)

    def at(self,x,y,orders):
        q=np.asarray(x)%1;p=np.asarray(y)%1
        i=np.searchsorted(self.x,q,side='right')-1;j=np.searchsorted(self.y,p,side='right')-1
        a=(q-self.x[i])/self.hx[i];b=(p-self.y[j])/self.hy[j]
        ax={u:self.weights(a,7-u) for u,v in orders};by={v:self.weights(b,7-v) for u,v in orders}
        return np.stack([np.einsum('na,nab,nb->n',ax[u],self.co[u,v][i,j],by[v]) for u,v in orders],axis=1)

    def chart(self,z,two=False):
        x,p=np.asarray(z,float).T;p=p-self.drift[0]
        start=np.floor(p-self.at(x,np.zeros_like(p),[(1,0)])[:,0]);lo=start.copy();hi=start+1
        w=np.clip(p,lo,hi)
        for k in range(52):
            sq,sp=self.at(x,w,[(1,0),(1,1)]).T
            err=(w-p)+sq;ad=1+sp
            if np.max(abs(err))<4e-14:break
            if np.min(ad)<=0:raise ArithmeticError('nonpositive material inversion derivative')
            lo=np.where(err<0,w,lo);hi=np.where(err>0,w,hi)
            n=w-err/ad;w=np.where((n>=lo)&(n<=hi),n,(lo+hi)/2)
        else:raise ArithmeticError('incomplete periodic material inverse')
        sy,b,a,c=self.at(x,w,[(0,1),(2,0),(1,1),(0,2)]).T;a=1+a
        wx=-b/a;wy=1/a
        J=np.stack([np.stack([a+c*wx,wx],axis=1),np.stack([c*wy,wy],axis=1)],axis=1)
        out=np.stack([(x+self.drift[1]+sy)%1,w%1],axis=1)
        if not two:return out,J
        bq,bt,at,ct=self.at(x,w,[(3,0),(2,1),(1,2),(0,3)]).T
        dw=(wx,wy);dd=[]
        for i,j in ((0,0),(0,1),(1,1)):
            z=float(i==0)*float(j==0);v=float(i==0)*dw[j]+float(j==0)*dw[i];u=dw[i]*dw[j]
            w2=-(bq*z+bt*v+at*u)/a
            dd.append(np.stack((bt*z+at*v+ct*u+c*w2,w2),axis=1))
        return out,J,np.stack(dd,axis=1)

    def variation(self,z,candidate,chart_value=None):
        pts,J=self.chart(z) if chart_value is None else chart_value
        x=z[:,0];w=pts[:,1]
        a,b,c,bt,at,ct=self.at(x,w,[(1,1),(2,0),(0,2),(2,1),(1,2),(0,3)]).T;a=1+a
        us,up,ua,ub,uc=candidate.at(x,w,[(1,0),(0,1),(1,1),(2,0),(0,2)]).T
        dw=-(us+candidate.drift[0])/a;dq=up+candidate.drift[1]+c*dw
        da=ua+at*dw;db=ub+bt*dw;dc=uc+ct*dw
        wx=J[:,0,1];wy=J[:,1,1];dx=-db/a+b*da/(a*a);dy=-da/(a*a)
        dJ=np.stack((np.stack((da+dc*wx+c*dx,dx),axis=1),
                     np.stack((dc*wy+c*dy,dy),axis=1)),axis=1)
        return np.stack((dq,dw),axis=1),dJ
