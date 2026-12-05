"""Close the genuine ring-23 mirror widths in center height before restoring the entire positive outer normal chart."""
from math import comb
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BPoly
from scipy.special import comb as binom, logsumexp
from numpy.polynomial.legendre import leggauss
import r939_roll_the_new_rounded_receiver_and_native_waist_over_a_single_center_support_and_separate_its_negative_bending_before_comparing_the_outer_material_tensors as old

Jet=old.core.J
op=old.op
PER=2*np.pi

# The ordered Bernstein controls and scalar displacement roots are those of the
# other, independently registered polar pair (source ae7aa02d). Here the two
# meridians are the native ring-23 and rounded receiver fixed-height sections.
def bern(n,x):
    k=np.arange(n+1)
    return binom(n,k)*x[...,None]**k*(1-x[...,None])**(n-k)

def speed(q):
    if np.max(abs(q))>=1:raise ArithmeticError('Vertical normal component exits its regular branch')
    return q/np.sqrt(1-q*q)

def gauss(ncells,ng):
    nodes,wt=leggauss(ng)
    return ((np.arange(ncells)[:,None]+(1+nodes)/2)/ncells).ravel(),np.tile(wt/(2*ncells),ncells)

def controls(p,u,n,B,C,limit,w):
    L=p.hi-p.lo
    left=p.left.section(np.full_like(u,p.lo),u);right=p.right.section(np.full_like(u,p.hi),u)
    def endpoint(V):
        a=np.hypot(1,V[1])
        return V[1]/a,V[2]/a**3
    a,da=endpoint(left);b,db=endpoint(right)
    lo=np.zeros((n+1,len(u)));hi=lo.copy();step=L/n
    for array in (lo,hi):
        array[0]=a;array[1]=a+step*da
        array[n]=b;array[n-1]=b-step*db
    for i in range(2,n-1):
        x=(i-1)*step;y=(n-i-1)*step
        mins=np.stack((lo[1]-C*x,lo[n-1]-B*y,np.full_like(u,-limit)))
        maxs=np.stack((hi[1]+B*x,hi[n-1]+C*y,np.full_like(u,limit)))
        lo[i]=w*logsumexp(mins/w,axis=0)
        hi[i]=-w*logsumexp(-maxs/w,axis=0)
    if np.max(abs(np.stack((lo,hi))))>=.9999:raise ArithmeticError('Endpoint rate exceeds the vertical branch')
    return left,right,lo,hi

def solve(p,u,n,B,C,limit,temp,nz,ng):
    S,T,lo,hi=controls(p,u,n,B,C,limit,temp);L=p.hi-p.lo
    if np.min(hi-lo)<-1e-9:raise ArithmeticError('Inverted ordered slope control envelopes')
    s,w=gauss(nz,ng);Q=bern(n,s);q0=Q@lo;dq=Q@(hi-lo);goal=(T[0]-S[0])/L
    lower=goal-w@speed(q0);upper=w@speed(q0+dq)-goal
    slack=L*np.minimum(lower,upper);where=int(slack.argmin())
    meta=dict(minimum_displacement_room=float(slack[where]),worst_angle=float(u[where]),
              ends=[float(lower.min()*L),float(upper.min()*L)],range=[float(np.min(lo)),float(np.max(hi))])
    if slack.min()<=0:return None,meta
    f0=np.zeros(len(u));f1=np.ones(len(u))
    for _ in range(47):
        mid=(f0+f1)/2;left=w@speed(q0+dq*mid)<goal
        f0=np.where(left,mid,f0);f1=np.where(left,f1,mid)
    theta=(f0+f1)/2;co=lo+theta*(hi-lo)
    full=speed(Q@co)
    rr=np.arange(nz+1)/nz;QC=bern(n,rr)@co;rate=bern(n-1,rr)@(np.diff(co,axis=0)*n/L)
    h=S[0]+np.r_[np.zeros((1,len(u))),np.cumsum((full*w[:,None]).reshape(nz,ng,len(u)).sum(axis=1),axis=0)*L]
    err=abs(h[-1]-T[0]).max()
    h[-1]=T[0]
    d1=speed(QC);d2=rate/(1-QC*QC)**1.5
    meta.update(displacement_residual=float(err),positive_rate_control_upper=float(np.max(np.diff(co,axis=0)*n/L)),
                negative_rate_control_lower=float(np.min(np.diff(co,axis=0)*n/L)),lambda_range=[float(theta.min()),float(theta.max())])
    return (h,d1,d2,co,theta),meta


