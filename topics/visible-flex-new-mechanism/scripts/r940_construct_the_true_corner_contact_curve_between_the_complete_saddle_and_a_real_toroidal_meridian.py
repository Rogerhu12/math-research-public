"""Physical two-contact curve and verified material derivatives of the corner chart."""
from pathlib import Path
from functools import lru_cache
import numpy as np
from flint import arb,ctx
import star, separator as s, mounted as g
from mounted import rat,sq,sc,n2,un,cross,dot,v
from points import point
ctx.prec=132
root=Path('curve-input');root.mkdir(exist_ok=True)
R=rat(49,100);B=2*R;Z=rat(0);one=rat(1)
O=(rat(8,100),rat(-1965,1000),rat(525,1000));M=(rat(-672071,10**7),rat(-15809357,10**7),rat(13798040,10**7))
up=(Z,Z,one);down=sc(up,-1);near=(rat(11,1000),rat(11,1000),Z)
q0=v(near,down,R);ph=s.phi0-rat(3,1000);er=(ph.cos(),ph.sin(),Z);et=(-ph.sin(),ph.cos(),Z)
A=v(v(s.C,er,s.r),up,s.he);be=v(A,down,B)
az=s.phi0+g.box(rat(-3,1000),rat(3,1000));eall=(-az.sin(),az.cos(),Z)
F0=g.basis(10000000,10000000)[0]
def save(name,a):
    np.savetxt(root/(name+'.txt'),np.asarray(a,dtype=np.int64),fmt='%d')
def trigder(x,l):
    if x>g.L or x< -g.L:return Z
    a=max(x.lower(),(-g.L).lower()).union(min(x.upper(),g.L.upper()))
    d=2*l*g.A*(2*a).cos()
    return d.union(Z) if not(x<g.L and x> -g.L) else d
@lru_cache(maxsize=None)
def jet(sl,sh,vl,vh):
    x=g.interval(sl+vl,sh+vh);y=g.interval(sl-vh,sh-vl)
    p=10*g.A*g.sine(x);q=-g.A*g.sine(y)/10
    a=(1-sq(p)).sqrt();b=(1-sq(q)).sqrt();w=(1-sq(p*q)).sqrt()
    dp=trigder(x,rat(10));dq=trigder(y,rat(-1,10));da=-p*dp/a;db=-q*dq/b
    n=sc((p*b,a*q,-a*b),1/w)
    nx=v(sc((dp*b,da*q,-da*b),1/w),n,p*dp*q*q/(w*w))
    ny=v(sc((p*db,a*dq,-a*db),1/w),n,q*dq*p*p/(w*w))
    bx=v(sc((a,Z,p),g.S),nx,R);by=v(sc((Z,b,q),g.S),ny,R)
    ss=v(bx,by);vv=v(bx,by,-1)
    pos,normal=star.actual((10000000,10000000,sl,sh,vl,vh))
    return v(pos,normal,R),tuple(dot(d,ss) for d in F0),tuple(dot(d,vv) for d in F0)
def exact0():
    pd,qd=star.frames(10000000,10000000)
    px,cx,sx,dc,ss=star.dir_integrals(10000000,10000000,805000,805000,0,512)
    py,cy,sy,ec,tt=star.dir_integrals(10000000,10000000,705000,705000,1,512)
    P=sc(v(v(v(sc(star.ep,px+cx),star.eq,py+cy),pd,sx),qd,sy),g.S)
    tx=v(sc(star.ep,1+dc),pd,ss);ty=v(sc(star.eq,1+ec),qd,tt)
    fx=g.A*g.sine(g.interval(805000,805000));fy=g.A*g.sine(g.interval(705000,705000))
    N=sc(cross(tx,ty),-1/(1-sq(fx*fy)).sqrt())
    return v(P,N,R)
