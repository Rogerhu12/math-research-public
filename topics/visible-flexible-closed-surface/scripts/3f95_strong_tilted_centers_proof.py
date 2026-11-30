"""Directed full-domain geometry and marked Gram for moving-center tilted disks."""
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
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


P=load('3f95_strong_tilted_circle_mark_proof')
G=P.G
I,rat=G.I,G.rat


def absolute(v):
    return I(np.maximum.reduce((np.zeros_like(v.l),v.l,-v.h)), np.maximum(-v.l,v.h))


def periodic(x, cosine=False):
    # The chosen integer is merely the center of an exactly enclosed reduction.
    k=np.rint((x.l+x.h)/np.pi).astype(np.int64)
    d=x-I(k)*G.PI/2
    s,c=G.small_trig(d),G.small_trig(d,True)
    if cosine:
        k=k+1
    phase=k%4
    return I(np.choose(phase,[s.l,c.l,-s.h,-c.h]),np.choose(phase,[s.h,c.h,-s.l,-c.l]))


def constants(data):
    spec=data['physical']
    assert Q(spec['target'])==Q(1,2)
    return tuple(rat(Q(spec[k])) for k in ('beta','center','frequency'))


def gram(data,n,m):
    deg,nm=data['n'],data['m']
    co=np.array(data['coefficients'])
    split=(deg+1)*(nm+1)
    aa=co[:split].reshape(deg+1,nm+1)
    hh=co[split:].reshape(deg+1,nm)
    radial_a=[P.polys(c,n) for c in aa.T]
    radial_h=[P.polys(c,n) for c in hh.T]
    cs=[I(1)]+[G.trig_table(m,j,True) for j in range(1,nm+1)]
    sn=[I(0)]+[G.trig_table(m,j,False) for j in range(1,nm+1)]
    b,amp,f=constants(data)
    high,low,rmin,pmin,jmin=0.,0.,10.,10.,10.
    where=None
    for start in range(0,n,16):
        rr=np.arange(start,min(start+16,n))
        x=(I(rr,rr+1)/n)[:,None]
        A,Ax,Au,H,Hx,Hu=[I(0) for _ in range(6)]
        for j,(c,dx) in enumerate(radial_a):
            t,dt=c[rr,None],dx[rr,None]
            A,Ax,Au=A+t*cs[j],Ax+dt*cs[j],Au-j*t*sn[j]
        for j,(c,dx) in enumerate(radial_h,1):
            t,dt=c[rr,None],dx[rr,None]
            H,Hx,Hu=H+t*sn[j],Hx+dt*sn[j],Hu+j*t*cs[j]
        d=1+A
        pp=A+2*x*Ax
        p,l,q=1+pp,1+Hu,2*x*Hx
        y=x*d.square()
        cv=cs[1]*G.small_trig(H,True)-sn[1]*G.small_trig(H)
        w=-6*b*y*(1-y).square()
        w0=-3*y*(1-y).square()
        center=amp*w0*periodic(2*G.PI*f*y,True)
        lam=(center+w*cv).square()
        base=(-3*x*(1-x).square()).square()/2
        e=1+base
        E=(2*pp+pp.square()+lam*p.square()+d.square()*q.square()-base)/e
        F=((1+lam)*p*Au+d.square()*q*l)/e.sqrt()
        d2=2*A+A.square()
        l2=2*Hu+Hu.square()
        GG=(1+lam)*Au.square()+d2+l2+d2*l2
        eig=(absolute(E+GG)+((E-GG).square()+4*F.square()).sqrt())/2
        high=max(high,float(np.max(eig.h)))
        if (local:=float(np.max(eig.l)))>low:
            low=local
            i,j=np.unravel_index(np.argmax(eig.l),eig.l.shape)
            where=[int(rr[i]),int(j)]
        rmin=min(rmin,float(np.min(d.l)))
        pmin=min(pmin,float(np.min(p.l)))
        jmin=min(jmin,float(np.min((p*l-Au*q).l)))
    assert min(rmin,pmin,jmin)>0
    return dict(radial=n,angular=m,whole_upper=high,point_lower=low,point_cell=where,
                radius_ratio_lower=rmin,radius_derivative_lower=pmin,jacobian_lower=jmin)


def physical_values(r,b,amp,f):
    x=r.square()
    q=1-x
    beta=b*q*q.square()
    bp=-6*b*r*q.square()
    bpp=-6*b*q*(1-5*x)
    w=r*bp
    w0=-3*x*q.square()
    atom=periodic(2*G.PI*f*x,True)
    a=amp*w0*atom
    ap=amp*((-6*r*q*(1-3*x))*atom-w0*4*G.PI*f*r*periodic(2*G.PI*f*x))
    ar=-3*amp*r*q.square()*atom
    return beta,bp,bpp,w,a,ap,ar


