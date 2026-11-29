"""Positive C2 speed and C3 Cartesian preparation at the actual registered angles."""
import math
import numpy as np
from scipy.fft import rfft
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0

REAL = np.longdouble


class Septic:
    """Each end has its registered 0/1/2 jet and a shared zero third jet."""
    def __init__(self, knots, three):
        self.knots = np.asarray(knots, dtype=REAL)
        self.data = np.asarray(three, dtype=REAL)
        if (self.data.ndim != 4 or self.data.shape[:2] != (3, len(self.knots))
                or self.data.shape[-1] != 3 or self.data.shape[2] % 2 != 1
                or np.any(np.diff(self.knots) <= 0)):
            raise ValueError('incomplete registered Cartesian control field')
        self.forward = self._powers(self.data, np.diff(self.knots))
        self.backward = self._powers(self.data[:, ::-1], -np.diff(self.knots)[::-1])[:, ::-1]

    @staticmethod
    def _powers(three, gaps):
        y, dy, ddy = three
        h = gaps[:, None, None]
        a, b, c = y[:-1], h * dy[:-1], h*h*ddy[:-1]/2
        # Differences remove a common translation before coefficient formation.
        end = (y[1:] - a) - (b + c)
        slope = h*dy[1:] - b - 2*c
        acceleration = h*h*ddy[1:] - 2*c
        d = 10*end - 4*slope + acceleration/2
        e = -15*end + 7*slope - acceleration
        f = 6*end - 3*slope + acceleration/2
        g = d + 4*e + 10*f  # P5'''(1)/6
        return np.stack((a, b, c, np.zeros_like(a), e + 4*d + g,
                         f - 6*d - 3*g, 4*d + 3*g, -d - g))

    def at(self, t, order):
        t = np.asarray(t, dtype=REAL)
        if t.ndim != 2 or t.shape[1] != self.data.shape[2] or not 0 <= order <= 3:
            raise ValueError('use every true angular label and a registered radial order')
        if np.any(t < self.knots[0]) or np.any(t > self.knots[-1]):
            raise ValueError('radius outside the prepared Cartesian field')
        i = np.clip(np.searchsorted(self.knots, t, side='right') - 1, 0, len(self.knots)-2)
        j = np.broadcast_to(np.arange(t.shape[1]), t.shape)
        left = t - self.knots[i]
        right = self.knots[i+1] - t
        h = self.knots[i+1] - self.knots[i]
        near_left = left <= right
        x = np.where(near_left, left, right) / h
        scale = np.where(near_left, h, -h) ** order
        answer = np.zeros(t.shape + (3,), dtype=REAL)
        for k in range(7, order-1, -1):
            factor = math.prod(range(k-order+1, k+1))
            val = np.where(near_left[..., None], self.forward[k, i, j], self.backward[k, i, j])
            answer = answer*x[..., None] + factor*val
        return answer / scale[..., None]


def bump(t, order):
    # Evaluate near the nearer endpoint, including its exact 0..3 zero trace.
    width = REAL(T0)*3/4
    u = (np.asarray(t, dtype=REAL) - REAL(T0)/8) / width
    x = np.minimum(u, 1-u)
    a = np.array([0, 0, 0, 0, 256, -1024, 1536, -1024, 256], dtype=REAL)
    for _ in range(order):
        a = a[1:]*np.arange(1, len(a))
    value = np.polynomial.polynomial.polyval(np.clip(x, 0, REAL('.5')), a)
    return np.where((u > 0) & (u < 1), value / np.where(u <= REAL('.5'), width, -width)**order, 0)


def smooth(u):
    # S(1-u)=1-S(u) preserves small endpoint tails in the nearer coordinates.
    x = np.minimum(u, 1-u)
    s = x**3*(10+x*(-15+6*x))
    return np.where(u <= REAL('.5'), s, 1-s)


def smooth_prime(u):
    return 30*(u*(1-u))**2


def smooth_second(u):
    return 60*u*(1-u)*(1-2*u)


def primitive_smooth(u):
    x = np.minimum(u, 1-u)
    q = x**4*(REAL('2.5')+x*(-3+x))
    return np.where(u <= REAL('.5'), q, u-REAL('.5')+q)


def cumulative(nodes, values):
    return np.concatenate((np.zeros_like(values[:1]), np.cumsum(
        np.diff(nodes)[:, None]*(values[:-1]+values[1:])/2, axis=0)))


def angular_coeff(data):
    return rfft(np.asarray(data, dtype=REAL), axis=2) / data.shape[2]