def run():
    assert dot(v(O,s.C,-1),eall)<0 and dot(v(O,near,-1),eall)<0
    C=exact0();dl=v(A,C,-1);d0=n2(dl)-B*B;dr=dot(dl,er);de=dot(dl,et);dz=dl[2];az2=sq(dr)+sq(dz)
    def geom(h):
        k=sq(h)/(B+(B*B-sq(h)).sqrt());ev=-B-(d0+2*h*de)/(2*k);root=(az2-sq(ev)).sqrt()
        sin=(ev*dr+root*dz)/az2;minuscos=(ev*dz-root*dr)/az2
        normal=v(sc(er,sin),up,minuscos);p=v(v(A,et,h),normal,k);b1=v(A,normal,B)
        return p,k,sin,minuscos,b1
    # Whole exact rectangles. Failure of an interval only drops that interval.
    curve=[];levels=[];middles=[];true_outer=[point(C)];bnd=v(be,q0,-1)
    mer=[];maxangle=dot(sc(v(A,s.C,-1),1/s.B),down).acos()
    for j in range(1024):
        a=maxangle*g.box(rat(j,1024),rat(j+1,1024));mer.append(point(v(A,v(sc(down,a.cos()),er,a.sin()),B)))
    save("meridian-slices",mer)
    for lo in range(21000,71500,50):
        h=g.box(-rat(lo+50,100000),-rat(lo,100000));res=geom(h);p,k,sn,mc,b1=res
        if not (sn>0 and mc<0 and dot(v(p,s.C,-1),eall)<0 and dot(v(p,near,-1),eall)<0):continue
        if not (dot(v(q0,p,-1),v(p,O,-1))>0 and dot(v(be,p,-1),v(p,O,-1))>0):continue
        gain=dot(v(p,be,-1),bnd)
        if not(gain>=0 or 2*B*k*(1+mc)*n2(bnd)>sq(gain)):continue
        if not(dot(v(C,p,-1),v(p,O,-1))>0):continue
        curve.append([lo,lo+50,*point(p)])
        # Store genuine points at the registered midpoint, with a rigorous interval
        # around the unknown exact #0 corner. Values enter the level only after admission.
        mid=geom(-rat(2*lo+50,200000));pm,bm=mid[0],mid[4];middles.append([lo,*point(pm)])
        n0=sc(v(C,pm,-1),1/B);n1=sc(v(bm,pm,-1),1/B)
        for num in range(33):
            alpha=rat(num,32);nn=v(sc(n0,alpha),n1,1-alpha);nnorm=n2(nn).sqrt()
            if B*nnorm>rat(972,1000):
                y=v(pm,nn,rat(972,1000)/nnorm);levels.append([lo,num,*point(y)])
    save('curve',curve);save('level',levels);save('midpoints',middles)
    # A fresh material decomposition is required at the actual moving-saddle corner,
    # where an enclosing box around the old wide chart cannot certify equality.
    nearrows=[];far=[]
    for i in range(705000,755000,3125):
        for j in range(10000,50000,2500):
            bb,ds,dv=jet(i,i+3125,j,j+2500);nearrows.append([*point(bb),*point(ds),*point(dv)])
    parts=[(-1350000,705000,-50000,50000),(705000,755000,-50000,10000)]
    for s0,s1,v0,v1 in parts:
        todo=[(s0,s1,v0,v1)]
        while todo:
            z=todo.pop();a,b,c,d=z
            p,n=star.actual((10000000,10000000,*z));bb=v(p,n,R)
            close=b>=600000;ss=b-a;vv=d-c
            # Subdivide the only material region near the exact saturating corner.
            target=1400 if close else (12000 if b>=250000 else 52000)
            if max(ss,vv)<=target:
                far.append(point(bb));continue
            k=0 if ss>=vv else 2;m=(z[k]+z[k+1])//2
            low=list(z);high=list(z);low[k+1]=m;high[k]=m;todo.extend([tuple(low),tuple(high)])
    save('far-wide',far);save('near-wide',nearrows)
    for which in ('wide','narrow'):
        lower,upper,half=(-1350000,755000,50000) if which=='wide' else (730000,806000,3000)
        for l in np.linspace(lower,upper,1001,dtype=int):
            for w in [-half,0,half]:
                p,n=star.actual((10000000,10000000,int(l),int(l),w,w));true_outer.append(point(v(p,n,R)))
        for l in (lower,upper):
            for w in np.linspace(-half,half,257,dtype=int):
                p,n=star.actual((10000000,10000000,l,l,int(w),int(w)));true_outer.append(point(v(p,n,R)))
    save('true-outer-edges',true_outer)
    print('true_saturated_corner',point(C),'registered_parameter_boxes',len(curve),'conditional_level_sites',len(levels),'far_wide_material_boxes',len(far),'local_derivative_boxes',len(nearrows),'new_genuine_exterior_stations',len(true_outer),flush=True)
if __name__=='__main__':run()
