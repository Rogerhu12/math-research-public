"""Certify two physical axial joins of the new compact cap from the true .10 shoulder.

All geometric choices use a common W, spherical curvature radius, intrinsic angular
radius, spindle parameter and physical pole height. A directed check produces
genuine bounded-curvature meridians on the long and short mirror axes. All other
angular samples provide necessary reachability tests. No full bridge field is
solved during this one-time material choice.
"""
from fractions import Fraction as F
import numpy as np
from scipy.signal import resample
from flint import arb,ctx



def rational(value):
    return value if isinstance(value,F) else F(str(value))


def ball(q):
    q=rational(q)
    return arb(q.numerator)/q.denominator


def hull(lo,hi):
    return lo.union(hi)


def det(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))


def smooth(x):return x**4*(35+x*(-84+x*(70-20*x)))
def primitive(x):return x**5*(7+x*(-14+x*(10-2.5*x)))
def dsm(x):return 140*x**3*(1-x)**3
def ddsm(x):return 420*x**2*(1-x)**2*(1-2*x)


def segment(kind,x,L,rigorous=False):
    """Physical p' and its first three physical derivatives. x is normalized."""
    f=ball if rigorous else float
    sin=(lambda v:v.sin()) if rigorous else np.sin
    cos=(lambda v:v.cos()) if rigorous else np.cos
    asin=(lambda v:v.asin()) if rigorous else np.arcsin
    pi=arb.pi() if rigorous else np.pi
    k=f('1.7');e=f('.025');lf=f('.38');beta0=-asin(f('.15'))
    beta1=pi/2-f('.18')
    if kind=='initial':
        t=f('.10')+lf*x
        a=f('.28')*t**3;aa=f('.84')*t**2;aaa=f('1.68')*t;aaaa=f('1.68')
        s=smooth(x);sd=dsm(x)/lf;sdd=ddsm(x)/lf**2
        sddd=840*x*(1-x)*(1-5*x+5*x*x)/lf**3
        return (a+(f('.15')-a)*s,aa*(1-s)+(f('.15')-a)*sd,
                aaa*(1-s)-2*aa*sd+(f('.15')-a)*sdd,
                aaaa*(1-s)-3*aaa*sd-3*aa*sdd+(f('.15')-a)*sddd)
    if kind=='flat1':return f('.15')+0*x,0*x,0*x,0*x
    if kind=='flat2':return -cos(f('.18'))+0*x,0*x,0*x,0*x
    if kind=='ramp_up':beta=beta0+k*L*primitive(x);v=k*smooth(x);dv=k*dsm(x)/L;ddv=k*ddsm(x)/L**2
    elif kind=='turn':beta=beta0+k*e/2+k*L*x;v=k;dv=ddv=0
    elif kind=='ramp_down':beta=beta1-k*e/2+k*L*(x-primitive(x));v=k*(1-smooth(x));dv=-k*dsm(x)/L;ddv=-k*ddsm(x)/L**2
    elif kind=='sphere_ramp':beta=beta1+L*primitive(x);v=smooth(x);dv=dsm(x)/L;ddv=ddsm(x)/L**2
    elif kind=='sphere':beta=pi/2-f('.16')+L*x;v=1;dv=ddv=0
    else:raise KeyError(kind)
    s=sin(beta);c=cos(beta)
    return -s,-c*v,s*v**2-c*dv,c*v**3+3*s*v*dv-c*ddv


KEYS=('initial','flat1','ramp_up','turn','ramp_down','flat2','sphere_ramp','sphere')
GX,GW=np.polynomial.legendre.leggauss(24)


def integral(kind,L,x,rigorous):
    if not rigorous:
        x=np.asarray(x)
        return L*x/2*(segment(kind,x[...,None]*(1+GX)/2,L)[0]@GW)
    # All eight velocity pieces are monotone. Endpoint rectangles enclose
    # their true integrals without any floating quadrature assumption.
    n=256
    v=segment(kind,arb(0),L,True)[0];total=arb(0)
    for i in range(1,n+1):
        w=segment(kind,x*i/n,L,True)[0];total+=v.union(w);v=w
    return L*x*total/n