class Clock:
    def __init__(self, nodes, speeds, mass):
        self.s = np.asarray(nodes, dtype=REAL)
        self.speed = np.asarray(speeds, dtype=REAL)
        self.mass = np.asarray(mass, dtype=REAL)
        if np.any(self.speed <= 0) or np.any(np.diff(self.s) <= 0) or np.any(np.diff(self.mass) <= 0):
            raise ValueError('positive complete speed and target mass required')
        self.cum = cumulative(self.s, self.speed)
        self.i = np.stack([np.clip(np.searchsorted(self.cum[:, j],self.mass,side='right')-1,
                                   0, len(self.s)-2) for j in range(self.speed.shape[1])], axis=1)
        self.j = np.broadcast_to(np.arange(self.speed.shape[1]), self.i.shape)
        self.h = self.s[self.i+1]-self.s[self.i]
        self.a = self.speed[self.i,self.j]
        self.delta = self.speed[self.i+1,self.j]-self.a
        remaining = self.mass[:,None]-self.cum[self.i,self.j]
        left = np.zeros_like(remaining)
        right = np.ones_like(remaining)
        for _ in range(np.finfo(REAL).nmant+4):
            u = (left+right)/2
            below = self.h*(self.a*u+self.delta*primitive_smooth(u)) < remaining
            left = np.where(below,u,left)
            right = np.where(below,right,u)
        self.u = (left+right)/2
        self.u = np.where(remaining == 0, 0, self.u)
        self.u = np.where(self.mass[:,None] == self.cum[self.i+1,self.j], 1, self.u)
        self.u[0] = 0
        self.u[-1] = 1
        self.T = self.s[self.i]+self.h*self.u
        self.T[[0,-1]] = self.s[[0,-1],None]
        self.value = self.a+self.delta*smooth(self.u)
        self.grad = self.delta*smooth_prime(self.u)/self.h
        self.second = self.delta*smooth_second(self.u)/self.h**2
        self.mass_residual = self.cum[self.i,self.j]+self.h*(
            self.a*self.u+self.delta*primitive_smooth(self.u))-self.mass[:,None]

    def differential(self, dv, dmass):
        da = dv[self.i,self.j]
        dd = dv[self.i+1,self.j]-da
        dcum = cumulative(self.s, dv)
        dt = (dmass[:,None]-dcum[self.i,self.j]-self.h*(
            da*self.u+dd*primitive_smooth(self.u)))/self.value
        dt[[0,-1]] = 0
        dvalue = da+dd*smooth(self.u)+self.grad*dt
        dgrad = dd*smooth_prime(self.u)/self.h+self.second*dt
        return dt,dvalue,dgrad


