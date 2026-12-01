"""One true position with two transverse material clocks and independently movable Cartesian numerators."""
import numpy as np
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import product,clock_jet,spatial
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import unary
from r935_the_finite_cayley_rotation_of_the_actual_projective_cartesian_taylor_jet import bernstein


def second_clock(c,scale):
    n=c.labels;u=np.eye(3)[np.argmin(abs(n),axis=1)]
    u-=n*np.sum(n*u,axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
    v=np.cross(n,u)
    # K ranges from 1-scale to 1+scale. Both native halves use their own physical material labels.
    return np.column_stack((1+scale*n[:,0],scale*u[:,0],scale*v[:,0],-scale*n[:,0],0*n[:,0],-scale*n[:,0]))


def recip(a):
    v=a[:,0]
    return unary(a,1/v,-1/v**2,2/v**3)


def axis_cross(e,x):
    return np.cross(e,x,axis=-1)


def add(a,b):
    n=max(len(a),len(b))
    out=np.zeros((n,)+a.shape[1:],dtype=np.result_type(a,b))
    out[:len(a)]+=a;out[:len(b)]+=b
    return out


def conv(a,b,op):
    out=np.zeros((len(a)+len(b)-1,)+op(a[0],b[0]).shape,dtype=np.result_type(a,b))
    for i,v in enumerate(a):
        for j,w in enumerate(b):out[i+j]+=op(v,w)
    return out


def times(a,b):
    return conv(a,b,product)


def monomial(v,j):
    a=np.zeros((j+1,)+v.shape);a[j]=v
    return a


def coefficient_jets(c,q):
    return np.asarray([spatial(c,x) for x in q])


def parameters(c,spec):
    H=clock_jet(c);K=second_clock(c,spec['slope']);one=H*0;one[:,0]=1.
    t=spec['time_power'];axis=np.eye(3)[spec['axis']]
    h1=np.stack((one,-3*H,3*H))
    K2=product(K,K)
    h2=add(monomial(one,0),monomial(K2,2*t))
    return one,H,K,K2,h1,h2,t,axis


def full_numerator(c,parent,controls,spec):
    one,H,K,K2,h1,h2,t,e=parameters(c,spec)
    A,B,C,D,M=[coefficient_jets(c,a) for a in controls]
    base=coefficient_jets(c,parent);base[0]+=c.X
    first=add(times(h1,base),add(A,times(H[None],B)))
    rot=times(h2,first)
    J=axis_cross(e,first)
    rot=add(rot,times(monomial(2*spec['mix']*K,t),J))
    rot=add(rot,times(monomial(2*spec['mix']*K2,2*t),axis_cross(e,J)))
    return add(add(rot,times(h1,add(C,times(K[None],D)))),M),times(h1,h2)


def evalp(c,t):
    result=np.zeros_like(c[0])
    for v in c[::-1]:result=result*t+v
    return result


def torus_bound(c,N,D,cuts):
    d=D[:,:,0]
    dN=np.einsum('nij,tnjk->tnik',c.L,N[:,:,1:3])
    dD=np.einsum('nij,tnj->tni',c.L,D[:,:,1:3])
    T=add(conv(d,dN,lambda a,b:a[:,None,None]*b),
          -conv(N[:,:,0],dD,lambda a,b:b[:,:,None]*a[:,None,:]))
    gram=conv(T,T,lambda a,b:a@b.swapaxes(1,2))
    d2=conv(d,d,np.multiply);d4=conv(d2,d2,np.multiply)
    # c.L is the normalization of the original metric. Its exact normalized tensor is I.
    defect=add(gram,-d4[:,:,None,None]*np.eye(2))
    degree=len(defect)-1
    if len(d4)<=degree:d4=np.pad(d4,((0,degree+1-len(d4)),(0,0)))
    out=[]
    for l,r in zip(cuts[:-1],cuts[1:]):
        A=bernstein(defect,(l,r));h=bernstein(d4,(l,r))
        divisor=np.where(np.all(h>0,axis=0)[None],h,1/256)
        ev=np.linalg.eigvalsh(A/divisor[:,:,None,None]);mag=np.max(abs(ev),axis=-1)
        i,j=np.unravel_index(np.argmax(mag),mag.shape)
        out.append(dict(interval=[l,r],upper=float(mag[i,j]),material=c.labels[j].tolist(),vertex=int(i),
                        numerator_degree=degree,fallback_materials=int(np.sum(~np.all(h>0,axis=0)))))
    return out


class Shape:
    def __init__(self,c,t,parent,controls,spec,role=None,order=0,ix=None,poly=None):
        self.L=c.L;self.labels=c.labels;self.weights=c.weights
        if poly is None:poly=full_numerator(c,parent,controls,spec)
        N,D=poly
        self.X=product(recip(evalp(D,t)),evalp(N,t))
        if role is None:return
        one,H,K,K2,h1,h2,m,e=parameters(c,spec)
        first=evalp(h1,t);second=evalp(h2,t)
        weight=(recip(first) if role in (0,1) else recip(second) if role in (2,3) else recip(product(first,second)))
        if role==1:weight=product(weight,H)
        if role==3:weight=product(weight,K)
        weight=weight*t**order
        cols=[]
        for i in ix:
            if i==0:v=c.V.copy()
            else:
                j,k=divmod(int(i)-1,3);v=np.zeros_like(c.X);v[:,:,k]=c.P[:,:,j]
            v=product(weight,v)
            if role in (0,1):
                w=axis_cross(e,v)
                v=v+product(product(2*spec['mix']*t**m*K,recip(second)),w)
                v=v+product(product(2*spec['mix']*t**(2*m)*K2,recip(second)),axis_cross(e,w))
            cols.append(v)
        self.P=np.stack(cols,axis=2).reshape(len(c.X),6,3*len(cols))
        self.V=np.zeros_like(c.V);self.dim=1+3*self.P.shape[2]
        self.diagonal=np.asarray([1+9*j+4*k for j in range(len(cols)) for k in range(3)])
    def six(self,unused):
        return self.X
    def bind(self,jac):
        return jac[...,self.diagonal].reshape(jac.shape[:-1]+(-1,3)).sum(axis=-1)
