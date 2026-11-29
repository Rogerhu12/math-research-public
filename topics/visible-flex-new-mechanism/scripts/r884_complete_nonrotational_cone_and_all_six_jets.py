"""Full marked ruling map on a cone and all six derivatives of its literal Cartesian position."""
from math import comb, factorial
import numpy as np


def times(a, v):
    return np.asarray(a)[..., None] * v


def radial_branch(radius, start_radius, slope, w):
    if slope == 0:
        raise ValueError("a cylindrical band has a different development")
    sign = np.sign(slope)
    r, r0 = radius / abs(slope), start_radius / abs(slope)
    discriminant = r*r + w*w*(r*r-r0*r0)
    if np.any(discriminant.real <= 0):
        raise ValueError("the selected radial ruling branch has a turning point")
    lam = sign*(r-r0)*(r+r0)/(r0+np.sqrt(discriminant))
    if np.any((r0+sign*lam).real <= 0):
        raise ValueError("the ruling branch crosses the selected polar cut")
    return r, r0, lam


class Oval:
    """Centered finite primitive of the explicit R884 oval, plus its actual derivatives."""
    def __init__(self, d0, slope, height, amplitude, order=12):
        self.d0, self.u, self.height = d0, slope, height
        self.a, self.order = amplitude, order
        if order < 1 or abs(np.real(amplitude)) > .04 or slope != -.75:
            raise ValueError("explicit oval range")
        self.coeff = {}
        for degree in range(order + 1):
            factor=(amplitude/4)**degree/factorial(degree)
            for positive in range(degree+1):
                negative=degree-positive
                m=1+2*(positive-negative)
                self.coeff[m]=self.coeff.get(m,0)+factor*comb(degree,positive)*(-1)**negative

    def controls(self, imaginary_amplitude):
        return Oval(self.d0,self.u,self.height,self.a+1j*imaginary_amplitude,self.order)

    def ruling(self, alpha):
        k=1+self.a*np.cos(2*alpha)
        kp=-2*self.a*np.sin(2*alpha)
        kpp=-4*self.a*np.cos(2*alpha)
        kppp=8*self.a*np.sin(2*alpha)
        f=k*(k*k-self.u**2)
        fp=3*k*k-self.u**2
        w=-self.u*kp/f
        wp=-self.u*(kpp/f-kp**2*fp/f**2)
        wpp=-self.u*(kppp/f-3*kp*kpp*fp/f**2-6*k*kp**3/f**2+2*kp**3*fp**2/f**3)
        return w,wp,wpp

    def trace(self, alpha):
        zero=np.zeros_like(alpha+self.a)
        one=zero+1
        k=1+self.a*np.cos(2*alpha)
        kp=-2*self.a*np.sin(2*alpha)
        kpp=-4*self.a*np.cos(2*alpha)
        theta=alpha+np.pi/2+(self.a/2)*np.sin(2*alpha)
        T=np.stack((np.cos(theta),np.sin(theta),zero),axis=-1)
        n=np.stack((-np.sin(theta),np.cos(theta),zero),axis=-1)
        ez=np.stack((zero,zero,one),axis=-1)
        A=-self.u/k
        Ap=self.u*kp/k**2
        App=self.u*(kpp/k**2-2*kp**2/k**3)
        B=-np.sqrt(1-A*A)
        Bp=-A*Ap/B
        Bpp=-(Ap*Ap+A*App+Bp*Bp)/B
        P=times(A,n)+times(B,ez)
        Pp=times(Ap,n)-times(A*k,T)+times(Bp,ez)
        Ppp=times(App-A*k*k,n)-times(2*Ap*k+A*kp,T)+times(Bpp,ez)
        G=[]
        for derivative in range(3):
            x=zero.copy();y=zero.copy()
            for m,coef in self.coeff.items():
                angle=m*alpha+derivative*np.pi/2
                fac=self.d0*coef*m**(derivative-1)
                x=x+fac*np.cos(angle);y=y+fac*np.sin(angle)
            G.append(np.stack((x,y,zero+(self.height if derivative==0 else 0)),axis=-1))
        return G,(P,Pp,Ppp),(T,times(k,n),times(kp,n)-times(k*k,T))


class FourierPort:
    """Real cosine/sine coefficients (2, modes, ...), in the actual donor's material angle."""
    fields=("position","P","T","c","q")

    def __init__(self, coefficients):
        self.coefficients=coefficients
        for name in self.fields:
            v=np.asarray(coefficients[name])
            if v.ndim!=(3 if name in self.fields[:3] else 2) or v.shape[0]!=2 or v.shape[1]<1:
                raise ValueError("invalid Fourier port array for "+name)
            if (v.ndim==3 and v.shape[-1]!=3) or np.any(v[1,0]!=0) or not np.isfinite(v).all():
                raise ValueError("invalid Cartesian size, constant sine term or nonfinite coefficient")

    def move(self, direction, amount):
        return FourierPort({name:self.coefficients[name]+amount*direction[name] for name in self.fields})

    def angular(self,name,alpha):
        coef=np.asarray(self.coefficients[name])
        m=np.arange(coef.shape[1])
        out=[]
        for j in range(3):
            angle=alpha[...,None]*m+j*np.pi/2
            co=np.cos(angle)*m**j
            si=np.sin(angle)*m**j
            out.append(np.tensordot(co,coef[0],axes=(-1,0))+np.tensordot(si,coef[1],axes=(-1,0)))
        return out

    def ruling(self,alpha):
        c,cp,cpp=self.angular("c",alpha)
        q,qp,qpp=self.angular("q",alpha)
        if np.any(c.real==0):
            raise ValueError("zero signed angular normal derivative")
        w=-q/c
        wp=(-qp-w*cp)/c
        wpp=(-qpp-w*cpp-2*wp*cp)/c
        return w,wp,wpp

    def trace(self,alpha):
        return tuple(self.angular(k,alpha) for k in self.fields[:3])


