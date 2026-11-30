"""Continuous Gram, reach and marked separation for nonorthogonal spatial-center velocities."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    p=Path(__file__).with_name(name+'.py')
    s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m


C=load('3f95_strong_tilted_center_gram')
T=load('3f95_strong_tilted_transverse_centers')
G,I=C.G,C.I


def physical(d):
    return [G.rat(Q(d['physical'].get(k,0))) for k in T.KEYS]


def evaluate(x,ca,ch,angle,phys,jet):
    def build(table):
        v,dx,du,dxx,dxu,duu=table
        return (C.Jet(v,dx,du),C.Jet(dx,dxx,dxu),C.Jet(du,dxu,duu)) if jet else (v,dx,du)
    def trig(v,cos):return v.trig(cos) if jet else C.P.periodic(v,cos)
    a,ax,au=build(ca);h,hx,hu=build(ch)
    co,sn=angle
    if jet:
        x=C.Jet(x,1)
        co,sn=C.Jet(co,0,-sn),C.Jet(sn,0,co)
        params=[C.Jet(q) for q in phys];pi=C.Jet(G.PI)
    else:
        params=phys;pi=G.PI
    d=1+a;pp=a+2*x*ax;p=1+pp;q=2*x*hx;l=1+hu
    y=x*d.square()
    chh,shh=trig(h,True),trig(h,False)
    v=co*chh-sn*shh
    c=-(sn*chh+co*shh)
    _,bx,_,center,_,_,_,_=T.B.data_at(y,params[:8],pi,lambda z:trig(z,True),lambda z:trig(z,False))
    side,_=T.lateral(y,params)
    t=center+2*y*bx*v
    dE=side.square()+2*side*v+t.square()
    native_F=side*c
    base=(-3*x*(1-x).square()).square()/2;e=1+base
    E=(2*pp+pp.square()+dE*p.square()+2*native_F*p*d*q+d.square()*q.square()-base)/e
    F=((1+dE)*p*au+native_F*d*(p*l+au*q)+d.square()*q*l)/e.sqrt()
    d2=2*a+a.square();l2=2*hu+hu.square()
    g=(1+dE)*au.square()+2*native_F*au*d*l+d2+l2+d2*l2
    return (E,F,g),(d,p,p*l-au*q)


def values(r,params):
    x=r.square()
    bb,bx,bxx,a,ax,sh,_,_=T.B.data_at(x,params[:8],G.PI,lambda z:C.P.periodic(z,True),C.P.periodic)
    side,sx=T.lateral(x,params)
    return bb,2*r*bx,2*bx+4*x*bxx,2*x*bx,a,2*r*ax,-3*r*(1-x).square()*sh,side,2*r*sx


def geometry(d,n,m):
    params=physical(d)
    assert n%8==0 and Q(d['physical']['target'])==Q(1,2)
    rim=sum((Q(d['physical'].get(k,0)) for k in ('beta','tilt1','tilt2')),Q(0))
    assert rim and abs(rim)!=Q(3,25)
    i=np.arange(n);r=I(i,i+1)/n;H=C.P.shoulder_height(n)
    b,bp,bpp,w,a,ap,ar,side,sp=values(r,params)
    cb,sb=G.small_trig(b,True),G.small_trig(b)
    cy0,cy=C.P.directed_integral(side*cb-a*sb,I(1)/n)
    cz0,cz=C.P.directed_integral(side*sb+a*cb,I(1)/n,H)
    v=I(np.arange(m),np.arange(m)+1)*2/m-1
    cu=(1-v.square()).sqrt()
    low,high,capnorm=10.,0.,0.
    for start in range(0,n,16):
        rr,b1,b2,ww,aa,a1,ra,c,c1,y,z,cb1,sb1=[k[start:start+16,None] for k in
                                                  (r,bp,bpp,w,a,ap,ar,side,sp,cy,cz,cb,sb)]
        radial=1+c*v;t=aa+ww*v;speed=(radial.square()+t.square()).sqrt()
        assert np.min(radial.l)>0
        z0=z+G.rat(Q(3,25));cn=-y*sb1+z0*cb1;ct=y*cb1+z0*sb1
        s0=(radial*cn-t*(rr+ct*v))/speed
        nn=rr.square()+y.square()+z.square()+2*rr*(y*cb1+z*sb1)*v
        capnorm=max(capnorm,float(np.max(nn.sqrt().h)))
        low=min(low,float(np.min(s0.l)))
        tr=ra+b1*v;kt=c*cu
        ii=radial*(a1+b1*c+(2*b1+rr*b2)*v)-t*v*(c1-b1*t)
        m11=(ii-2*kt*radial*b1*cu+kt.square()*tr)/(speed*speed.square())
        m12=(radial*b1*cu-kt*tr)/speed.square()
        m22=tr/speed
        eig=(C.P.absolute(m11+m22)+((m11-m22).square()+4*m12.square()).sqrt())/2
        high=max(high,float(np.max(eig.h)))
    j=3*n//8;r0=G.rat(Q(3,8));bw=values(r0,params)[0]
    witnesses=[]
    for sg in (-1,1):
        yy=cy0[j]+sg*r0*G.small_trig(bw,True);zz=cz0[j]+sg*r0*G.small_trig(bw)
        dy,dz=yy+cy,zz-cz
        d2=(r-C.P.absolute(dy*cb-dz*sb)).square()+(dy*sb+dz*cb).square()
        witnesses.append(min(float(np.min(d2.sqrt().l)),float((1-C.P.absolute(yy)).l),float((zz+H-G.rat(Q(3,25))).l)))
    D=2*I(max(capnorm,float(G.rat(Q(154056493,10**8)).h)))
    K=max(high,float(G.rat(Q(278282162,10**8)).h))
    W=min(low,float((G.rat(Q(44175721,10**8))-G.rat(Q(3,25))).l))
    radius=G.rat(Q(8,25));held=max(witnesses)
    assert (radius*I(K)).h<1 and W>radius.h and (radius/D).l>G.rat(Q(1,10)).h
    assert (I(held)/D).l>G.rat(Q(1,20)).h
    return dict(radial=n,angles=m,cap_shifted_support=low,all_support=W,cap_curvature=high,
                all_curvature=K,cap_norm=capnorm,D=float(D.h),reach_over_D=float((radius/D).l),
                held=witnesses,held_over_D=float((I(held)/D).l),reach='8/25')


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('field',type=Path)
    ap.add_argument('--radial',type=int,default=1024);ap.add_argument('--angular',type=int,default=640)
    ap.add_argument('--geometry',action='store_true')
    o=ap.parse_args();d=json.loads(o.field.read_text())
    report=dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                field=hashlib.sha256(o.field.read_bytes()).hexdigest(),physical=d['physical'])
    C.physical_parameters=physical;C.evaluate=evaluate
    if o.geometry:report['geometry']=geometry(d,o.radial,o.angular)
    else:report['gram']=C.certify(d,o.radial,o.angular)
    print(json.dumps(report,sort_keys=True))
