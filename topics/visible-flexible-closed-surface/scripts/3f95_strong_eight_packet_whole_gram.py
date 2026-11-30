"""Uniform fixed-g Gram for four phase-balanced opposite packet pairs with a shaped envelope."""
import argparse,json,importlib.util
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
HERE=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('eightgeo',HERE/'3f95_strong_eight_packet_geometry.py');S=importlib.util.module_from_spec(s);s.loader.exec_module(S)
P=S.P;C=S.C;I=P.I
def remainder(scale,a1,a2):
    t=S.T*scale;c=1-t*t/2;w=S.W*4
    mI,qI=P.moments(10);m=list(map(S.maxq,mI));q=list(map(S.maxq,qI))
    q0=S.minq(qI[0]);cstar=t*t*m[2]/(4*q0)
    d=t*t*q[2]/(4*q0)
    nr=[t**4*m[4]/(2*k*q0) for k in (24,6,2)]
    r0=(nr[0]+cstar*d)/c
    r1=(nr[1]+cstar*4*d+r0*2*d)/c
    r2=(nr[2]+cstar*(2+8+2)*d+4*r1*d+2*r0*d)/c
    b=cstar+r0;ba=2*cstar+r1;baa=2*cstar+r2
    y1m=ba*q[0]+t*t*(m[2]+b*q[2])/2
    y2m=baa*q[0]+t*t*(2*ba*q[2]+m[2]+b*q[2])/2
    y1=w*y1m;y2=w*y2m
    rY1=w*(r1*q[0]+(cstar+b)*t*t*q[2]/2+t**4*m[4]/12)
    rY2=w*(r2*q[0]+(cstar+2*ba+b)*t*t*q[2]/2+t**4*m[4]/4)
    A=Q(1571,1000)*t*S.W*m[1];avg=Q(71,100)
    mz=t*avg*(m[1]+b*q[1]);mz1=mz+t*ba*avg*q[1]
    rZ1=w*((ba+b)*t*avg*q[1]+t**3*m[3]/4)
    z2=w*((baa+2*ba)*t*avg*q[1]+t**3*(m[3]+b*q[3])/2);z1=A+rZ1
    my=b*q[0]+t*t*m[2]/4;rz=b*t*avg*q[1]+t**3*m[3]/12;rz1=(ba+b)*t*avg*q[1]+t**3*m[3]/4
    ru=w*(rY1+y1*my+rZ1*mz+A*rz)
    rua=w*(rY2+y2*my+y1*y1m+z2*mz+rZ1*mz1+A*rz1)
    U=w*(y1*(1+b*q[0])+z1*mz)
    Ua=w*(y2*(1+b*q[0])+z2*mz+y1*y1m+z1*mz1)
    dx=a2*U+a1**2*Ua;dy=a1*(1+b)*(y1+t*z1)
    re=2*(a2*ru+a1*a1*rua)+dx**2+a1*a1*(y1*y1+2*A*rZ1+rZ1**2)
    # The pair-mean cos^4 has oscillation <=1/4 because its only variable
    # coefficient is the normalized fourth harmonic divided by eight.
    osc=(t**4*(m[4]+b*q[4])/96+2*t**6*(m[6]+b*q[6])/720)/(q0*c)
    return 2*re,2*dx*dy,2*(1+b)*osc+dy**2,min((1-dx)**2,1)-dx*dy

def transverse(n):
    ps=C.pieces();total=C.integrals(Q(0),ps);zn=S.phases();z2=[(r*r-i*i,2*r*i) for r,i in zn]
    wA=C.symmetric(S.T*S.W*Q(2,n));wD=C.symmetric(S.T**2*S.W**2*total[1]*2*Q(2,n))
    # Any suffix of the alternating two opposite second-harmonic pairs has
    # magnitude <= 2. Partial integration interpolates adjacent complete suffixes.
    vals=[]
    for j in range(n):
        u=Q(2*(2*j+1),n);ar=ai=dr=di=I(0)
        for k in range(4):
            if u>=k+1:continue
            p,g,m=total if u<=k else C.integrals(u-k,ps);v=(k-u)*g+m
            a,b=zn[k];r,i=z2[k]
            ar-=a*p*S.T*S.W;ai-=b*p*S.T*S.W
            dr+=r*v*S.T**2*S.W**2;di+=i*v*S.T**2*S.W**2
        ar+=wA;ai+=wA;dr+=wD;di+=wD
        vals.append((dr,di,ar**2-ai**2,2*ar*ai))
    return vals
def cover(n,m):
    _,__,boxes=S.enclosure(n);v=transverse(m);U=Q(0);peak=None;err=[]
    for i,(lo,hi,b) in enumerate(boxes):
        a,ap,app=[I(I(l).l,I(h).h) for l,h in b[:3]];aw=a*app;g=aw+ap**2;h=-aw/2
        scl=b[0][1];a1=max(abs(b[1][0]),abs(b[1][1]))/scl;a2=max(abs(b[2][0]),abs(b[2][1]))/scl
        rb=remainder(scl,a1,a2)
        mx=0
        for j,(dr,di,ac,ad) in enumerate(v):
            x=g*dr+h*ac;y=g*di+h*ad
            w=max(-x.l,x.h)**2+max(-y.l,y.h)**2
            if w>mx:mx=w;where=j
        amp=Q(isqrt(mx)+1,P.D)
        et,ft,gt,lam=rb;upper=max(amp+et+ft,gt+ft)/lam
        if upper>U:U=upper;peak=[i,where];err=[float(x) for x in (amp,et,ft,gt,lam)]
    flat=remainder(Q(1),Q(0),Q(0))
    U=max(U,max(flat[0]+flat[1],flat[2]+flat[1])/flat[3])
    return dict(taper_cells=len(boxes),transverse_cells=m,worst=peak,critical_bounds=err,whole_fixed_g_upper=I(U).h,units=P.D,decimal_upper=float(U))
if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('--split',type=int,default=18);q.add_argument('--y',type=int,default=384);o=q.parse_args();print(json.dumps(cover(o.split,o.y)))

