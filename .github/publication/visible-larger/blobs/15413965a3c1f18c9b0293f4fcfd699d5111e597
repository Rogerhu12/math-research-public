"""One common position for the R895 positive packet, arclength and periodic spatial skew."""
import numpy as np
from fractions import Fraction as F
from functools import lru_cache
from math import comb
import positive_macro_director as original
import positive_polynomial_longitude_profile as fixed

TAU=original.TAU
WB=float(fixed.WB);EPS=original.EPS
WIDTH=(.025,.06,WB+EPS)
P0,Z0=original.P0,original.Z0


def profile(x,kind):
    if kind==2:return fixed.broad(x)
    return original.marker(x,WIDTH[kind],(1.e-6,2.e-6)[kind])


def latitude(x,kind):
    change,f1,f2=profile(x,kind);f=original.BASE+change;z=1+f*f
    return np.arctan(f),f1/z,f2/z-2*f*f1*f1/z**2


def actual_latitude(t,alpha):
    s=np.mod(t,TAU);f=original.BASE+0*s;d=0*s;dd=0*s
    for kind,c in enumerate((.055,.18,1.98+2.57*alpha)):
        x=(s-c+np.pi)%TAU-np.pi
        v,a,b=profile(x,kind);f+=v;d+=a;dd+=b
    den=1+f*f
    return np.arctan(f),d/den,dd/den-2*f*d*d/den**2


def basis_values(t,order):
    # One set of common endpoint coordinates defines all three jets.
    u=1-t
    if order==0:return u**3*(1+3*t+6*t*t),u**3*t*(1+3*t),.5*u**3*t*t
    if order==1:return -30*t*t*u*u,u*u*(1+2*t-15*t*t),t*u*u*(1-2.5*t)
    return -60*t*u*(1-2*t),t*u*(-36+60*t),u*(1-8*t+10*t*t)


class Primitive:
    def __init__(self,nodes,y,v,a):
        self.nodes=nodes;self.y=y;self.v=v;self.a=a
    def __call__(self,x,nu=0):
        i=np.clip(np.searchsorted(self.nodes,x,side="right")-1,0,len(self.nodes)-2)
        h=self.nodes[i+1]-self.nodes[i];t=(x-self.nodes[i])/h
        z=basis_values(t,nu);q=basis_values(1-t,nu);sign=(-1)**nu
        # Remove the common constant before adding the displacement basis.
        y=(self.y[i] if nu==0 else np.zeros_like(self.y[i]))
        h=h[...,None];dyp=self.y[i+1]-self.y[i]
        y=y+sign*q[0][...,None]*dyp/h**nu
        y=y+h**(1-nu)*(z[1][...,None]*self.v[i]-sign*q[1][...,None]*self.v[i+1])
        return y+h**(2-nu)*(z[2][...,None]*self.a[i]+sign*q[2][...,None]*self.a[i+1])
    def derivative(self,n=1):
        return lambda x:self(x,n)
    def speed_control_min(self):
        h=np.diff(self.nodes);vel=self.v[:,0];acc=self.a[:,0];dy=np.diff(self.y[:,0])
        return float(np.min(np.stack((vel[:-1],vel[:-1]+h*acc[:-1]/4,
            5*dy/h-2*(vel[:-1]+vel[1:])+h*(acc[1:]-acc[:-1])/4,
            vel[1:]-h*acc[1:]/4,vel[1:]))))





def integrated(nodes,data):
    vals,slopes=data(nodes)
    half=np.diff(nodes)/2
    samples=(nodes[1:]+nodes[:-1])[:,None]/2+half[:,None]*original.GX
    f,_=data(samples)
    increments=half[:,None]*np.einsum("ijc,j->ic",f,original.GW)
    primitive=np.vstack((np.zeros(f.shape[-1]),np.cumsum(increments,axis=0)))
    poly=Primitive(nodes,primitive,vals,slopes)
    return poly,primitive[-1]


def unit_derivatives(t,b,bp,bpp):
    c,z=np.cos(b),np.sin(b)
    er=np.stack((np.cos(t),np.sin(t),0*t),axis=-1)
    et=np.stack((-np.sin(t),np.cos(t),0*t),axis=-1)
    ez=np.zeros_like(er);ez[...,2]=1.
    u=c[...,None]*er+z[...,None]*ez
    B=-z[...,None]*er+c[...,None]*ez
    ut=c[...,None]*et+bp[...,None]*B
    utt=(-c[...,None]*er-2*(z*bp)[...,None]*et
         +bpp[...,None]*B-(bp*bp)[...,None]*u)
    return u,ut,utt


