"""Directed exact-angle 181 references and a centered physical Gram enclosure."""
from fractions import Fraction as Q
import numpy as np
from mpmath import iv


def directed_sum(F, values):
    """Pairwise outward additions over the first axis, including the odd last term."""
    x=values
    while len(x[0])>1:
        n=len(x[0])//2
        z=F.add((x[0][:2*n:2],x[1][:2*n:2]),(x[0][1:2*n:2],x[1][1:2*n:2]))
        if len(x[0])%2:
            z=tuple(np.concatenate((v,w[-1:]),axis=0) for v,w in zip(z,x))
        x=z
    return x[0][0],x[1][0]


def exact_references(K, coeff, frame):
    """Evaluate every input angular mode at each of the 181 declared real pi-multiples."""
    F=K.F;n=181;nm=coeff[0].shape[-1]
    gamma=K.true_frame(frame,n,True)
    # theta=(2j+1)pi/(6n), so the base angle (3m)theta has 4n residue classes.
    m=np.arange(nm,dtype=np.int64)
    idx=(m[:,None]*(2*np.arange(n)[None,:]+1))%(4*n)
    cos=np.array([F.ivbox(iv.cos(iv.pi*j/(2*n))) for j in range(4*n)])
    sin=np.array([F.ivbox(iv.sin(iv.pi*j/(2*n))) for j in range(4*n)])
    trigs=(cos,sin)
    def raw(a,axis,b):
        # cos(x)'=-sin(x); sin(x)'=cos(x), with negative second derivative.
        tang=int(axis==1);ichoice=(tang+b)%2
        sign=-1 if (b==1 and tang==0) or b==2 else 1
        w=sign*(3*m)**b
        trig=trigs[ichoice][idx]
        v=F.mul((coeff[0][a,axis],coeff[1][a,axis]),F.pt(w.astype(float)))
        return directed_sum(F,F.mul((v[0][:,None],v[1][:,None]),(trig[:,:,0],trig[:,:,1])))
    jets={}
    for a in range(3):
        tab=[[raw(a,axis,b) for axis in range(3)] for b in range(3)]
        y,z,d=tab
        jets[a,0]=y
        jets[a,1]=[F.sub(z[0],y[1]),F.add(z[1],y[0]),z[2]]
        jets[a,2]=[F.sub(F.sub(d[0],F.mul(F.pt(2.),z[1])),y[0]),
                   F.sub(F.add(d[1],F.mul(F.pt(2.),z[0])),y[1]),d[2]]
        if a==0:
            for b in range(3):jets[a,b]=[F.add(v,g) for v,g in zip(jets[a,b],gamma[b])]
    return jets


def centered(K,whole,point,old,target0,target1,dr,du):
    """Enclose normalized residuals by radial and angular derivatives on the common box.

    old is the true bare Hermite reference at all 181 fixed angles. dr and du
    enclose half the actual physical radial and angular lengths. Use only
    in the open interior where the frozen metric equals its 181-angle mean.
    """
    F,I=K.F,K.I
    V,U,A,B,D=(whole[q] for q in ((1,0),(0,1),(2,0),(1,1),(0,2)))
    V0,U0=point[1,0],point[0,1]
    Vb,Ub,Ab,Bb=(old[q] for q in ((1,0),(0,1),(2,0),(1,1)))
    tw=F.pt(2.)
    def times2(z):return F.mul(tw,z)
    def mean(x):return F.div(directed_sum(F,x),F.pt(181.))
    dE=times2(mean(I.dot(Vb,Ab)))
    dG=times2(mean(I.dot(Ub,Bb)))
    zero=(F.sub(I.normsq(V0),target0[0]),I.dot(V0,U0),F.sub(I.normsq(U0),target0[1]))
    ds=(F.sub(times2(I.dot(V,A)),dE),F.add(I.dot(A,U),I.dot(V,B)),F.sub(times2(I.dot(U,B)),dG))
    dt=(times2(I.dot(V,B)),F.add(I.dot(B,U),I.dot(V,D)),times2(I.dot(U,D)))
    res=[K.base.grow(w,F.hi(F.hi(dr*K.base.mag(s))+F.hi(du*K.base.mag(t)))) for w,s,t in zip(zero,ds,dt)]
    e,g=target1
    x=F.div(res[0],e);z=F.div(res[2],g);y=F.div(res[1],I.iroot(F.mul(e,g)))
    c=F.mul(F.pt(.5),F.add(x,z));d=F.mul(F.pt(.5),F.sub(x,z))
    ray=F.hi(K.base.mag(c)+I.iroot(F.add(I.square(d),I.square(y)))[1])
    row=F.hi(np.maximum(K.base.mag(x),K.base.mag(z))+K.base.mag(y))
    return float(np.max(np.minimum(row,ray)))
