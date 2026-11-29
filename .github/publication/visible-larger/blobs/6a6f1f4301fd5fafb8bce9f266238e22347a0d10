"""R936 two Cartesian half-arm moments with material plateau exchange.

The two free angular bump integrals correct the original slowly curved
reference.  The original R931 initial sphere and entire cap programs are used.
"""
import math

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, root

import r931_four_lens_caps_and_signed_radial_profile as base

P0, W, FIRST, MIDDLE_GAP = 2.25, 1.18, 1.05, .50
I1, I2 = (11.20, 11.55), (12.43, 12.65)


def control_bump(s, interval):
    a, b = interval
    return base.smooth(2*min(s-a,b-s)/(b-a))


def pulse_at(s, length):
    if s <= 0. or s >= 2*base.PULSE.length+length:
        return 0.
    return base.PULSE.angle(min(s, 2*base.PULSE.length+length-s))


def pulse_cuts(start, length):
    end = start+2*base.PULSE.length+length
    return [start+x for x in base.PULSE.knots]+[end-x for x in base.PULSE.knots]


class AlignedGeometry(base.Geometry):
    def __init__(self, t, tol=2e-11):
        if not 0 <= t <= .9:
            raise ValueError("t must be in [0,.9]")
        self.t = t
        self.lens = base.LensPair(float(base.smooth(t/.9)),tol)
        self.delta = float(self.lens.shift[0])
        self.bz = float(self.lens.dp[2])
        self.original = base.primitive([0.,.02,1.,11.8,base.SE]+
                                      [11.8+x for x in base.TAIL.knots],
                                      lambda s: base.polar(base.theta0(s)),tol)
        self.edge = self.original(base.SE)+[0.,base.Z0]
        self.endarc = base.primitive(base.END.knots,
                                     lambda s: base.polar(base.END.angle(s)),tol)
        k=[0.,4.65,base.L]
        a=4.65
        for q in base.RADIAL:
            k.extend(a+x for x in q.knots)
            a+=q.length
        self.rad=base.primitive(k,lambda u: base.polar(base.radial_angle(u))[::-1],tol)
        self.dL,self.pL=self.rad(base.L)
        self.arms,self.mu,self.h,self.act,self.error={}, {}, {}, {}, {}
        self.cuts={}
        self.tol=tol
        for j in (1,-1):
            self._arm(j)

    def _arm(self,j):
        beta=.02*j
        cb,sb=math.cos(beta),math.sin(beta)
        d=self.delta/2
        parallel=d*cb+self.bz*sb
        transverse=-d*sb+self.bz*cb
        rise=base.PULSE
        def ideal(mu):
            f=lambda s: 2*math.sin(mu*rise.angle(s)/2)**2
            integral=sum(quad(f,a,b,epsabs=1e-14,epsrel=1e-13)[0]
                         for a,b in zip(rise.knots[:-1],rise.knots[1:]))
            return 4*integral+4*P0*math.sin(mu*W/2)**2
        mu=brentq(lambda m: ideal(m)-parallel,0.,1.,xtol=5e-324) if d>0 else 0.
        h=transverse/(2*math.sin(mu*W)) if mu else 0.
        self.mu[j], self.h[j] = mu,h
        first,second=P0-h,P0+h
        pos2=FIRST+2*rise.length+first+MIDDLE_GAP
        cuts=list(self.original.knots)+pulse_cuts(FIRST,first)+pulse_cuts(pos2,second)
        for a,b in (I1,I2):
            cuts.extend([a,(a+b)/2,b])
        cuts=np.unique(cuts)
        self.cuts[j]=cuts
        self.act[j]=np.zeros(2)
        def integral(act):
            def velocity(s):
                a0=j*base.theta0(s)
                change=self.angle_change(s,j,act)
                fac=2*math.sin(change/2)
                return fac*np.array([-math.sin(a0+change/2), math.cos(a0+change/2)])
            return base.primitive(cuts,velocity,self.tol)(base.SE)
        target=-np.array([d,self.bz])
        if d>0:
            result=root(lambda x:integral(x)-target,np.zeros(2),tol=3e-11)
            act=result.x
            error=integral(act)-target
            if np.linalg.norm(error)>max(2e-11,10*self.tol):
                raise ArithmeticError("R936 full physical endpoint correction did not close")
            self.act[j]=act
        else:
            error=np.zeros(2)
        self.error[j]=error
        self.arms[j]=base.primitive(cuts, lambda s:base.polar(self.angle(s,j)),self.tol)

    def angle_change(self,s,j,act):
        h=self.h[j]
        second=FIRST+2*base.PULSE.length+P0-h+MIDDLE_GAP
        return (self.mu[j]*(pulse_at(s-FIRST,P0-h)-pulse_at(s-second,P0+h))+
                act[0]*control_bump(s,I1)+act[1]*control_bump(s,I2))

    def angle(self,s,arm,m=None):
        return arm*base.theta0(s)+self.angle_change(s,arm,self.act[arm])

    def record(self,x,z):
        data=super().record(x,z)
        data.update(waist_target=[self.delta/2,0.,self.bz],
                    plateau_transfers=self.h,
                    actual_angular_actuators={k:v.tolist() for k,v in self.act.items()},
                    full_half_moment_residual={k:v.tolist() for k,v in self.error.items()})
        return data
