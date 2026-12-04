"""Refine only the unresolved wide-radius test and bound a material route even without a ray root."""
from fractions import Fraction as Q
import numpy as np
from flint import arb
from scipy.optimize import brentq
import r938_enclose_the_clairaut_speed_and_complete_length_of_a_diagonal_on_the_frozen_wide_material_radius as old

ar,hull,bounds,rational=old.ar,old.hull,old.bounds,old.rational


class Profile(old.Profile):
    def angle(self,c):
        def density(p):return c/(p*(p**2-c**2).sqrt())
        return sum(w*hull(density(p.upper()),density(p.lower())) for w,p in zip(self.w,self.rows,strict=True))

    def traverse(self,a,b):
        def density(p,c):return 1/(1-(c/p)**2).sqrt()
        return sum(w*hull(density(p.upper(),a),density(p.lower(),b)) for w,p in zip(self.w,self.rows,strict=True))

    def cap(self):
        return min(float(self.lo.min()),bounds(self.p1)[0],bounds(self.p0)[0])

    def route(self,target):
        # One through path with this fixed c, then a segment on the registered
        # last circle. It is available for every shift, including large offsets.
        if not hasattr(self,'fixed_routes'):
            self.fixed_routes=[];cap=self.cap()
            for ratio in (0.,.16,.34,.50,.65,.77,.85,.91,.95,.975):
                c=ar(rational(cap*ratio))
                self.fixed_routes.append((c,self.angle(c),self.traverse(c,c)))
        best=None
        for c,shift,ell in self.fixed_routes:
            route=ell+self.p1*abs(target-shift)
            if best is None or bounds(route)[1]<bounds(best[0])[1]:best=(route,bounds(c),bounds(shift))
        return dict(length=bounds(best[0]),constant=best[1],advance=bounds(best[2]))

    def shoot(self,j,count):
        if j<=0 or 2*j>count:raise ValueError('Positive nonzero shift at most a half turn required')
        target=2*arb.pi()*j/count;goal=float(target.mid());cap=self.cap()*(1.-1e-7)
        def estimate(curve):
            def value(x):return float(self.dm@(x/(curve*np.sqrt(curve*curve-x*x))))
            return brentq(lambda c:value(c)-goal,0.,cap,xtol=2e-14) if value(cap)>goal else cap
        a,b=estimate(self.lo),estimate(self.hi)
        lower=ar(0);upper=None
        for eps in (1e-9,2e-7,1e-5,3e-4,.003,.02):
            ca=ar(rational(max(0.,a-eps)))
            if self.angle(ca)<target:
                lower=ca;break
        for eps in (1e-9,2e-7,1e-5,3e-4,.003,.02):
            cb=ar(rational(min(cap,b+eps)))
            if self.angle(cb)>target:
                upper=cb;break
        if upper is None:
            cb=ar(rational(cap))
            if self.angle(cb)>target:upper=cb
        if upper is None:return dict(status='unresolved through root',angle=bounds(target))
        # Norm and speed are even in c. The reflected geometry contains every negative shift.
        c=hull(lower,upper);ell=self.traverse(lower,upper)
        return dict(status='root enclosed',constant=bounds(c),length=bounds(ell),angle=bounds(target),c=c,length_ball=ell)