def directed_integral(g,step,terminal=I(0)):
    # Include both end-node bounds and the full signed partial-cell integral.
    n=len(g.l)
    low,high=np.empty(n+1),np.empty(n+1)
    low[-1],high[-1]=terminal.l,terminal.h
    v=g*step
    for j in range(n-1,-1,-1):
        low[j]=G.down(low[j+1]-v.h[j])
        high[j]=G.up(high[j+1]-v.l[j])
    end=I(low,high)
    inside=I(low[1:],high[1:])-I(np.minimum(0,v.l),np.maximum(0,v.h))
    return end,inside


def shoulder_height(n):
    x=I(np.arange(n+1))/n
    theta=G.PI*x.square()*(3-2*x)/2
    sn=G.small_trig(theta)
    # Right/left Riemann sums for monotone sin(theta).
    step=rat(Q(17,20))/n
    acc=rat(Q(3,20))
    for j in range(n):
        acc=acc+I(sn.l[j],sn.h[j+1])*step
    return acc


def geometry(data,n,m):
    b,amp,f=constants(data)
    i=np.arange(n)
    r=I(i,i+1)/n
    h=shoulder_height(n)
    beta,bp,bpp,w,a,ap,ar=physical_values(r,b,amp,f)
    sb,cb=G.small_trig(beta),G.small_trig(beta,True)
    cy0,cy=directed_integral(-a*sb,I(1)/n)
    cz0,cz=directed_integral(a*cb,I(1)/n,h)
    cu=I(np.arange(m),np.arange(m)+1)*2/m-1
    su=(1-cu.square()).sqrt()
    sup,kmax,norm=10.,0.,0.
    shift=rat(Q(3,25))
    for start in range(0,n,16):
        j=np.arange(start,min(n,start+16))
        rr,bb,b1,b2,ww,aa,a1,ad,y,z,cb1,sb1=[v[j,None] for v in
                (r,beta,bp,bpp,w,a,ap,ar,cy,cz,cb,sb)]
        cn=-y*sb1+(z+shift)*cb1
        ct=y*cb1+(z+shift)*sb1
        t=aa+ww*cu
        speed=(1+t.square()).sqrt()
        S=(cn-t*(rr+ct*cu))/speed
        sup=min(sup,float(np.min(S.l)))
        ct0=y*cb1+z*sb1
        nn=rr.square()+y.square()+z.square()+2*rr*ct0*cu
        norm=max(norm,float(np.max(nn.sqrt().h)))
        v11=(a1+(2*b1+rr*b2)*cu+b1*t.square()*cu)/(speed*speed.square())
        v12=b1*su/speed.square()
        v22=(ad+b1*cu)/speed
        k=(absolute(v11+v22)+((v11-v22).square()+4*v12.square()).sqrt())/2
        kmax=max(kmax,float(np.max(k.h)))
    rw=rat(Q(3,8))
    assert n%8==0
    j=3*n//8
    bw=physical_values(rw,b,amp,f)[0]
    witnesses=[]
    for sign in (-1,1):
        yy=cy0[j]+sign*rw*G.small_trig(bw,True)
        zz=cz0[j]+sign*rw*G.small_trig(bw)
        dy,dz=yy+cy,zz-cz
        parallel=dy*cb-dz*sb
        transverse=dy*sb+dz*cb
        distance=((r-absolute(parallel)).square()+transverse.square()).sqrt()
        witnesses.append(min(float(np.min(distance.l)),float((1-absolute(yy)).l),float((zz+h-rat(Q(3,25))).l)))
    # The identical stationary lower disk / both shoulders / barrel have these
    # bounds from the independently executable 9/25 companion profiles result.
    static_norm=rat(Q(154056493,10**8))
    static_support=rat(Q(44175721,10**8))
    static_curvature=rat(Q(278282162,10**8))
    D=2*I(max(norm,float(static_norm.h)))
    K=max(kmax,float(static_curvature.h))
    W=min(sup,float((static_support-shift).l))
    reach=rat(Q(8,25))
    held=max(witnesses)
    assert (reach*I(K)).h<1 and W>reach.h and (reach/D).l>rat(Q(1,10)).h
    assert (I(held)/D).l>rat(Q(1,20)).h
    return dict(radial=n,angular=m,center_y_at_pole=[float(cy0.l[0]),float(cy0.h[0])],
                center_z_at_pole=[float(cz0.l[0]),float(cz0.h[0])],cap_shifted_support=sup,
                all_shifted_support=W,cap_curvature=kmax,all_curvature=K,cap_norm=norm,
                diameter_upper=float(D.h),reach_over_diameter=float((reach/D).l),
                reach="8/25",held_witnesses=witnesses,held_over_diameter=float((I(held)/D).l))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('field',type=Path)
    parser.add_argument('--radial',type=int,default=1024)
    parser.add_argument('--angular',type=int,default=512)
    parser.add_argument('--geometry',action='store_true')
    args=parser.parse_args()
    assert args.radial>0 and args.angular>0
    d=json.loads(args.field.read_text())
    report=dict(field=hashlib.sha256(args.field.read_bytes()).hexdigest(),physical=d['physical'],
                source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    if args.geometry:
        report['geometry']=geometry(d,args.radial,args.angular)
    else:
        report['fixed_gram']=gram(d,args.radial,args.angular)
    print(json.dumps(report,sort_keys=True))