class Piece:
    def __init__(self,kind,n):
        self.h=w=WIDTH[kind]
        nodes=np.unique(np.r_[np.linspace(-w,w,n+1),
                [-WB+EPS,WB-EPS] if kind==2 else []])
        def data(x):
            b,bp,bpp=latitude(x,kind)
            c,z=np.cos(b),np.sin(b);cp=-z*bp;zp=c*bp
            v=np.hypot(c,bp);vp=(c*cp+bp*bpp)/v;rot=np.exp(1j*x)
            a=(c*v-P0**2)*rot;da=(cp*v+c*vp)*rot+1j*a
            p=(-c*z+P0*Z0-1j*bp)*rot
            dp=(-cp*z-c*zp-1j*bpp)*rot+1j*p
            return (np.stack((v-P0,z*v-Z0*P0,c*c-P0**2,
                              a.real,a.imag,p.real,p.imag),axis=-1),
                    np.stack((vp,zp*v+z*vp,2*c*cp,da.real,da.imag,dp.real,dp.imag),axis=-1))
        self.poly,self.total=integrated(nodes,data)
        # This clamped mathematical primitive has a constant extension. The
        # physical integral and its slope vanish at both true support ends;
        # prescribe the shared exact zero jets even if libm returns tiny noise.
        self.poly.v[[0,-1]]=0.
        self.poly.a[[0,-1]]=0.
        self.derivative=self.poly.derivative()
        self.second=self.poly.derivative(2)
        self.min_bernstein_speed=P0+self.poly.speed_control_min()
        if self.min_bernstein_speed<=0:
            raise ArithmeticError("The represented material arclength has a nonpositive derivative control")
        self.nodes=nodes
        self.arc_knots=P0*(nodes+w)+self.poly(nodes)[:,0]
        self.arc=self.arc_knots[-1]

    def invert(self,goal):
        i=np.clip(np.searchsorted(self.arc_knots,goal,side="right")-1,0,len(self.nodes)-2)
        a=self.nodes[i];b=self.nodes[i+1]
        s=a+(b-a)*(goal-self.arc_knots[i])/(self.arc_knots[i+1]-self.arc_knots[i])
        for _ in range(40):
            residual=P0*(s+self.h)+self.poly(s)[...,0]-goal
            done=np.abs(residual)<=4.e-15
            if np.all(done):break
            a=np.where(residual<0,s,a);b=np.where(residual>0,s,b)
            test=s-residual/(P0+self.derivative(s)[...,0])
            s=np.where(done,s,np.where((test>a)&(test<b),test,.5*(a+b)))
        return s


