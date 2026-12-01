"""Directed native endpoint boxes for the actual high-order response, including its unrestricted Cartesian correction."""
import numpy as np
from r935_carry_three_paid_oblique_endpoint_displacements_into_a_different_meridian import Body as Transferred
from r935_directed_full_rational_time_endpoints_on_the_octic_closed_sphere import OcticEndpoint
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import Body,I,F,box


class Endpoint(Body):
    def __init__(self,w,p,cor,spec):
        cut=spec['cut'];self.m=2 if cut==2 else 1
        self.d=F(spec['d']);self.lam=F(spec['lam'])
        self.low=Transferred(w.model,w.axis,w.modes,w.fields,list(p[:cut])+list(cor),w.transfer)
        self.high=OcticEndpoint(w,[np.zeros(w.dimension)],list(p[cut:]),w.transfer)
        self.maxk=max(self.low.maxk,self.high.maxk)

    def radial(self,l,r):
        # The archived implementation returns a native zero prefix followed by H times the displacement.
        empty=super(OcticEndpoint,self.high).radial(l,r)
        all_rows=self.high.radial(l,r)
        H=I((3+l)/4,(3+r)/4)
        rows=[(i,k,tr,v*I(1/H.b,1/H.a)) for i,k,tr,v in all_rows[len(empty):]]
        return self.low.radial(l,r),rows

    def position(self,rad,trig):
        low=super().position(rad[0],trig)
        u=super().position(rad[1],trig);m=self.m
        U=[x.sq() for x in u]
        def ends(x,v):
            z=1+self.d**(2*m)+self.lam**m*(x*x+v)**m
            den=I(z).sqrt()
            if m==2:den=den.sqrt()
            return I(x)*I(1/den.b,1/den.a)
        out=[]
        for i,x in enumerate(u):
            rr=U[(i+1)%3]+U[(i+2)%3]
            vv=[ends(y,v) for y in (x.a,x.b) for v in (rr.a,rr.b)]
            v=low[i]+I(min(t.a for t in vv),max(t.b for t in vv));out.append(box(v.a,v.b))
        return out
