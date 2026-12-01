"""Endpoint enclosures for the true finite Fourier/compact polynomial Cartesian ring correction."""
from functools import lru_cache
from fractions import Fraction as Q
from r935_directed_bearing_phases_and_their_exact_closed_spherical_primitive import BearingPosed
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,box,I,prange
from r935_directed_fourier_positions_and_complete_diameter_of_the_spinning_latitudes import deriv
from r935_enclose_the_actual_nonlinear_bearing_endpoints_and_two_handed_witnesses import bq
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import DEN,T2


class DressedEndpoint(BearingPosed):
    def __init__(self,model,stages,d,rad,ph,power,fields,before):
        super().__init__(model,stages,d,rad,ph,[q[:before] for q in power])
        weights=[sum(F(q[i]) for q in power) for i in range(before,len(power[0]))]
        self.parts={}
        for i,field in enumerate(fields):
            lo=F(field['low']);hi=F(field['high']);co=field['coeff'];nf=len(co[0])
            self.maxk=max(self.maxk,nf-1)
            for k in range(nf):
                for t in (0,1):
                    for j in range(3):
                        a=weights[3*i+j]
                        if not a or (k==0 and t):continue
                        key=(lo,hi,j,k,t)
                        P=self.parts.setdefault(key,[Q(0)]*(len(co)+6))
                        for n,row in enumerate(co):
                            v=F(row[k][t][j])*a
                            for shift,mul in ((0,1),(2,-3),(4,3),(6,-1)):
                                P[n+shift]+=mul*v
        self.parts={key:(P,deriv(P),deriv(deriv(P))) for key,P in self.parts.items()}

    @lru_cache(maxsize=300)
    def coefficients(self,l,r):
        old=super().coefficients(l,r)
        addition={}
        for (lo,hi,j,k,t),(P,Pd,Pdd) in self.parts.items():
            a=max(l,lo);b=min(r,hi)
            if a>=hi or b<=lo or a>b:continue
            half=(hi-lo)/2;cen=(lo+hi)/2
            vl=(a-cen)/half;vr=(b-cen)/half
            z=bq(I(a,b));s=bq((1-I(a,b).sq()).sqrt())
            A,D,DD=[bq(prange(f,vl,vr)) for f in (P,Pd,Pdd)]
            V=T2(A,-s*D/half,s*s*DD/(half*half)-z*D/half)
            lb=Q(V.x.a,DEN);ub=Q(V.x.b,DEN)
            if a>l or b<r:lb=min(lb,0);ub=max(ub,0)
            x,y,h=addition.get((j,k,t),(Q(0),Q(0),Q(0)))
            addition[j,k,t]=(x+lb,y+ub,h+Q(V.dd.mag(),DEN))
        # Fourier labels may occur in both lists; Body.position deliberately sums every row.
        return old+[(j,k,t,box(a,b),h) for (j,k,t),(a,b,h) in addition.items()]
