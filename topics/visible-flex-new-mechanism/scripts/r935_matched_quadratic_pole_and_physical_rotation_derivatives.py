"""A matched twofold quadratic polar tail and physical derivative checks.

The profile, load amplitudes and secondary eigenvalues stay frozen. The
twofold exterior source uses north-regular primary waves on the same analytic
profile; a onefold Green identity checks the cubic rate independently of the
horizontal translation gauge. Remaining polar channels are reported as such.
"""
from fractions import Fraction
from math import comb
from types import SimpleNamespace

import numpy as np
from scipy.fft import dct, dst
from scipy.integrate import cumulative_simpson, solve_ivp

from r935_longdouble_refined_meridian_and_rotation_fields import (
    LD, LongDoubleRefinedGrid, RefinedAction, _fraction, _json_numbers,
)


class PoleGreenGrid(LongDoubleRefinedGrid):
    def __init__(self, old, cfg, count, length):
        a=Fraction(old["profile_a"])
        b,d=(sum(map(Fraction,r))/2 for r in old["static_proof"]["rectangle"])
        self._radius_poly=tuple(map(_fraction,(b,1-b+a-d,3*d-a,-2*d)))
        super().__init__(old,cfg,count,length)

    def set(self, coefficients):
        super().set(coefficients)
        self._polar_coeff=np.asarray(coefficients,dtype=LD).copy()
        self._jost_cache={}

    def shape_at(self, x):
        x=np.asarray(x,dtype=LD)
        z=np.tanh(x)
        u=1/np.cosh(x)
        s=u*u
        t=z*z
        p0,p1,p2,p3=self._radius_poly
        val=((p3*t+p2)*t+p1)*t+p0
        pt=(3*p3*t+2*p2)*t+p1
        ptt=6*p3*t+2*p2
        tx,txx=2*z*s,2*s*(1-3*t)
        log0=np.log(val)/2
        l=pt*tx/(2*val)
        l2=(ptt*tx*tx+pt*txx)/(2*val)-2*l*l
        w=2*t-1
        zero=np.zeros_like(t)
        one=np.ones_like(t)
        prev,curr=(zero,zero,zero),(one,zero,zero)
        for i,c in enumerate(self._polar_coeff):
            T,Tw,Tww=curr
            ht=-T+2*s*Tw
            htt=-4*Tw+4*s*Tww
            h=c/((1+i)**2)
            log0=log0+h*s*T
            l=l+h*ht*tx
            l2=l2+h*(htt*tx*tx+ht*txx)
            nxt=(w,one,zero) if i==0 else (2*w*T-prev[0],2*T+2*w*Tw-prev[1],
                                            4*Tw+2*w*Tww-prev[2])
            prev,curr=curr,nxt
        V=np.exp(log0)
        p=l2+l*l
        rho=u*V
        rhox=rho*(l-z)
        rxx=rho*(p-2*z*l+2*z*z-1)
        return SimpleNamespace(z=z,u=u,V=V,l=l,potential=p,rho=rho,rhox=rhox,rxx=rxx)

    def jost(self,j,lam):
        key=j,float(lam)
        if key in self._jost_cache:
            return self._jost_cache[key]
        nu=np.sqrt(LD(j*j)-LD(lam))
        far=max(float(self.length)+12.,23.)
        sfar=LD(1)/np.cosh(LD(far))**2
        _,p1,p2,p3=self._radius_poly
        gs0=-(p1+2*p2+3*p3)/2+sum(c/((1+i)**2) for i,c in enumerate(self._polar_coeff))
        pcoef=4*gs0
        # y=u^nu v, v=1+a u^2+O(u^4) at the tip. Backward evolution
        # suppresses the growing numerical solution of the v' equation.
        a=(nu*(nu+1)-(j*j-1)*pcoef)/(4*(nu+1))
        initial=[float(1+a*sfar),float(-2*np.tanh(LD(far))*sfar*a)]
        def fun(x,Y):
            g=self.shape_at(x)
            return [Y[1],float(2*nu*g.z*Y[1]+(nu*(nu+1)*g.u**2-(j*j-1)*g.potential)*Y[0])]
        sol=solve_ivp(fun,(far,1.75),initial,method="DOP853",dense_output=True,
                      rtol=1.e-13,atol=3.e-15)
        if not sol.success:
            raise ArithmeticError("polar regular ODE failed: "+sol.message)
        def evaluate(x):
            xx=np.asarray(x,dtype=LD)
            v,vx=np.asarray(sol.sol(np.asarray(xx,dtype=float)),dtype=LD)
            g=self.shape_at(xx)
            power=g.u**nu
            return power*v, power*(vx-nu*g.z*v)
        self._jost_cache[key]=evaluate
        return evaluate

    def even_integral(self, f):
        # On midpoint nodes this is the integral from zero of the complete
        # cosine-II interpolant (its constant is integrated separately).
        coeff=dct(np.asarray(f,dtype=LD),type=2,norm="ortho")
        om=np.arange(1,self.n,dtype=LD)*np.arccos(LD(-1))/LD(self.length)
        sine=np.zeros_like(coeff)
        sine[:-1]=coeff[1:]/om
        return coeff[0]*self.x/np.sqrt(LD(self.n))+dst(sine,type=3,norm="ortho")

    def endpoint_derivative(self,v):
        coeff=dct(np.asarray(v,dtype=LD),type=4,norm="ortho")
        signs=np.ones(self.n,dtype=LD)
        signs[1::2]=-1
        return -np.sqrt(LD(2)/self.n)*np.sum(signs*self.frequency*coeff,dtype=LD)


