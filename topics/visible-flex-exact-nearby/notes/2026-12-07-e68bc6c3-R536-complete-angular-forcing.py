"""Complete weak residual and material Fourier tails of the R536 physical locks."""
from fractions import Fraction as Q
from math import isqrt
import json

def d(x):
    return Q(str(x))

def root_up(x):
    n=10**64
    y=(x.numerator*n*n+x.denominator-1)//x.denominator
    return Q(isqrt(y)+1,n)

def upper(x,n=70):
    s=10**n
    k=-((-x.numerator*s)//x.denominator)
    return f"{k//s}.{k%s:0{n}d}"

def exp_minus(x):
    # Upper bound for exp(-x), using a positive lower bound for exp(x/256).
    t=x/256
    s=t0=Q(1)
    for k in range(1,26):
        t0*=t/k
        s+=t0
    return 1/s**256

def prices(m):
    h,l=Q(1,256),Q(7,32)
    shape0,shape1=h*h*l*l,h*l
    w2=d('2.966'); wr=d('1.723'); wmin=d('1.59065')
    q0=d(['2.849424e-12','2.650316e-12'][m==7])
    p=d(['2.047814e-11','1.857430e-11'][m==7])
    a=d('2.436718e-12'); hs=d('1.006e-9')
    x=d(['4.346666e-7','7.301401e-7'][m==7])
    low=d(['3.358717e-12','3.238740e-12'][m==7])
    nonlinear=d(['2.55e-15','6.05e-15'][m==7])
    A,A1,A2=map(d,['2.319474','.788363','3.131725'])
    opD,opS,opG,opV=map(d,['1.535','.776',20,45])
    n=3*(m+1)
    T=d('11.970')
    wL=d('2.467609')
    Lp,La,Lq=wL*p,wL*a,root_up(T)*q0
    def field(pp,aa,qq):
        return root_up((opD*pp+opS*aa)**2+(opS*pp+opG*aa)**2)+opV*qq/n
    qbody=field(Lp,La,Lq)
    # sqrt(n-1) with an outward 64-place error lies strictly below sqrt(n).
    den=root_up(Q(n-1));assert den*den<n
    cap=2*d('1.000008')*(3*d('2.9e-12')+opS*d('.0184')*a)/den
    L1=root_up(4*h**3*l**3/3); L0=root_up(2*h**5*l**5)
    body=field(A*L1,A1*L0,A*L0)
    f=d('1.885e-9'); C=d('.3879'); WL=d('.63144'); SL=d('.7946')
    shellD=(d('2.096')*d('1.087')+d('.233')*d('.218')+f/C*d('2.096'))/(WL*SL)
    shellG=w2/(WL*SL)*(2*(d('.059')+d('1.087')+2*d('2.477')*d('1.598'))+f*(2+3*d('2.55')/WL)+2*f/C*(1+d('1.087')))
    assert shellD<d('4.66') and shellG<108
    metric=d('.394')*L1+d('1.000000001')*(shellD*(2*h*h*l*l)+shellG*2*h**3*l**3)
    base=d(['2.251637e-11','8.591496e-13'][m==7])
    high=base+qbody+cap+x*(body+metric)+nonlinear
    all_angle=root_up(high*high+low*low)

    # Covers both translations of the complete balanced physical field.
    # exp(.017*7)<1.127 by the geometric Taylor tail bound.
    tau=d('.119')
    assert 1+tau+tau*tau/(2*(1-tau/3))<d('1.127')
    amp=d('1.127'); V=d('4.774'); P=d('1.511'); Z=d('.512'); K=d('2.477')
    def translated(shell):
        g=x*shape0 if shell else 0
        g1=x*shape1/wmin if shell else 0
        g2=x/wmin**2 if shell else 0
        e=d('2.00001')*g
        hh=amp*(q0+(x*shape0*A if shell else 0))
        hp=amp*(p+(x*shape1*A/wmin if shell else 0))
        ha=amp*(a+(x*shape0*A1/wmin if shell else 0))
        hxx=amp*(hs+(x*A*(1+shape1)/wmin**2 if shell else 0))
        hxt=amp*(hs+(x*(shape1+shape0)*A1/wmin**2 if shell else 0))
        htt=amp*(hs+(x*(shape0*A2+shape1*A)/wmin**2 if shell else 0))
        xx=hxx+g1*(P+hp)+e
        tt=htt+g1*(P+hp)+e
        xt=hxt+g1*(Z+ha)
        winc=2*hh+2*P*hp+2*Z*ha+hp*hp+ha*ha
        wbar=winc+2*(V+hh)*e
        dw=2*hh+(1+e)*(2*P*hp+2*Z*ha+hp*hp+ha*ha)+e*(P*P+Z*Z)
        assert d('.5689')-dw>d('.5688')
        fbar=d('2.7927e-8')+d('7.525')*xx+d('8.152')*tt+2*d('1.141')*xt+xx*tt+xt*xt+K*wbar+g2*(d('7.001')+wbar)
        return (1+e)*w2*fbar/(d('.5688')*d('.7541'))
    nbody=root_up(T)*translated(False)+root_up(d('.003438'))*translated(True)
    # Real c=0 polar branch at weight 1.04 along the actual short real q_m trace.
    pp=d('1.04')**7*d('.0184')*a
    raw=21*pp
    mu=d('.000341')/d('2.07')*q0
    osc=pp+(d('.0431')*raw+d('.00027')*mu)/3
    mean=(d('.0141')*raw+d('1.001')*mu)/d('.9997')
    dcaps=2*d('1.000008')*d('1.57')*(osc+mean+d('1.04')**7*d('.0184')*p)
    assert dcaps<d('1e-10')
    tails=[]
    for j in [128,512,1120,2049,4097]:
        B=root_up(Q(2))*(nbody*exp_minus(d('.017')*j)/(3*j)+d('.0101')*exp_minus(d('.035')*j)/root_up(Q(3*j-1)))
        tails.append(dict(j=j,weak=upper(min(high,B)),angularLoss=upper(root_up(Q(1+9*j*j))*B)))
    return dict(m=m,low=upper(low,24),old=upper(base,24),highParticular=upper(qbody,24),highCaps=upper(cap,24),shapeScalar=upper(body,24),shapeMetric=upper(metric,24),high=upper(high,24),full=upper(all_angle,24),stripBody=upper(nbody,24),stripCapChange=upper(dcaps,24),tails=tails)

print(json.dumps([prices(m) for m in (3,7)],indent=2))
