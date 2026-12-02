"""Tight true-root scalars using periodic analytic quadrature on the original metric."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np
from mpmath import iv


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    args=parser.parse_args()
    sys.path.insert(0,str(args.source))
    from finite_window_tube_interval import I,dyad,pack,rot,plus,scale,dot,norm2,vals
    from interior_parabolic_rings_interval import coefficients,merid
    from meridian_simpson_interval import integral
    N=256
    iv.dps=40
    index=np.arange(N)
    cos=pack([iv.cos(2*iv.pi*i/N) for i in range(N)])
    sin=pack([iv.sin(2*iv.pi*i/N) for i in range(N)])
    modes=np.arange(1,N//2+1)
    args_table=modes[:,None]*index[None,:]%N
    cm,sm=cos[args_table],sin[args_table]
    def total(v):
        while v.a.shape[-1]>1:
            v=v[...,::2]+v[...,1::2]
        return v[...,0]
    def mean(v):
        return total(v)/N+I(-1e-48,1e-48)
    def primitive(v):
        # The actual input is even and has zero true mean. Its primitive
        # vanishes at the reflection meridian. Nyquist sine vanishes at nodes.
        coeff=2*total(cm*v[None,:])/N
        work=sm*(coeff/(3*modes))[:,None]
        return total(I(work.a.T,work.b.T))+I(-1e-37,1e-37)
    def absmax(v):
        return max(abs(float(np.min(v.a))),abs(float(np.max(v.b))))
    def calc(y,width=F(0)):
        cf=coefficients(y,args.source,args.source,width=width,original=True)
        base=merid(y,width)
        # Sharpen the primitive at its rational center before extending over the belt.
        rr,zz=integral(y,16384)
        for k,v in enumerate((rr,zz)):
            dev=dyad(width)*I(-absmax(base[1][k]),absmax(base[1][k]))
            base[0]=tuple(pack([v])[0]+dev if j==k else b for j,b in enumerate(base[0]))
        def jet(d,k,complex_box=False):
            out=[base[d][0],I(0.),base[d][1]] if k==0 else [I(0.),I(0.),I(0.)]
            for (m,c,p),b in cf.items():
                value=b[d] if isinstance(b[d],I) else dyad(b[d])
                if complex_box:
                    # Coefficient absolute bound for either sin or cos at |Im(3u)|<=1.
                    trig=I(-8.,8.)*(m if k else 1)
                else:
                    rr=(m//3*index)%N
                    trig=(sin if p else cos)[rr] if not k else (m if p else -m)*(cos if p else sin)[rr]
                out[c]=out[c]+value*trig
            return tuple(out)
        def rows(box):
            v=jet(1,0,box);a=jet(2,0,box)
            w=[plus(jet(j,1,box),rot(jet(j,0,box))) for j in range(3)]
            return v,a,*w
        # For complex analytic absolute estimates use sums of absolute
        # coefficient bounds. The real interval hull of independent [-8,8]
        # terms about a real constant encloses that same complex disk radius.
        v0,a0,w0,b0,c0=rows(True)
        assert all(absmax(x)<100 for row in (v0,a0,w0,b0,c0) for x in row)
        assert absmax(w0[0])<.03 and absmax(w0[2])<.03 and absmax(w0[1]-base[0][0])<.01
        assert .35<float(np.min(base[0][0].a))<=float(np.max(base[0][0].b))<.37
        v,a,w,b,c=rows(False)
        speed=norm2(w).sqrt()
        sy=dot(w,b)/speed
        syy=(norm2(b)+dot(w,c)-sy.sq())/speed
        rho,ry,ryy=mean(speed),mean(sy),mean(syy)
        uu=speed/rho; uuy=(sy-ry*uu)/rho
        uy=primitive(uuy)
        uyy=primitive((syy-ryy*uu-2*ry*uuy)/rho)
        t=uy/uu;ty=(uyy-t*uuy)/uu
        P=plus(v,scale(w,-t));Py=plus(plus(a,scale(b,-t)),scale(w,-ty))
        e=mean(norm2(P)*uu)
        ey=mean(2*dot(P,Py)*uu+norm2(P)*uuy)
        K=-(ryy-ey*ry/(2*e))/(e*rho)
        return K,rho,ry/e.sqrt()
    mid=F(".5000615498329183");w=F(1,8*10**9)
    left=calc(mid-w)[0];right=calc(mid+w)[0]
    print("endpoint target curvature",vals(left),vals(right),flush=True)
    assert float(left.b)<0<float(right.a)
    _,r,pwide=calc(mid,w)
    _,_,p=calc(mid)
    # The original wider belt established |dK/dy|<59. Here rho<.37, e<4,
    # and the exact central curvature vanishes within w of the midpoint.
    change=dyad(F(2)*F(37,100)*59*2*w*w)
    p=p+I(-change.b,change.b)
    print("narrow original root",str(mid-w),str(mid+w),"rho",vals(r),"rho_s",vals(p),flush=True)
    assert F(float(r.a))>F(".358080077628")-F("3e-10") and F(float(r.b))<F(".358080077628")+F("3e-10")
    assert F(float(p.a))>F("1.0000284840576")-F("4e-11") and F(float(p.b))<F("1.0000284840576")+F("4e-11")


if __name__=="__main__":
    main()
