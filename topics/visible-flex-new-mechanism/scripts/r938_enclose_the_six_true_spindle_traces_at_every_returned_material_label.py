"""Enclose a true ruled spindle rim in original material labels, including its physical second jet.

The taper estimate used here is proved in R938-one-explicit-taper-update-and-a-marked-planar-
rotation-enclose-the-entire-ruled-spindle-rim.md. Fixed scalars supplied as binary64 numbers
are interpreted as exact dyadics. No stored Cauchy field or approximate material frame is used.
"""
from fractions import Fraction
from functools import lru_cache
import numpy as np
from flint import arb, fmpq


def number(x):
    if isinstance(x, arb):
        return x
    if isinstance(x, (float, np.floating)):
        x = Fraction.from_float(float(x))
    q = Fraction(x)
    return arb(fmpq(q.numerator, q.denominator))


def pad(bound):
    mag = number(bound).upper()
    return (-mag).union(mag)


def magnitude(values):
    return sum(abs(value).upper() ** 2 for value in values).sqrt().upper()


@lru_cache(maxsize=1)
def eccentric_integral_series():
    # sqrt((1-h^2 y)/(1-y)) = sum c_j y^j with 0 <= c_j <= 1.
    # Positivity follows from the derivative. The upper bound follows on
    # multiplying the inverse-square-root series by sqrt(1-h^2 y).
    h2 = Fraction(47, 50) ** 2
    coeff = [Fraction(1)]
    for j in range(64):
        previous = coeff[j-1] if j else 0
        coeff.append(((2*(1+h2)*j+1-h2)*coeff[j]-2*h2*(j-1)*previous)/(2*(j+1)))
    if any(c < 0 or c > 1 for c in coeff):
        raise ArithmeticError('Invalid elliptic integral coefficients')
    return tuple(c/(2*j+1) for j,c in enumerate(coeff))


def eccentric_integral(z):
    y = z*z
    coeff = eccentric_integral_series()
    acc = number(coeff[-1])
    for c in reversed(coeff[:-1]):
        acc = number(c) + y*acc
    az = abs(z).upper()
    if not az < number('.61'):
        raise ValueError('Original spindle no longer inside the series domain')
    order = 2*len(coeff)+1
    return z*acc + pad(az**order/(order*(1-az*az)))