# The exact normalization, two-jet pullback and finite positive section are from
# 592a15ed5fe5c5b7135b2a3857739e7ff372594e. This family supplies different
# native and upper donors and a different physical height and radial clock.
def lift(values,z,theta):
    h,p,k,b,m,rho=values
    a,zx,zu,zxx,zxu,zuu=z.a;c,tx,tu,txx,txu,tuu=theta.a
    def dd(v,w,t,s,j,l):return p*j+b*l+k*v*w+m*(v*s+w*t)+(rho-h)*t*s
    return Jet(h,p*zx+b*tx,p*zu+b*tu,
               dd(zx,zx,tx,tx,zxx,txx),dd(zx,zu,tx,tu,zxu,txu),dd(zu,zu,tu,tu,zuu,tuu))

def pull(donor,z,phi,ax,ay):
    A=ax*phi.cos();B=ay*phi.sin();v=A.a+1j*B.a;d=v/v[0]
    theta=Jet(np.angle(v[0]),d[1].imag,d[2].imag,(d[3]-d[1]**2).imag,
              (d[4]-d[1]*d[2]).imag,(d[5]-d[2]**2).imag)
    scale=op.physical.root(A*A+B*B)
    H=donor.section(z.a[0],theta.a[0]);field=scale*lift(H,z,theta)
    expected=(ax.a[0]*ay.a[0])**2/scale.a[0]**3*H[5]
    return field,expected

def pack(j,rho):
    h,p,b,k,m,hh=j.a
    return np.stack((h,p,k,b,m,rho))


class Fixed:
    def __init__(self,donor,height,n):
        for count in (n,2*n,4*n):
            u=PER*np.arange(count)/count;V=donor.section(np.full_like(u,height),u)
            vals=np.stack((V[0],V[3],V[5]-V[0]),axis=1)
            self.poly=BPoly.from_derivatives(np.r_[u,PER],np.r_[vals,vals[:1]],extrapolate='periodic')
            D=20*np.diff(self.poly.c,n=2,axis=0)/(PER/count)**2;up=np.zeros_like(self.poly.c)
            for i in range(6):
                for j in range(max(0,i-2),min(3,i)+1):
                    up[i]+=comb(3,j)*comb(2,i-j)/comb(5,i)*D[j]
            self.rhomin=(up+self.poly.c).min()
            self.ok_size=count
            if self.rhomin>1e-7:break
        if self.rhomin<=1e-7:raise ArithmeticError('Frozen donor spline fails its whole-angle positive-radius control test')
        self.axes=self.poly(np.array([0.,np.pi/2]));self.height=height
    def section(self,z,u):
        h=self.poly(u);d=self.poly(u,1);k=self.poly(u,2)
        return np.stack((h,0*h,0*h,d,0*h,h+k))


class Disk:
    def section(self,z,t):
        a=np.ones_like(t);b=np.zeros_like(t)
        return np.stack((a,b,b,b,b,a))

def indexed(j,i):
    return Jet.array(j.a[:,i])

