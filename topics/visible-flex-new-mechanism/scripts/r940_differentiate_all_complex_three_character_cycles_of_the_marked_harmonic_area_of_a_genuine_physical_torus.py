"""A translation-independent complex comparison of all edges and triangular cycles of a true harmonic character Gram."""
from itertools import combinations

import numpy as np

from true_marked_complex_character_gram import density_data,response


def target_gram(ref,shape,periods,points):
    h=ref.at(points(shape))
    T=np.pad(np.linalg.cholesky(h),((0,0),(0,0),(0,1)))
    P=periods(T.reshape(*shape,2,3))
    return density_data(P,np.zeros((len(T),3)),np.zeros(3))[-1]


def value(M,goal,need_load=False):
    edges=list(combinations(range(len(M)),2))
    triangles=list(combinations(range(len(M)),3))
    W=np.zeros_like(M);sq=0.;mx=[0.,0.,0.]
    for i,j in edges:
        a,z=M[i,j],goal[i,j]
        weight=1/(len(edges)*(.12+abs(z))**2)
        delta=abs(a)**2-abs(z)**2
        sq+=weight*delta**2
        mx[0]=max(mx[0],abs(delta))
        if need_load:W[j,i]+=2*weight*delta*np.conj(a)
    for i,j,k in triangles:
        a,b,c=M[i,j],M[j,k],M[k,i]
        x,y,z=goal[i,j],goal[j,k],goal[k,i]
        weight=1/(len(triangles)*(.04+abs(x*y)+abs(y*z)+abs(z*x))**2)
        delta=a*b*c-x*y*z
        sq+=weight*abs(delta)**2
        mx[1]=max(mx[1],abs(delta.real));mx[2]=max(mx[2],abs(delta.imag))
        if need_load:
            s=weight*np.conj(delta)
            W[j,i]+=s*b*c;W[k,j]+=s*a*c;W[i,k]+=s*a*b
    smoothing=.002
    root=np.sqrt(smoothing*smoothing+sq)
    if need_load:W=(W+W.conj().T)/(2*root)
    return float(sq/(root+smoothing)),mx,W


def physical(P,x,b,goal,need_load=False):
    x,w,rho,z,M=density_data(P,x,b)
    val,mx,W=value(M,goal,need_load)
    if not need_load:return val,mx
    h,T=response(P,x,w,rho,z,W)
    X=(-2*h*rho/w)[...,None]*(2*((b@b)*x-b))/rho.size
    return val,mx,(X.reshape(-1,3),T)


def audit(P,x,b,goal,dx,dT,periods):
    h=2**-17
    X=x.reshape(-1,3);dx=dx.reshape(-1,3)
    val,mx,(px,pt)=physical(P,X,b,goal,True)
    plus=physical(periods(P.T+h*dT),X+h*dx,b,goal)[0]
    minus=physical(periods(P.T-h*dT),X-h*dx,b,goal)[0]
    slope=(px*dx).sum()+(pt*dT.reshape(-1,2,3)).sum()
    err=abs((plus-minus)/(2*h)-slope)/(1+abs(slope))
    before=P.U
    try:
        P.U=before+np.array([.1875,-.20703125])
        drift=abs(physical(P,X,b,goal)[0]-val)
    finally:
        P.U=before
    if err>3e-6 or drift>2e-11:
        raise ArithmeticError(('complex three-character physical derivative',err,drift))
    return [float(err),float(drift),val,mx]
