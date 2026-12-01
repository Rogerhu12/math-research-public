"""Enclose every posed Fourier latitude, both endpoint parities and the whole moving diameter."""
from functools import lru_cache
from fractions import Fraction as Q
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import T2,DEN,ZERO,ONE
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,basis,combine,box,I
from r935_enclose_the_actual_nonlinear_bearing_endpoints_and_two_handed_witnesses import bq
from r935_directed_fourier_positions_and_complete_diameter_of_the_spinning_latitudes import Body,jpoly,trigj


class PosedBody(Body):
    def __init__(self,model,stages,degree,radial,poly):
        size=1+(len(stages)+1)*(degree+1)
        self.raw=Body(model,stages,degree,[a[:size] for a in poly]);self.maxk=self.raw.maxk
        co=[sum(F(v[i]) for v in poly) for i in range(size,len(poly[0]))]
        L=basis(radial+1,'L')
        self.pose=[]
        for i in range(6):
            f=list(combine(co[i*radial:(i+1)*radial],L[1:]))
            f[0]=Q(0);self.pose.append(f)

    @lru_cache(maxsize=240)
    def coefficients(self,l,r):
        cell=self.raw.coefficients(l,r);eps=I(l,r)
        z=T2(bq(eps),-bq((1-eps.sq()).sqrt()),-bq(eps))
        poses=[jpoly(f,z,l,r) for f in self.pose]
        cs=[trigj(a) for a in poses[:3]];cols={}
        if l!=r:
            ends=[{(i,k,j):v for i,k,j,v in self.raw.radial(t,t)} for t in (l,r)]
            width=Q(22,7)*I((r-l)/2).sqrt().b
        for i,k,j,v,h in cell:
            key=(k,j)
            if key not in cols:cols[key]=[T2(ZERO) for _ in range(3)]
            if l==r:
                # A point call below uses positions only. Its derivative slots are not a cell certificate.
                slope=Q(0)
            else:
                a=ends[1][i,k,j]-ends[0][i,k,j]
                slope=max(abs(a.a),abs(a.b))/(r-l)+width*h
            cols[key][i]=T2(bq(v),bq(I(-slope,slope)),bq(I(-h,h)))
        zero=cols.setdefault((0,0),[T2(ZERO) for _ in range(3)])
        for v in cols.values():
            for axis,(c,s) in enumerate(cs):
                j=(axis+1)%3;k=(axis+2)%3;x,y=v[j],v[k]
                v[j]=c*x-s*y;v[k]=s*x+c*y
        for i in range(3):zero[i]+=poses[3+i]
        return [(i,k,j,box(Q(v.x.a,DEN),Q(v.x.b,DEN)),Q(v.dd.mag(),DEN)) for (k,j),V in cols.items() for i,v in enumerate(V)]
