"""Local physical bounds for the original registered R9009 shell on the entire surgery belt."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
from mpmath import iv


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    args=parser.parse_args();sys.path.insert(0,str(args.source))
    from finite_twojet import splines
    from finite_window_tube_interval import I,dyad,pack,beziers,meridian,plus,scale,rot,cross,dot,norm2
    from sharp_meridian_cells import sharpen
    from target_gauss_interval import trig_cache,mean,primitive
    n=2048;angles=384;iv.dps=35
    sp=splines(256)
    assert sha256(sp.c.astype("<f8").tobytes()).hexdigest()=="bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411"
    B=beziers(sp,n//256)
    geom=sharpen(meridian(n),n)
    q=dyad(F(9,20000));cs=trig_cache(angles)
    dh=pack([iv.pi/(3*angles)])[0]
    # The whole support of the fixed .04 cutoff is contained in [.46,.541].
    ids=[j for j in range(n) if F(j+1,n)>=F(".46") and F(j,n)<=F(".541")]
    lows=[np.inf,np.inf];highs=np.zeros(4);pd=np.full(2,np.inf)
    for start in range(0,len(ids),8):
        ix=np.asarray(ids[start:start+8])
        def j(d,k):
            out=[geom[2*d][ix],I(0.),geom[2*d+1][ix]] if k==0 else [I(0.),I(0.),I(0.)]
            for order,m in enumerate((3,6)):
                ampl=q if order==0 else q*q
                for c in range(3):
                    sine=int(c==1)
                    tr=cs[m,sine] if k%2==0 else cs[m,1-sine]
                    sign=(-1 if (k//2)%2 else 1)*(-1 if k%2 and not sine else 1)
                    out[c]=out[c]+sign*m**k*tr*ampl*B[d][ix,3*order+c,None]
            return tuple(out)
        x=j(0,0);v=j(1,0);a=j(2,0)
        w=plus(j(0,1),rot(x));b=plus(j(1,1),rot(v))
        c=plus(plus(j(0,2),scale(rot(j(0,1)),2)),rot(rot(x)))
        wyy=plus(j(2,1),rot(a))
        E,F0,G=norm2(v),dot(v,w),norm2(w)
        raw=cross(v,w);D=norm2(raw);nrm=scale(raw,I(1)/D.sqrt())
        A,B0,C=dot(a,nrm),dot(b,nrm),dot(c,nrm)
        k=dyad(F("6.2"))
        for sign in (-1,1):
            pd[0]=min(pd[0],float((k*E+sign*A).a.min()))
            pd[1]=min(pd[1],float((k*k*D+sign*k*(E*C+G*A-2*F0*B0)+A*C-B0.sq()).a.min()))
        s=G.sqrt();sy=dot(w,b)/s;syy=(norm2(b)+dot(w,wyy)-sy.sq())/s
        r,ry,ryy=mean(s),mean(sy),mean(syy)
        uu=s/r;uuy=(sy-ry*uu)/r;uuu=dot(w,c)/(s*r)
        uy=primitive(uuy,dh);uyy=primitive((syy-ryy*uu-2*ry*uuy)/r,dh)
        t=uy/uu;tu=(uuy-t*uuu)/uu;ty=(uyy-t*uuy)/uu
        P=plus(v,scale(w,-t));T=scale(w,I(1)/uu)
        P2=plus(plus(plus(a,scale(b,-2*t)),scale(c,t.sq())),scale(w,t*tu-ty))
        PT=scale(plus(plus(b,scale(c,-t)),scale(w,-tu)),I(1)/uu)
        TT=scale(plus(c,scale(w,-uuu/uu)),I(1)/uu.sq())
        ep,gp=norm2(P).sqrt(),norm2(T).sqrt()
        lows[0]=min(lows[0],float(ep.a.min()));lows[1]=min(lows[1],float(gp.a.min()))
        cross_ratio=dot(P,T)/(ep*gp)
        highs[0]=max(highs[0],float(np.maximum(abs(cross_ratio.a),abs(cross_ratio.b)).max()))
        for j,vec in enumerate((P2,PT,TT),1):
            highs[j]=max(highs[j],float(norm2(vec).sqrt().b.max()))
    print("registered old first vectors lower",lows,"cross cosine and three Hessian upper",highs.tolist(),
          "curvature 6.2 definite margins",pd.tolist(),flush=True)
    assert np.all(pd>0) and lows[0]>.85 and lows[1]>.30
    assert np.all(highs<np.array([.1,14.,3.,1.]))


if __name__=="__main__":
    main()
