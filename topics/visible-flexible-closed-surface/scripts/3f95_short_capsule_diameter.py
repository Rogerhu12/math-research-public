"""Directed diameter and reach of the widened, constant-width closed capsule."""
import importlib.util
from pathlib import Path
from fractions import Fraction as Q
from mpmath import iv
from mpmath.libmp import to_rational
import json

p=Path(__file__).with_name('3f95_r262_thick_capsule_sleeves.py')
spec=importlib.util.spec_from_file_location('capsule',p)
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)

def rat(v,j):
    a,b=to_rational(v._mpi_[j])
    return Q(a,b)

def angle(y):
    e=M.E
    integral=e*(y/e)**4*(Q(5,2)-3*y/e+(y/e)**2) if y<e else y-e/2
    return integral/(1-e)

def proof(n=2048):
    iv.dps=40;h=Q(1,2*n)
    lo_s=[];hi_s=[];lo_c=[];hi_c=[]
    for j in range(n+1):
        a=angle(j*h)
        rad=iv.pi*a.numerator/a.denominator
        s=iv.sin(rad);c=iv.cos(rad)
        lo_s.append(rat(s,0));hi_s.append(rat(s,1))
        lo_c.append(rat(c,0));hi_c.append(rat(c,1))
    # Sine increases and cosine decreases on this entire positive outer half.
    Qlo=[Q(0)]*(n+1);Qhi=Qlo.copy();Zlo=Qlo.copy();Zhi=Qlo.copy()
    for j in reversed(range(n)):
        Qlo[j]=Qlo[j+1]+h*lo_s[j];Qhi[j]=Qhi[j+1]+h*hi_s[j+1]
    for j in range(n):
        Zlo[j+1]=Zlo[j]+h*lo_c[j+1];Zhi[j+1]=Zhi[j]+h*hi_c[j]
    bound=Q(M.exact_geometry()['spine_r'])
    table=[]
    for L,diam,r0 in [(Q(1),Q(2719,1000),Q(31,100)),(Q(6,5),Q(2845,1000),Q(295,1000))]:
        # In each complete cell Q decreases and Z increases. Inner arc has the same Z and the smaller |1+Q|.
        d2hi=4*max((1+L*Qhi[j])**2+(M.C+L*Zhi[j+1])**2 for j in range(n))
        d2lo=4*max((1+L*x)**2+(M.C+L*y)**2 for x,y in zip(Qlo,Zlo,strict=True))
        a=L*Qhi[0]
        meridian_radius=L*(1-M.E)*Q(113,355)
        reach_candidates=[meridian_radius,bound-a]
        if not (d2hi<diam**2 and r0<min(reach_candidates) and r0>diam/10 and 2*M.C>diam/5 and M.D>diam/20):
            raise ArithmeticError((L,float(d2lo)**.5,float(d2hi)**.5,float(min(reach_candidates))))
        table.append(dict(L=str(L),D_squared_lower=str(d2lo),D_squared_upper=str(d2hi),D_lower_show=float(d2lo)**.5,D_upper_show=float(d2hi)**.5,
                          D_upper=str(diam),reach=str(r0),ratio=str(r0/diam),new_local_K_available=str(10/diam),spine_minus_width=str(bound-a),
                          meridian_radius_lower=str(meridian_radius),cap_K_upper=str(1/meridian_radius)))
    return table

if __name__=='__main__':print(json.dumps(proof()))
