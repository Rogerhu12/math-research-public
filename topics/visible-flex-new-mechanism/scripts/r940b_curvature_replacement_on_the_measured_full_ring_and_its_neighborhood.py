"""Local true Cartesian replacements for the 137-angle curvature peak on the current sleeve."""
import numpy as np
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import L
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def step(s):
    z=np.clip(s,0.,1.)
    return z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z)


class RingRepair:
    def __init__(self,parent,a,b,p0,power,coeff):
        self.parent=parent;self.a=float(a);self.b=float(b);self.p0=float(p0);self.power=int(power)
        self.coeff=np.asarray(coeff);self.mode=np.arange(self.coeff.shape[1])
        if not 0<self.a<self.b<L:raise ValueError('repair must lie in free tube')
    @classmethod
    def build(cls,parent,c,p0,width,power,n=129):
        a=max(.015,c-width);b=min(L-.015,c+width)
        p=2*np.pi*np.arange(n)/n;h=b-a
        ya=parent.six('tube',np.full(n,a),p);yb=parent.six('tube',np.full(n,b),p)
        # A cubic over the full radial gap from both actual end locations and speeds.
        a0=ya[:,0];a1=h*ya[:,1];e=yb[:,0]-a0;v=h*yb[:,1]
        coef=np.fft.rfft(np.stack((a0,a1,3*e-2*a1-v,-2*e+a1+v)),axis=1)/n
        return cls(parent,a,b,p0,power,coef)
    def six(self,k,t,p):
        t=np.asarray(t);p=np.asarray(p);out=np.zeros((len(t),6,3))
        i=(t>self.a)&(t<self.b)
        if k!='tube' or not np.any(i):return out
        t=t[i];p=p[i];h=self.b-self.a;x=(t-self.a)/h
        coeff=self.coeff;phase=np.exp(1j*p[:,None]*self.mode)
        def value(r,ang):
            if r==0:B=np.stack((np.ones_like(x),x,x*x,x**3),axis=1)
            elif r==1:B=np.stack((np.zeros_like(x),np.ones_like(x),2*x,3*x*x),axis=1)/h
            else:B=np.stack((np.zeros_like(x),np.zeros_like(x),2*np.ones_like(x),6*x),axis=1)/h**2
            z=np.einsum('nr,rmk->nmk',B,coeff,optimize=True)
            s=np.einsum('nm,nmk->nk',phase[:,1:]*(1j*self.mode[1:])**ang,z[:,1:]).real*2
            return s+z[:,0].real if ang==0 else s
        dif=np.stack([value(r,j) for r,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
        dif-=self.parent.six(k,t,p)
        l,ld,ldd=step(4*x);r,rd,rdd=step(4*(1-x));scale=4/h
        w=l*r;wt=scale*(ld*r-l*rd);wtt=scale**2*(ldd*r-2*ld*rd+l*rdd)
        base=(1+np.cos(p-self.p0))/2;m=self.power
        ph=base**m;ph1=np.zeros_like(p);ph2=np.zeros_like(p)
        if m:
            db=-.5*np.sin(p-self.p0);ddb=-.5*np.cos(p-self.p0)
            ph1=m*base**(m-1)*db;ph2=m*base**(m-1)*ddb
            if m>=2:ph2+=m*(m-1)*base**(m-2)*db**2
        w,wt,wp,wtt,wtp,wpp=(z[:,None] for z in (w*ph,wt*ph,w*ph1,wtt*ph,wt*ph1,w*ph2))
        y,u,v,uu,uv,vv=np.moveaxis(dif,1,0)
        out[i]=np.stack((w*y,wt*y+w*u,wp*y+w*v,wtt*y+2*wt*u+w*uu,
            wtp*y+wt*v+wp*u+w*uv,wpp*y+2*wp*v+w*vv),axis=1)
        return out


@measured('actual_radial_and_angular_Cartesian_curvature_replacement_fields')
def make(parent,rows):
    ss=sorted((r for r in rows if r['curvature_site'][0]=='tube'),key=lambda r:-r['max_principal'])
    sites=[(4.663043478260869,3.129209733641337)]
    for row in ss:
        _,t,p=row['curvature_site']
        if all(abs(t-z)>.085 or abs(np.angle(np.exp(1j*(p-a))))>.20 for z,a in sites):sites.append((t,p))
        if len(sites)>=3:break
    return [RingRepair.build(parent,t,p,width,j) for t,p in sites for width in (.12,.25,.48) for j in (0,4)]


def pocket137():
    t,p=4.663043478260869,3.129209733641337
    tt,pp=np.meshgrid(t+np.array([-.095,-.045,-.020,-.007,-.001,0.,.001,.007,.020,.045,.095]),
        p+np.array([-.23,-.12,-.05,-.015,0.,.015,.05,.12,.23]),indexing='ij')
    return tt.ravel(),pp.ravel()
