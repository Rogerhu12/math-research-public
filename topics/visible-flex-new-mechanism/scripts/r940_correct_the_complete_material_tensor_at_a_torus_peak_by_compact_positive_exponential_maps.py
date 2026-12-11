"""Compact positive material corrections whose center differential exactly calibrates two area forms or two full tensors."""
import numpy as np
from fractions import Fraction


DEN=2**30


def exponential_data(matrix):
    return np.linalg.eigh((matrix+matrix.T)/2)


def positive_root(a,inv=False):
    e,z=np.linalg.eigh(a)
    if np.min(e)<=0:raise ArithmeticError('singular material tensor')
    return (z*(1/np.sqrt(e) if inv else np.sqrt(e)))@z.T


def center_generator(current,target):
    # Solve A current A=target with a positive symmetric A.
    u=positive_root(current);v=positive_root(current,True)
    A=v@positive_root(u@target@u)@v;lam,z=exponential_data(A)
    if np.min(lam)<=0:raise ArithmeticError('nonpositive center stretch')
    S=(z*np.log(lam))@z.T
    ticks=np.rint(S*DEN).astype(np.int64)
    return (ticks+ticks.T)//2


def bump_time(t,clock):
    left,center,right=clock
    if t==center:return 1.
    if t<=left or t>=right:return 0.
    u=(t-left)/(center-left) if t<center else (right-t)/(right-center)
    return u*u*(3-2*u)


def moved(q,t,field):
    center,radius,clock,S,gain=field
    w=bump_time(t,clock)*gain
    base=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
    if w==0.:return base,J
    # The positive expansion bound uses integer matrix rows and the maximum 27/32 of -r chi'(r).
    A=np.asarray(S,np.int64)
    n=max(1,1+int(np.max(np.sum(abs(A),axis=1)))//DEN)
    val,V=exponential_data(A.astype(float)/DEN)
    for _ in range(n):
        v=(base-center+.5)%1.-.5
        r2=np.einsum('ij,ij->i',v,v);keep=np.flatnonzero(r2<radius**2)
        if not len(keep):break
        z=v[keep];a=1-r2[keep]/radius**2
        chi=w*a**4/n
        grad=(-8*w/(n*radius**2))*a[:,None]**3*z
        y=z@V;exp=np.exp(chi[:,None]*val);new=(y*exp)@V.T
        base[keep]=(center+new)%1.
        Z=np.einsum('ik,pk,jk->pij',V,exp,V)
        dsv=(y*exp*val)@V.T
        D=Z+grad[:,:,None]*dsv[:,None,:]
        J[keep]=J[keep]@D
    return base,J


def chart(q,t,fields):
    z=q.copy();D=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
    # Chronologically later selected local layers are applied first as right compositions.
    for f in reversed(fields):
        z,A=moved(z,t,f);D=D@A
    return z,D


def fixed_radius(center,markers,r):
    z=(markers-center+.5)%1.-.5;dist=np.sqrt(np.sum(z*z,axis=1))
    # Leave a strict gap even if the rational mark was rounded in the stored double table.
    if len(dist):r=min(r,max(0.,float(dist.min())-2.**-35)*.97)
    tick=int(np.floor(r*2**28))
    if tick<=0:return 0.
    bound=(Fraction(tick,2**28)+Fraction(1,2**35))**2
    for mark in markers:
        d=[Fraction(float(z))-Fraction(float(y)) for z,y in zip(mark,center)]
        d=[x-round(x) for x in d]
        if sum(x*x for x in d)<=bound:return 0.
    return tick/2**28
