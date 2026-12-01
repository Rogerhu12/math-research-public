"""Rational enclosures on the true nonlinear horizontal-bearing endpoint, including its moving material labels."""
from fractions import Fraction as Q
from math import atan2,pi,isqrt
from r935_diameters_and_ordered_normal_balls_for_the_whole_scaled_meridian import Body as PolynomialBody
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,F,basis,combine,prange,midpoint_sin_cos,box,SCALE,true_diameter,ceiling_sqrt,squared_lower
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,DEN,ZERO,ONE


def bq(x):return Box.bounds(x.a,x.b)
def mag(x):return Q(x.mag(),DEN)
def trig(x):
    # Taylor at a single dyadic center, followed by a global unit Lipschitz extension.
    l=Q(x.a,DEN);r=Q(x.b,DEN);ctr=(l+r)/2;h=(r-l)/2
    c=Q(1);s=ctr;tc=c;ts=s
    for i in range(1,10):
        tc*=-ctr**2/((2*i-1)*(2*i));ts*=-ctr**2/((2*i)*(2*i+1));c+=tc;s+=ts
    from math import factorial
    e=h+abs(ctr)**20/factorial(20)+abs(ctr)**21/factorial(21)
    return tuple(Box.bounds(max(Q(-1),v-e),min(Q(1),v+e)) for v in (c,s))


def cmul(u,v):return (u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0])
def cmulti(x,y):return (x*y[0],x*y[1])
def cadd(x,y):return tuple(u+v for u,v in zip(x,y))
def iconj(x):return x[0],-x[1]


class Body(PolynomialBody):
    def __init__(self,model,modes,p,fs,third,primitive,blend,remove):
        super().__init__(model,modes,p,fs,third)
        self.blend=F(blend);self.remove=bool(remove);self.t=self.h/self.ell
        self.primitive=combine([F(c) for c in primitive.coef],basis(len(primitive.coef),'C'))
        self.maxk=max(self.maxk,2*self.m)
    def radial(self,l,r):
        poly=super().radial(l,r)
        z=I(l,r);S=1-z.sq();U=self.b+(1-self.b)*z.sq()
        R=U.sqrt();inv=I(1/R.b,1/R.a);s=S.sqrt();m=self.m;k=Q(m*m-1,m)
        A=prange(self.A,l,r);ap=prange(self.Ap,l,r)
        G=-k*A*inv;C=(m*(m+1)*z*R*A-S*(R*ap+(m*m-1)*(1-self.b)*z*inv*A))*Q(1,m*m)
        J=prange(self.primitive,l,r);sm=I(1)
        for _ in range(m):sm*=s
        return poly,list(map(bq,(R,S,s,A,G,C,J,sm))),l==r
    def position(self,rad,angles):
        base,par,point=rad
        P=super().position(base,angles)
        if not self.t or not self.blend:return P
        m=self.m;t=self.t;ell=self.ell;h=self.h;R,S,s,A,G,C,J,sm=par;m1=Q(m-1,m*2);m2=Q(m+1,2*m)
        ang=[tuple(bq(v) for v in a) for a in angles]
        def shifted(k,d):return cmul(ang[abs(k)],trig(k*d)) if k>=0 else iconj(cmul(ang[-k],trig(-k*d)))
        T=t*G*sm
        dh=min(mag(T),Q(1,m))
        dt=Box.bounds(-dh,dh)
        if point:
            l0,r0=-dh,dh
            for _ in range(32):
                c=(l0+r0)/2;v=Box.exact(c)+T*shifted(m,Box.exact(c))[1]
                if v.b<0:l0=c
                else:r0=c
            lo=l0;l0,r0=-dh,dh
            for _ in range(32):
                c=(l0+r0)/2;v=Box.exact(c)+T*shifted(m,Box.exact(c))[1]
                if v.a>0:r0=c
                else:l0=c
            dt=dt.meet(Box.bounds(lo,r0))
        else:
            for _ in range(5):dt=dt.meet(-T*shifted(m,dt)[1])
        zp=shifted(1,dt);pr=shifted(m+1,dt);ne=shifted(1-m,dt)
        xy=cmulti(R*s,cadd(zp,cmulti(t*m*G*sm/2,cadd(cmulti(Q(1,m+1),pr),cmulti(Q(1,1-m),ne)))))
        vxy=cmulti(A*s*sm,cadd(cmulti(m1,ang[m+1]),cmulti(m2,iconj(ang[m-1]))))
        xy=cadd(cmulti(ell,xy),cadd(cmulti(-ell*R*s,ang[1]),cmulti(-h,vxy)))
        hs=t*C*sm*shifted(m,dt)[0]+t*t*(-J/2+(Q(m,4))*G*C*sm*sm*(shifted(2*m,dt)[0]-1))
        ez=ell**2*hs-h*ell*C*sm*ang[m][0]
        if self.remove:
            d1=-G*sm*ang[m][1];d2=-m*G*sm*ang[m][0]*d1
            hh=cmul(cmulti(R*s,ang[1]),(-d1*d1/2,d2))
            cc=cadd(ang[m+1],iconj(ang[m-1]))
            hh=cadd(hh,cmul((ZERO,Q(m,2)*R*G*d1*s*sm),cc))
            vv=-m*C*sm*d1*ang[m][1]-J/2+Q(m,4)*G*C*sm*sm*(ang[2*m][0]-1)
            xy=cadd(xy,cmulti(-h*h/ell,hh));ez-=h*h*vv
        return [box(v.a+self.blend*Q(x.a,DEN),v.b+self.blend*Q(x.b,DEN)) for v,x in zip(P,(*xy,ez))] if self.blend>=0 else [
             box(v.a+self.blend*Q(x.b,DEN),v.b+self.blend*Q(x.a,DEN)) for v,x in zip(P,(*xy,ez))]


def certify(body,turn,C,reg,opt):
    D,ids=true_diameter(body,*opt['diameter_grid']);out=[]
    for comp in reg['components']:
        wt=[F(c) for c in comp['weights']];wt=[c/sum(wt) for c in wt];err=Q(0);x=[];y=[];tags=[]
        for j in comp['indices']:
            v=C.labels[j];z=max(Q(-1),min(Q(1),F(v[2])));p=Q(round(atan2(v[1],v[0])*2**30/(2*pi)),2**30)
            tags.append((str(z),str(p)));xx=body.point(z,p);yy=body.point(z,p-turn)
            for ar,w in ((x,xx),(y,yy)):ar.append([(f.a+f.b)/2 for f in w])
            err=max(err,sum(ceiling_sqrt(sum(((f.b-f.a)/2)**2 for f in w)) for w in (xx,yy)))
        var=squared_lower(x,y,wt,comp['parity']);a=max(Q(0),Q(isqrt(var.numerator*SCALE**2//var.denominator),SCALE)-err)
        out.append(dict(parity=comp['parity'],lower=str(a),tags=tags,weights=list(map(str,wt)),endpoint_error=str(err)))
    return dict(diameter_upper=str(D),diameter_cells=opt['diameter_grid'],active_cells=ids,material_witnesses=out,
                material_ratio_lower=str(min(Q(x['lower']) for x in out)/D))
