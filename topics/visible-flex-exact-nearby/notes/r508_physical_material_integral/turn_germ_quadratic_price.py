"""Quantitative quadratic Taylor remainders in the true signed physical chart."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location
wave_file=Path(__file__).resolve().parents[1]/'2026-12-07-e68bc6c3-amplitude-finite-curvature-warp.py'
spec=spec_from_file_location('signed_warp',wave_file)
warp=module_from_spec(spec)
spec.loader.exec_module(warp)
rootup,up=warp.rootup,warp.up

def higher_bounds(radius,delta,G,realThird):
    # h''' over a strip wider than the actual shift. Use Cauchy there for
    # fourth and fifth derivatives on the real or conjugate segment.
    r=radius/12;s=radius*F('.875')
    if delta>=r:raise ValueError("curvature-label shift leaves the working strip")
    p=-((-128*r.numerator*s.denominator)//(r.denominator*s.numerator))
    c=realThird*rootup((2*G/((radius-s)**2*realThird))**p,128)
    return c/(r-delta),2*c/(r-delta)**2,c

def side(i,d,co):
    rx,materialGap,m,M,C2,C3,rho,G,Vmax,k1,k1a,k0a=map(F,(
       ['.00095','.000192','.65643044','1.22927531','2.097284','333.93424','.00017022677','10.756','8','13.976','542','64.081581']
       if i==0 else ['.00049','.00000798','.88092939','1.10505216','.324526','164.11543','.00142318078','1.48','64','2571.624','486','31.11542']))
    lowG=(F('2.67'),F('1.36'))[i]
    r=rx*F('.85'); angularStrip=F('.00028')
    potential=2000+21/(rx-r)**2+189*r/angularStrip**2
    order=len(co)-1
    tail=potential*(d/r)**(order+1)/(1-d/r)/d**2
    K2=tail+sum(F.from_float(max(abs(c[0]),abs(c[1])))*d**(n-2) for n,c in enumerate(co) if n>=2)
    delta=2*d*rootup(d,2);C4,C5,C3b=higher_bounds(rho,delta,G,C3)
    C2b=C2+delta*C3b
    ep=delta**2*((1+delta*C2b/m)*C3b/m+(C2b/m)**2)
    eb=delta**2*C3b/(6*m)
    Pmin=m*m*(1-ep)
    BL=m*(1-eb)
    binv=rootup(1/BL**2,3)
    fac=1/Pmin*binv
    # Dividing by |Xhat| gives the quadratic, rather than linear, price.
    faceFactor=(ep/(1-ep)+eb/(1-eb))/(m*m)
    Eface=(Vmax*faceFactor+rootup(F(9,4),3)*k0a*delta**2*C2b*binv/2)*binv/d**2
    L0=C2*C2+2*M*C3/3
    l4=M*C5/10+5*C3b**2/18+C4*(C2+C2b)/6
    corr=(F(5,4)*(l4*delta**2+L0*(ep+2*eb))/((1-ep)*(1-eb)**2*m**4))
    slope= (k1a/m**3+2*k1*C2/m**4+F(5,4)*((2*C2*C3+F(2,3)*(C2*C3+M*C4))/m**5+4*L0*C2/m**6))
    E1=binv/d*(k1*ep/Pmin+corr+slope*delta**2*C2b/2)
    price=fac*K2+Eface+E1
    return dict(curvatureNormalWindow=float(d),bothMaterialSides=d<materialGap*lowG,negativeMaterialSide=d<(F('.001106') if not i else F('.00005199'))*lowG,
                curvatureQuadraticUpper=float(up(K2,5)),curvatureCauchyTail=float(up(tail,5)),
                lockedQuadraticUpper=float(up(price,5)),warpFactor=float(up(fac,7)),
                warpSpatialRemainder=float(up(Eface+E1,5)),
                lockedIndoorWindowLower=float(int(d/binv*10**14)/10**14))
def calculate(s):
    return [[side(i,F(d),row['taylor']) for d in ['.000005','.00001','.00002','.00004','.00006']]
            for i,row in enumerate(s['curvatureNormalTaylor'])]
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('taylor',type=Path);z=p.parse_args()
    print(json.dumps(calculate(json.loads(z.taylor.read_text())),indent=2))
