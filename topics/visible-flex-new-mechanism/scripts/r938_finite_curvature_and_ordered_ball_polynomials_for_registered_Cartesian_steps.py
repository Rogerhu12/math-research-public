"""Finite curvature envelopes and exact rational tests along a registered Cartesian spatial step."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from scipy.linalg import eigh


def square_envelope(six,columns):
    _,t,c,tt,tc,cc=np.asarray(six,float)
    _,jt,jc,jtt,jtc,jcc=np.asarray(columns,float)
    tang=np.stack((t,c),axis=1)
    d_tang=np.stack((jt,jc),axis=1)
    n=np.cross(t,c);n/=np.linalg.norm(n)
    h=np.array([[tt,tc],[tc,cc]])
    dh=np.array([[jtt,jtc],[jtc,jcc]])
    k,v=eigh(np.einsum('m,ijm->ij',n,h),tang.T@tang)
    old=tang@v
    dB=np.einsum('aim,ij->ajm',d_tang,v)
    C=np.einsum('ui,vj,uvm->ijm',v,v,h)
    dC=np.einsum('ui,vj,uvmk->ijmk',v,v,dh)
    gamma=np.einsum('mi,abm->abi',old,C)
    H=C-np.einsum('mi,abi->abm',old,gamma)
    dH=dC-np.einsum('mik,abi->abmk',dB,gamma)
    corners=np.stack([H[i,i]+s*H[0,1] for i in (0,1) for s in (-1,1)])
    corner_jac=np.stack([dH[i,i]+s*dH[0,1] for i in (0,1) for s in (-1,1)])
    frame=old.T@old;dframe=np.einsum('ma,mbn->abn',old,dB);dframe=(dframe+dframe.swapaxes(0,1))/2
    if not np.allclose(frame,np.eye(2),atol=3.e-7,rtol=3.e-7):raise ArithmeticError('singular normalized directional frame')
    return dict(k=k,frame=frame,dframe=dframe,corners=corners,dir=corner_jac)


def pieces(record,x):
    """Return valid affine supports for this orientation and all four second-form cones."""
    A=record['frame']+record['dframe']@x
    lower,U=np.linalg.eigh(A);u=U[:,0]
    dot=np.einsum('a,b,abk->k',u,u,record['dframe'])
    v=record['corners']+record['dir']@x;norm=np.linalg.norm(v,axis=1)
    jac=np.einsum('jm,jmk->jk',v/np.where(norm>0,norm,1.)[:,None],record['dir'])
    return float(lower[0]),dot,norm,jac


def rat(x):
    if isinstance(x,Q):return x
    return Q.from_float(float(x))


def clean(p):
    z=list(p)
    while len(z)>1 and not z[-1]:z.pop()
    return z


def plus(p,q):
    k=max(len(p),len(q))
    return clean([(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(k)])


def factor(k,p):
    return clean([k*x for x in p])


def times(p,q):
    z=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):z[i+j]+=x*y
    return clean(z)


def minus(p,q):return plus(p,factor(-1,q))


def dot(a,b):
    z=[Q(0)]
    for p,q in zip(a,b,strict=True):z=plus(z,times(p,q))
    return z


def cross(a,b):
    return [minus(times(a[(i+1)%3],b[(i+2)%3]),times(a[(i+2)%3],b[(i+1)%3])) for i in range(3)]


def affine(v,d):return [[rat(a),rat(b)] for a,b in zip(v,d,strict=True)]


def curvature_line(six,direction,K):
    x=[affine(v,d) for v,d in zip(six,direction,strict=True)]
    W=cross(x[1],x[2]);L=dot(W,W);e=dot(x[1],x[1]);f=dot(x[1],x[2]);g=dot(x[2],x[2])
    p,q,r=[dot(W,v) for v in x[3:]];alpha=factor(rat(K)**2,times(L,L))
    def subtract(a,b,c,d,y):
        val=plus(times(g,times(a,c)),times(e,times(b,d)))
        val=minus(val,times(f,plus(times(a,d),times(b,c))))
        return minus(times(alpha,y),val)
    m00=subtract(p,q,p,q,e);m01=subtract(p,q,q,r,f);m11=subtract(q,r,q,r,g)
    return dict(area_squared=L,first_minor=m00,second_minor=m11,
                determinant=minus(times(m00,m11),times(m01,m01)))


def ball_line(source,dsource,target,dtarget,tau,cap):
    T=affine(source[1],dsource[1]);C=affine(source[2],dsource[2]);W=cross(T,C)
    A=affine(source[0],dsource[0]);B=affine(target,dtarget)
    dx=[minus(b,a) for a,b in zip(A,B,strict=True)]
    distance=dot(dx,dx);L=dot(W,W);v=dot(W,dx)
    score=minus(factor(rat(cap)**2,times(times(distance,distance),L)),factor(4*rat(tau)**2,times(v,v)))
    return dict(area_squared=L,chord_squared=distance,both_signed_ball_tests=score)


def bernstein(p,left,right):
    n=len(p)-1;a,b=rat(left),rat(right);w=b-a
    if b<a:raise ValueError('reversed scientific step interval')
    coefficients=[w**k*sum(p[j]*comb(j,k)*a**(j-k) for j in range(k,n+1)) for k in range(n+1)]
    return [sum(coefficients[k]*Q(comb(i,k),comb(n,k)) for k in range(i+1)) for i in range(n+1)]


def sign_table(table,a,b,depth=3):
    """Isolate finite subintervals. Mixed coefficients alone never prove failure or success."""
    stack=[(rat(a),rat(b),0)];out=[]
    while stack:
        left,right,level=stack.pop();row={};status='verified'
        for name,p in table.items():
            B=bernstein(p,left,right);lo=min(B);hi=max(B)
            strict=name in ('area_squared','chord_squared')
            kind='verified' if (lo>0 if strict else lo>=0) else 'violated' if (hi<=0 if strict else hi<0) else 'unresolved'
            row[name]=dict(lower=str(lo),upper=str(hi),status=kind)
            if kind=='violated':status='violated'
            elif kind=='unresolved' and status=='verified':status='unresolved'
        if status=='unresolved' and level<depth and left<right:
            mid=(left+right)/2;stack.extend(((mid,right,level+1),(left,mid,level+1)))
        else:out.append(dict(interval=[str(left),str(right)],status=status,tests=row))
    return out
