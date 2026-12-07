"""Compact positive polar metric for a wide-waist shoulder. Angles are radians.

Use PositiveCap(rim_radius, outward_slope, rim_K). at_x(x) takes the
normalized conformal disk radius and returns the physical polar geometry.
The mathematical definition uses the integrals in the companion note.
Floating-point evaluations in this file are diagnostics of that fixed metric.
"""
from math import acos, atan, cos, exp, log, sin, tan
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq


def step(u):
    if u <= 0.0:
        return 0.0
    if u >= 1.0:
        return 1.0
    a, b = -1.0/u, -1.0/(1.0-u)
    m = max(a, b)
    return exp(a-m)/(exp(a-m)+exp(b-m))


class PositiveCap:
    def __init__(self, rim_radius, outward_slope, rim_K):
        if not (.990 <= rim_radius <= .991 and -.451 <= outward_slope <= -.449
                and .063 <= rim_K <= .065):
            raise ValueError("input outside the proved budget box")
        self.rim_radius = rim_radius
        self.rim_K = rim_K
        self.A = acos(outward_slope)
        self.base = .35
        self.edge = sin(self.A)/(rim_radius*rim_K)
        self.cuts = (.085, .1, self.A-.003, self.A-.001, self.A)
        self.tol = 2e-13
        a = self.A

        def integral(f, l, r):
            return quad(f, l, r, epsabs=2e-15, epsrel=3e-14, limit=100)[0]

        pole_mass = sin(.085) + integral(lambda u: self.P(u)*cos(u), .085, .1)
        rim_mass = integral(lambda u: self.B(u)*cos(u), a-.003, a-.001)
        rim_mass += sin(a)-sin(a-.001)
        self.c = (rim_radius-self.base*sin(a)-(self.edge-self.base)*rim_mass)/pole_mass
        self.pole = self.base+self.c
        self.pieces = []
        state = self.spherical_state(.085)
        for l, r in zip(self.cuts[:-1],self.cuts[1:]):
            sol = solve_ivp(self.rhs, (l, r), state, method="DOP853", dense_output=True,
                            rtol=self.tol, atol=self.tol*.01, max_step=(r-l)/8)
            if not sol.success:
                raise RuntimeError(sol.message)
            state = sol.y[:, -1]
            self.pieces.append(sol.sol)
        self.log_scale = float(state[3])
        self.x_pole_piece = tan(.085/2)*exp(-self.log_scale)

    def P(self, u):
        return 1-step((u-.085)/.015)

    def B(self, u):
        return step((u-self.A+.003)/.002)

    def rho(self, u):
        return self.base+self.c*self.P(u)+(self.edge-self.base)*self.B(u)

    def spherical_state(self, u):
        return (self.pole*sin(u), 2*self.pole*sin(u/2)**2,
                self.pole*u, log(tan(u/2)))

    def rhs(self, u, state):
        radius = self.rho(u)
        return (radius*cos(u), radius*sin(u), radius, radius/state[0])

    def state(self, u):
        if u <= .085:
            return self.spherical_state(u)
        for end, solution in zip(self.cuts[1:], self.pieces):
            if u <= end:
                return tuple(map(float, solution(u)))
        raise ValueError("normal angle outside disk")

    def at_x(self, x):
        """Fields with s and z measured outward from the regular pole."""
        if not 0 <= x <= 1:
            raise ValueError("conformal radius must be in [0,1]")
        if x == 0:
            return dict(x=0., angle=0., radius=0., depth=0., length=0.,
                        slope=1., conformal_lambda=2*self.pole*exp(self.log_scale),
                        K=1/self.pole**2, k_meridian=1/self.pole, k_parallel=1/self.pole)
        if x <= self.x_pole_piece:
            u = 2*atan(x*exp(self.log_scale))
        elif x == 1:
            u = self.A
        else:
            target = log(x)+self.log_scale
            u = brentq(lambda t:self.state(t)[3]-target,.085,self.A,
                       xtol=5e-15,rtol=1e-14)
        r,z,s,_ = self.state(u)
        ks,kq = 1/self.rho(u),sin(u)/r
        return dict(x=x, angle=u, radius=r, depth=z, length=s, slope=cos(u),
                    conformal_lambda=r/x, K=ks*kq, k_meridian=ks, k_parallel=kq)


if __name__ == "__main__":
    import argparse
    import json
    from fractions import Fraction as F
    parser = argparse.ArgumentParser()
    parser.add_argument("--radius", type=float, default=.99018177)
    parser.add_argument("--slope", type=float, default=-.45005)
    parser.add_argument("--curvature", type=float, default=.06391903)
    args = parser.parse_args()
    cap = PositiveCap(args.radius,args.slope,args.curvature)
    # Rational common budgets. Elementary sine and cosine bounds in the note.
    rlo,rhi,Fmin = F(990,1000),F(991,1000),F(35,100)
    qlo,qhi = F(892,1000),F(894,1000)
    pmax, dmax = F(451,1000),F(3,1000)
    assert qlo*qlo < 1-pmax*pmax
    assert qhi*qhi > 1-F(449,1000)**2
    assert qhi/(rlo*F(63,1000)) < F(1435,100)
    tail_height = dmax*(F(145,10)-Fmin)
    tail_radius = pmax*tail_height
    pole_mass = rhi-Fmin*qlo+tail_radius
    assert pole_mass/F(848,10000) < F(824,100)
    assert rhi+Fmin*(1-qlo)+tail_radius < F(1049,1000)
    assert Fmin*(1+pmax)+F(101,1000)*pole_mass+tail_height < F(621,1000)
    assert 1/F(859,100)**2 > F(13,1000)
    assert F(99,1000)/(Fmin*F(1049,1000)) > F(13,1000)
    assert qlo/(F(145,10)*F(1049,1000)) > F(13,1000)
    rim=cap.at_x(1)
    assert abs(rim["radius"]-args.radius)<1e-10
    assert abs(rim["K"]-args.curvature)<1e-10
    assert abs(rim["slope"]-args.slope)<1e-13
    print(json.dumps({"input":[args.radius,args.slope,args.curvature],
                      "pole_radius":cap.pole,"rim_radius_of_curvature":cap.edge,
                      "pole":cap.at_x(0),"rim":rim,
                      "max_reference_radius":cap.state(acos(0.))[0]}))
