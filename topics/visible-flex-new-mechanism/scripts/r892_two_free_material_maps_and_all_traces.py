"""Two complete triangular material changes on a genuine fixed parent chart."""
import numpy as np
from numpy.polynomial import Polynomial,Chebyshev
from r891_separator_fixed_material_world_and_paths import inverse,solve_two
from r892_two_sided_thermal_raw_material_chart import material_jets,transform
from r891_separator_support_and_whole_radial_target import SUPPORT,label_set

MAPS={'radial':(0.,0),'angle':(0.,1),'rim_radial':(.875,0),'rim_angle':(.875,1)}

def labels(radial,angular,reg_radial,reg_angle):
    shape=[k for k in label_set(radial,angular,0) if k[0] in SUPPORT]
    extra=[('heat_neck',0,0,0),('heat_body',0,0,0)]
    reg=[(kind,i,j,t) for kind in MAPS for i in range(reg_radial+1)
         for j in range(reg_angle+1) for t in range(1 if j==0 else 2)]
    return shape+extra+reg+[('thermal_chart',0,0,0)]

def powers(i):
    x=Polynomial([0.,1.])
    p=Chebyshev.basis(i).convert(kind=Polynomial)(2*x-1)
    return p,p.deriv(),p.deriv(2)

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

class Assignment:
    def __init__(self,labs,q):
        self.terms=[]
        self.thermal=0.
        loss=[0.,0.]
        pol={}
        for (kind,i,j,trig),v in zip(labs,q,strict=True):
            if kind=='thermal_chart':
                self.thermal=float(np.sin(v));continue
            if kind not in MAPS or v==0:continue
            start,axis=MAPS[kind];width=1.-start
            if i not in pol:pol[i]=powers(i)
            amp=.025*(width if axis==0 else 1.)*v/(1+i)**2
            # W=64 x^3(1-x)^3 <=1, |W'|<=12, |d T_i(2x-1)/dx|<=2i².
            loss[axis]+=abs(amp)*((12+2*i*i)/width if axis==0 else j)
            self.terms.append((start,width,axis,amp,j,trig,pol[i]))
        self.floors=1.-np.asarray(loss)
        if self.floors.min()<=.025:raise ValueError("positive two-map derivative bound unresolved")

    def derivatives(self,u,phi,axis):
        z=[np.zeros_like(u) for unused in ORD]
        for start,width,which,amp,j,mode,pol in self.terms:
            if which!=axis:continue
            active=u>start;x=np.clip((u-start)/width,0.,1.)
            cs=np.cos(j*phi);sn=np.sin(j*phi)
            c=sn if mode else cs;ca=j*(cs if mode else -sn)
            h=x*(1-x);hp=1-2*x
            W=64*h**3;Wp=192*h*h*hp;Wpp=384*h*(hp*hp-h)
            val,d1,d2=(coeff(x) for coeff in pol)
            term=(W*val,Wp*val+W*d1,Wpp*val+2*Wp*d1+W*d2)
            f=[np.where(active,amp*term[n]/width**n,0.) for n in range(3)]
            for k,(n,a) in enumerate(ORD):
                z[k]+=f[n]*([c,ca,-j*j*c][a])
        return z

    def field(self,u,phi):
        u,phi=np.broadcast_arrays(u,phi)
        f,fu,fa,fuu,fua,faa=self.derivatives(u,phi,0)
        U=u+f;Ux=1+fu;Ua=fa
        j,jx,ja,jxx,jxa,jaa=self.derivatives(U,phi,1)
        A=phi+j
        return [(U,A),(Ux,jx*Ux),(Ua,1+jx*Ua+ja),
                (fuu,jxx*Ux*Ux+jx*fuu),(fua,jxx*Ux*Ua+jxa*Ux+jx*fua),
                (faa,jxx*Ua*Ua+2*jxa*Ua+jaa+jx*faa)]

def actual(sh,assignment,chart,ur,angle,scattered=False):
    if scattered:
        u,ph=np.broadcast_arrays(ur,angle)
    else:
        u,ph=np.meshgrid(ur,angle,indexing='ij')
    labels=assignment.field(u,ph)
    U,T=labels[0]
    v,a,ctrl,err=inverse(chart,U,T)
    # Map the parent raw parameters to actual world raw parameters once.
    # material_jets has (...,6,2); compose the complete world jets here.
    if assignment.thermal!=0:
        m=material_jets(v,a,assignment.thermal)
        v,a=m[...,0,0],m[...,0,1]
        orig=sh.sampled(v,a,six=True)['X']
        u0,t0=orig[...,1,:],orig[...,2,:]
        def m1(i):
            return u0*m[...,i,0,None]+t0*m[...,i,1,None]
        def m2(i,j,k):
            return (m1(k)+orig[...,3,:]*(m[...,i,0]*m[...,j,0])[...,None]+
                    orig[...,4,:]*(m[...,i,0]*m[...,j,1]+m[...,i,1]*m[...,j,0])[...,None]+
                    orig[...,5,:]*(m[...,i,1]*m[...,j,1])[...,None])
        W=np.stack((orig[...,0,:],m1(1),m1(2),m2(1,1,3),m2(1,2,4),m2(2,2,5)),axis=-2)
    else:
        W=sh.sampled(v,a,six=True)['X']
    def rhs(i):
        x,y=labels[i];return np.stack((chart.length*x,y),axis=-1)
    x=solve_two(ctrl[1],ctrl[2],rhs(1));y=solve_two(ctrl[1],ctrl[2],rhs(2))
    def first(X):
        return W[...,1,:]*X[...,0,None]+W[...,2,:]*X[...,1,None]
    def quad(z,X,Y):
        return (z[0]*(X[...,0]*Y[...,0])[...,None]+
                z[1]*(X[...,0]*Y[...,1]+X[...,1]*Y[...,0])[...,None]+
                z[2]*(X[...,1]*Y[...,1])[...,None])
    def second(i,X,Y):
        move=solve_two(ctrl[1],ctrl[2],rhs(i)-quad(ctrl[3:],X,Y))
        return first(move)+quad([W[...,j,:] for j in (3,4,5)],X,Y)
    six=np.stack((W[...,0,:],first(x),first(y),second(3,x,x),second(4,x,y),second(5,y,y)),axis=-2)
    if not scattered:six=np.moveaxis(six,-2,1)
    return dict(six=six,raw_u=v,raw_normal_angle=a,old_material_u=U,old_material_phi=T,
                parent_inverse_residual=err,triangular_derivative_floors=assignment.floors,
                parent_chart_floor=chart.lower_bounds())

def inverse_triangular(assignment,U,T):
    """Recover named coordinates of an actual physical heat-cut point."""
    U,T=np.broadcast_arrays(U,T)
    ang_extent=1+sum(abs(item[3]) for item in assignment.terms if item[2]==1)
    lo=T-ang_extent;hi=T+ang_extent
    for unused in range(55):
        m=(lo+hi)*.5
        b=m+assignment.derivatives(U,m,1)[0] < T
        lo=np.where(b,m,lo);hi=np.where(b,hi,m)
    phi=(lo+hi)*.5;lo=np.zeros_like(U);hi=np.ones_like(U)
    for unused in range(55):
        m=(lo+hi)*.5
        b=m+assignment.derivatives(m,phi,0)[0]<U
        lo=np.where(b,m,lo);hi=np.where(b,hi,m)
    return (lo+hi)*.5,phi
