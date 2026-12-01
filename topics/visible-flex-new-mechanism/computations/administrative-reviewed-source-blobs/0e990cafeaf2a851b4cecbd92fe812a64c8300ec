"""The actual circular ground and two lower meridian responses in analytic Chebyshev enclosures."""
from fractions import Fraction as Q
import mpmath as mp
from r935_dyadic_chebyshev_series_and_regular_polar_division import Space
from r935_validated_chebyshev_inverse_of_the_regular_polar_meridian_equation import PolarInverse,Box
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import Ring,cartesian,dfield,add,tensor


def trial(g,fun,degree,dps):
    # Arbitrary precision is used only to choose dyadic trials. The residual verifies each algebraic operation.
    with mp.workdps(dps):
        n=degree+1;angles=[mp.pi*(j+mp.mpf('.5'))/n for j in range(n)]
        val=[fun(mp.cos(x)) for x in angles];co=[]
        for k in range(n):
            v=mp.fsum(v*mp.cos(k*x) for x,v in zip(angles,val))*(1 if k==0 else 2)/n
            co.append(Q(str(mp.nstr(v,dps-4))))
    return g.polynomial(co).nominal()


class Plan:
    def __init__(self,lb,ub,cfg,record):
        self.cfg=cfg;self.record=record;self.B=Box.bounds(lb,ub);self.mid=(lb+ub)/2;self.inv={}
        self.sp=[Space(r,cfg['cap_degree'],cfg['bits']) for r in cfg['radii']]
        if len(self.sp)<13 or any(a.r<=b.r for a,b in zip(self.sp,self.sp[1:])):raise ValueError('decreasing radii required')
        self.rs=[Ring(g) for g in self.sp];g=self.sp[0];z=g.z();self.b=g.scalar(lb,ub)
        U=self.b+(1-self.b)*z*z
        def R(z):
            b=mp.mpf(self.mid.numerator)/self.mid.denominator
            return mp.sqrt(b+(1-b)*z*z)
        a=trial(g,R,cfg['trial_degree'],cfg['dps']);ai=trial(g,lambda z:1/R(z),cfg['trial_degree'],cfg['dps'])
        self.R=U.sqrt(a,ai);self.Ri=self.R.inverse(ai)
        self.Rp=(1-self.b)*z*self.Ri
        self.T=-z*self.R+self.rs[0].S*self.Rp
        self.L=-1+self.rs[0].S*(-2*z*self.Rp*self.Ri+
                    self.rs[0].S*self.b*(1-self.b)*self.Ri*self.Ri*self.Ri*self.Ri)
        self._Ki={}
    def G(self,i):
        g=self.sp[i]
        return [a.shrink(g) for a in (self.R,self.Ri,self.Rp,self.T,self.L)]
    def Ki(self,i):
        if i in self._Ki:return self._Ki[i]
        g=self.sp[i];R,Ri,Rp,T,L=self.G(i);K=self.rs[i].S+T*T
        def value(z):
            b=mp.mpf(self.mid.numerator)/self.mid.denominator;v=mp.sqrt(b+(1-b)*z*z)
            t=-z*v+(1-z*z)*(1-b)*z/v
            return 1/(1-z*z+t*t)
        p=trial(g,value,self.cfg['trial_degree'],self.cfg['dps']);self._Ki[i]=K.inverse(p)
        return self._Ki[i]
    def solve(self,k,i,rhs,center=0):
        key=(k,i)
        if key not in self.inv:
            inv=PolarInverse(self.sp[i],k,self.B,self.cfg['inverse'])
            self.inv[key]=inv
            self.record(dict(k=k,stage=i,attempts=inv.report))
        return self.inv[key].apply(rhs,center)
    def D(self,f,n,i):
        # The input may have originated on an earlier, wider ellipse.
        return self.rs[i].S*f.derivative(self.sp[i])-n*self.rs[i].z*f.shrink(self.sp[i])
    def ground(self):
        A=self.solve(3,0,self.sp[0].scalar(0),1);g=self.sp[1];r=self.rs[1];R,Ri,Rp,T,L=self.G(1)
        a=A.shrink(g);C=(12*r.z*R*a-r.S*(R*A.derivative(g)+8*Rp*a)).scale(Q(1,9))
        return cartesian(r,3,a.scale(Q(1,3)),(r.S*a).scale(Q(2,3)),C),A
    def responses(self,fields,start,P,order,channels=None):
        # All vector fields are smooth on a common material sphere. This is the source of the endpoint cancellations.
        i=start+1;g=self.sp[i];r=self.rs[i]
        rows=[dfield(f,r) for f in fields];E,D,G=tensor(rows,P)
        Rp,invR,der,T,L=self.G(i)
        far=i+2;R2,IV,Rp2,T2,L2=self.G(far)
        end=i+3;ge=self.sp[end];rr=self.rs[end]
        R3,I3,Rp3,T3,L3=self.G(end);z=rr.z;S=rr.S
        ks=getattr(self,'second_order_harmonics',(0,2,4,6,8)) if order==2 else list(range(1,14,2))
        if channels is not None:
            if any(k not in ks for k in channels):
                raise ValueError('requested harmonic is outside this response')
            ks=channels
        result=[]
        for k in ks:
            B=E.component(k,0,-4).scale(Q(1,2));D0=D.component(k,1,-2)
            A=G.component(k,0,0).scale(Q(1,2))*invR
            if k==0:
                # A=s^-1 A0; here the actual horizontal radial displacement is s F.
                F=A.over_S()
                hp=(B.over_S().shrink(ge)-T3*self.D(F,1,end)).over_S()
                f=cartesian(rr,0,F.shrink(ge),None,hp.primitive())
            elif k==1:
                # D0 is the sine coefficient of the covariant mixed source.
                aa=self.D(A,0,i+1)
                num=(self.D(aa,-2,far)-L2*A.shrink(self.sp[far])-
                    IV*(self.D(D0,-1,far)+B.shrink(self.sp[far])))
                f2=num.over_S().over_S()
                fx=f2.primitive();ff=fx.primitive()
                h=R3*(A.derivative(ge)-fx.shrink(ge))-(T3*A.shrink(ge)+D0.shrink(ge)).over_S()
                f=cartesian(rr,1,A.shrink(ge).over_S().scale(Q(1,2)),ff.shrink(ge)-A.shrink(ge).scale(Q(1,2)),h)
            else:
                za=self.D(A,k-1,i+1)
                num=(self.D(za,k-3,far).scale(Q(k,k-1))+k*L2*A.shrink(self.sp[far])-
                     IV*(k*self.D(D0,k-2,far)+k*k*B.shrink(self.sp[far])))
                W=self.solve(k,far,num.over_S().over_S());w=W.shrink(ge)
                E0=A.shrink(ge)
                high=w.scale(Q(k-1,2*k));low=(S*w).scale(Q(k+1,2*k))-E0.scale(Q(1,k-1))
                h=(-(R3*self.D(W,k+1,end)+(k*k-1)*T3*w).scale(Q(1,k*k))
                   +(R3*za.shrink(ge).scale(Q(1,k-1))+T3*E0-D0.shrink(ge)).over_S().scale(Q(1,k)))
                f=cartesian(rr,k,high,low,h)
            result.append(f)
        return add(*result),end