class PoleGreenAction(RefinedAction):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self._tail_cache=None
        self._matching_strain=None
        self._physical_rate=False
        self._tail_records={"twofold_calls":0,"primary_overlap":{},
                            "method":"matched quadratic m=2 and translation-invariant cubic m=1",
                            "exterior_quadrature_extent":8,"jost_ode":"binary64 DOP853; first Frobenius correction at max(L+12,23)",
                            "scope":"numerical exterior matching of this quadratic channel; other polar modes are not enclosed"}

    def _polar_first(self,j,x):
        g=self.g
        lam=g.mode(j,self.indices[j])[0]
        jost=g.jost(j,lam)
        mask=(g.x>=2.)&(g.x<=3.25)
        if j not in self._tail_records["primary_overlap"]:
            jj,jx=jost(g.x[mask])
            den=np.sum(jj*jj,dtype=LD)
            amp=np.sum(jj*self.y[j][mask],dtype=LD)/den
            mismatch=self.y[j][mask]-amp*jj
            dm=self.ys[j][mask]-amp*jx
            self._tail_records["primary_overlap"][j]=dict(amplitude=float(amp),
                relative_l2=float(np.sqrt(np.sum(mismatch*mismatch)/
                                          np.sum(self.y[j][mask]**2))),
                derivative_relative_l2=float(np.sqrt(np.sum(dm*dm)/
                                           max(LD("1e-100"),np.sum(self.ys[j][mask]**2)))))
        amp=LD(self._tail_records["primary_overlap"][j]["amplitude"])
        y,yx=jost(x)
        y,yx=amp*y,amp*yx
        t=g.shape_at(x)
        yxx=(j*j-(j*j-1)*t.potential-lam)*y
        a=t.u*y
        ax=t.u*(yx-t.z*y)
        axx=t.u*(yxx-2*t.z*yx+(2*t.z*t.z-1)*y)
        b,bx,bxx=-a/j,-ax/j,-axx/j
        c=(t.rho*bx-t.rhox*(j*a+b))/(j*t.u**2)
        cx=-t.rhox*ax/t.u**2+t.V*lam*y/(j*j)
        cxx=(-t.rxx*ax-t.rhox*axx-2*t.z*t.rhox*ax)/t.u**2
        cxx+=t.V*lam*(t.l*y+yx)/(j*j)
        return self._harmonic(j,(a,b,c),(ax,bx,cx),(axx,bxx,cxx))

    def _tail_data(self):
        if self._tail_cache is not None:
            return self._tail_cache
        g=self.g
        L=LD(g.length)
        regular=g.jost(2,0.)
        gL,gxL=regular(L)
        logder=gxL/gL
        seed=np.cosh(2*g.x)/np.cosh(2*L)
        lift0=g.solve_regular(2,3*g.potential*seed)
        h=seed+lift0
        hx=2*np.sinh(2*g.x)/np.cosh(2*L)+g.derivative(lift0,1)
        end=2*np.tanh(2*L)+g.endpoint_derivative(lift0)
        # The two quadratures overlap the same true analytic exterior.
        # Their difference and the last two units of xi expose truncation.
        tails=[]
        for order in (28,44):
            xx,ww=np.polynomial.legendre.leggauss(order)
            x=L+LD(4)*(xx.astype(LD)+1)
            nodes={j:self._polar_first(j,x) for j in (3,13)}
            kernel=regular(x)[0]/gL
            tails.append((x,LD(4)*ww.astype(LD)*kernel,nodes,g.shape_at(x)))
        self._tail_cache=h,hx,end-logder,logder,tails
        return self._tail_cache

    def _amplitudes(self,field):
        # The circular derivatives of the two primary angular modes are
        # orthogonal on every full material-angle row. Read the coefficients
        # where each testing field is largest, away from polar cancellation.
        coeff=[]
        for j in (3,13):
            base=self.first[j][:2]
            sizes=np.sum(base*base,axis=(0,2,3),dtype=LD)
            r=int(np.argmax(sizes))
            coeff.append(np.sum(base[:,r]*field[:2,r],dtype=LD)/sizes[r])
        return coeff

    def _tail_rhs(self,T,tails):
        ac,bc=self._amplitudes(T.left),self._amplitudes(T.right)
        values,ends=[],[]
        for x,weights,basis,g in tails:
            left=ac[0]*basis[3]+ac[1]*basis[13]
            right=bc[0]*basis[3]+bc[1]*basis[13]
            tmp=self.strain(left,right,T.tensor,T.pure)
            E,J,G=self._parts(tmp,2)
            rates,_=self._source_derivatives(tmp,False)
            jx=self._angular_projection(rates[1],2,sine=True)
            rhs=(E+(g.potential-1)*G+jx+2*g.z*J)/(g.V*g.u**2)
            values.append(np.sum(weights*rhs,dtype=LD))
            ends.append(np.sum(np.abs((weights*rhs)[x>LD(self.g.length)+6]),dtype=LD))
        return values[1],dict(gauss28=float(values[0]),gauss44=float(values[1]),
                              gauss_difference=float(values[1]-values[0]),
                              last_two_units_absolute=float(ends[1]))

    def second(self,T):
        previous=getattr(self,"_matching_strain",None)
        self._matching_strain=T
        try:
            return super().second(T)
        finally:
            self._matching_strain=previous

    def _mode(self,j,beta,rhs,residual,e,ex,jmix,G,gx,second=None):
        base=super()._mode(j,beta,rhs,residual,e,ex,jmix,G,gx,second)
        if j==2 and second is not None and self._matching_strain is not None:
            g=self.g
            h,hx,divisor,logder,tails=self._tail_data()
            target,stats=self._tail_rhs(self._matching_strain,tails)
            old_slope=g.endpoint_derivative(beta)
            amplitude=(target-old_slope)/divisor
            hy=amplitude*h
            hxy=amplitude*hx
            hxx=(4-3*g.potential)*hy
            b=g.u*hy
            bx=g.u*(hxy-g.z*hy)
            bxx=g.u*(hxx-2*g.z*hxy+(2*g.z*g.z-1)*hy)
            a,ax,axx=-2*b,-2*bx,-2*bxx
            c=(g.rho*bx-g.rhox*(2*a+b))/(2*g.u**2)
            cx=-g.rhox*ax/g.u**2
            cxx=(-self.rho_xx*ax-g.rhox*axx-2*g.z*g.rhox*ax)/g.u**2
            base+=self._harmonic(2,(a,b,c),(ax,bx,cx),(axx,bxx,cxx))
            stats.update(regular_log_slope=float(logder),dirichlet_slope=float(old_slope),
                         robin_divisor=float(divisor),matched_beta_at_L=float(amplitude),
                         closure_after_update=float(old_slope+divisor*amplitude-target))
            self._tail_records["twofold_calls"]+=1
            self._tail_records["last_quadratic_twofold"]=stats
        if j==1 and second is None and getattr(self,"_record_cubic",False):
            g=self.g
            I=g.even_integral(rhs/g.u)
            bx=-g.u**2*I
            old=g.u*(g.derivative(beta,1)-g.z*beta)
            delta=bx-old
            # Adding any constant to b and subtracting it from a changes only
            # a rigid horizontal translation. Choose its value at the final
            # sampled row. The full angular derivative is gauge independent.
            db=np.asarray(cumulative_simpson(np.asarray(delta,dtype=float),
                          x=np.asarray(g.x,dtype=float),initial=0.),dtype=LD)
            db-=db[-1]
            dc=g.rho*delta/g.u**2
            dcx=g.rhox*delta/g.u**2
            base+=self._harmonic(1,(-db,db,dc),(-delta,delta,dcx))
            self._regular_position+=self._cart_position(1,-db,db,dc)
            self._tail_records["cubic_onefold_green"]=dict(
                max_rate_change=float(np.max(np.abs(delta))),
                max_scaled_rate_change=float(np.max(np.abs(delta/g.u**2))),
                compact_scaled_change=float(np.max(np.abs((delta/g.u**2)[g.x<=4]))),
                last_integral=float(I[-1]))
        return base

    def radial(self,a,parity):
        spectral=super().radial(a,parity)
        if not getattr(self,"_physical_rate",False):
            return spectral
        # The finite DCT-IV even extension imposes value zero at L; its
        # odd partner imposes slope zero there. A physical position/rotation
        # need satisfy neither artificial condition. On the terminal collar
        # differentiate the actual samples by a degree-eight local polynomial,
        # then blend back to the same spectral derivative on the interior.
        g=self.g
        out=spectral.copy()
        width=9
        weights=np.array([(-1)**i*comb(width-1,i) for i in range(width)],dtype=LD)
        for row in np.flatnonzero(g.x>LD(g.length)-2):
            start=min(max(0,row-width//2),g.n-width)
            k=row-start
            w=np.zeros(width,dtype=LD)
            for j in range(width):
                if j!=k:
                    w[j]=weights[j]/(weights[k]*(k-j))
            w[k]=-np.sum(w,dtype=LD)
            # Subtract the value before differentiating to annihilate a
            # constant translation or axial pole rotation to machine precision.
            local=np.tensordot(w,(a[start:start+width]-a[row]),axes=(0,0))/g.dx
            t=min(LD(1),g.x[row]-(LD(g.length)-2))
            mix=t*t*(3-2*t)
            out[row]=(1-mix)*spectral[row]+mix*local
        return out

    def _position_derivatives(self,position):
        old=self._physical_rate
        self._physical_rate=True
        try:
            return super()._position_derivatives(position)
        finally:
            self._physical_rate=old

    def _action_reading(self,reference,w):
        old=self._physical_rate
        self._physical_rate=False
        try:
            actions,defect=super()._action_reading(reference,w)
            self._tail_records["same_fields_with_endpoint_dct"]=dict(actions=actions,rotation_equation_defect=defect)
            self._physical_rate=True
            return super()._action_reading(reference,w)
        finally:
            self._physical_rate=old

    def value(self,x,q,extra):
        out=super().value(x,q,extra)
        out["polar_green"]=_json_numbers(self._tail_records)
        return out