class Body(old.Body):
    def __init__(self,body,opts,time,setting,left,lo,r):
        super().__init__(body,opts,time,opts['design'],left,lo,r)
        self.settings=setting
        self.zr=self.receiver.O+(body.S*body.h-r)*np.cos(body.q/body.h+.006)-.003
        self.zl=lo
        self.closing=None
        p=SimpleNamespace(lo=self.zl,hi=self.zr,left=self.left,right=self.right)
        u=np.array([0.,np.pi/2]);L=self.zr-self.zl
        B=setting['rate']/(2*r)
        self.stage=[]
        # The order is fixed for this physical family. The last step only records
        # whether these two particular closed meridians exist.
        raw,info=solve(p,u,setting['degree'],B,setting['negative'],setting['limit'],
                       .00007,48,12)
        self.info=info
        if raw is None:raise ValueError('Two real mirror displacements are outside this finite turn law: '+str(info))
        h,pz,k,controls,mix=raw
        z=np.linspace(self.zl,self.zr,len(h))
        for idx,(s,j) in enumerate(((self.left,0),(self.right,-1))):
            E=s.section(np.full_like(u,z[j]),u)
            h[j],pz[j],k[j]=E[0],E[1],E[2]
        self.curve=BPoly.from_derivatives(z,np.stack((h,pz,k),axis=1))
        self.bounds=dict(width_control_lower=float(self.curve.c.min()),
            endpoint_slope_rates=[(s.section(np.full_like(u,v),u)[2]/(1+s.section(np.full_like(u,v),u)[1]**2)**1.5).tolist()
                                  for s,v in ((self.left,self.zl),(self.right,self.zr))])
        if self.bounds['width_control_lower']<=0:raise ValueError('A physical meridian width is not known positive from its coefficients')
        self.d=min(setting['stop'],.50*(self.zr-self.right.O),.15*L)
        self.fade=min(.021,L/16)
        self.fixed=[Fixed(self.left,self.zl+self.d/2,512),Fixed(self.right,self.zr-self.d/2,512)]
        self.bounds['positive_frozen_horizontal_radii']=[s.rhomin for s in self.fixed]
        self.disk=Disk()
    def axes(self,z):
        u,idx=np.unique(z,return_inverse=True)
        v=self.curve(u);d=self.curve(u,nu=1);k=self.curve(u,nu=2)
        return [Jet(v[idx,j],d[idx,j],0.,k[idx,j]) for j in range(2)]
    def donor(self,j,Z,T,axes):
        sign=1 if j==0 else -1;edge=self.zl if j==0 else self.zr
        donor=self.left if j==0 else self.right;fixed=self.fixed[j]
        flat=Jet(np.zeros_like(T.a[0]))
        F,rho=pull(fixed,flat,T,axes[0]/fixed.axes[0],axes[1]/fixed.axes[1])
        distance=sign*(Z-edge);mask=distance.a[0]<self.d+self.fade
        if mask.any():
            dist=indexed(distance,mask);local=edge+sign*old.join.stopped(dist,self.d)
            z,idx=np.unique(local.a[0],return_inverse=True)
            denom=[lift(donor.section(z,np.full_like(z,phi))[:,idx],local,Jet(0.*idx)) for phi in (0.,np.pi/2)]
            native,rb=pull(donor,local,indexed(T,mask),
                indexed(axes[0],mask)/denom[0],indexed(axes[1],mask)/denom[1])
            w=old.join.cutoff((dist-self.d)/self.fade)
            F.a[:,mask]=(native*(1-w)+indexed(F,mask)*w).a
            rho[mask]=rb*(1-w.a[0])+rho[mask]*w.a[0]
        return F,rho
    def center(self,z,u):
        z,u=np.broadcast_arrays(z,u);z=z.ravel();u=u.ravel()
        low=z<=self.zl;high=z>=self.zr;inside=~(low|high);out=np.empty((6,len(z)))
        if low.any():out[:,low]=self.left.section(z[low],u[low])
        if high.any():out[:,high]=self.right.section(z[high],u[high])
        if inside.any():
            Z=Jet(z[inside],1.,0.);T=Jet(u[inside],0.,1.)
            a=self.axes(Z.a[0]);left=self.zl+old.join.stopped(Z-self.zl,self.d)
            right=self.zr-old.join.stopped(self.zr-Z,self.d)
            x=(Z-left)/(right-left)
            w=x+self.settings['ease']*(old.join.cutoff(x)-x)
            A,ra=self.donor(0,Z,T,a);B,rb=self.donor(1,Z,T,a)
            M=(1-w)*A+w*B;rm=(1-w.a[0])*ra+w.a[0]*rb
            v=self.settings['ellipse']*16*(w*(1-w))*(w*(1-w))
            E,re=pull(self.disk,Z,T,*a)
            M=M*(1-v)+E*v;rm=rm*(1-v.a[0])+re*v.a[0]
            out[:,inside]=pack(M,rm)
        return out
