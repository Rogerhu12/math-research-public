"""The fixed R940C material, its full closed reference, and spatial transfer from a true B donor."""
from functools import lru_cache
import numpy as np
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as B
import r940b_returned_vertical_spine_and_registered_equal_length_meridians as S
from r940b_full_latitude_length_centers_and_physical_second_derivatives import target_radius
from r859_material_two_jets_with_variations import Jet,lift,variable
from r932_released_two_hard_ports_and_whole_geometry import six_arrays
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

ID='R940C-broad-upper-flat-constricted-sleeve-smooth-axial-speed-v1'
L=B.L
UPPER=1.66
ZERO=np.zeros(B.COUNT)
VERT=ZERO.copy();VERT[0]=-B.THETA
QUAD,WG=np.polynomial.legendre.leggauss(32)


def radial(t):
    u=t/L;w=np.pi/L;s=np.sin(np.pi*u);c=np.cos(np.pi*u)
    f=s**4;ft=4*w*s**3*c;ftt=4*w*w*(3*s*s*c*c-f)
    s7=u**4*(35+u*(-84+u*(70-20*u)));sp=140*u**3*(1-u)**3/L
    spp=420*u*u*(1-u)**2*(1-2*u)/L**2
    D=2.37+.5*(1-s7)-.9*f;Dt=-.5*sp-.9*ft;Dtt=-.5*spp-.9*ftt
    v=1+f/20;vt=ft/20
    Z=-t-(3*t/8-np.sin(2*w*t)/(4*w)+np.sin(4*w*t)/(32*w))/20
    return D,Dt,Dtt,Z,-v,-vt


def target(k,t,p):
    if k=='tube':
        D,Dt,_,_,v,_=radial(t)
        return np.stack((v*v+Dt*Dt,D*D),axis=1)
    if k.endswith('flat'):return np.stack((np.ones_like(t),t*t),axis=1)
    y=reference(k,t,np.zeros_like(p),True)
    return np.sum(y[:,1:3]**2,axis=2)


def revolution(r,rt,rtt,z,zt,ztt,p):
    p=np.asarray(p)
    a=np.stack((np.cos(p),np.sin(p),np.zeros_like(p)),axis=1)
    b=np.stack((-np.sin(p),np.cos(p),np.zeros_like(p)),axis=1);ez=np.array([0.,0.,1.])
    return np.stack((r[:,None]*a+z[:,None]*ez,rt[:,None]*a+zt[:,None]*ez,
        r[:,None]*b,rtt[:,None]*a+ztt[:,None]*ez,rt[:,None]*b,-r[:,None]*a),axis=1)


@lru_cache(maxsize=28)
def oldZ(data):
    t=np.frombuffer(data)
    def vz(x):
        _,k=B.rates(x,ZERO);return np.sqrt(1+(B.A*k)**2)
    return -S.integrate_piecewise(t,S.TARGET_CUTS,vz)


def reference(k,t,p,new=True):
    t=np.asarray(t,float);p=np.asarray(p,float)
    if k=='tube':
        if new:return revolution(*radial(t),p)
        d,dt,dtt=target_radius(t,'tube');_,kk=B.rates(t,ZERO)
        v=np.sqrt(1+(B.A*kk)**2)
        m=S.density(t);mp=S.density_prime(t)
        vt=(m*mp-dt*dtt)/v
        return revolution(d,dt,dtt,oldZ(S.number(t)),-v,-vt,p)
    low=k.startswith('lower');flat=k.endswith('flat')
    y=B.cap(t,p,low,VERT,flat=flat,folded=False).copy()
    if low:
        end=radial(np.array([L]))[3][0] if new else oldZ(S.number([L]))[0]
        y[:,0,2]+=end+L
    elif new and not flat:
        a=np.stack((np.cos(p),np.sin(p),np.zeros_like(p)),axis=1)
        b=np.stack((-np.sin(p),np.cos(p),np.zeros_like(p)),axis=1)
        y[:,0]+=.5*a;y[:,2]+=.5*b;y[:,5]-=.5*a
    return y