def material_segments(par,rigorous):
    f=ball if rigorous else float
    pi=arb.pi() if rigorous else np.pi
    asin=(lambda v:v.asin()) if rigorous else np.arcsin
    sin=(lambda v:v.sin()) if rigorous else np.sin
    cos=(lambda v:v.cos()) if rigorous else np.cos
    A=f(par['A']);W=f(par['W']);R=f(par['R'])
    if str(par['A'])!='.1' or str(par['W'])!='1.83' or str(par['R'])!='.1':
        raise ValueError("The smooth profile is defined on this specific material")
    widths=[f('.38'),None,f('.025'),(pi/2-f('.18')+asin(f('.15')))/f('1.7')-f('.025'),
            f('.025'),None,f('.04'),f('.06')]
    p0=1+f('.07')*A**4
    fixed=sum(integral(kind,L,f('1'),rigorous) for kind,L in zip(KEYS,widths) if L is not None)
    duration=W-sum(L for L in widths if L is not None)
    v1=f('.15');v2=-cos(f('.18'))
    x=(sin(R)-p0-fixed-v2*duration)/(v1-v2)
    widths[1]=x;widths[5]=duration-x
    if not (widths[1]>0 and widths[5]>0):raise ArithmeticError("Nonpositive true platform duration")
    return widths,p0


def metric_bounds(par):
    widths,p=material_segments(par,True);wholeP=p;wholeV=arb('.00028');wholeQ=arb(0);wholeK=arb(0);wholeC=arb(4)
    for kind,L in zip(KEYS,widths):
        n=64;origin=p
        for i in range(n):
            lo=arb(i)/n;hi=arb(i+1)/n
            vl,ql,_,_=segment(kind,lo,L,True);vr,qr,_,_=segment(kind,hi,L,True)
            v=vl.union(vr);dt=L/n
            pos=p.union(p+dt*v)
            if kind=='initial':q=arb(0).union(ball('1.07'))
            elif kind=='flat1' or kind=='flat2':q=arb(0)
            else:
                # |beta'|<=1.7 and nonnegative; use the actual step endpoints
                # for monotone beta and for monotone beta' on this one piece.
                if kind=='ramp_up':speed=ball('1.7')*smooth(lo).union(smooth(hi))
                elif kind=='ramp_down':speed=ball('1.7')*(1-smooth(lo)).union(1-smooth(hi))
                elif kind=='sphere_ramp':speed=smooth(lo).union(smooth(hi))
                elif kind=='turn':speed=ball('1.7')
                else:speed=arb(1)
                q=-(1-v**2).sqrt()*speed
            wholeP=wholeP.union(pos);wholeV=wholeV.union(v);wholeQ=wholeQ.union(q);wholeK=wholeK.union(-q/pos)
            wholeC=wholeC.union(4+pos*q-v**2);p+=dt*v
        # Each segment restarts at the tighter independently integrated value.
        p=origin+integral(kind,L,arb(1),True)
    if not (wholeP>0 and wholeV>-1 and wholeV<1 and wholeC>0 and wholeK>-9 and wholeK<9):
        raise ArithmeticError("Directed positive-metric, angular transfer or curvature range failed")
    return dict(platform_durations=[str(widths[i]) for i in (1,5)],p=str(wholeP),dp=str(wholeV),ddp=str(wholeQ),
                intrinsic_K=str(wholeK),four_plus_c=str(wholeC),terminal_p=str(p))


class Derivative:
    def __init__(self,profile,j,m=1.):self.profile=profile;self.j=j;self.m=m
    def __call__(self,z):return self.m*self.profile.fields(self.profile.A+self.profile.W*np.asarray(z))[self.j]
    def deriv(self):return Derivative(self.profile,self.j+1,self.m*self.profile.W)
    def __truediv__(self,c):return Derivative(self.profile,self.j,self.m/c)