def marker_inverse(port,radius,phi,d0,u):
    radius,phi=np.broadcast_arrays(np.asarray(radius,dtype=float),np.asarray(phi,dtype=float))
    # A positive whole-domain C/H certificate is required by the caller.
    span=np.pi/(2*abs(u))
    lo,hi=phi-span,phi+span
    for _ in range(54):
        a=(lo+hi)/2
        w=port.ruling(a)[0]
        _,r0,lam=radial_branch(radius,d0,u,w)
        delta=np.arctan2(w*lam,r0+np.sign(u)*lam)
        drift=(a-phi)+delta/abs(u)
        lo=np.where(drift<=0,a,lo)
        hi=np.where(drift>=0,a,hi)
    return (lo+hi)/2,hi-lo


def evaluate_marker(port,alpha,radius,phi,d0,u):
    """Literal first/second derivative of Gamma(alpha)+lambda(P+wT), also for inexact frames."""
    radius,phi,alpha=np.broadcast_arrays(radius,phi,alpha)
    sign=np.sign(u)
    w,wp,wpp=port.ruling(alpha)
    _,_,lam=radial_branch(radius,d0,u,w)
    h=d0+u*(1+w*w)*lam
    c=h+lam*wp
    if np.any(h.real<=0) or np.any(c.real<=0):
        raise ValueError("degenerate radial or angular Jacobian")
    delta=abs(u)*(phi-alpha)
    radial=np.cos(delta); tangential=sign*np.sin(delta)
    x0=(radial,tangential)
    x1=(-radius*tangential,radius*radial)
    xi=(x0,x1)
    ai=[(tt-w*rr)/c for rr,tt in xi]
    li=[rr+lam*u*w*v for (rr,_),v in zip(xi,ai,strict=True)]
    gg,pp,tt=port.trace(alpha)
    g,gp,gpp=gg
    p,pp1,pp2=pp
    t,tp,tpp=tt
    v=p+times(w,t)
    vp=pp1+times(wp,t)+times(w,tp)
    vpp=pp2+times(wpp,t)+times(2*wp,tp)+times(w,tpp)
    fa=gp+times(lam,vp)
    faa=gpp+times(lam,vpp)
    jets=[g+times(lam,v)]
    jets += [times(li[i],v)+times(ai[i],fa) for i in range(2)]
    for i,j in ((0,0),(0,1),(1,1)):
        if (i,j)==(0,0): rr,ss=0.,0.
        elif (i,j)==(0,1): rr,ss=u*x1[0]/radius,u*x1[1]/radius
        else: rr,ss=-radius*u*x0[0],-radius*u*x0[1]
        cross=li[i]*ai[j]+li[j]*ai[i]
        aa=ai[i]*ai[j]
        # The developed X has no lambda-lambda coefficient.
        rr=rr+cross*u*w+aa*u*(d0+lam*(u+2*wp))
        ss=ss-cross*(u+wp)-aa*lam*(wpp-u*u*w)
        aij=(ss-w*rr)/c
        lij=rr+lam*u*w*aij
        jets.append(times(lij,v)+times(aij,fa)+times(cross,vp)+times(aa,faa))
    return np.stack(jets),dict(alpha=alpha,lam=lam,H=h,C=c,ratio=c/h)


def evaluate(port,radius,phi,d0,u):
    alpha,width=marker_inverse(port,radius,phi,d0,u)
    jets,diag=evaluate_marker(port,alpha,radius,phi,d0,u)
    w=port.ruling(alpha)[0]
    r0=d0/abs(u)
    diag["inverse_width"]=width
    diag["inverse_residual"]=(alpha-phi)+np.arctan2(w*diag["lam"],r0+np.sign(u)*diag["lam"])/abs(u)
    return jets,diag


def control(port, displaced, step, diag, radius, phi, d0, u):
    """Analytic implicit angle derivative; displaced is the same trace with an imaginary control step."""
    alpha,lam=diag["alpha"],diag["lam"]
    r0,r=d0/abs(u),np.asarray(radius)/abs(u)
    w=port.ruling(alpha)[0]
    dw=displaced.ruling(alpha)[0].imag/step
    den=np.sign(u)*(r0+np.sign(u)*lam)+w*w*lam
    dl=-w*lam**2*dw/den
    da=-diag["H"]/diag["C"]*((r0+np.sign(u)*lam)*lam*dw+r0*w*dl)/(abs(u)*r*r)
    result,_=evaluate_marker(displaced,alpha+1j*step*da,radius,phi,d0,u)
    return result.imag/step
