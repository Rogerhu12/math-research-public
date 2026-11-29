"""An exactly periodic circle action from two strictly increasing material maps."""
from fractions import Fraction as Q

import numpy as np
from r859_material_two_jets_with_variations import Jet,bernstein,lift,positive_inverse,variable


DELTA = 1/16
ORDERS = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def labels(n,kr,d,ka):
    if any(type(x) is not int for x in (n,kr,d,ka)) or n<8 or min(kr,d)<0 or ka<1:
        raise ValueError('invalid full material action degrees')
    rad = [('radial_action',i,k) for i in range(3,n-3) for k in range(-kr,kr+1)]
    ang = [('angular_action',i,k) for i in range(d+1) for k in range(-ka,ka+1) if k]
    return rad+ang


def trig(x,k):
    if not k:
        return x*0+1
    sn,cs = (abs(k)*x).sincos()
    return sn if k<0 else cs


def cheb(x,n):
    a,b = lift(1.),x
    for _ in range(n):
        a,b = b,2*x*b-a
    return a


class Action:
    def __init__(self,degrees,values,direction=None):
        self.degrees = tuple(degrees)
        self.names = labels(*self.degrees)
        values = np.asarray(values,dtype=float)
        direction = np.zeros_like(values) if direction is None else np.asarray(direction,dtype=float)
        if values.shape!=(len(self.names),) or direction.shape!=values.shape:
            raise ValueError('material action coefficient list does not match the full basis')
        if not np.isfinite(values).all() or not np.isfinite(direction).all():
            raise ValueError('nonfinite material action coefficient')
        self.values = dict(zip(self.names,values,strict=True))
        self.coefficients = {
            name:Jet(coefficients={(0,0,0):v,(0,0,1):d})
            for name,v,d in zip(self.names,values,direction,strict=True) if v!=0 or d!=0
        }

    def radial_controls(self,theta):
        n,kr,_,_ = self.degrees
        harmonics = {k:trig(theta,k) for k in range(-kr,kr+1)}
        positive = []
        # The final middle control is the fixed reference used to scale the others.
        for i in range(3,n-2):
            z = lift(1.)
            for k,m in harmonics.items():
                coef = self.coefficients.get(('radial_action',i,k))
                if coef is not None:
                    z = z+coef*m
            positive.append(z*z+DELTA)
        mean = sum(positive,lift(0.))/len(positive)
        return [lift(1.)]*3+[v/mean for v in positive]+[lift(1.)]*3

    @staticmethod
    def radial_primitive(controls):
        out = [lift(0.)]
        for speed in controls:
            out.append(out[-1]+speed/len(controls))
        # By normalization and the three fixed coefficients at either end, these
        # numbers and every angular/shape derivative are prescribed identically.
        n = len(controls)
        for j in range(4):
            out[j] = lift(j/n)
            out[n-j] = lift(1-j/n)
        return out

    def angular_controls(self,y):
        _,_,d,ka = self.degrees
        T = [cheb(2*y-1,i) for i in range(d+1)]
        weight = 256*(y*(1-y))**4
        def value(k):
            s = lift(0.)
            for i,v in enumerate(T):
                a = self.coefficients.get(('angular_action',i,k))
                if a is not None:
                    s = s+a*v
            return s*weight
        return [(value(k),value(-k)) for k in range(1,ka+1)]

    @staticmethod
    def angle_primitives(modes,theta):
        kmax = len(modes)
        sines = [theta*0]
        cosines = [theta*0+1]
        for k in range(1,2*kmax+1):
            s,c = (k*theta).sincos()
            sines.append(s)
            cosines.append(c)
        def cos_primitive(k):
            return lift(0.) if not k else sines[abs(k)]/abs(k)
        def sin_primitive(k):
            return lift(0.) if not k else (1-cosines[abs(k)])/k
        mean = lift(1+DELTA)
        raw = lift(1.)
        primitive = lift(0.)
        for k,(a,b) in enumerate(modes,1):
            mean = mean+(a*a+b*b)/2
            raw = raw+a*cosines[k]+b*sines[k]
            primitive = primitive+2*(a*cos_primitive(k)+b*sin_primitive(k))
            for j,(c,d) in enumerate(modes,1):
                low,high = cos_primitive(k-j),cos_primitive(k+j)
                primitive = primitive+(a*c+b*d)*low/2+(a*c-b*d)*high/2
                primitive = primitive+a*d*(sin_primitive(j+k)+sin_primitive(j-k))
        return theta+primitive/mean,(raw*raw+DELTA)/mean

    def forward(self,u,phi):
        controls = self.radial_controls(phi)
        y = bernstein(self.radial_primitive(controls),u)
        modes = self.angular_controls(y)
        alpha,R = self.angle_primitives(modes,phi)
        return y,alpha,bernstein(controls,u),R

    @staticmethod
    def scalar_angle_primitive(modes):
        # Holding the already supplied y fixed, collect the exact same real Fourier
        # primitive for bisection. Full jet evaluation is used at the resulting root.
        n = len(modes)
        N = 2*n+1
        c = [0.]*N
        b = [0.]*N
        mean = 1+DELTA
        pairs = [(a.value,v.value) for a,v in modes]
        for k,(a,v) in enumerate(pairs,1):
            mean = mean+(a*a+v*v)/2
            c[k] = c[k]+2*a
            b[k] = b[k]+2*v
            for j,(h,z) in enumerate(pairs,1):
                c[abs(k-j)] = c[abs(k-j)]+(a*h+v*z)*.5
                c[k+j] = c[k+j]+(a*h-v*z)*.5
                b[k+j] = b[k+j]+a*z
                if j!=k:
                    b[abs(j-k)] = b[abs(j-k)]+(a*z if j>k else -a*z)
        def value(theta):
            primitive = 0.
            for k in range(1,N):
                primitive = primitive+(c[k]*np.sin(k*theta)+b[k]*(1-np.cos(k*theta)))/k
            return theta+primitive/mean
        return value

    def inverse(self,y,alpha):
        if not self.coefficients:
            return y,alpha,dict(radial=dict(residual=0.,bracket=0.),
                                angle=dict(residual=0.,bracket=0.))
        modes = self.angular_controls(y)
        lo = 2*np.pi*np.floor(alpha.value/(2*np.pi))
        span = lambda p:self.angle_primitives(modes,p)
        value,ai = positive_inverse(alpha,lo,lo+2*np.pi,
                                     lambda p:span(p)[0],lambda p:span(p)[1],
                                     scalar_primitive=self.scalar_angle_primitive(modes))
        controls = self.radial_controls(value)
        pre = self.radial_primitive(controls)
        numeric = [z.value for z in pre]
        def value_at(x):
            v = numeric
            for _ in range(1,len(numeric)):
                v = [(1-x)*a+x*b for a,b in zip(v[:-1],v[1:],strict=True)]
            return v[0]
        raw,ri = positive_inverse(y,0.,1.,lambda x:bernstein(pre,x),lambda x:bernstein(controls,x),
                                  scalar_primitive=value_at)
        return raw,value,dict(radial=ri,angle=ai)

    def time(self,u,phi,beta):
        u,phi = lift(u),lift(phi)
        if not np.isfinite(beta):
            raise ValueError('invalid phase')
        y,a,_,_ = self.forward(u,phi)
        raw,p,info = self.inverse(y,a+float(beta))
        end = (u.value==0.)|(u.value==1.)
        return u.where(end,raw),(phi+float(beta)).where(end,p),info

    def exact_degree(self):
        n,kr,_,ka = self.degrees
        q = {k:abs(Q.from_float(float(v))) for k,v in self.values.items()}
        delta = Q(1,16)
        weights = [delta+(1+sum(q.get(('radial_action',i,k),0) for k in range(-kr,kr+1)))**2
                   for i in range(3,n-2)]
        yd = min(Q(1),len(weights)*delta/sum(weights))
        mean = 1+delta+sum(sum(v for (kind,i,j),v in q.items()
                                if kind=='angular_action' and j==k)**2
                           for k in range(-ka,ka+1) if k)/2
        R = delta/mean
        return dict(radial_lower=str(yd),angular_lower=str(R),jacobian_lower=str(yd*R),
                    period='2*pi',fixed_boundary_two_jets=True,
                    finite_binary_evaluation_roundoff_certified=False)
