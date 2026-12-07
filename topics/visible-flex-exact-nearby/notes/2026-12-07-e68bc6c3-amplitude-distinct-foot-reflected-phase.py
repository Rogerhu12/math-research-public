"""Rational majorants for the two-foot reflected physical first variation."""
from fractions import Fraction as F
import json

def root_upper(x):
    a,b=0,10**12
    while b*b*x.denominator<10**24*x.numerator: b*=2
    while b-a>1:
        m=(a+b)//2
        if m*m*x.denominator>=10**24*x.numerator: b=m
        else: a=m
    return F(b,10**12)

def up(x,scale=10**12):
    return (-((-x.numerator*scale)//x.denominator))/scale

def evaluate():
    y=F('.000765')
    e=F('4.005e-11')
    m,M=F('.39464'),F('2.531')
    # R516's finite bound is 1 plus a sum of positive Fourier majorants.
    H=F('1.137465')
    hmin=2-H-F('.028688')*H
    clk=3*e/m
    assert y*M+clk<F('.00199')
    assert F('.00081')*M+clk<F('.0026')
    assert F('.000769')*M+clk<F('.00199')
    dy=F('2.532')
    assert M+clk/(F('.00081')-F('.000769'))<dy
    hn=H*(1+F('.028688'))
    ry=F('2.55')
    tau=3*ry*dy*hn
    b=F('.0002505')
    assert hmin*(y*m-clk)>b and tau<23 and tau/3<F('7.6')
    # Complex collars for all integer l >= 200000.
    D=F(1,300*200000)
    assert 4*D<F('1e-6') and y+ry*7*4*D<F('.000769')
    assert 300>4*7*F('7.6') and y*ry+7*4*D<F('.0021')
    # Entire transferred scalar on |t|<=.0002, |Im p|<=.006.
    W,Wlo=F('4.457'),F('.599')
    kap,klo=F(21),F('2.1')
    Q,Qlo=F('2.5'),F('.48')
    vel=F('2.08')
    beta=3*W/(2*F('.002')*Wlo)
    d1=kap/(4*F('.0002')*klo)+F('.2')+(W/F('.0002')+vel*3*W/F('.002'))/(2*Wlo)
    a=root_upper(kap)/Qlo
    ainv=Q*root_upper(1/klo)
    A=ainv*(F(1,4)+F('.0002')*d1)
    t=F('.000001')
    scaled=F(3,2)*A+t*A/F('.0001')+3*t*vel*A/F('.0039')+3*t**3*a*beta/F('.0039')+A*(F(1,4)+t*d1)+t**3*a*beta**2+t**2*F('1.6')*F('118')*W*root_upper(1/klo)
    assert scaled<100
    assert root_upper(kap)*3*ry*dy*hn*F(2,3)/Qlo<200
    # physical endpoint cut conversion cost <200*l for each end
    endConst=F(2,3)*F(5,24)*3*(tau/3)*20*ry
    assert endConst<200
    # scaled Laurent maximum, the two ordinary analytic tails and finite parts.
    per=100*ry*(3*(F(2,3)+F(1,2)+F(1,4))+F(2,3))
    assert 2*per*300*root_upper(F(300))<F('2e7')
    kmin=F('.00000227')
    d0=F('1.088e18')
    # R535 bounds on the smaller shifted Mobius contour.
    q=F(1000); qi=F(12); zg=F(1)
    g=F(100)
    L=(F('20.538')/(2*kmin)+g)/2
    rootA=F(20000)
    expup=lambda x:(1-x/256)**(-256)
    ym=F('.002457'); pnorm=F('1.511')*expup(96*ym)
    Wmax=F('4.425')*expup(194*ym)+F('2e-10')
    assert (F('7.65')*97*F('.512')*expup(97*ym)+F('.39')*pnorm+F('1.722'))*root_upper(1/F('.568'))<q
    assert root_upper(Wmax)/(F('.995')*F('.243'))<qi
    assert F('.39')+2*F('1.722')*pnorm*(F('.913')/F('.995')**2+F('1e-7')/F('.568'))/F('.243')<g
    assert 194*F('7.65')*F('4.425')*expup(194*ym)/F('.568')<rootA
    length=F('1.561')
    bulk=2*d0*ry*length+2*ry*q*root_upper(1/kmin)*L
    bulkSlope=ry*length*tau*(L+zg*qi*rootA/2)+2*endConst
    assert bulk<F('1.1e19') and bulkSlope<F('4e8')
    out={}
    for j in [100000,117000,131072,196608,262144]:
        l=2*j
        # A decreasing geometric envelope after the first column of each row.
        c=b-F(5,2*l)
        assert c>0
        pre=root_upper(F(2))*(F('1.1e19')+F('4e8')*l+F('2e7')*l*root_upper(F(l)))
        # e**x >= (1 + x/N)**N works for all positive x. 1/(1-e^-c)<=1+1/c.
        upper=pre*(1+b*l/65536)**(-65536)*(1+1/c)
        out[j]=up(upper,10**60)
    upperImag=F('.002273')
    assert hn*(y*M+clk)<upperImag
    far={}
    for low,high in [(32768,524288),(65536,1048576),(131072,2097152)]:
        length=low+high
        pre=root_upper(F(high+1))*(F('1.1e19')+F('4e8')*length+F('2e7')*length*root_upper(F(length)))
        ex=b*high-upperImag*low
        dc=b-F(5,2*high)
        envelope=pre*(1+ex/65536)**(-65536)
        far[str(low)+'to'+str(high)]=up(envelope*root_upper((1+1/upperImag)*(1+1/dc)),10**90)
    return dict(maximumImaginaryLabel=up(upperImag),farSeparatedOrders=far,materialMobiusShift=float(y),northLabelDerivativeLower=-up(-hmin),
                bothSignedImaginaryLabelsLower=float(b),physicalPhaseDerivativeUpper=up(tau),
                collarScaledPotentialUpper=up(scaled),bulkConstantUpper=up(bulk,1),
                bulkLinearUpper=up(bulkSlope,1),physicalClockConversionPerEndPerMode=up(endConst),
                sameSignDifferentFootWeightedSchur=out)
if __name__=='__main__':
    print(json.dumps(evaluate(),indent=2))