class RuledSpindle:
    def __init__(self, radius, height):
        self.P = number(radius)
        self.H = number(height)
        if isinstance(radius, arb):
            valid = self.P >= number('.43') and self.P <= number('.70')
        else:
            fixed = Fraction.from_float(float(radius)) if isinstance(radius, (float,np.floating)) else Fraction(radius)
            valid = Fraction(43,100) <= fixed <= Fraction(7,10)
        if not valid:
            raise ValueError('True transfer constants require .43 <= P <= .70')
        self.S,self.h = number('.35'),number('.94')
        self.a,self.v = number('.6'),number('.8')
        self.Pb = self.S*self.a
        self.delta = number(Fraction(1, 2**38))
        self.Kmean = 1/(2*self.S**2)
        self.Pstar = self.Pb + self.v*self.delta
        self.vstar = self.v - self.Pb*self.delta*self.Kmean

    def shape_start(self, t):
        s,c = t.sin(),t.cos()
        x = s*s
        xp,xpp = 2*s*c,2*(c*c-s*s)
        xppp = -4*xp
        h2,a2 = self.h**2,self.a**2
        D0,B0 = 1-a2*x,1-h2*a2*x
        D = h2*D0*D0 + self.v**2*(1-h2)*x
        Dx = -2*h2*a2*D0 + self.v**2*(1-h2)
        Dxx = 2*h2*a2**2
        dD,ddD = Dx*xp,Dxx*xp**2+Dx*xpp
        A = self.S*self.h*B0.sqrt()*D0.sqrt()*D0/D
        ld = -h2*a2/(2*B0)-3*a2/(2*D0)-Dx/D
        ldd = -(h2*a2)**2/(2*B0**2)-3*a2**2/(2*D0**2)-Dxx/D+(Dx/D)**2
        Ap,App = A*ld*xp,A*((ld**2+ldd)*xp**2+ld*xpp)
        factor = -self.v*(1-h2)/2
        b = factor*xp/D
        bp = factor*(xpp/D-xp*dD/D**2)
        bpp = factor*(xppp/D-2*xpp*dD/D**2-xp*ddD/D**2+2*xp*dD**2/D**3)
        return A,Ap,App,b,bp,bpp

    def shape_updated(self, alpha):
        A,Ap,App,b,bp,bpp = self.shape_start(alpha)
        g = self.Kmean*A*A+b*b
        gp = 2*(self.Kmean*A*Ap+b*bp)
        dA = b*Ap-A*bp-self.v*A*(g-1)
        db = self.Kmean*A*Ap+b*bp-self.v*b*(1+g)
        dbp = self.Kmean*(Ap*Ap+A*App)+bp*bp+b*bpp-self.v*(bp*(1+g)+b*gp)
        factor = self.delta/self.Pb
        return A+factor*dA,b+factor*db,bp+factor*dbp

    def ruling(self, beta):
        tau = self.P/self.Pstar
        w = (tau*tau-1)/(1+(1+(1+beta*beta)*(tau*tau-1)).sqrt())
        phi = -(beta*w/(1+w)).atan()
        return w,phi

    def inverse(self, u):
        # Iterate only to propose a dyadic alpha. The last radius is certified
        # by the global lower bound .54 on the derivative of the lift.
        x = float(u.mid())
        for _ in range(10):
            a = number(x)
            _,b,_ = self.shape_updated(a)
            _,phi = self.ruling(b)
            x = float((u-phi/self.vstar).mid())
        a = number(x)
        _,b,_ = self.shape_updated(a)
        _,phi = self.ruling(b)
        error = abs(a+phi/self.vstar-u).upper()/number('.54')
        if not error < number('1e-6'):
            raise ArithmeticError('Could not isolate a marked inverse angle')
        # Interval Newton on a certified bracket. The global derivative bracket
        # 1 +- .354/.798 follows from the explicit convex-combination formula.
        for _ in range(5):
            box = a+pad(error)
            _,bi,bpi = self.shape_updated(box)
            w,_ = self.ruling(bi)
            jac = 1 - w*bpi/(self.vstar*(1+(1+bi*bi)*w))
            if not jac > number('.54'):
                raise ArithmeticError('Inversion derivative interval lost positivity')
            _,bm,_ = self.shape_updated(a)
            _,fm = self.ruling(bm)
            update = a-(a+fm/self.vstar-u)/jac
            a = number(float(update.mid()))
            error = abs(update-a).upper()
        return a+pad(error)

    def original(self,t):
        s,c=t.sin(),t.cos()
        z=self.a*s
        d=(1-z*z).sqrt()
        b=(1-(self.h*z)**2).sqrt()
        phi=(self.a*c/self.v).atan()/self.h
        sn,cs=phi.sin(),phi.cos()
        X = [self.S*self.h*d*sn,self.S*eccentric_integral(z),self.H+self.S*self.h*(d*cs-1)]
        Xz=[-self.h*z*sn/d,b/d,-self.h*z*cs/d]
        Xphi=[d*cs,number(0),-d*sn]
        T=[self.v*s*f+c/d**2*g for f,g in zip(Xz,Xphi,strict=True)]
        E=[c*f-self.v*s/d**2*g for f,g in zip(Xz,Xphi,strict=True)]
        N=[b*sn,self.h*z,b*cs]
        return X,T,E,N

    def proxy(self,u):
        t=self.inverse(number(u))
        A,b,bp=self.shape_updated(t)
        w,phi=self.ruling(b)
        sigma=self.Pstar*w/self.vstar
        c,s=phi.cos(),phi.sin()
        X,T,E,N=self.original(t)
        X=[x+self.delta*t+sigma*(t-b*e) for x,t,e in zip(X,T,E,strict=True)]
        Tr=[c*t+s*e for t,e in zip(T,E,strict=True)]
        Er=[-s*t+c*e for t,e in zip(T,E,strict=True)]
        den=A*(1+w*(1+b*b-bp/self.vstar))
        # k times the two components of the normalized principal vector
        # squared: its normalizing factor cancels the numerator 1+b^2 in k.
        radial,angular=b*c+s,c-b*s
        n,m,ell=radial**2/den,radial*angular/den,angular**2/den
        six=(X,[-t for t in Tr],[self.P*e for e in Er],[-n*z for z in N],
             [-self.vstar*e+self.P*m*z for e,z in zip(Er,N,strict=True)],
             [-self.P*self.vstar*t-self.P**2*ell*z for t,z in zip(Tr,N,strict=True)])
        return six,(Er,[-t for t in Tr],N),(n,m,ell)

    def compare(self,labels,nine):
        """Arb upper bounds at every supplied binary64 label of one saved finite rim."""
        u=np.asarray(labels)
        nine=np.asarray(nine)
        if nine.shape!=(3,3,len(u),3) or len(u)==0 or not np.all(np.isfinite(nine)):
            raise ValueError('Invalid saved physical trace array')
        indices=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        transfer=tuple(map(number,('1.5e-11','2.7e-11','1.89e-11','1.6e-9','1.6e-9','1.6e-9')))
        upper=[number(0) for _ in indices]
        where=[None for _ in indices]
        frame_max=number(0)
        frame_index=None
        latitude_max=number(0)
        latitude_index=None
        def unit(vec):
            norm2=sum(v*v for v in vec)
            if not norm2>0:
                raise ArithmeticError('A saved finite rim frame is singular')
            length=norm2.sqrt()
            return [v/length for v in vec]
        for i,angle in enumerate(u):
            six,frame,shape=self.proxy(number(float(angle)))
            t,e=([number(float(v)) for v in nine[a,b,i]] for a,b in ((1,0),(0,1)))
            ei=unit(e)
            skew=sum(w*v for w,v in zip(t,ei,strict=True))
            ti=unit([w-skew*v for w,v in zip(t,ei,strict=True)])
            normal=[ei[(j+1)%3]*ti[(j+2)%3]-ei[(j+2)%3]*ti[(j+1)%3] for j in range(3)]
            f=magnitude([x-y for col,other in zip(frame,(ei,ti,normal),strict=True)
                         for x,y in zip(col,other,strict=True)])+number('4.3e-11')
            if frame_index is None or f.upper()>frame_max:
                frame_max,frame_index=f.upper(),i
            ell=-sum(number(float(v))*n for v,n in zip(nine[0,2,i],normal,strict=True))/sum(v*v for v in e)
            de=abs(ell-shape[2]).upper()+number('1.4e-9')
            if latitude_index is None or de.upper()>latitude_max:
                latitude_max,latitude_index=de.upper(),i
            for k,(row,(a,b)) in enumerate(zip(six,indices,strict=True)):
                e=magnitude([v-number(float(z)) for v,z in zip(row,nine[a,b,i],strict=True)])+transfer[k]
                if where[k] is None or e.upper()>upper[k]:
                    upper[k]=e.upper()
                    where[k]=i
        return dict(order=['X','Xs','Xu','Xss','Xsu','Xuu'],
            exact_donor_minus_saved_euclidean_uppers=[str(x) for x in upper],
            at_label_index=where, labels=len(u), radius=str(self.P), height=str(self.H),
            normalized_frame_operator_upper=str(frame_max),normalized_frame_at_label_index=frame_index,
            positive_dN_angular_curvature_upper_error=str(latitude_max),curvature_at_label_index=latitude_index,
            true_incoming_radius_slope=str(-self.vstar+pad(number('3.6')*self.delta**2)),
            definition='Exact rational analytic spindle and symmetric 2^-38 taper versus the six stored dyadic Cartesian traces at each original stored material angle.')