class Profile:
    def __init__(self,par):
        self.A=float(par['A']);self.W=float(par['W'])
        self.widths,p=material_segments(par,False)
        self.starts=self.A+np.r_[0.,np.cumsum(self.widths)]
        self.edges=(self.starts-self.A)/self.W;self.edges[0]=0.;self.edges[-1]=1.
        self.p0=[p]
        for key,w in zip(KEYS,self.widths):self.p0.append(self.p0[-1]+integral(key,w,1.,False))
        self.d2=Derivative(self,2)
        self.coeffs=np.array(self.widths)
    def fields(self,t):
        t=np.asarray(t);scalar=t.ndim==0;z=np.atleast_1d(t)
        idx=np.clip(np.searchsorted(self.starts,z,side='right')-1,0,len(KEYS)-1)
        out=np.empty((5,len(z)))
        for j in np.unique(idx):
            mask=(idx==j);frac=np.clip((z[mask]-self.starts[j])/self.widths[j],0.,1.)
            L=self.widths[j];k=KEYS[j]
            out[0,mask]=self.p0[j]+integral(k,L,frac,False)
            for m,value in enumerate(segment(k,frac,L),1):out[m,mask]=value
        return out[:,0] if scalar else out
    def at(self,t):return self.fields(t)[:3]


def axial_data(A):
    # On one quarter the only smoothed edge is a kink of the turning angle.
    # Its signed L1 change is jump * second moment / 2, bounded using support.
    pi=arb.pi();b=ball('.30');rh=ball('.32');kh=1/rh
    delta=51*pi/452
    ax=rh+(1/b-rh)*delta.sin()
    ay=rh*delta.cos()+(1-delta.cos())/b
    gap=(kh-b)*ball('.04')**2/2
    A=ball(A);c=ball('.07');v=4*c*A**3
    data=[]
    for k,pos in ((kh,hull(ax-gap,ax)),(b,hull(ay,ay+gap))):
        q=(v/k)**2
        integral=A*q/7
        z=ball('.01')+hull(A-integral/(1+(1-q).sqrt()),A-integral/2)
        data.append((pos+c*A**4/k,z,(v/k).asin(),12*c*A**2/(k**2-v**2).sqrt()))
    return data


def exact_axes(parameters,angles):
    A,W,rad,R,h,zp,k=map(ball,[parameters[a] for a in ("A","W","radius","R","h","pole","curvature")])
    if "evaluated_sigma" in parameters:h=1/(1+ball(parameters["evaluated_sigma"])).sqrt()
    alpha=R/h
    if not (alpha<arb.pi()/2 and k>0):return None
    sinR=R.sin();cosR=R.cos()
    v=h*h*(R/2-(2*R).sin()/4)
    xr=rad*hull(R-v/(1+(1-(h*sinR)**2).sqrt()),R-v/2)
    target=((xr,zp-rad*h*(1-cosR),-(h*sinR).acos()),
            (rad*h*alpha.sin(),zp-rad*h*(1-alpha.cos()),alpha-arb.pi()/2))
    out=[]
    for init,end,middle in zip(axial_data(parameters["A"]),target,angles,strict=True):
        x0,z0,a,initial_curv=init;xx,zz,b=end;mid=middle
        if not ((a>mid or a<mid) and (b>mid or b<mid)):return None
        slopes=[a,mid,b];length=W;dx=xx-x0;dz=zz-z0
        for aa,bb in zip(slopes[:-1],slopes[1:]):
            sg=1 if bb>aa else -1
            length-=abs(bb-aa)/k
            dx-=sg*(aa.cos()-bb.cos())/k
            dz-=sg*(bb.sin()-aa.sin())/k
        M=[[arb(1)]*3,[th.sin() for th in slopes],[th.cos() for th in slopes]]
        determinant=det(M)
        if not (determinant>0 or determinant<0):return None
        rhs=[length,dx,dz];ss=[]
        for j in range(3):
            C=[[rhs[i] if jj==j else M[i][jj] for jj in range(3)] for i in range(3)]
            ss.append(det(C)/determinant)
        cap_max=(1+(1/h**2-1)/cosR**2).sqrt()/rad
        if not (all(v>ball('.0002') for v in ss) and initial_curv<k and cap_max<k):return None
        # Propagate the whole actual axis, including its uncertain incoming
        # radius and all three straight lengths. Convexity bounds segments;
        # directed closed cells, with trigonometric extrema included by Arb,
        # bound the full two circular arcs. Smoothing costs arbitrarily little.
        x,z=x0,z0;cover=(x*x+z*z);minimum_z=z
        def take(xx,zz):
            nonlocal cover,minimum_z
            cover=cover.union(xx*xx+zz*zz);minimum_z=minimum_z.union(zz)
        for j,th in enumerate(slopes):
            x+=ss[j]*th.sin();z+=ss[j]*th.cos()
            take(x,z)
            if j==2:break
            nxt=slopes[j+1];sgn=1 if nxt>th else -1
            for ui in range(32):
                cell=hull(arb(ui)/32,arb(ui+1)/32)
                angle=th+cell*(nxt-th)
                take(x+sgn*(th.cos()-angle.cos())/k,
                     z+sgn*(angle.sin()-th.sin())/k)
            x+=sgn*(th.cos()-nxt.cos())/k;z+=sgn*(nxt.sin()-th.sin())/k
        out.append(dict(radius_squared_range=str(cover),height_range=str(minimum_z),
                        inside_radius_1_45=bool(cover<ball("1.45")**2),start=(str(x0),str(z0),str(a)),target=(str(xx),str(zz),str(b)),
                        intermediate=str(mid),straight_lengths=list(map(str,ss)),determinant=str(determinant),
                        incoming_abs_curvature=str(initial_curv),cap_curvature_bound=str(cap_max)))
    return out


