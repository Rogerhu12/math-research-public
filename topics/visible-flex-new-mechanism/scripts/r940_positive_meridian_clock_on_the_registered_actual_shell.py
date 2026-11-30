"""A positive, angle-dependent meridian map with the original hard open collars fixed."""
import numpy as np
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss
from r940_parallel_superellipse_and_two_complete_marked_open_ports import CUTOFF,field,target
from r940_clamped_ambient_fields_and_continuous_one_tenth_diameter_bounds import modes
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import basis,measured


def compose_original(t,p,r,dr,ddr,c):
    n=len(t);v,d,dd=basis(r)
    z=np.stack((r+v@c[:,0],p+v@c[:,1]),axis=1)
    g=np.eye(2)[None,:,:]+np.zeros((n,2,2));g[:,:,0]+=d@c
    b=np.zeros((n,2,2,2));b[:,:,0,0]=dd@c
    j=np.zeros_like(g);j[:,0,:]=dr;j[:,1,1]=1.
    h=np.zeros_like(b);h[:,0]=ddr
    first=g@j
    second=np.einsum('noab,nai,nbj->noij',b,j,j)+np.einsum('noa,naij->noij',g,h)
    return z,first,second


def circular(phi,table):
    n=table.shape[1];factor=n/(2*np.pi);s=phi*factor;j=np.floor(s).astype(int);x=s-j
    ws=(((1-x)**3,3*x**3-6*x*x+4,-3*x**3+3*x*x+3*x+1,x**3),
        (-3*(1-x)**2,9*x*x-12*x,-9*x*x+6*x+3,3*x*x),
        (6*(1-x),18*x-12,6-18*x,6*x))
    ids=(j[:,None]+np.arange(-1,3))%n
    rows=table.T[ids]
    return tuple(np.einsum('nj,njl->nl',np.stack(w,axis=1),rows)*(factor**i/6) for i,w in enumerate(ws))


class Clock:
    @measured('positive_meridian_speed_controls_from_actual_registered_parent')
    def __init__(self,q,c,count=25,angles=48):
        self.c=c.copy()
        self.cuts=np.linspace(CUTOFF,1.,count-2)
        knots=np.r_[[CUTOFF]*3,self.cuts,[1.]*3]
        self.B=BSpline(knots,np.eye(count),3)
        self.Q=self.B.antiderivative()
        self.origin=self.Q(CUTOFF)
        self.mask=np.zeros(count);self.mask[5:-5]=1.
        mid=np.array([np.mean(knots[j+1:j+4]) for j in range(count)])
        ts,ps=np.meshgrid(mid,np.arange(angles)*2*np.pi/angles,indexing='ij')
        t=ts.ravel();p=ps.ravel();v,d,_=basis(t)
        z=field(t+v@c[:,0],p+v@c[:,1]);X=z+modes(z)@q
        Y=(1+d@c[:,0])[:,None]*X[:,1]+(d@c[:,1])[:,None]*X[:,2]
        self.speed=np.linalg.norm(Y,axis=1).reshape(ts.shape)
        self.goal=np.sqrt(target(mid)[:,0,0])
        if not np.all(np.isfinite(self.speed)) or min(np.min(self.speed),np.min(self.goal))<=0:
            raise ArithmeticError('nonpositive guide speed')
        self.nodes,self.weights=leggauss(4)
        integ=self.partial(self.cuts[:-1],self.cuts[1:])
        self.prefix=np.vstack((np.zeros(count),np.cumsum(integ,axis=0)))
        self.mass=self.prefix[-1]
        self.den=self.mass@self.goal

    def partial(self,left,right):
        # Both endpoints belong to one knot span. Four Gauss points integrate degree six.
        half=(right-left)/2
        b=self.B((left[:,None]+right[:,None])/2+half[:,None]*self.nodes)
        return np.einsum('nj,njk,j,n->nk',b@self.mask,b,self.weights,half)

    @measured('implicit_positive_material_map_value_and_two_derivatives')
    def map(self,t,p,sigma):
        if sigma<0. or sigma>1.:raise ValueError('meridian blend outside positivity theorem')
        t,p=np.broadcast_arrays(t,p);t=t.ravel();p=p.ravel();r=t.copy()
        dr=np.zeros((len(t),2));dr[:,0]=1.;ddr=np.zeros((len(t),2,2))
        pick=np.flatnonzero((t>self.B.t[5])&(t<self.B.t[-6])) if sigma else []
        if len(pick):
            z=t[pick];angle=p[pick]
            a,ap,app=circular(angle,self.speed)
            g,gp,gpp=(arr@self.mass/self.den for arr in (a,ap,app))
            k=np.clip(np.searchsorted(self.cuts,z,side='right')-1,0,len(self.cuts)-2)
            I=self.Q(z)-self.origin
            Iw=self.prefix[k]+self.partial(self.cuts[k],z)
            wi=Iw@self.goal
            def dot(x,y):return np.einsum('ij,ij->i',x,y)
            val,btp,btpp=(dot(I-sigma*Iw,aa)+sigma*wi*gg for aa,gg in ((a,g),(ap,gp),(app,gpp)))
            lo=np.full_like(z,CUTOFF);hi=np.ones_like(z)
            for _ in range(48):
                mid=(lo+hi)/2;below=dot(self.Q(mid)-self.origin,a)<val
                lo=np.where(below,mid,lo);hi=np.where(below,hi,mid)
            dest=(lo+hi)/2;b=self.B(z);db=self.B(z,nu=1)
            w=b@self.mask;dw=db@self.mask;av=dot(b,a);ad=dot(db,a);mv=b@self.goal;md=db@self.goal
            rhs=av+sigma*w*(g*mv-av)
            rhs_t=ad+sigma*(dw*(g*mv-av)+w*(g*md-ad))
            rhs_p=(1-sigma*w)*dot(b,ap)+sigma*w*gp*mv
            bx=self.B(dest);a0=dot(bx,a);ar=dot(self.B(dest,nu=1),a);a1=dot(bx,ap)
            ib=self.Q(dest)-self.origin
            rt=rhs/a0;rp=(btp-dot(ib,ap))/a0
            rrtt=(rhs_t-ar*rt*rt)/a0
            rrtp=(rhs_p-a1*rt-ar*rt*rp)/a0
            rrpp=(btpp-dot(ib,app)-2*a1*rp-ar*rp*rp)/a0
            r[pick]=dest;dr[pick]=np.stack((rt,rp),axis=1)
            ddr[pick]=np.stack((rrtt,rrtp,rrtp,rrpp),axis=1).reshape(-1,2,2)
            if np.min(rt)<=0 or not np.all(np.isfinite(ddr)):raise ArithmeticError('inverse speed')
        return compose_original(t,p,r,dr,ddr,self.c)
