"""Original-input crossed-window and finite-band homogenous normalizer bounds for R222."""
from fractions import Fraction as F
from math import factorial
import fourfold_codazzi_high_natural_original_divisor_screen as screen

A = screen.A
LIMIT = 8192
D = ("99", "190", "692", "5166", "97:3000", "3001:5199", "5200:8191", "8192:L", "L+1:infty")
G = tuple(map(F, (".262",".573",".198",".222",".182",".068",".099",".317","1.28")))


def identify(k):
    if k in (99,190,692,5166):
        return (99,190,692,5166).index(k)
    return 4 if k<=3000 else (5 if k<5200 else 6)


def screen_original():
    screen.pin_inputs()
    close=[0]*7
    for k in range(97,LIMIT):
        z=identify(k);g=G[z];r=screen.residue(k);er=12*(k+1)
        # The true reciprocal divisor is at least 2.5*k*distance-37.
        if 5*k*(abs(r)-er)*g.numerator > 2*A*(37*g.numerator+g.denominator):
            continue
        close[z]+=1
        t,eps=F(r,A),F(er,A)
        center=abs(-4*k*(t-t**3/6)+F("-73.913325")/2*(1-t*t/2))
        error=(4*k+37)*eps + 4*k*abs(t)**5/120 + 37*abs(t)**4/24 + F(".00002")
        assert (center-error)*g>1
    return close


def exp_minus(x):
    assert x>0
    term=F(1);total=term
    for j in range(1,121):
        term=term*x/j
        total+=term
    return 1/total


def ceil_decimal(x):
    s=10**12
    return F((x.numerator*s+x.denominator-1)//x.denominator,s)


def joint():
    p=F(185,4096);full=F("1.048");gap=p*p/(1-p);comp=F("1.013")
    assert 1/(1-p)<full
    err=F(".000053")*(1+F("1.43")/4)+comp*F("1.43")/4096
    c1,clo,chi=map(F,("5.745","6.05","5.49"))
    assert c1*c1>33 and clo*clo>1+F(32)/F(".9") and chi*chi>1+F(32)/F("1.1")
    low_second=c1*chi*exp_minus((3905-F("1.1")*3000)/64)
    lowcost=full*(err+low_second)+gap*comp
    cost1=[];cost2=[]
    for i,g in enumerate(G):
        if i<3:
            k=(99,190,692)[i]
            direct=c1*exp_minus((1024-F("1.1")*k)/64)
            uf=full*(err+direct)
        elif i==3:
            direct=c1*exp_minus((F(".9")*5166-4288)/64)
            uf=full*(err+direct)+gap*comp
        elif i in (4,5):
            uf=full*(err+comp)
        else:
            k=5200 if i==6 else 8192
            direct=c1*clo*exp_minus((F(".9")*k-4288)/64)
            uf=full*(err+direct)+gap*comp
        cost1.append(g*uf/F(16))
        if i==8:
            cost2.append(F("1.061")*F(5,2)*F("1.001")*F(".001505"))
        else:
            factor=lowcost if i in (0,1,2,4) else full*(err+comp)
            cost2.append(g*factor*screen.root_up(F(1,4*4097),3))
    f1=F("10.611")*F(".85397203137024")*(F("4.028426")+F(".178")*F(".080612"))
    f2=F("10.611")*F(".42812090371085")*(F("4.028027")+F("8.553825")*F(".000000000279"))
    rows=[(ceil_decimal(f1*a),ceil_decimal(f2*b)) for a,b in zip(cost1,cost2)]
    total=screen.root_up(sum((a+b)**2 for a,b in rows),2)+F(".015")
    assert total<F(".610102478818")
    return rows,ceil_decimal(total)


if __name__=="__main__":
    print("R222 original signed close counts",screen_original())
    rows,total=joint()
    for n,(a,b) in zip(D,rows):
        print(n,str(a),str(b))
    print("joint high natural and infinity",str(total))
