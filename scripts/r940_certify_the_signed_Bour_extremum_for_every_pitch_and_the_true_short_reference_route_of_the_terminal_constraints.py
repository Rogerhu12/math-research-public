"""Certify the signed extremizer on the entire real pitch interval and the selected reference-path budget."""
import json,math
from pathlib import Path
from flint import arb,ctx
ctx.prec=128
p=[arb(x)/10**7 for x in [9646528,3285036,-28732,332244,11825182,-2717264,-716508,-3530708,-263739,3132862,342478,63901,-117955,-147459,-113085]]
pi=arb.pi();zero=arb(0);Q=10**7
def interval(a,b):
    return arb((a+b)/2,((b-a)/2).upper())
def high(a):
    x=math.ceil(float(a.upper())*Q)+2
    assert arb(x)/Q>a
    return x
def val(u):
    F,b,j,h,*_=p
    S=[(k*u).sin() for k in range(1,6)];C=[(k*u).cos() for k in range(1,6)]
    f=F+b*S[1]+j*S[3];d=2*b*C[1]+4*j*C[3];e=-4*b*S[1]-16*j*S[3];g=-8*b*C[1]-64*j*C[3]
    w=-S[0]-3*h*S[2];wp=-C[0]-9*h*C[2];wpp=S[0]+27*h*S[2]
    aks=[p[i] for i in [4,5,6,11,13]];bks=[p[i] for i in [7,8,10,12,14]]
    gauge1=sum((k+1)*(a*C[k]-b*S[k]) for k,(a,b) in enumerate(zip(aks,bks)))
    return f,d,e,g,w,wp,wpp,gauge1
def measure(u,vv):
    f,d,e,g,w,wp,wpp,_=val(u)
    M=d*d+w*w;Mp=2*(d*e+w*wp);Mpp=2*(e*e+d*g+wp*wp+w*wpp)
    T=f*f-vv;Tp=2*f*d;Tpp=2*(d*d+f*e)
    S=d*d*f*f/(M*T)
    dl=2*e/d+2*d/f-Mp/M-Tp/T
    dd=2*(g/d-(e/d)**2)+2*(e/f-(d/f)**2)-Mpp/M+(Mp/M)**2-Tpp/T+(Tp/T)**2
    return S*(dd+dl*dl)
def curvature_registration(u):
    f,d,e,g,w,wp,wpp,theta=val(u);m=(d*d+w*w).sqrt();mp=(d*e+w*wp)/m
    A=w/m;B=d/m;Ap=(wp-mp*A)/m;Bp=(e-mp*B)/m
    R=p[9];D=[d+R*Ap,(f+R*A)*theta,w-R*Bp]
    speed=sum(j*j for j in D).sqrt()
    dot=(d*D[0]+f*theta*D[1]+w*D[2])/speed
    slope=f*m/(4*R*abs(dot))
    far=[d+2*R*Ap,(f+2*R*A)*theta,w-2*R*Bp]
    return slope,sum(j*j for j in far).sqrt()
def main():
    # A maximizer must have S>=S(0)>=1. This forces the longitude into the indicated interval.
    vmax=arb(18)/100;wid=arb(225)/1000
    fmin=p[0]-abs(p[1])-abs(p[2]);bound=vmax*(2*abs(p[1])+4*abs(p[2]))/(fmin**2-vmax**2).sqrt()
    assert (1-3*p[3])*wid.sin()>bound
    upper=-10**20
    for i in range(128):
        u=interval(-wid+2*wid*i/128,-wid+2*wid*(i+1)/128)
        for j in range(12):
            vv=interval(vmax**2*j/12,vmax**2*(j+1)/12);upper=max(upper,high(measure(u,vv)))
    assert upper<0
    # Every true material coordinate has m>.35, by separating |sin u|>=.4 and its complement.
    assert (1-3*p[3])*arb(4)/10>arb(35)/100
    assert 2*p[1]*(1-2*(arb(4)/10)**2)-4*abs(p[2])>arb(35)/100
    u0=5*pi/6;u1=11*pi/12;bar=arb(math.comb(128,64))/4**64
    wmin=pi/3-pi*bar/(1-bar);eps=arb(1)/10**6;R=p[9]
    assert wmin>arb(8)/10
    drift=R/(arb(35)/100)*(((arb(8)/10).cos()-1)/(arb(12)/100)**2).exp()
    assert 2*drift<eps
    b,t=curvature_registration(interval(u0-eps,u0+eps))
    assert b<2 and arb(4)/10+pi*bar/(1-bar)<wmin
    # On w>=wmin all inverse preimages near this material station are strictly beyond the complete splice.
    # The true q clock is orientation preserving; prove its global condition separately on the smooth reference.
    mx=0;loDot=True
    for i in range(2048):
        sc,_=curvature_registration(interval(2*pi*i/2048,2*pi*(i+1)/2048))
        assert sc>0 and bar*sc<1
        mx=max(mx,high(sc))
    far=0
    for i in range(128):
        a=u0-eps;b=u1+eps;_,z=curvature_registration(interval(a+(b-a)*i/128,a+(b-a)*(i+1)/128))
        far=max(far,high(z))
    cap=pi*R+(u1-u0+eps)*arb(far)/Q
    assert cap<arb(155)/100
    row=dict(precision=ctx.prec,Q=Q,pitch_squared_boxes=1536,max_Suu_upper_Q=upper,active_half_period_radians=.225,new_terminal_radians=-.18,clock_max_Q=mx,angular_drift_upper_Q=high(drift),outer_longitude_speed_upper_Q=far,reference_path_upper_Q=high(cap),chord_displacement_upper_with_one_ppm_Q=high(cap*arb(1000002)/1000000/2))
    out=Path('world');out.mkdir(exist_ok=True);(out/'whole-pitch-and-short-reference-path.json').write_text(json.dumps(row,indent=1));print('signed-pitch-and-actual-path',row,flush=True)
if __name__=='__main__':main()
