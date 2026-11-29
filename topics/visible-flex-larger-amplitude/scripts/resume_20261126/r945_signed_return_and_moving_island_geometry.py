"""R945 signed original shoulders, translated elliptic islands and two full cap disks."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq,root
from r931_four_lens_caps_and_signed_radial_profile import (EX,EY,EZ,R,J,LENS,
               Turn,Primitive,primitive,smooth,smooth_integral,polar)
BETA,B,Z0,RE=1.385,.03,3.05,1.14
A,DELTA,RC,PLATEAU,GAP=1.25,math.atan(.20),1.04,1.90,4.8
TILT,ZC,NU=.20,2.,2.**-18

class LensPair:
    def __init__(self, tau, tol):
        self.tau = tau
        self.rise = Turn(0., A, RC/math.cos(DELTA), .001)
        self.b = self.rise.length
        self.m = 2*self.b + PLATEAU
        self.extent = 2*self.m + GAP/2
        self.up = Primitive([0., A], EX,
                            lambda r, T: self.transport(r, -1, T), tol)
        # On the return integrate positive travel distance q=A-r.
        self.down = Primitive([0., A], self.up(A),
                              lambda q, T: -self.transport(A-q, 1, T), tol)
        k = self.rise.knots
        knots = sorted(set(k + [self.b+.12,self.b+PLATEAU]+[self.m-x for x in k]))
        def shift_speed(s):
            diff = self.frame1(s)[0]-EX
            diff[0] = -np.dot(diff,diff)/2.
            return diff
        self.offset = primitive(knots, shift_speed, tol)
        self.gamma = lambda s: s*EX+self.offset(s)
        self.d1 = self.gamma(self.m)
        self.dp = self.d1 - R*self.d1
        self.shift = -4*self.offset(self.m)[0]*EX

    def sphere(self, r, side):
        v = r/A
        h = v*(1-v)
        b = DELTA + side*LENS*h**3
        br = side*LENS*3*h*h*(1-2*v)/A
        V = np.array([math.cos(b), 0., -math.sin(b)])
        Vb = np.array([-math.sin(b), 0., -math.cos(b)])
        a = self.tau*r
        n = -math.cos(a)*EY - math.sin(a)*V
        nr0 = math.sin(a)*EY - math.cos(a)*V - r*np.sinc(a/np.pi)*br*Vb
        return n, nr0

    def transport(self, r, side, T):
        n, nr0 = self.sphere(r, side)
        return -self.tau*np.dot(T, nr0)*n

    def frame1(self, s):
        if s <= self.b:
            r, rs, side = (1-NU/A)*self.rise.angle(s),(1-NU/A)*self.rise.speed(s),-1
            T = self.up(r)
        elif s < self.b + PLATEAU:
            v=np.clip((s-self.b-.12)/(PLATEAU-.12),0.,1.)
            r=A-NU+NU*smooth(v)
            rs=NU*30*v*v*(1-v)**2/(PLATEAU-.12)
            side=-1
            T=self.up(r)
        else:
            q = self.m-s
            r, rs, side = self.rise.angle(q), -self.rise.speed(q), 1
            T = self.down(A-r)
        n, nr0 = self.sphere(r, side)
        D = np.cross(n, T)
        eta = -float(np.dot(D, nr0)/np.dot(T, nr0))
        return T, D, n, eta, -rs*self.tau*np.dot(T, nr0)

    def pair(self, s):
        if s <= self.m:
            return (self.gamma(s), *self.frame1(s))
        q = 2*self.m-s
        T, D, n, eta, k = self.frame1(q)
        # T2=-R T1(m-s). The signed k2 has the same sign as k1.
        return self.d1 - R*(self.d1-self.gamma(q)), -R*T, -R*D, R*n, eta, k

    def chart(self, s):
        a, m, w = self.extent, self.m, GAP
        origin = -a*EX+self.shift
        if s <= -a:
            return s*EX+self.shift, EX, EZ, -EY, TILT, 0.
        if s < -w/2:
            q, T, D, n, eta, k = self.pair(s+a)
            return origin+q, T, D, n, eta, k
        if s <= w/2:
            t = s+w/2
            e = .001*w
            slope = -2*TILT/(w-e)
            ramp = Turn(TILT, -TILT, -1/slope, e)
            return origin+self.dp+t*EX, EX, EZ, -EY, ramp.angle(t), 0.
        if s < a:
            q, T, D, n, eta, k = self.pair(s-w/2)
            return origin+self.dp+w*EX+J*q, J*T, -J*D, J*n, -eta, k
        return s*EX, EX, EZ, -EY, -TILT, 0.

    def surface(self, x, z):
        z=z-ZC
        bound=abs(z)*.201+.00001
        s = brentq(lambda q: q+z*self.chart(q)[4]-x, x-bound, x+bound,
                   xtol=2e-13)
        p, T, D, n, eta, k = self.chart(s)
        return p+z*(D+eta*T)+ZC*EZ,T,D,n,s,k


TAIL=Turn(.020002,BETA,1.10,.001)
SE=11.8+TAIL.length+.012
END=Turn(BETA,-np.pi/2,RE,1e-5)
PULSE=Turn(0.,1.18,1.05,.001)
P0,W,FIRST=2.25,1.18,.070
A0=FIRST+2*PULSE.length+P0
SCURVES=(Turn(0.,.25,1.18,.0001),Turn(.25,-.25,1.18,.0001),
         Turn(-.25,0.,1.18,.0001))
SCUT=np.r_[A0,A0+np.cumsum([a.length for a in SCURVES])]
B0=float(SCUT[-1])
I1,I2=(11.20,11.55),(12.43,12.65)
RADIAL=(Turn(0.,.34,1.04,.0001),Turn(.34,.0001,1.04,.0001),
        Turn(.0002,np.pi/2,1.012,.0001))
U1=RADIAL[0].length
U2=U1+RADIAL[1].length
LONG=U2+4.75
L=LONG+RADIAL[-1].length+.001
RADIAL_START=(0.,U1,LONG)


def grad5(v):
    v=max(0.,min(1.,v))
    return 30*v*v*(1-v)**2


def angular_marks():
    v=[0.,.02,.065,.068,A0,B0,11.8,SE]
    for a,p in zip(SCURVES,SCUT):
        v.extend(p+k for k in a.knots)
    return np.unique(v+[11.8+k for k in TAIL.knots])


def radial_marks():
    v=[0.,U2,LONG,L-.001,L,U1+.010,U1+.045,U1+.055]
    for a,p in zip(RADIAL,RADIAL_START):
        v.extend(p+k for k in a.knots)
    return np.unique(v)


def theta0(s,arm=1,der=False):
    if s<=.02:return 0.
    for a,b,l,h in ((.02,.068,0.,.02),(.068,A0,.02,.020001),
                     (B0,11.8,.020001,.020002)):
        if a<=s<=b:
            t=(s-a)/(b-a)
            return (h-l)*grad5(t)/(b-a) if der else l+(h-l)*smooth(t)
    if s<A0:return .020001 if not der else 0.
    if s<B0:
        i=min(2,np.searchsorted(SCUT[1:],s,side="right"))
        v=s-SCUT[i]
        return arm*SCURVES[i].speed(v) if der else .020001+arm*SCURVES[i].angle(v)
    return TAIL.speed(s-11.8) if der else TAIL.angle(s-11.8)


def radial_angle(u):
    if u<=U1:return RADIAL[0].angle(u)
    if u<=U2:return RADIAL[1].angle(u-U1)
    if u<=LONG:return .0001+.0001*smooth((u-U2)/4.75)
    return RADIAL[-1].angle(u-LONG)


def radial_rate(u):
    if u<=U1:return RADIAL[0].speed(u)
    if u<=U2:return RADIAL[1].speed(u-U1)
    if u<=LONG:return .0001*grad5((u-U2)/4.75)/4.75
    return RADIAL[-1].speed(u-LONG)

def control_bump(s, interval):
    a, b = interval
    return smooth(2*min(s-a,b-s)/(b-a))


def pulse_at(s, length):
    if s <= 0. or s >= 2*PULSE.length+length:
        return 0.
    return PULSE.angle(min(s, 2*PULSE.length+length-s))


def pulse_cuts(start, length):
    end = start+2*PULSE.length+length
    return [start+x for x in PULSE.knots]+[end-x for x in PULSE.knots]



class AlignedGeometry:
    def __init__(self,t,tol=2e-11):
        if not 0<=t<=.9:raise ValueError("t must lie in [0,.9]")
        self.t,self.tol=t,tol
        self.tau=float(smooth(t/.9))
        self.lens=LensPair(self.tau,tol)
        self.delta=float(self.lens.shift[0])
        self.bz=float(self.lens.dp[2])
        self.original={j:primitive(angular_marks(),lambda s,j=j:polar(theta0(s,j)),tol)
                       for j in (-1,1)}
        self.edge=self.original[1](SE)+[0.,Z0]
        self.endarc=primitive(END.knots,lambda s:polar(END.angle(s)),tol)
        self.rad=primitive(radial_marks(),lambda u:polar(radial_angle(u))[::-1],tol)
        self.dL,self.pL=self.rad(L)
        self.arms,self.mu,self.h,self.act,self.error={}, {}, {}, {}, {}
        self.cuts={}
        for j in (1,-1):self._arm(j)

    def mark(self,s,j,tfield=True):
        if not tfield:
            q=self.original[j](abs(s))+[0.,Z0]
            return q*np.array([1. if s>=0. else -1.,j])
        P=self.arms[j]
        e=self.edge*np.array([1.,j])
        q=e-P(SE)+P(abs(s))
        if s<0:q[0]=2*(e[0]-P(SE)[0])-q[0]
        return q

    def radial_original(self,s,u,j):
        d,p=self.rad(u)
        t=np.sign(s)*theta0(abs(s),j)
        x,z=self.mark(s,j,False)
        return np.array([x+d*np.sin(t),B+p,z-j*d*np.cos(t)])

    def cap(self,x,z,sg):
        q=self.lens.surface(x,z)[0].copy()
        q[1]=sg*(B+self.pL+q[1])
        return q

    def _arm(self,j):
        beta=.02*j
        cb,sb=math.cos(beta),math.sin(beta)
        d=self.delta/2
        parallel=d*cb+self.bz*sb
        transverse=-d*sb+self.bz*cb
        rise=PULSE
        def ideal(mu):
            f=lambda s: 2*math.sin(mu*rise.angle(s)/2)**2
            integral=sum(quad(f,a,b,epsabs=1e-14,epsrel=1e-13)[0]
                         for a,b in zip(rise.knots[:-1],rise.knots[1:]))
            return 4*integral+4*P0*math.sin(mu*W/2)**2
        mu=brentq(lambda m: ideal(m)-parallel,0.,1.,xtol=5e-324) if d>0 else 0.
        h=transverse/(2*math.sin(mu*W)) if mu else 0.
        self.mu[j], self.h[j] = mu,h
        first,second=P0-h,P0+h
        pos2=B0
        cuts=list(angular_marks())+pulse_cuts(FIRST+h,first)+pulse_cuts(pos2,second)
        for a,b in (I1,I2):
            cuts.extend([a,(a+b)/2,b])
        cuts=np.unique(cuts)
        self.cuts[j]=cuts
        self.act[j]=np.zeros(2)
        def integral(act):
            def velocity(s):
                a0=j*theta0(s,j)
                change=self.angle_change(s,j,act)
                fac=2*math.sin(change/2)
                return fac*np.array([-math.sin(a0+change/2), math.cos(a0+change/2)])
            return primitive(cuts,velocity,self.tol)(SE)
        target=-np.array([d,self.bz])
        if d>0:
            result=root(lambda x:integral(x)-target,np.zeros(2),tol=3e-11)
            act=result.x
            error=integral(act)-target
            if np.linalg.norm(error)>max(2e-11,10*self.tol):
                raise ArithmeticError("R945 full physical endpoint correction did not close")
            self.act[j]=act
        else:
            error=np.zeros(2)
        self.error[j]=error
        self.arms[j]=primitive(cuts, lambda s:polar(self.angle(s,j)),self.tol)

    def angle_change(self,s,j,act):
        h=self.h[j]
        second=B0
        return (self.mu[j]*(pulse_at(s-FIRST-h,P0-h)-pulse_at(s-second,P0+h))+
                act[0]*control_bump(s,I1)+act[1]*control_bump(s,I2))

    def angle(self,s,arm,m=None):
        return arm*theta0(s,arm)+self.angle_change(s,arm,self.act[arm])

