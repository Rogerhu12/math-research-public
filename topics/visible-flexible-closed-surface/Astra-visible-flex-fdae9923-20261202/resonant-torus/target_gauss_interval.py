"""Directed radial target-curvature boxes for the original R9009 arclength metric."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from mpmath import iv
from finite_window_tube_interval import I,lo,hi,dyad,pack,plus,scale,rot,dot,norm2
from released_tube_factors import weight
from finite_twojet import splines

def mean(v):
    n=v.a.shape[1]
    cap=np.maximum(abs(v.a),abs(v.b)).max(1,keepdims=True)
    err=hi(cap*1e-11+1e-290)
    return I(lo(v.a.mean(1,keepdims=True)-err),hi(v.b.mean(1,keepdims=True)+err))
def primitive(v,width):
    n=v.a.shape[1];cap=np.maximum(abs(v.a),abs(v.b)).max(1,keepdims=True)
    err=hi(n*cap*1e-11+1e-290)
    lower=np.minimum(v.a,0.);upper=np.maximum(v.b,0.)
    Z=np.zeros((len(v.a),1))
    # Integrate from both reflection symmetry planes: the normalized-speed
    # derivative primitive is exactly zero at u=0 and pi/3.
    fl=np.column_stack((Z,np.cumsum(v.a,axis=1)[:,:-1]))+lower
    fu=np.column_stack((Z,np.cumsum(v.b,axis=1)[:,:-1]))+upper
    bl=-np.column_stack((np.cumsum(v.b[:,::-1],axis=1)[:,:-1][:,::-1],Z))-upper
    bu=-np.column_stack((np.cumsum(v.a[:,::-1],axis=1)[:,:-1][:,::-1],Z))-lower
    return I(lo(np.maximum(fl,bl)-err),hi(np.minimum(fu,bu)+err))*width
def trig_cache(n):
    iv.dps=32;theta=[iv.mpf([j,j+1])*iv.pi/(3*n) for j in range(n)]
    return {(k,p):pack([([iv.cos,iv.sin][p])(k*t) for t in theta])[None,:] for k in (3,6) for p in (0,1)}
def target_boxes(prep,ang=1024,chunk=16,ys_select=None):
    q=np.load(prep);n=int(q['ny'])
    B=[I(q[f'a{j}'],q[f'b{j}']) for j in range(3)]
    gg=[I(q[f'a{j}'],q[f'b{j}']) for j in range(6,12)]
    cu=trig_cache(ang);width=pack([iv.pi/(3*ang)])[0]
    amp=dyad(F(9,20000));sp=splines(256)
    assert np.array_equal(sp.c[:3],np.repeat(sp.c[:1],3,axis=0))
    # The original inner angular displacement is a known finite harmonic.
    # The new true-circle perturbation is bounded independently of the old one.
    def inner(order):
        v=[I(0.),I(0.),I(0.)]
        for h in (0,1):
            m=3*(h+1);am=amp if h==0 else amp*amp
            for j in (0,1):
                cf=I(float(sp.c[0,3*h+j]))
                if order==0:tr=cu[m,int(j==1)]
                else:tr=(1 if j==1 else -1)*m*cu[m,int(j==0)]
                v[j]=v[j]+am*cf*tr
        return tuple(v)
    old0=inner(0);old1=plus(inner(1),rot(old0))
    residual=[dyad(F(85,10**7)),dyad(F(17,10**7))]
    cd=[]
    for vv,bound in zip((old0,old1),residual):
        err=I(-float(bound.b),float(bound.b))
        cd.append((err-vv[0],err-vv[1],I(0.)))
    idxs=np.arange(n) if ys_select is None else np.array(ys_select)
    result=np.zeros((len(idxs),2))
    for loidx in range(0,len(idxs),chunk):
        ids=idxs[loidx:loidx+chunk]
        Y=I(ids[:,None]/n,(ids[:,None]+1)/n)
        chi=weight(Y,F(0),F(2,5));base=[(gg[2*j][ids],gg[2*j+1][ids]) for j in range(3)]
        def native(d,uu):
            v=[base[d][0],I(0.),base[d][1]] if uu==0 else [I(0.),I(0.),I(0.)]
            for h in (0,1):
                m=3*(h+1);am=amp if h==0 else amp*amp
                for j in range(3):
                    if uu==0:tr=cu[m,int(j==1)]
                    else:tr=(1 if j==1 else -1)*m*cu[m,int(j!=1)]
                    v[j]=v[j]+B[d][ids,3*h+j,None]*am*tr
            return tuple(v)
        V=plus(native(1,0),scale(cd[0],chi[1]));A=plus(native(2,0),scale(cd[0],chi[2]))
        W=[]
        for d in range(3):
            W.append(plus(plus(native(d,1),rot(native(d,0))),scale(cd[1],chi[d])))
        w,b,c=W;speed=norm2(w).sqrt();sy=dot(w,b)/speed
        syy=(norm2(b)+dot(w,c)-sy.sq())/speed
        r,r1,r2=mean(speed),mean(sy),mean(syy)
        Uu=speed/r;Uuy=sy/r-speed*r1/r.sq()
        Uy=primitive(Uuy,width)
        Uyy=primitive(syy/r-2*sy*r1/r.sq()-speed*r2/r.sq()+2*speed*r1.sq()/(r*r*r),width)
        tau=Uy/Uu;tauy=Uyy/Uu-Uy*Uuy/Uu.sq()
        P=plus(V,scale(w,-tau));P1=plus(plus(A,scale(b,-tau)),scale(w,-tauy))
        e=mean(norm2(P)*Uu);ep=mean(2*dot(P,P1)*Uu+norm2(P)*Uuy)
        K=-(r2-ep*r1/(2*e))/(e*r)
        result[loidx:loidx+len(ids)]=np.column_stack((K.a[:,0],K.b[:,0]))
    return idxs,result
