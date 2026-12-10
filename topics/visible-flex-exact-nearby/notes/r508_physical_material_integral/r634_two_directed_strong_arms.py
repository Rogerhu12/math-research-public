"""Both one-sided arms and the complete two-physical-direction inverse."""
from fractions import Fraction as F
from math import factorial
import json
from r634_whole_four_derivative_graph import root_hi


def check():
    u=F(27501,24577)
    z=F('.00141')*(27500-24576)
    decay=1/sum(z**i/factorial(i) for i in range(70))
    ratio=root_hi(u,6)*decay
    dual=root_hi(F(1,680)+ratio**2/20,2)
    d=F('1.7320508075688772')
    l=1/d
    arm=[]
    for h1,h2,k1,k2 in [('4.713504','4.846848','3.992e-24','4.105e-24'),
                         ('108.348536','109.820161','9.176e-23','9.300e-23')]:
        h=root_hi(F(h1)**2+F(h2)**2,2)
        k=root_hi(F(k1)**2+F(k2)**2,2)
        arm.append(l*(root_hi(50,2)*dual*h+50*k))
    t=50*l
    a=F('1.610')
    eta=F('7.727839')
    I=F('67.710')
    tiny=F(1,10**200)
    def norm(a,b,c,d):
        t=a*a+b*b+c*c+d*d
        return root_hi((t+root_hi(t*t-4*(a*d-b*c)**2,2))/2,2)
    rows=[]
    for s,n,rv,phys in [
        (arm[0],arm[1],F('1.106125e-22'),F('5.530623e-27')),
        (arm[1],arm[0],F('1.024721e-22'),F('5.123605e-27'))]:
        c,d0=a,a*n
        e,g=s*a,t+s*a*n
        weak=norm(c,d0,e,g)
        e1=eta*e+I*l*tiny*c
        g1=eta*g+I*l*(1+tiny*d0)
        strong=norm(c,d0,e1,g1)
        # Two complete physical output tests have H^{1/3}_X norms <1.5.
        f2=root_hi(2,2)*F('1.5')*phys
        y=c*f2+d0*rv
        x=e*f2+g*rv
        wx=eta*x+I*l*tiny*(1+y)
        def interp(b):
            cut=2**77
            return x*root_hi(F((cut+1)**4)*(wx/x),4*b)
        Y=root_hi(F('3.2'),2)*2/F('.44')*interp(6)+root_hi(2,2)*y
        H=F('16.116')*interp(2)+root_hi(F('1.5')**2*2,2)*y
        rows.append(dict(weakInverse=float(weak),weightedInverse=float(strong),
                    directPhysicalPair=float(y),directExteriorWeak=float(x),
                    directExteriorWeighted=float(wx),directHeightL2=float(Y),
                    directHeightHthird=float(H)))
    return dict(ratio=float(ratio),southArm=float(arm[0]),northArm=float(arm[1]),result=rows)


if __name__=='__main__':
    print(json.dumps(check(),sort_keys=True))
