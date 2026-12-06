"""Outward enclosure of all four ordered hard-cap rolling tests and all hard diameters.
The square-root rounding is checked by integer inequalities; all univariate quadrature is enclosed in Arb.
"""
from pathlib import Path
import json
import math
import sys

import numpy as np
from flint import arb,ctx

S=2**20
def binary(x):
    p,q=float(x).as_integer_ratio()
    return arb(p)/q

def approx(x,units=32):
    k=int(round(float(x.mid())*S))
    if not abs(x-k/arb(S)).upper() < arb(units)/S:
        raise ArithmeticError(('insufficient scalar rounding radius',str(x),units))
    return k

def turn(angle,n,m):
    e=binary(.024);one=arb(1);L=angle/(1-e)
    def A(t):return t**3*(1-t/2)
    def g(t):
        if t<e:v=e*A(t/e)
        elif t>1-e:v=1-e-e*A((1-t)/e)
        else:v=t-e/2
        return L*v
    # Integrals of cos(g(t)),sin(g(t)), with t in [0,1], multiplied by L.
    # At the two smooth piece boundaries both first derivatives are continuous.
    # Everywhere |g'|<=L and |g''|<=1.5 L/e, so both integrands have the following uniform error.
    err=(L*(L**2+3*L/(2*e))/(24*(n*m)**2)).upper()
    pad=(-err).union(err)
    X=[arb(0)];Y=[arb(0)];G=[g(arb(0))]
    xx=arb(0);yy=arb(0);step=L/(n*m)
    for j in range(n):
        for k in range(m):
            t=arb(2*(j*m+k)+1)/(2*n*m);gg=g(t)
            xx+=step*gg.cos();yy+=step*gg.sin()
        X.append(xx+pad);Y.append(yy+pad);G.append(g(arb(j+1)/n))
    return X,Y,G,L

def itab(seq,units=32):
    return np.array([approx(a,units) for a in seq],dtype=np.int64)

def gridabs(a,n):return [a*j/n for j in range(n+1)]

def standard(s):
    return np.asarray(s,dtype=np.int64)

def norm_floor(v):
    q=np.asarray(v,dtype=np.int64)
    z=np.sqrt(q.astype(float)).astype(np.int64)
    z=np.where(z*z>q,z-1,z)
    z=np.where((z+1)*(z+1)<=q,z+1,z)
    assert (z*z<=q).all() and (q<(z+1)*(z+1)).all()
    return z

def curves(cfg,turns,b,flat):
    n=cfg['n'];A,B,G,L=turns[0];U,V,W,L2=turns[1]
    rn=binary(cfg['nose']);rs=binary(cfg['shoulder']) if flat else arb(0);ro=binary(cfg['roll'])
    dx=binary(cfg['offset']);H=binary(cfg['height']);tip=binary(cfg['length']);bb=binary(b)
    c=rn*B[-1];h=rs*B[-1];lip=binary(.045) if flat else arb(0)
    # The exact turn obeys A[-1]=B[-1] by reversal symmetry of its tangent angle.
    # Using B[-1] everywhere also fixes the exact poles and the two closed flat/cylindrical seams.
    a=c+h+lip;straight=tip-h-c
    assert straight.lower()>0 and a.upper()<arb(22)/10
    x=[];p=[];nx=[];nr=[]
    def section(X,P,NX,NR):
        start=1 if x else 0
        x.extend(X[start:]);p.extend(P[start:]);nx.extend(NX[start:]);nr.extend(NR[start:])
    zero=arb(0);one=arb(1)
    if flat:
        w=gridabs(lip,12)
        section([zero]*len(w),[a-v for v in w],[one]*len(w),[zero]*len(w))
        section([rs*y for y in B],[a-lip-rs*z for z in A],[q.cos() for q in G],[q.sin() for q in G])
    grid=gridabs(straight,n)
    section([h+v for v in grid],[c]*len(grid),[zero]*len(grid),[one]*len(grid))
    section([h+straight+rn*v for v in A],[c-rn*v for v in B],[q.sin() for q in G],[q.cos() for q in G])
    x[-1]=tip;p[-1]=zero;nx[-1]=one;nr[-1]=zero
    R=[bb+ro*q for q in U];Z=[-ro*q for q in V]
    R[-1]=bb;Z[-1]=-ro*V[-1]
    nxO=[q.sin() for q in W];nzO=[q.cos() for q in W]
    bot=gridabs(bb,n)[1:];R.extend(bb-v for v in bot);Z.extend([Z[-1]]*len(bot))
    nxO.extend([zero]*len(bot));nzO.extend([-one]*len(bot))
    di=max(rs.upper()*L.upper()/n,straight.upper()/n,rn.upper()*L.upper()/n,lip.upper()/12)
    do=max(ro.upper()*L2.upper()/n,bb.upper()/n)
    return (itab(x),itab(p),itab(nx,2),itab(nr,2)),(itab(R),itab(Z),itab(nxO,2),itab(nzO,2)),a,di.upper(),do.upper()

def projection(I,sg,cs,sn,dx,H):
    x,y,nx,nr=I
    X=x[:,None]+dx+sg*nx[:,None]
    Y=y[:,None]+sg*nr[:,None]
    yz=Y*sn//S;z=H-Y*cs//S
    return norm_floor(X*X+yz*yz),z