class Preparation:
    """One finite control-ring branch; the exported field uses fixed-label quintics."""
    def __init__(self,t,raw_t,three,m,md,ell,cut,minimum_horizontal=1.e-10):
        self.t = np.asarray(t,dtype=REAL)
        self.raw_t = np.asarray(raw_t,dtype=REAL)
        self.m,self.md,self.ell = (np.asarray(a,dtype=REAL) for a in (m,md,ell))
        if (self.t[0] != 0 or self.t[-1] != 1 or self.raw_t[0] != 0 or self.raw_t[-1] != 1
                or not T0 < cut < 1 or not np.any(self.t == cut)
                or self.ell.shape != self.t.shape or self.ell[0] != 0 or np.any(self.m<=0)):
            raise ValueError('invalid full prepared field, original tail, or true target')
        self.zero = (self.t==0)|(self.t>=cut)
        self.src = Septic(t,three)
        self.phi_count = self.src.data.shape[2]
        self.labels = np.broadcast_to(self.raw_t[:,None], (len(self.raw_t),self.phi_count))
        self.vel = self.src.at(self.labels,1)
        self.chi = bump(self.raw_t,1)[:,None]
        self.L = self.ell[-1]
        self.horizontal = np.hypot(self.vel[:,:,0], self.vel[:,:,1])
        self.initial = cumulative(self.raw_t, self.speeds(np.zeros(self.phi_count, dtype=REAL))[0])[-1]-self.L
        self.reason = ''
        if np.min(self.horizontal)<=minimum_horizontal or np.any(self.initial>=0) or not np.any(self.chi):
            self.reason='one or more positive-root control labels lack a strict branch margin'
            return
        low = np.zeros(self.phi_count, dtype=REAL)
        high = np.ones_like(low)
        for _ in range(40):
            bad=cumulative(self.raw_t,self.speeds(high)[0])[-1] <= self.L
            if not bad.any():break
            high[bad]*=2
        else:
            self.reason='could not enclose every actual positive root'
            return
        for _ in range(np.finfo(REAL).nmant+4):
            a=(low+high)/2
            below=cumulative(self.raw_t,self.speeds(a)[0])[-1] < self.L
            low=np.where(below,a,low);high=np.where(below,high,a)
        self.a=(low+high)/2
        self.raw_speed,z=self.speeds(self.a)
        self.n=self.vel.copy();self.n[:,:,2]=z
        self.n/=self.raw_speed[:,:,None]
        self.slope=cumulative(self.raw_t,self.n[:,:,2]*self.chi)[-1]
        if np.any(self.slope<=0):
            self.reason='a positive root did not have a positive finite derivative'
            return
        self.total=cumulative(self.raw_t,self.raw_speed)[-1]
        self.scale=self.L/self.total
        self.clock=Clock(self.raw_t,self.raw_speed*self.scale,self.ell)
        self.r=self.m[:,None]/self.clock.value
        self.rr=(self.md[:,None]-self.clock.grad*self.r**2)/self.clock.value
        self.hero=[]
        for order in range(4):
            value=self.src.at(self.clock.T,order)
            value[:,:,2]+=self.a*bump(self.clock.T,order)
            self.hero.append(value)

    def speeds(self,a):
        z=self.vel[:,:,2]+self.chi*a
        return np.hypot(self.horizontal,z), z

    @property
    def branch(self):
        return 'full_raw_Cartesian_branch' if self.reason else 'represented_C3_preparation_positive_C2_speed'

    def state(self):
        if self.reason:
            delta=np.zeros_like(self.src.data)
            extra=dict(reason=self.reason)
        else:
            f,z,zz,_=self.hero
            r,rr=self.r[:,:,None],self.rr[:,:,None]
            delta=np.stack((f,z*r,zz*r*r+z*rr))-self.src.data
            extra=dict(height_nodes=self.a,actual_height_root_slope=self.slope,
                       original_root_error=self.total-self.L,finite_clock_r=self.r,
                       finite_clock_rr=self.rr,normalized_inverse_mass_error=self.clock.mass_residual,
                       unpinned_hard_jet_change=delta[:,[0,-1]].copy())
            delta[:,self.zero]=0
        return dict(branch=self.branch,control_t=np.asarray(self.t,float),coeff=angular_coeff(delta),
                    initial_length_error=self.initial,minimum_sampled_horizontal_speed=float(self.horizontal.min()),**extra)

    def derivative(self,three,m,md,ell):
        dsrc=Septic(self.t,three)
        if self.reason:
            return dict(coeff=angular_coeff(np.zeros_like(dsrc.data)),branch=self.branch)
        unbumped=dsrc.at(self.labels,1)
        dv=np.sum(self.n*unbumped,axis=2)
        da=(ell[-1]-cumulative(self.raw_t,dv)[-1])/self.slope
        dv+=self.n[:,:,2]*self.chi*da
        dscale=(ell[-1]-self.scale*cumulative(self.raw_t,dv)[-1])/self.total
        dt,dv,dg=self.clock.differential(self.scale*dv+dscale*self.raw_speed,ell)
        dr=(m[:,None]-self.r*dv)/self.clock.value
        drr=(md[:,None]-dg*self.r**2-2*self.clock.grad*self.r*dr-self.rr*dv)/self.clock.value
        delta=[]
        for j in range(3):
            value=dsrc.at(self.clock.T,j)
            value[:,:,2]+=da*bump(self.clock.T,j)
            delta.append(value+self.hero[j+1]*dt[...,None])
        f,z,zz=delta
        r,rr=self.r[:,:,None],self.rr[:,:,None]
        cr,crr=dr[:,:,None],drr[:,:,None]
        dcontrols=np.stack((f,z*r+self.hero[1]*cr,
            zz*r*r+2*self.hero[2]*r*cr+z*rr+self.hero[1]*crr))-dsrc.data
        dcontrols[:,self.zero]=0
        return dict(coeff=angular_coeff(dcontrols),branch=self.branch,dheight=da,dtotal=np.asarray(ell[-1],dtype=REAL))


def payload(prep):
    """All expensive prepared values survive process restarts, including the two-sided cell powers."""
    def data(obj, skip=()):
        return {k: np.asarray(v) if isinstance(v,np.generic) else v for k,v in vars(obj).items() if k not in skip}
    result=dict(preparation=data(prep,('src','clock')),source=data(prep.src))
    if not prep.reason:result['clock']=data(prep.clock)
    return result


def restored(state):
    obj=Preparation.__new__(Preparation)
    vars(obj).update(state['preparation'])
    obj.src=Septic.__new__(Septic);vars(obj.src).update(state['source'])
    if not obj.reason:
        obj.clock=Clock.__new__(Clock);vars(obj.clock).update(state['clock'])
    return obj
