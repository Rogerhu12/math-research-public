"""C2 arclength and spatial primitives for the single positive spherical-curvature packet.

All first and second material derivatives below belong to the same finite
position that is returned. Each published interval carries one quintic
Bernstein primitive, with the same value and first two traces at its knots.
"""
import numpy as np
from scipy.interpolate import BPoly
import positive_macro_director as target

TAU=target.TAU
P0,Z0=target.P0,target.Z0


def integrated(nodes,data):
    vals,slopes=data(nodes)
    half=np.diff(nodes)/2
    samples=(nodes[1:]+nodes[:-1])[:,None]/2+half[:,None]*target.GX
    f,_=data(samples)
    increments=half[:,None]*np.einsum("ijc,j->ic",f,target.GW)
    primitive=np.vstack((np.zeros(f.shape[-1]),np.cumsum(increments,axis=0)))
    poly=BPoly.from_derivatives(nodes,np.stack((primitive,vals,slopes),axis=1))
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
        self.h=w=target.WIDTH[kind]
        nodes=np.unique(np.r_[np.linspace(-w,w,n+1),
                [-target.WB+target.EPS,target.WB-target.EPS] if kind==2 else []])
        def data(x):
            b,bp,bpp=target.latitude(x,kind)
            c,z=np.cos(b),np.sin(b);cp=-z*bp;zp=c*bp
            v=np.hypot(c,bp);vp=(c*cp+bp*bpp)/v;rot=np.exp(1j*x)
            a=(c*v-P0**2)*rot;da=(cp*v+c*vp)*rot+1j*a
            p=(-c*z+P0*Z0-1j*bp)*rot
            dp=(-cp*z-c*zp-1j*bpp)*rot+1j*p
            return (np.stack((v-P0,z*v-Z0*P0,c*c-P0**2,
                              a.real,a.imag,p.real,p.imag),axis=-1),
                    np.stack((vp,zp*v+z*vp,2*c*cp,da.real,da.imag,dp.real,dp.imag),axis=-1))
        self.poly,self.total=integrated(nodes,data)
        self.derivative=self.poly.derivative()
        self.second=self.derivative.derivative()
        self.min_bernstein_speed=float(np.min(P0+self.derivative.c[...,0]))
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
        w=target.WINDOW_HALF
        nodes=np.linspace(c-w,c+w,max(16,n//8)+1)
        def data(t):
            b,bp,bpp=target.latitude(t-.055,0)
            u,ut,_=unit_derivatives(t,b,bp,bpp)
            cos=np.cos(b);sin=np.sin(b);v=np.hypot(cos,bp)
            vp=bp*(bpp-cos*sin)/v
            f,fp=target.window((t-c)/w)
            return (f*v)[...,None]*u,(fp*v/w+f*vp)[...,None]*u+(f*v)[...,None]*ut
        self.poly,self.total=integrated(nodes,data)
        self.derivative=self.poly.derivative();self.second=self.derivative.derivative()
        self.a,self.b=nodes[0],nodes[-1]


def period_blend(t):
    # This fixed free interval follows both narrow markers and precedes
    # the moving broad packet, at every original physical phase.
    a=.245;b=.255;u=np.clip((t-a)/(b-a),0.,1.)
    return (u**3*(10-15*u+6*u*u),30*u*u*(1-u)**2/(b-a),
            60*u*(1-u)*(1-2*u)/(b-a)**2)


class Director(target.Director):
    def __init__(self,n):
        self.pieces=[Piece(i,n) for i in range(3)]
        self.windows=[Window(c,n) for c in target.WINDOW_CENTERS]
        calibration,self.ratio,self.coefficients,self.d,sigma=target.constants()
        self.lam=P0+sum(p.total[0] for p in self.pieces)/TAU
        self.divisions=n;self.shift=2.57*P0/self.lam
        self.center=float(self.psi_at_longitude(1.98,0.))
        self.material=dict(lambda_spherical=self.lam,original_calibration_lambda=calibration,
                 d=self.d,constant_h_over_d=self.ratio,h_over_d_coefficients=self.coefficients.tolist(),
                 window_centers=target.WINDOW_CENTERS,window_half=target.WINDOW_HALF,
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
        beta,bt,btt=target.actual_latitude(t,alpha)
        rows=(t,tq,tqq,beta,bt*tq,btt*tq*tq+bt*tqq,cart[0],cart[1]*tq[:,None],
              cart[2]*tq[:,None]**2+cart[1]*tqq[:,None])
        return tuple(v.reshape(arr.shape+v.shape[1:]) for v in rows)