def bend_upper(y,b):
    if not b:return y
    x,q,z=(S.rows(a) for a in y.transpose(2,0,1))
    mask=x.value>=0;absx=x.where(mask,-x)
    length=(absx-1.14).where(absx.value>1.14,0.)
    span=length.where(length.value<.45,.45)
    end=length-.45;end=end.where(end.value>0,0.)
    amp=lift(-b).where(mask,.75*b);dx=lift(0.);dz=lift(0.)
    for n,w in zip(QUAD,WG,strict=True):
        u=(1+n)*span/.90;theta=amp*u**3*(10+u*(-15+6*u))
        sin,_=theta.sincos();half,_=(theta/2).sincos()
        dx-=2*w*half**2;dz+=w*sin
    sn,cs=(amp*B.smooth(length/.45)).sincos()
    half,_=(amp/2).sincos();full,_=amp.sincos()
    dx=(span/2)*dx-2*end*half**2;dz=(span/2)*dz+end*full
    dx=dx.where(mask,-dx);dz=dz.where(mask,-dz)
    g=B.smooth(z/.45);h=z-(B.CAP+B.R)
    return six_arrays((x+g*(dx-h*sn),q,z+g*(dz+h*(cs-1))),x.value.shape)


def scalar(t,k,coeff):
    if k.startswith('lower'):return lift(1.) if coeff=='shift' else lift(0.)
    if k.startswith('upper'):return lift(0.)
    u=variable(t,(1,0,0))/L
    if coeff=='shift':return u**4*(35+u*(-84+u*(70-20*u)))
    return (np.pi*u).sincos()[0]**4


class Source:
    def __init__(self,donor):self.donor=donor

    @lru_cache(maxsize=38)
    def sample(self,k,tk,pk):
        t=np.frombuffer(tk);p=np.frombuffer(pk)
        ref=reference(k,t,p)
        if k=='upper-flat':return ref,np.zeros_like(ref)
        diff=self.donor.six(k,t,p)-reference(k,t,p,False)
        return ref,diff


class World:
    def __init__(self,source,coeff):
        self.source=source;self.coeff=np.asarray(coeff,float)
        if self.coeff.shape!=(13,):raise ValueError('expected thirteen real R940C parameters')
    def six(self,k,t,p):
        t=np.asarray(t,float);p=np.asarray(p,float)
        q=self.coeff
        if q[0]:
            ref,diff=self.source.sample(k,S.number(t),S.number(p));y=ref+q[0]*diff
        else:y=reference(k,t,p)
        xyz=[S.rows(a) for a in y.transpose(2,0,1)]
        w=scalar(t,k,'shift')
        for j in range(3):xyz[j]+=q[j+1]*w
        # Two different radial phases of genuinely nonplanar second/third harmonics.
        # The retained B displacement also remains free with its own coefficient.
        if k=='tube' and np.any(q[5:]):
            u=variable(t,(1,0,0))/L;ph=variable(p,(0,1,0));win=scalar(t,k,'modes')
            sn,cs=ph.sincos()
            for i,(h,skew,sinmode) in enumerate(((2,False,False),(2,False,True),(3,False,False),(3,False,True),
                                                   (1,True,False),(1,True,True),(2,True,False),(2,True,True))):
                if q[5+i]==0:continue
                a,c=(h*ph).sincos();val=a if sinmode else c
                if skew:
                    f=q[5+i]*win*(2*u-1)*val
                    xyz[0]+=f*cs;xyz[1]+=f*sn
                else:xyz[2]+=q[5+i]*win*val
        out=six_arrays(xyz,t.shape)
        if k.startswith('upper'):out=bend_upper(out,q[4])
        return out


def rule(n,angles,phase):
    from r940b_s_bend_complete_shoulders_and_same_material_spatial_solver import Rule
    out=[]
    for k,t,p,_ in Rule(n,angles,phase).blocks:
        if k=='upper-flat':t=1.13+(t-1.13)*(.53/.03)
        out.append((k,t,p,target(k,t,p)))
    return out

class Registered:
    def __init__(self,source,q):
        from r940b_full_latitude_length_centers_and_physical_second_derivatives import compose
        self.compose=compose;self.world=World(source,q[:13]);self.q=np.asarray(q[13:])
        if self.q.shape!=(4,):raise ValueError('four independent angular clock coefficients')
        if np.hypot(*self.q[:2])+2*np.hypot(*self.q[2:])>=.85:
            raise ValueError('angular map lacks certified positive derivative')
    def six(self,k,t,p):
        if k!='tube' or not np.any(self.q):return self.world.six(k,t,p)
        w=scalar(t,k,'modes');phase=variable(p,(0,1,0));s,c=phase.sincos();s2,c2=(2*phase).sincos()
        ph=phase+w*(self.q[0]*s+self.q[1]*c+self.q[2]*s2+self.q[3]*c2)
        z=six_arrays((ph,lift(0.),lift(0.)),t.shape)[:,:,0]
        J=np.zeros((len(t),2,2));J[:,0,0]=1;J[:,1]=z[:,1:3]
        H=np.zeros((len(t),2,2,2));H[:,1]=z[:,[3,4,4,5]].reshape(-1,2,2)
        return self.compose(self.world.six(k,t,z[:,0]),J,H)
