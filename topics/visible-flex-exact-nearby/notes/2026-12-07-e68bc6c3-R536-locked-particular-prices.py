"""R536 scalar budgets. Decimal inputs are exact rational upper bounds."""
from fractions import Fraction as Q
from pathlib import Path
import json, math
D=lambda x:Q(str(x))
def sqrt_up(v):
    a=10**48
    return Q(math.isqrt((v.numerator*a*a+v.denominator-1)//v.denominator)+1,a)
def fmt(x):
    a=10**24;v=-(-(x.numerator*a)//x.denominator)
    return f"{v//a}.{v%a:024}"
def calc(m,root,shell_extent=None):
    H=D('0.003438');wr=D('1.723');WL=D('.63144');SL=D('.7946');C=D('.3879')
    A=D('.513');P=D('1.512');M=D('1.142');V=D('2.21212');K=D('2.477');F=D('1.885e-9')
    wm=D('1.59065');wneg=D('.9987');wp2=D('2.966');e=Q(7,32);h=Q(1,256)
    d=h*h*e*e;dp=h*e;alpha=D('2.319474');alpha1=D('.788363');alpha2=D('3.131725')
    q0=D(['2.849424e-12','2.650316e-12'][m==7]);ps=D(['2.047814e-11','1.857430e-11'][m==7]);ang=D('2.436718e-12');hess=D('1.006e-9')
    dc=(3*m*ang+ps)/wneg;dm=(3*m*ps+ang)/wneg;dw=2*(q0+P*ps+A*ang)
    flow=D('1.016')/D('.69023238')
    initial=flow*(D('1.561')*wr/SL*(dm+M/C*dc)+D('1.561')*D('3.091')*(dc/C+dw/(2*WL)))+D('2.032375')*D('8.959390e-11')/3
    cy=2*d*D('8.53')+(d*alpha2+dp*alpha+dp*wr*P)/wm**2
    my=2*d*M+(dp*alpha1+d*alpha1+dp*wr*A)/wm**2
    wy=2*d*alpha+2/wm*(P*dp*alpha+A*d*alpha1)+2*d*D('2.55')
    regular=wr/SL*(my+M/C*cy)+D('3.091')*(d+cy/C+wy/(2*WL))
    lower=(Q(int(root['leadingLowerQ128']),2**128)-H*regular/D('.999'))/D('1.154693')
    xi=initial/lower
    assert xi<D('1e-6') and lower>D('.006411')
    if shell_extent is not None:
        assert 0<=shell_extent<=D('1e-6')
        xi=shell_extent
    def fee(shell):
        d0=xi*d if shell else Q(0);d1=xi*dp/wm if shell else Q(0);d2=xi/wm**2 if shell else Q(0)
        a0=q0+(xi*d*alpha if shell else 0);a1=ps+(xi*dp*alpha/wm if shell else 0);a2=ang+(xi*d*alpha1/wm if shell else 0)
        x=hess+(xi*alpha*(1+dp)/wm**2 if shell else 0)
        y=hess+(xi*(dp+d)*alpha1/wm**2 if shell else 0)
        z=hess+(xi*(d*alpha2+dp*alpha)/wm**2 if shell else 0)
        A0,C0,M0=(D('.059'),D('1.087'),D('.218')) if shell else (D('8.152'),D('7.526'),D('1.142'))
        length=sqrt_up(H if shell else D('11.97'))
        delta=D('2.00001')*d0; ex2=D('2.00001')*d0*d0
        t2=d1*max(a1,a2)+ex2
        tx=x+d1*P+2*d0+t2;tz=z+d1*P+2*d0+t2;ty=y+d1*A+t2
        w1=2*(a0+P*a1+A*a2);w2=a1*a1+a2*a2
        r2=(A0+C0+2*M0)*t2+tx*tz+ty*ty+K*(w2+2*V*ex2+2*a0*delta)+d2*(w1+w2+2*(V+a0)*delta)
        wbare=w1+w2+2*(V+a0)*delta
        fsharp=F+C0*tx+A0*tz+2*M0*ty+tx*tz+ty*ty+K*wbare+d2*(D('4.425')+wbare)
        diff=2*a0+D('1.00001')*(2*P*a1+2*A*a2+w2)+delta*D('2.55')
        # |log rho| <= 2|gamma| + 1.5 |Delta W|/(W-|Delta W|).
        l=2*d0+Q(3,2)*diff/(WL-diff);dr=l/(1-l)
        reset=length*wp2/(WL*SL)*fsharp*dr
        r_old=length*wp2/(WL*SL)*(3*F/WL*(a0+P*a1+A*a2)+F*(2*d0+3*d0*D('2.55')/WL+(2*d0*(C0+1)+d1*P)/C))
        r_angle=length*wr*F*a2/(C*WL*SL)
        quad=length*wp2/(WL*SL)*r2
        return dict(old=r_old+r_angle,quad=quad,reset=reset,strongBaselineWeighted=length*wp2/(WL*SL)*fsharp)
    # Outside and inside estimates integrated separately; using total T outside only enlarges them.
    regions=[fee(False),fee(True)];extra=sum(z['old']+z['quad']+z['reset'] for z in regions)
    old=D(['1.220455e-12','1.223650e-12'][m==7])
    eta=D(['1.336287e-11','1.212663e-11'][m==7])/16
    kap=D('1.483e-14')
    lin=old+D('2.47')*eta+D('.40')*kap
    col=D(['1.538362e-7','1.795445e-7'][m==7])+D('5.694558e-7')*D('.000060294')+D('3e-12')
    polar=D('4e-16')
    total=lin+xi*col+extra+polar
    return dict(m=m,footChangeUpper=fmt(initial),regularUnitUpper=fmt(regular),slopeLowerFloor12=str((lower*10**12).__floor__()),xiUpper=fmt(xi),baseWithoutEtaOrKW=fmt(lin),compactLinear=fmt(xi*col),nonlinearOutside={k:fmt(v) for k,v in regions[0].items()},nonlinearInside={k:fmt(v) for k,v in regions[1].items()},completeProjectedResidual=fmt(total))
if __name__=='__main__':
    input_file=Path(__file__).with_name('2026-12-07-e68bc6c3-R536-locked-particular-shell-receipt.json')
    root=json.loads(input_file.read_text());print(json.dumps([calc(m,root) for m in (3,7)],indent=2))
