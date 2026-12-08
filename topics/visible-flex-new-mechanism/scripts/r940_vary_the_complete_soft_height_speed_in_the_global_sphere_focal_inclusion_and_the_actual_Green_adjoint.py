"""Compact symmetric height speeds on the true registered sphere and their complete material pressures."""
import numpy as np
from scipy.interpolate import BSpline
from curved_green_stress import cov,apply,dot
from full_height_law import height_columns
from whole_round_green import stable_sech


class FreeHeight:
    """Zero slope jets at both ends of the free interval; independent rigid motion above it."""
    def __init__(self,base,height_end,segments=22):
        self.base=np.asarray(base)
        self.lo=1.08
        self.hi=float(height_end)
        if self.hi<2.1:raise ValueError('insufficient free material range')
        seq=np.linspace(self.lo,self.hi,segments+1)
        knots=np.r_[np.repeat(seq[0],3),seq,np.repeat(seq[-1],3)]
        n=len(knots)-4
        self.q=BSpline(knots,np.eye(n)[:,3:-3],3,extrapolate=False)
        self.intq=self.q.antiderivative()
        self.dq=self.q.derivative()
        self.count=self.q.c.shape[1]

    def matrices(self,y):
        ay=np.clip(abs(y),self.lo,self.hi)
        slope=self.q(ay);d=self.dq(ay)*np.sign(y)[:,None]
        H=(self.intq(ay)-self.intq(self.lo))*np.sign(y)[:,None]
        return H,slope,d

    def base_values(self,y):
        b0,b1,b2=height_columns(y)
        return y+b0@self.base,1+b1@self.base,b2@self.base

    def values(self,y,c):
        return tuple(v+b@c for v,b in zip(self.base_values(y),self.matrices(y)))


def tensor(source,p):
    area,A,dy=source['area'],source['A'],source['E']
    v=np.einsum('nij,nj->ni',A,dy)
    h=p*p-1
    m=np.einsum('ni,ni->n',v,dy)/area
    beta=1+h*m
    if np.min(p)<=0 or np.min(beta)<=0:raise ArithmeticError('invalid world reparameterization')
    factor=np.sqrt(beta)
    return factor*area,factor[:,None,None]*(A-(h/(area*beta))[:,None,None]*v[:,:,None]*v[:,None,:])


class Replay:
    def __init__(self,source,speeds):
        self.radius=.07
        self.pos=0
        self.area,self.A=tensor(source,speeds)
    def tensors(self,kind,x,t):
        j=self.pos
        self.pos+=len(x)
        return self.A[j:self.pos],self.area[j:self.pos],[0.,0.,0.]


def vertical_work(rows,source,speeds,v,p,adj):
    """Return work per unit change of physical speed, directly in the original height coordinate."""
    values=[];beg=0
    for ids,T,B,w,A,area in rows:
        k=w.size
        dy=(source['E'][beg:beg+k]*speeds[beg:beg+k,None]).reshape(*w.shape,2)
        inv=A/area[:,:,None,None]
        gv=cov(B,v,ids);gp=cov(B,p,ids);gl=cov(B,adj,ids)
        iv=apply(inv,gv);ip=apply(inv,gp);il=apply(inv,gl)
        vy=dot(dy,iv);py=dot(dy,ip);ly=dot(dy,il)
        proj=dot(dy,apply(inv,dy));vv=dot(gv,iv);pp=dot(gp,ip);vl=dot(gl,iv)
        det=gv[:,:,0]*gp[:,:,1]-gv[:,:,1]*gp[:,:,0]
        f=stable_sech(v[ids]@T.T)
        physical=w*(2*f*det*vy**2/vv**1.5+
                    area*(2*py**2-pp*proj+2*vy*ly-vl*proj))
        values.append(physical.ravel()/speeds[beg:beg+k]);beg+=k
    if beg!=len(source['E']):raise ArithmeticError('incomplete vertical pressure')
    return np.concatenate(values)


def six_slacks(P,h,p,a,d):
    y,horizontal,ny,s0,nan,T,K,V=P.T
    m=np.maximum(0.,1-ny*ny)
    beta=1+(p*p-1)*m
    ell=np.sqrt(beta)/p
    tr=(T-(p*p-1)*V/beta+a/p*ny*m/beta)/ell
    dk=(K+a/p*ny*(T*m-V))/(ell*ell*beta)
    r=d/10
    support=(s0+.116*ny*h/p)/ell-r*(nan+.116*(ny/p)**2)/ell**2-.005
    diameter=d-2*np.sqrt(horizontal+h*h)
    return np.column_stack((2+r*tr,2-r*tr,1+r*tr+r*r*dk,1-r*tr+r*r*dk,support,diameter))


class Active:
    def __init__(self,model,P):
        self.P=P
        self.M=model.matrices(P[:,0])
        self.base=model.base_values(P[:,0])
    def evaluate(self,c,d,derivative=False):
        h,p,a=(v+b@c for v,b in zip(self.base,self.M))
        z=six_slacks(self.P,h,p,a,d)
        if not derivative:return z
        # Only evaluate smooth determinant and trace inequalities, including umbilics.
        dirs=(six_slacks(self.P,h+1.e-23j,p,a,d).imag/1.e-23,
              six_slacks(self.P,h,p+1.e-23j,a,d).imag/1.e-23,
              six_slacks(self.P,h,p,a+1.e-23j,d).imag/1.e-23)
        dc=sum(zj[:,:,None]*bj[:,None,:] for zj,bj in zip(dirs,self.M))
        dd=six_slacks(self.P,h,p,a,d+1.e-23j).imag/1.e-23
        return z,np.concatenate((dc,dd[:,:,None]),axis=2)


def full_margins(model,data,c,d):
    parts=[]
    for j in range(0,len(data),16000):
        coords=data[j:j+16000]
        h,p,a=model.values(coords[:,0],c)
        s=six_slacks(coords,h,p,a,d)
        parts.append(s)
    return np.concatenate(parts)