class Window:
    def __init__(self,c,n):
        w=original.WINDOW_HALF
        nodes=np.linspace(c-w,c+w,max(16,n//8)+1)
        def data(t):
            b,bp,bpp=latitude(t-.055,0)
            u,ut,_=unit_derivatives(t,b,bp,bpp)
            cos=np.cos(b);sin=np.sin(b);v=np.hypot(cos,bp)
            vp=bp*(bpp-cos*sin)/v
            f,fp=original.window((t-c)/w)
            return (f*v)[...,None]*u,(fp*v/w+f*vp)[...,None]*u+(f*v)[...,None]*ut
        self.poly,self.total=integrated(nodes,data)
        self.poly.v[[0,-1]]=0.;self.poly.a[[0,-1]]=0.
        self.derivative=self.poly.derivative();self.second=self.poly.derivative(2)
        self.a,self.b=nodes[0],nodes[-1]


def period_blend(t):
    # This fixed free interval follows both narrow markers and precedes
    # the moving broad packet, at every original physical phase.
    a=.245;b=.255;u=np.clip((t-a)/(b-a),0.,1.)
    return (u**3*(10-15*u+6*u*u),30*u*u*(1-u)**2/(b-a),
            60*u*(1-u)*(1-2*u)/(b-a)**2)


@lru_cache(maxsize=1)
def calibration():
    pieces=[Piece(i,384) for i in range(3)]
    windows=[Window(c,512) for c in original.WINDOW_CENTERS]
    lam=P0+sum(a.total[0] for a in pieces)/TAU
    ratio=-pieces[-1].total[5]/pieces[-1].total[3]
    xy=0j
    for c,a in zip((.055,.18,1.98),pieces):
        t=a.total
        xy+=np.exp(1j*c)*(ratio*(t[3]+1j*t[4])+t[5]+1j*t[6])
    z=TAU*(ratio*Z0*P0+P0**2)+sum(ratio*t.total[1]+t.total[2] for t in pieces)
    m=np.stack([w.total for w in windows],axis=-1)
    coeff=np.linalg.solve(m,-np.array((xy.real,xy.imag,z)))
    d=1.e-10/(1000+abs(ratio)+1.e5/original.WINDOW_HALF**2*np.sum(abs(coeff)))
    return lam,ratio,coeff,d,float(np.linalg.svd(m,compute_uv=False)[-1])


@lru_cache(maxsize=16)
def frozen_primitives(n):
    return tuple(Piece(i,n) for i in range(3)),tuple(Window(c,n) for c in original.WINDOW_CENTERS)


def fraction(v):
    return F.from_float(float(v))


def primitive_bounds(blob):
    bounds=[F(0)]*3
    lower=None
    # End data are the declared exact dyadic jets of the same Hermite
    # polynomial. This constructs exact Bernstein differences of those data.
    for i in range(len(blob.nodes)-1):
        h=fraction(blob.nodes[i+1])-fraction(blob.nodes[i])
        for j in range(blob.y.shape[1]):
            y0,y1=fraction(blob.y[i,j]),fraction(blob.y[i+1,j])
            v0,v1=fraction(blob.v[i,j]),fraction(blob.v[i+1,j])
            a0,a1=fraction(blob.a[i,j]),fraction(blob.a[i+1,j])
            co=[y0,y0+h*v0/5,y0+2*h*v0/5+h*h*a0/20,
                y1-2*h*v1/5+h*h*a1/20,y1-h*v1/5,y1]
            for k in range(3):
                bounds[k]=max(bounds[k],max(map(abs,co)))
                if k==1 and j==0:
                    val=min(co);lower=val if lower is None else min(lower,val)
                if k<2:co=[(5-k)*(b-a)/h for a,b in zip(co,co[1:])]
    return bounds,lower


def outward(q,upper=True):
    f=float(q)
    if upper and fraction(f)<q:return float(np.nextafter(f,np.inf))
    if not upper and fraction(f)>q:return float(np.nextafter(f,-np.inf))
    return f


@lru_cache(maxsize=16)
def core_enclosure(n):
    pieces,windows=frozen_primitives(n)
    _,ratio,c,d,_=calibration()
    pieces_data=[primitive_bounds(p.poly) for p in pieces]
    window_data=[primitive_bounds(p.poly)[0] for p in windows]
    h=fraction(ratio*d);D=fraction(d);small=abs(h)+abs(D)
    # pi < 22/7. The estimate uses directed inequalities for the
    # mathematical circle; no period or slope is inferred from point samples.
    lam_low=fraction(P0)+sum((fraction(p.total[0]) for p in pieces),F(0))/(2*F(22,7))
    lam_other=fraction(P0)+sum((fraction(p.total[0]) for p in pieces),F(0))/(2*F(314159,100000))
    lam_low=min(lam_low,lam_other,fraction(P0+sum(p.total[0] for p in pieces)/TAU))
    speed=min(fraction(P0),*(fraction(P0)+z[1] for z in pieces_data))
    if lam_low<=0 or speed<=0:
        return dict(core_reach_lower=None,error="nonpositive actual full arclength bound")
    C=[]
    for k in range(3):
        term=15*small
        for b,_ in pieces_data:term+=F(1733,1000)*small*b[k]
        for coeff,b in zip(c,window_data):term+=F(1733,1000)*abs(fraction(d*coeff))*b[k]
        C.append(term/lam_low)
    P=[2*C[0],C[1]+F(375,2)*C[0],C[2]+58000*C[0]]
    profile=fixed.coefficient_rounding_bounds()
    good_profile=max(profile)<F(1,1000000)
    eta=P[1]/F(727,1000);zeta=P[1]/F(46,100)
    bound=((1+eta)/F(19866,100000)+(P[2]+30*eta)/F(46,100)**2)/(1-zeta)**2 if zeta<1 else None
    # sqrt(1+.943^2) < 1.375. Applying the stricter 1.375 denominator
    # still leaves more than .363 separation after both perturbations.
    sep=F(1,2)/F(11,8)-2*P[0]
    reach=min(1/bound,sep/2) if good_profile and bound and bound>0 and sep>0 else None
    # The exact declared tangent profile also uses the fixed mathematical
    # marker polynomials and periodic trigonometric functions. Solver
    # float evaluations and inversion residuals are measured separately.
    return dict(physical_divisions=n,packet_control_bounds=[[outward(y) for y in z[0]] for z in pieces_data],
                window_control_bounds=[[outward(y) for y in z] for z in window_data],
                profile_float_coefficient_C0_C1_C2_error=[outward(y) for y in profile],
                raw_unclosed_primitive_C0_C1_C2=[outward(y) for y in C],
                periodic_primitive_C0_C1_C2=[outward(y) for y in P],original_skew_difference_same_longitude_C0_C1_C2=
                [outward(a+b) for a,b in zip(P,(F(32,10**9),F(19,10**9),F(5,10**7)))],
                actual_uniform_arclength_derivative_lower=outward(speed,False),
                represented_normal_cone_inverse_radius_upper=outward(bound) if bound else None,
                represented_core_separation_lower=outward(sep,False),
                core_reach_lower=outward(reach,False) if reach else None,
                all_physical_longitudes_and_phases=True,full_shell_reach=None,
                profile_and_spatial_jets_share_their_endpoint_data=True)


class Director(original.Director):
    def __init__(self,n):
        self.pieces,self.windows=frozen_primitives(n)
        cal,self.ratio,self.coefficients,self.d,sigma=calibration()
        self.lam=P0+sum(p.total[0] for p in self.pieces)/TAU
        self.divisions=n;self.shift=2.57*P0/self.lam
        self.center=float(self.psi_at_longitude(1.98,0.))
        self.material=dict(lambda_spherical=self.lam,actual_polynomial_calibration_lambda=cal,
                 d=self.d,constant_h_over_d=self.ratio,h_over_d_coefficients=self.coefficients.tolist(),
                 window_centers=original.WINDOW_CENTERS,window_half=original.WINDOW_HALF,
                 calibration_minimum_singular=sigma,primitive_mesh=n,single_packet=True,
                 minimum_arclength_Bernstein_speed=min(p.min_bernstein_speed for p in self.pieces),
                 angular_prefix_representation="C2 endpoint-value/slope/acceleration quintics, actual inverse derivatives; period residual corrected in fixed free interval")

    def psi_at_longitude(self,tau,alpha):
        t=np.mod(tau,TAU);a=P0*t
        for c,p in zip(self.centers(alpha),self.pieces):
            a=a+p.poly(np.clip(t-c,-p.h,p.h))[...,0]
        return a/self.lam

    def original_period_defect(self,alpha):
        h=self.ratio*self.d;d=self.d
        xy=0j;z=TAU*(h*Z0*P0+d*P0**2)
        for c,p in zip(self.centers(alpha),self.pieces):
            I=p.total;xy+=np.exp(1j*c)*(h*(I[3]+1j*I[4])+d*(I[5]+1j*I[6]))
            z+=h*I[1]+d*I[2]
        ans=np.array([xy.real,xy.imag,z])
        for c,win in zip(self.coefficients,self.windows):ans+=d*c*win.total
        return ans/self.lam

    def full_period_error(self,alpha):
        start=self.original_period_defect(alpha)
        return start-start*period_blend(np.array(TAU))[0]

    def values(self,psi,alpha):
        arr=np.asarray(psi);q=np.mod(arr.ravel(),TAU);goal=self.lam*q
        t=goal/P0;extra=0.;h0=self.ratio*self.d;d=self.d
        for c,p in zip(self.centers(alpha),self.pieces):
            start=P0*(c-p.h)+extra;inside=(goal>=start)&(goal<=start+p.arc);after=goal>start+p.arc
            if np.any(inside):t[inside]=c+p.invert(goal[inside]-start)
            extra+=p.total[0];t[after]=(goal[after]-extra)/P0
        jac=np.full_like(t,P0);jac2=np.zeros_like(t);j=np.exp(1j*t)
        hor=h0*P0**2-d*P0*Z0;vert=h0*Z0*P0+d*P0**2
        xy=[hor*np.expm1(1j*t)/1j,hor*j,1j*hor*j]
        zz=[vert*t,np.full_like(t,vert),np.zeros_like(t)]
        for c,p in zip(self.centers(alpha),self.pieces):
            x=t-c;active=(x>=-p.h)&(x<=p.h);u=np.clip(x,-p.h,p.h)
            blocks=(p.poly(u),p.derivative(u)*active[:,None],p.second(u)*active[:,None])
            jac+=blocks[1][:,0];jac2+=blocks[2][:,0]
            for k,I in enumerate(blocks):
                xy[k]+=np.exp(1j*c)*(h0*(I[:,3]+1j*I[:,4])+d*(I[:,5]+1j*I[:,6]))
                zz[k]+=h0*I[:,1]+d*I[:,2]
        cart=[np.stack((z.real,z.imag,zv),axis=-1) for z,zv in zip(xy,zz)]
        for c,p in zip(self.coefficients,self.windows):
            a=(t>=p.a)&(t<=p.b);v=np.clip(t,p.a,p.b)
            for k,z in enumerate((p.poly(v),p.derivative(v)*a[:,None],p.second(v)*a[:,None])):
                cart[k]+=d*c*z
        drift=self.original_period_defect(alpha)
        for k,b in enumerate(period_blend(t)):cart[k]=cart[k]/self.lam-b[:,None]*drift
        tq=self.lam/jac;tqq=-self.lam**2*jac2/jac**3
        beta,bt,btt=actual_latitude(t,alpha)
        rows=(t,tq,tqq,beta,bt*tq,btt*tq*tq+bt*tqq,cart[0],cart[1]*tq[:,None],
              cart[2]*tq[:,None]**2+cart[1]*tqq[:,None])
        return tuple(v.reshape(arr.shape+v.shape[1:]) for v in rows)
