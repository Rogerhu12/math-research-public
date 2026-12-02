"""Enclose the registered R9009 first form versus its own frozen mean on the entire inner half."""
import argparse
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
from mpmath import iv


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    p.add_argument("--sub",type=int,default=8);p.add_argument("--angles",type=int,default=384)
    args=p.parse_args();sys.path.insert(0,str(args.source))
    from finite_twojet import splines
    from finite_window_tube_interval import I,dyad,pack,beziers,meridian,dot,norm2,plus,scale,rot
    from sharp_meridian_cells import sharpen
    from released_tube_factors import weight
    from target_gauss_interval import mean,primitive,trig_cache
    F=Fraction
    n=256*args.sub;ang=args.angles
    sp=splines(256)
    assert sha256(sp.c.astype("<f8").tobytes()).hexdigest()=="bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411"
    boxes=beziers(sp,args.sub);geom=sharpen(meridian(n),n)
    trig=trig_cache(ang);width=pack([iv.pi/(3*ang)])[0]
    q=dyad(F(9,20000))
    def perturb(d,k,ids,cuff=False):
        out=[I(0.),I(0.),I(0.)]
        for h,m in enumerate((3,6)):
            amp=q if h==0 else q*q
            for j in range(3):
                scalar=I(float(sp.c[0,3*h+j])) if cuff else boxes[d][ids,3*h+j,None]
                s=int(j==1)
                t=trig[m,s] if k==0 else (1 if s else -1)*m*trig[m,1-s]
                out[j]=out[j]+amp*scalar*t
        return tuple(out)
    v=perturb(0,0,[],True)
    w=plus(perturb(0,1,[],True),rot(v))
    cuffs=[]
    for old,rad in zip((v,w),(F(85,10**7),F(17,10**7))):
        bound=dyad(rad);err=I(-bound.b,bound.b)
        cuffs.append((err-old[0],err-old[1],I(0.)))
    # Bounds for the native window are symmetric about the signed reflection planes.
    # All scalar angular integrands below are even, so [0,pi/3] contains the complete extrema.
    stops=int(np.ceil(.56*n))
    upper=[0.,0.,0.]
    locations=[0,0,0]
    for start in range(0,stops,12):
        ids=np.arange(start,min(stops,start+12))
        Y=I(ids[:,None]/n,(ids[:,None]+1)/n)
        chi=weight(Y,F(0),F(2,5))
        r,ry,zy=geom[0][ids],geom[2][ids],geom[3][ids]
        wbase=(I(0.),r,I(0.));vbase=(ry,I(0.),zy)
        def added_w(d):
            return plus(plus(perturb(d,1,ids),rot(perturb(d,0,ids))),scale(cuffs[1],chi[d]))
        dw=added_w(0);dw_y=added_w(1)
        unregistered=plus(perturb(1,0,ids),scale(cuffs[0],chi[1]))
        W=plus(wbase,dw)
        speed=norm2(W).sqrt()
        ds=(2*r*dw[1]+norm2(dw))/(speed+r)
        ds_y=(r*dw_y[1]+ry*(dw[1]-ds)+dot(dw,dw_y))/speed
        mean_ds=mean(ds);mean_dsy=mean(ds_y);rho=r+mean_ds
        Su1=(ds-mean_ds)/rho
        Su=1+Su1
        Uy=primitive((ds_y-mean_dsy-(ry+mean_dsy)*Su1)/rho,width)
        dv=plus(unregistered,scale(W,-Uy/Su))
        # E=e0+Delta, e=e0+mean(Delta*Su) because mean(Su)=1 exactly.
        E0=norm2(vbase)
        Delta=2*dot(vbase,dv)+norm2(dv)
        edelta=mean(Delta*Su)
        e=E0+edelta
        diag=(Delta-edelta)/e
        off=(dot(vbase,dw)+dot(dv,W))/(e.sqrt()*speed)
        # G=rho^2 exactly in registered angular arclength.
        norm=(diag.sq().sqrt()+(diag.sq()+4*off.sq()).sqrt())*.5
        rings=norm.b.max(axis=1)
        for i,condition in enumerate((np.ones(len(ids),dtype=bool),(ids+1>=.46*n)&(ids<=.541*n),
                                      (ids+1>=.55*n)&(ids<=.56*n))):
            if np.any(condition):
                cand=int(np.argmax(np.where(condition,rings,-1.)))
                if rings[cand]>upper[i]:upper[i]=float(rings[cand]);locations[i]=int(ids[cand])
    print("directed old relative metric upper, inner through .56 / surgical belt / overlap",
          upper,"radial cells",locations,"denominator",n,"angular cells",ang,flush=True)
    change=dyad(F(".0016"));mark=dyad(F(".000003"))
    inner=max(upper[0],float(((1+I(upper[1]))*(1+change).sq()-1).b))
    marked=float(((1+I(inner))*(1+mark).sq()-1).b)
    print("complete R9030 unfit inner metric upper including central surgery and markers",marked,flush=True)


if __name__=="__main__":
    main()