def support_upper(theta0,theta1,k,W):
    pivot=np.clip((theta0-theta1+k*W)/(2*k),0,W)
    def part(v,t):
        return (np.sin(v)-np.sin(np.maximum(0,v-k*t)))/k+np.maximum(0,t-v/k)
    return part(theta0,pivot)+part(theta1,W-pivot)


def whole_support(actual,row,spindle):
    n=96;u=np.arange(n)*2*np.pi/n
    state=resample(actual,n,axis=0)
    X0=state[:,12:15];T0=state[:,6:9]
    rad=float(rational(row["radius"]));h=float(rational(row["h"]));W=float(rational(row["W"]));pole=float(rational(row["pole"]))
    k=float(rational(row["curvature"]));R=float(rational(row["R"]))
    X,E,_=spindle(R,u,1/h**2-1,True)
    O=np.array([[0.,0.,-1.],[0.,1.,0.],[1.,0.,0.]])
    X=rad*X@O.T+np.array([0,0,pole-rad*h]);T=E[:,:,1]@O.T
    m=96;z=1-2*(np.arange(m)+.5)/m;phi=np.arange(m)*np.pi*(3-np.sqrt(5))
    dirs=np.vstack((np.eye(3),-np.eye(3),np.column_stack((np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z))))
    theta0=np.arccos(np.clip(T0@dirs.T,-1,1));theta1=np.arccos(np.clip(T@dirs.T,-1,1))
    directional=support_upper(theta0,theta1,k,W)-(X-X0)@dirs.T
    chord=W-np.linalg.norm(X-X0,axis=1)
    turning=k*W-np.arccos(np.clip(np.sum(T0*T,axis=1),-1,1))
    return dict(angles=n,directions=len(dirs),min_directional_margin=float(np.min(directional)),
          min_chord_margin=float(np.min(chord)),min_normalized_tangent_margin=float(np.min(turning)/k))



def certify(cfg,actual):
    ctx.prec=160
    par=cfg["new_material"]
    ends=exact_axes(par,[-arb.pi()/4,arb.pi()/3])
    if ends is None:raise ArithmeticError("The common-pole two-axis exact length certificate failed")
    bounds=metric_bounds(par)
    return dict(directed_common_pole_axes=ends,directed_metric_bounds=bounds,
                chosen_material=par,interior_meridians_proved=False,
                whole_surface_reach_proved=False)
