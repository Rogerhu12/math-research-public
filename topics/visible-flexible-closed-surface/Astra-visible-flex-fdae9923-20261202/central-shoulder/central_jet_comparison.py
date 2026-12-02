"""Directed all-angle bounds for the five central jet differences used in finite surgery."""
import argparse
import sys
from fractions import Fraction as F
from math import comb
from pathlib import Path

import numpy as np
from mpmath import iv
from matched_frame_interval import guarded_samples


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    args=parser.parse_args();sys.path.insert(0,str(args.source))
    from finite_window_tube_interval import I,dyad,pack,rot,plus,scale,dot,norm2
    from interior_parabolic_rings_interval import coefficients,merid
    from meridian_simpson_interval import integral
    N=8192
    _,frames,pos,M,terminal,average=guarded_samples(N)
    # Axis extraction uses the true period angle 2pi/3; numerical matrices here
    # are approximants. The fixed frame/position error is added below.
    axis=np.array([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]])/np.sqrt(3)
    T0=np.array([1.,0.,0.])
    align=np.stack((np.cross(T0,axis),T0,axis))
    tangent,normal,binormal=[frames[:,:,k]@align.T for k in range(3)]
    z=pos@align.T;end=align@terminal
    offset=(end[0]+1j*end[1])/(-1.5+1j*np.sqrt(3)/2)
    z[:,0]+=offset.real;z[:,1]+=offset.imag;z[:,2]-=axis@average
    y=F(".5000615498329183");width=F(1,8*10**9)
    cf=coefficients(y,args.source,args.source,width=width,original=True)
    base=merid(y,width)
    pt=integral(y,16384)
    def cap(v):
        return max(abs(float(np.min(v.a))),abs(float(np.max(v.b))))
    base[0]=tuple(pack([v])[0]+dyad(width)*I(-cap(base[1][j]),cap(base[1][j])) for j,v in enumerate(pt))
    R=dyad(F(".358080077628"))+I(-3e-10,3e-10)
    p=dyad(F("1.0000284840576"))+I(-4e-11,4e-11)
    def mag(v):
        squared=norm2(v)
        return float(I(np.maximum(0.,squared.a),squared.b).sqrt().b.max())
    def sub(a,b):
        return plus(a,scale(b,-1))
    def reps(full):
        iv.dps=38
        def arg(j):
            return iv.mpf([j,j+1] if full else j)*2*iv.pi/(3*N)
        us=[arg(i) for i in range(N)]
        trig={(m,k,pol):pack([([iv.cos,iv.sin][pol])(m*u+k*iv.pi/2) for u in us])
              for m in (3,6) for k in range(4) for pol in (0,1)}
        def jet(d,k):
            out=[base[d][0],I(0.),base[d][1]] if not k else [I(0.),I(0.),I(0.)]
            for (m,c,pol),vals in cf.items():
                b=vals[d] if isinstance(vals[d],I) else dyad(vals[d])
                out[c]=out[c]+b*m**k*trig[m,k,pol]
            return tuple(out)
        def phys(d,k):
            out=(I(0.),I(0.),I(0.))
            for h in range(k+1):
                term=jet(d,h)
                for _ in range(k-h):term=rot(term)
                out=plus(out,scale(term,comb(k,h)))
            return out
        x,V,w,V1,w1,V2,w2=[phys(d,k) for d,k in [(0,0),(1,0),(0,1),(1,1),(0,2),(1,2),(0,3)]]
        # All comparisons subtract the same constant meridian height.
        x=(x[0],x[1],x[2]-base[0][1])
        S=norm2(w).sqrt();sy=dot(w,V1)/S;su=dot(w,w1)/S
        return x,V,w,V1,w1,V2,w2,S,sy,su,pack([iv.cos(u) for u in us]),pack([iv.sin(u) for u in us])
    full=reps(True)
    def sum_pair(v):
        while v.a.size>1:v=v[::2]+v[1::2]
        return v[0]
    ry=sum_pair(full[8])/N
    lam=ry/p
    Uu=full[7]/R
    Uyu=(full[8]-ry*Uu)/R
    du=cap(Uu-1)*22/21
    dy=cap(Uyu)*22/21
    assert du<2e-6 and dy<5e-5
    def registered(raw):
        x,V,w,V1,w1,V2,w2,S,sy,su,co,si=raw
        U=S/R;Uy=(sy-ry*U)/R;U1=su/R
        su2=(norm2(w1)+dot(w,w2)-su.sq())/S
        syu=(dot(V1,w1)+dot(w,V2)-sy*su)/S
        U2=su2/R;Uy1=(syu-ry*U1)/R
        t=I(-dy,dy)/U;tu=(Uy-t*U1)/U;t2=(Uy1-t*U2-2*tu*U1)/U
        P=sub(V,scale(w,t));Px=sub(sub(V1,scale(w1,t)),scale(w,tu))
        Pxx=sub(sub(sub(V2,scale(w2,t)),scale(w1,2*tu)),scale(w,t2))
        fac=U1/U
        T=scale(w,I(1)/U)
        TT=scale(sub(w1,scale(w,fac)),I(1)/U.sq())
        TTT=scale(plus(sub(w2,scale(w1,3*fac)),scale(w,3*fac.sq()-U2/U)),I(1)/(U*U.sq()))
        P1=scale(Px,I(1)/U)
        P2=scale(sub(Pxx,scale(Px,fac)),I(1)/U.sq())
        def cart(v):
            return v[0]*co-v[1]*si,v[0]*si+v[1]*co,v[2]
        return [cart(v) for v in (x,T,TT,P,P1)], mag(TTT),mag(P2)
    _,third_old,p2_old=registered(full)
    old,_,_=registered(reps(False))
    assert third_old<1.05 and p2_old<2
    inn=np.arange(N)*2*np.pi/(3*N)
    rn,pn,B=.358080077628,1.0000284840576,.08452645
    c=-.0015*(1+.1*np.cos(3*inn));kg=-pn/rn
    kappa=np.hypot(kg,c)
    e=(kg*normal+c[:,None]*binormal)/kappa[:,None]
    n=np.cross(e,tangent)
    b=-(B-.00045*pn/(pn*pn+(rn*c)**2))*np.sin(3*inn)
    def vector(a):
        return tuple(I(a[:,j]-1e-13,a[:,j]+1e-13) for j in range(3))
    trial=[vector(z),scale(vector(tangent),R),vector((rn*rn*kappa)[:,None]*normal),
           scale(vector(e),lam),scale(vector(pn*tangent+(rn*b)[:,None]*n),lam)]
    # Conservatively include the Cauchy frame, axis extraction, centroid,
    # quadrature, and the shift from u to U(u), before extending node bounds.
    padding=[3e-6+.37*du,2e-6+du,2e-6+du,4e-6+2*du,6e-6+2*du]
    at=[mag(sub(a,b))+eps for a,b,eps in zip(trial,old,padding)]
    # Nearest periodic registered node is within half a cell. The old centroid
    # height differs from its meridian height by < .001*sup|Uu-1|.
    gap=1.001*22/(21*N)
    d0pp=at[2]+(1.05+.5)*gap
    d1pp=2+1.4
    d0p=at[1]+d0pp*gap
    d1p=at[4]+d1pp*gap
    d0=at[0]+d0p*gap+.001*cap(Uu-1)
    d1=at[3]+d1p*gap
    print("registered shift",du,dy,"nodes [d0,d0p,d0pp,d1,d1p]",at,flush=True)
    print("all-angle finite center bounds d0,d0p,d0pp,d1,d1p,d1pp",
          d0,d0p,d0pp,d1,d1p,d1pp,flush=True)
    assert d0<9e-6 and d0p<8e-5 and d0pp<.001
    assert d1<.00043 and d1p<.0015 and d1pp<3.5


if __name__=="__main__":
    main()
