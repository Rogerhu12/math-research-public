"""Directed initial-area interval for the parabolic cut of the genuine sphere."""
from flint import arb,ctx

ctx.prec=128
ONE=arb(1)
PI=arb.pi()
B=arb(796)/1000
R=arb(204)/1000
C=arb(115)/100
QM=-arb(45)/100
QP=-arb(13)/100

def lower_area(q,steps):
    coef=1-2*q*C
    zm=(2*(B*B-q*q)/(coef+(coef*coef+4*C*C*(B*B-q*q)).sqrt())).sqrt()
    area=4*PI*(1-zm/B)
    dt=PI/(2*steps)
    for j in range(steps):
        t=(j*dt).union((j+1)*dt)
        sn=t.sin();cs=t.cos()
        z=zm*sn;zd=zm*cs;x=q-C*z*z
        yf=(coef+C*C*(zm*zm+z*z)).sqrt()
        y=zm*cs*yf
        yd=-zm*sn*yf+zm*cs*C*C*z*zd/yf
        W=(1+4*C*C*z*z).sqrt()
        # Both terms squared through Arb's special integer power.
        vel=((W*zd)**2+yd**2).sqrt()
        n12=-(q+C*z*z)/(B*W)
        angle=n12.acos()
        half=((1-n12)/(1+n12)).sqrt()
        sphere=4*zd/B*(PI-(y/(-x)).atan())
        face=4*zd*y*(W-2*C*R/(W*W))
        edge=4*R*vel*(angle+R*half*(1/B-2*C*(zd/vel)**2/W))
        area+=dt*(sphere+face+edge)
    return area

def main():
    q=QM
    y=(B*B-q*q).sqrt()
    beta=(-q/B).acos()
    base=2*PI*(1-q/B)+PI*y*y+2*PI*R*y*(beta+R*(beta/2).tan()/B)
    assert base<arb(12120)/1000
    stack=[(QM,QP,0)]
    lo=arb(100);visits=0;leaves=0;deep=0
    while stack:
        left,right,depth=stack.pop()
        if depth>14:
            raise AssertionError((left,right))
        visits+=1
        # Refine the parameter before spending time on endpoint angular boxes.
        if depth<5:
            success=False
        else:
            count=256 if depth<7 else (512 if depth<9 else 1024)
            val=lower_area(left.union(right),count)
            success=bool(val>arb(12160)/1000)
        if success:
            leaves+=1;deep=max(deep,depth)
            if val.lower()<lo:
                lo=val.lower()
        else:
            mid=(left+right)/2
            stack.extend([(left,mid,depth+1),(mid,right,depth+1)])
    neg=4*arb(3).sqrt()*(2*C*B).asinh()
    h=(arb(1700)/1000).cos()
    front=2*((arb(1700)/1000).sin()**2+(arb(511)/1000)**2).sqrt()
    assert h-arb(307)/1000>QM and h+arb(307)/1000<B
    assert neg<10 and front>arb(2228)/1000
    print('PARABOLIC_INITIAL_AREA',visits,leaves,deep,str(base.upper()),str(lo),
          str(neg.upper()),str(front.lower()),flush=True)

if __name__=='__main__':
    main()