def bins(q,z):
    a=q.ravel();b=z.ravel();w=2**12
    ids=np.stack((a//w,b//w),axis=1)
    k,idx=np.unique(ids,axis=0,return_inverse=True)
    lox=np.full(len(k),2**50,np.int64);loz=lox.copy()
    hix=np.full(len(k),-2**50,np.int64);hiz=hix.copy()
    np.minimum.at(lox,idx,a);np.minimum.at(loz,idx,b)
    np.maximum.at(hix,idx,a);np.maximum.at(hiz,idx,b)
    return lox,hix,loz,hiz

def scans(boxes,R,Z):
    lx,hx,lz,hz=boxes
    low=2**62;high=0
    for x,z in zip(R,Z):
        a=np.maximum(np.maximum(lx-x,x-hx),0);b=np.maximum(np.maximum(lz-z,z-hz),0)
        low=min(low,int(np.min(a*a+b*b)))
        # The farthest azimuth for the original hard diameter is opposite in the horizontal plane.
        v=(hx+x)**2+np.maximum(abs(lz-z),abs(hz-z))**2
        high=max(high,int(v.max()))
    return low,high

def self_diameter(x,y):
    m=0
    for a,b in zip(x,y):m=max(m,int(np.max((x-a)**2+(y+b)**2)))
    return (arb(m).sqrt()/S).upper()

def run(cfg,out):
    ctx.prec=128;out.mkdir(exist_ok=True,parents=True);ans=[]
    n=cfg['n'];nt=cfg['azimuths'];pi=arb.pi()
    turns=[turn(pi/2,n,cfg['quadrature']),turn(pi,n,cfg['quadrature'])]
    agrid=[pi*j/nt for j in range(nt+1)]
    cs=itab([q.cos() for q in agrid],2);sn=itab([q.sin() for q in agrid],2)
    H=approx(binary(cfg['height']),2);dx=approx(binary(cfg['offset']),2)
    for b in cfg['outer_openings']:
        for flat in (False,True):
            I,O,a,di,do=curves(cfg,turns,b,flat)
            # Node bound in projected (rho,z), including the integer product and square-root floors:
            # |perp coordinate|<2.2+1, |radius error|<(32+2) units, trig errors <2 units.
            # The projected (x,y) errors are <36 and <42 units; z <44 units.
            # Hence the joint two-dimensional error is <100 units, also for the outer curve.
            err=arb(100)/S
            gi=(di/2+(a.upper())*pi/(2*nt)+err).upper()
            gs=(di+(a.upper()+1)*pi/(2*nt)+err).upper()
            go=(do/2+err).upper();gos=(do+err).upper()
            R,Z,NR,NZ=O
            Q=[];P=[];boxes=[]
            for sign in (0,-1,1):
                q,z=projection(I,sign,cs,sn,dx,H);Q.append(q);P.append(z);boxes.append(bins(q,z))
            mind=[]
            _,mx=scans(boxes[0],R,Z)
            Dcross=(arb(mx).sqrt()/S+gi+go).upper()
            Di=self_diameter(I[0],I[1])+di+2*err
            Do=self_diameter(Z,R)+do+2*err
            D=max(Dcross,Di.upper(),Do.upper())
            for sign,idx in [(-1,1),(1,2)]:
                low,_=scans(boxes[idx],R,Z)
                mind.append((arb(low).sqrt()/S-gs-go-1).lower())
            for sg in (-1,1):
                low,_=scans(boxes[0],abs(R+sg*NR),Z+sg*NZ)
                mind.append((arb(low).sqrt()/S-gi-gos-1).lower())
            # On the marked phi=0 meridian the exact half-turn sends (dx+x,0,H-rho) to
            # (-(dx+x),0,H+rho). Each original hard point remains a legal material mark.
            xx=I[0]+dx;r0=I[1];z0=H-r0;z1=H+r0
            m=0;idx=(0,0)
            for j,(rr,zz) in enumerate(zip(R,Z)):
                l0=norm_floor((xx-rr)**2+(z0-zz)**2)
                l1=norm_floor((-xx-rr)**2+(z1-zz)**2)
                gap=abs(l1-l0);i=int(np.argmax(gap))
                if int(gap[i])>m:m=int(gap[i]);idx=(i,j)
            # True each distance differs from the dyadic read by <2*err+1/S.
            amp=(arb(m)/(2*S)-2*err-arb(1)/S).lower()
            drec=dict(b=b,attachment='flat' if flat else 'cylindrical',r=1,inner_cut_radius=str(a),
              initial_hard_D_upper=str(D),four_all_phase_cross_clearances=[str(v) for v in mind],
              hard_marked_half_chord_lower=str(amp),mark_indices=idx,cover=[str(w) for w in (gi,gs,go,gos)],
              passes=bool(D<10 and min(mind)>0 and amp>3))
            print('DIRECTED_LONG_CAP_ALL_PHASE',json.dumps(drec),flush=True)
            ans.append(drec);(out/'continuation.json').write_text(json.dumps(ans,indent=2)+'\n')
            np.savez_compressed(out/f'directed-hard-read-{b}-{flat}.npz',inner=np.array(I),outer=np.array(O),
                cosine=cs,sine=sn,scale=S,longitude_half_circle_panels=nt,selected_witness=idx)
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
