"""Build and evaluate a Bishop center with a positive inner-side stretch on the original H88 body."""
from fractions import Fraction as Q
from math import comb
from functools import lru_cache
import numpy as np
from r935_projective_elliptical_latitudes_on_a_piecewise_bishop_center import AXES,cross_matrix


def poly_mul(a,b):
    n=len(a)-1;m=len(b)-1
    rational=isinstance(a[0],Q) or isinstance(b[0],Q)
    x=[0]*(n+m+1)
    for i,ai in enumerate(a):
        for j,bj in enumerate(b):
            w=Q(comb(n,i)*comb(m,j),comb(n+m,i+j)) if rational else comb(n,i)*comb(m,j)/comb(n+m,i+j)
            x[i+j]+=w*ai*bj
    return x


def add(a,b):
    n=max(len(a),len(b))
    if len(a)<n:a=poly_mul(a,[1]*(n-len(a)+1))
    if len(b)<n:b=poly_mul(b,[1]*(n-len(b)+1))
    return [u+v for u,v in zip(a,b,strict=True)]


def scaled(a,x):return [q*x for q in a]
def sub(a,b):return add(a,scaled(b,-1))
def diff(a):return scaled([v-u for u,v in zip(a[:-1],a[1:],strict=True)],len(a)-1) if len(a)>1 else [a[0]*0]


def primitive(a,width):
    v=[a[0]*0];step=width/len(a)
    for q in a:v.append(v[-1]+step*q)
    return v


def power(a):
    n=len(a)-1;out=[];z=list(a)
    for j in range(n+1):
        out.append(comb(n,j)*z[0])
        z=[v-u for u,v in zip(z[:-1],z[1:],strict=True)]
    return out


def pieces(axis,b,alpha,pose,fraction,as_power=False):
    az=axis[2];one=az*0+1;ds=2*az/len(AXES)
    typ=object if isinstance(az,Q) else int
    pre=np.eye(3,dtype=typ)*one;ez=np.array([0,0,1],dtype=typ)
    center=np.asarray([0*one,0*one,-az]);out=[]
    step=[0*one]*3+[one]*3;bell=poly_mul(step,sub([one],step))
    for j,(e,row) in enumerate(zip(AXES,pose,strict=True)):
        a,extra,mass=row;K=cross_matrix(e).astype(typ);KK=K@K
        u=add(scaled(step,a),scaled(bell,extra));u2=poly_mul(u,u)
        g0=add([one],add(scaled(step,-a*a/(1+a*a)),scaled(bell,mass)))
        gamma=one/(1+a*a)-(one+mass*mass)/8
        y=[-one+2*one*j/len(AXES),-one+2*one*(j+1)/len(AXES)]
        S=sub([one],poly_mul(y,y))
        shift=add(y,[alpha]);U=add([b],scaled(poly_mul(shift,shift),(one-b)/(one-abs(alpha))**2))
        ee=axis[1] if e[0] else axis[0]
        r2=scaled(poly_mul(S,U),ee**2)
        us=scaled(diff(u),one/ds)
        guard=scaled(poly_mul(r2,poly_mul(us,us)),4*fraction/(3*gamma))
        g=add(g0,guard)
        cz=primitive(poly_mul(g,sub([one],u2)),ds)
        cx=primitive(poly_mul(g,scaled(u,2)),ds)
        polys=[power(q) for q in (u,cz,cx)] if as_power else (u,cz,cx)
        out.append((pre,center,*polys,K,KK))
        center=center+pre@(ez*cz[-1]+(K@ez)*cx[-1])
        pre=pre@(np.eye(3,dtype=typ)+K*(2*a/(1+a*a))+KK*(2*a*a/(1+a*a)))
    return out


def traces(co,where,width):
    def value(q):
        n=len(q)-1
        B=np.column_stack([comb(n,k)*where**k*(1-where)**(n-k) for k in range(n+1)])
        return B@q
    d=diff(co);dd=diff(d)
    return np.stack((value(co),value(d)/width,value(dd)/width**2),axis=1)


@lru_cache(maxsize=192)
def numerical_pieces(axis,b,alpha,parameters,fraction):
    return pieces(axis,b,alpha,np.asarray(parameters).reshape(4,3),fraction)


def evaluate(x,model,pose,fraction):
    axis,b,alpha=model
    az=axis[2];ds=2*az/len(AXES);height=x[:,0,2]
    cell=np.clip(np.floor((height+az)/ds).astype(int),0,len(AXES)-1)
    result=np.empty_like(x,dtype=np.result_type(x,pose,fraction));ez=np.array([0.,0.,1.])
    for j,(pre,C,uc,cz,cx,K,KK) in enumerate(numerical_pieces(tuple(axis),b,alpha,tuple(np.asarray(pose).ravel()),fraction)):
        mask=cell==j
        if not np.any(mask):continue
        xx=x[mask];z=(height[mask]+az)/ds-j
        u,us,uss=traces(uc,z,ds).T
        den=1+u*u;f=2*u/den;g=2*u*u/den
        fu=2*(1-u*u)/den**2;gu=4*u/den**2
        fuu=4*u*(u*u-3)/den**3;guu=4*(1-3*u*u)/den**3
        M=pre@(np.eye(3)+f[:,None,None]*K+g[:,None,None]*KK)
        Ms=pre@((fu*us)[:,None,None]*K+(gu*us)[:,None,None]*KK)
        Mss=pre@((fuu*us**2+fu*uss)[:,None,None]*K+(guu*us**2+gu*uss)[:,None,None]*KK)
        center=traces(cz,z,ds)[:,:,None]*(pre@ez)+traces(cx,z,ds)[:,:,None]*(pre@(K@ez))
        center[:,0]+=C
        r=xx.copy();r[:,:,2]=0.
        def act(M,b):return np.einsum('nij,nj->ni',M,b)
        first=center[:,1]+act(Ms,r[:,0]);second=center[:,2]+act(Mss,r[:,0])
        y=np.empty_like(r,dtype=result.dtype);y[:,0]=center[:,0]+act(M,r[:,0])
        for i in (1,2):y[:,i]=act(M,r[:,i])+xx[:,i,2,None]*first
        for k,(i,l) in enumerate(((1,1),(1,2),(2,2)),3):
            si=xx[:,i,2,None];sl=xx[:,l,2,None]
            y[:,k]=act(M,r[:,k])+xx[:,k,2,None]*first+si*sl*second+sl*act(Ms,r[:,i])+si*act(Ms,r[:,l])
        result[mask]=y
    return result
