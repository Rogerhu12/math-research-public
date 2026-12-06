"""Arb enclosure of the radial Gauss-Codazzi solutions and two actual space curves."""
import json
import math
from fractions import Fraction
from pathlib import Path
import sys
from flint import arb, ctx

ctx.prec=136
def num(v):
    q=Fraction(v)
    return arb(q.numerator)/q.denominator
def hull(a,b):
    return a.union(b)
def limits(v):
    lo=math.nextafter(float(v.lower()),-math.inf)
    hi=math.nextafter(float(v.upper()),math.inf)
    if not math.isfinite(lo+hi):raise ArithmeticError(('nonfinite',str(v)))
    return [lo,hi]
def subset(a,b):
    return a.lower()>=b.lower() and a.upper()<=b.upper()

def derivatives(P,Z,c,C,d):
    w=1/(1-d*P**2).sqrt()
    V=1/Z.sqrt()
    wp=d*P*w**3
    velZ=2*P*(c**2-C**2*w**4)
    Vp=-velZ*V**3/2
    f=2*(w*V-1)/P
    fc=c*f
    fp=(2*(wp*V+w*Vp)-f)/P
    az=2*(c**2-C**2*w**4)+2*P*(2*c*fc-4*C**2*w**3*wp)
    ac=c*(f**2+fp)
    nm=(C*w**3-w*c,C*w**3+w*c)
    np=(3*C*w**2*wp-wp*c-w*fc,3*C*w**2*wp+wp*c+w*fc)
    return w,V,velZ,fc,az,ac,Vp,nm,np,wp

def center(C,d,p0):
    # v=(Z-1)/t, t=P^2, is the average of c^2-C^2/(1-dt)^2.
    t0=p0**2;t=hull(arb(0),t0)
    v0=1-C**2
    c=hull(num('.99998'),num('1.00002'))
    v=v0+hull(num('-.00006'),num('.00006'))
    A=((1-d*t)*(1+v*t)).sqrt()
    f=(d-v+d*v*t)/(A*(1+A))
    vnew=c**2-C**2/(1-d*t)**2
    if not subset(vnew,v) or not subset(1+t*c*f,c):
        raise ArithmeticError('the initial regular scalar Volterra box did not close')
    V=1/(1+t*v).sqrt();w=1/(1-d*t).sqrt()
    cend=1+t0*c*f
    Zend=1+t0*vnew
    a=[C*w**3-w*c,C*w**3+w*c]
    ang=[p0*z*V for z in a]
    s=p0*V
    radial=[p0*hull(arb(0),z).cos()*V for z in ang]
    zpos=[p0*hull(arb(0),z).sin()*V for z in ang]
    capB=(abs(C)*w**3+w*c).max(abs(C)*w+c/w)
    return Zend,cend,s,ang,radial,zpos,capB

def integrate(C,d,target,n):
    h=arb(1)/n;span=hull(arb(0),h)
    # The chosen n is a multiple of 1000.
    assert n%1000==0
    p0=arb(1)/1000
    Z,c,s,ang,R,zpos,B0=center(C,d,p0)
    peak=B0.upper();crossing=None;outer=None;Kold=C**2-1
    pending=0
    for i in range(n//1000,n*4):
        x=arb(i)/n;P=hull(x,arb(i+1)/n)
        _,V0,dZ0,dc0,_,_,_,n0,_,_=derivatives(x,Z,c,C,d)
        for pad in (2,4,8,16,32,64,128,256):
            Zb=Z+hull(-h*pad,h*pad);cb=c+hull(-h*pad,h*pad)
            if Zb.lower()<=0:continue
            rd=derivatives(P,Zb,cb,C,d)
            if subset(Z+span*rd[2],Zb) and subset(c+span*rd[3],cb):break
        else:raise ArithmeticError(('inward box',i,n))
        # Tighten the attained intermediate values before bounding Taylor remainders.
        for _ in range(2):
            Zb=Z+span*rd[2];cb=c+span*rd[3]
            rd=derivatives(P,Zb,cb,C,d)
        w,V,dZ,dc,Z2,c2,Vp,nb,np,wp=rd
        K=C**2*w**4-cb**2
        Kp=4*C**2*w**3*wp-2*cb*dc
        B=(abs(C)*w**3+w*cb).max(abs(C)*w+cb/w)
        peak=peak.max(B.upper()).upper()
        sb=s+span*V
        innerA=[ang[j]+span*nb[j]*V for j in range(2)]
        Rb=[R[j]+span*innerA[j].cos()*V for j in range(2)]
        zb=[zpos[j]+span*innerA[j].sin()*V for j in range(2)]
        if K.contains(0):
            if not Kp>0:raise ArithmeticError(('unlocated change of curvature sign',i,str(K),str(Kp)))
            crossing=sb if crossing is None else hull(crossing,sb)
        if sb.overlaps(target):
            pending+=1
            allv=[P,sb,K,B,*innerA,*Rb,*zb]
            outer=allv if outer is None else [hull(a,b) for a,b in zip(outer,allv)]
        h2=h**2/2
        for j in range(2):
            ga=nb[j]*V
            R[j]+=h*ang[j].cos()*V0+h2*(-innerA[j].sin()*ga*V+innerA[j].cos()*Vp)
            zpos[j]+=h*ang[j].sin()*V0+h2*(innerA[j].cos()*ga*V+innerA[j].sin()*Vp)
            ang[j]+=h*n0[j]*V0+h2*(np[j]*V+nb[j]*Vp)
        Z+=h*dZ0+h2*Z2;c+=h*dc0+h2*c2
        s+=h*V0+h2*Vp
        if s>target:
            if not outer or crossing is None or not outer[2]>0:raise ArithmeticError('exit not certified')
            P,_,Ke,Be,a,b,x,y,z1,z2=outer
            return dict(cells=i+1-n//1000,active_end_cells=pending,
                        crossing_s=limits(crossing),P=limits(P),K=limits(Ke),B=limits(peak)[1],
                        angle_x=limits(a),angle_y=limits(b),radial_x=limits(x),radial_y=limits(y),
                        z_x=limits(z1),z_y=limits(z2),height_delta=limits(abs(z2-z1)),
                        true_rigid_marked_half_chord=limits(abs(x-y)))
    raise ArithmeticError('target was not reached')

def main(config,dest):
    d=Path(dest);d.mkdir(exist_ok=True,parents=True)
    specs=json.loads(Path(config).read_text(),parse_float=str)
    for name,C,k,send in specs['inputs']:
        c=num(C);k=num(k);t=num(send)
        for n in (8000,24000):
            try:
                report=integrate(c,k,t,n)
                break
            except ArithmeticError as e:
                print('TIGHTEN_RADIAL',name,n,str(e),flush=True)
        else:raise ArithmeticError(('no enclosed complete disk',name))
        report.update(n=n,code=name,s_end=send)
        print('TRUE_NEGATIVE_TO_POSITIVE_EXIT',json.dumps(report),flush=True)
        (d/(name+'-directed-range.json')).write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
    main(*sys.argv[1:])
