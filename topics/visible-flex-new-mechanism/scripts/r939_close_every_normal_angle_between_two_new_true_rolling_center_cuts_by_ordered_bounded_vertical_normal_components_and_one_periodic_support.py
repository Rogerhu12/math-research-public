"""Construct one actual support on an entire rolling-center annulus by integrating its bounded normal slope."""
import numpy as np
from scipy.interpolate import BPoly, BSpline, make_interp_spline
from scipy.special import comb,logsumexp
from numpy.polynomial.legendre import leggauss
import r939_construct_an_enlarged_final_round_receiver_and_a_new_initial_nonround_receiver_on_the_same_intrinsic_disk_with_guarded_physical_center_collars as broad

PER=2*np.pi

def bern(n,x):
    k=np.arange(n+1)
    return comb(n,k)*x[...,None]**k*(1-x[...,None])**(n-k)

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

class SlopeWorld(broad.Section):
    def __init__(self,p,opt):
        super().__init__(p,opt,opt['stops'])
        self.width=opt['slope_collar'];self.nz=opt['slope_radial']
        if self.width>=min(p.reserve,(p.hi-p.lo)/8):raise ValueError('Hard continuation ends before protected blending interval')
        self.raw_breaks=np.linspace(p.lo,p.hi,self.nz+1)
        self.coeff=None
    def fit(self,opt):
        ua=PER*np.arange(opt['slope_angles'])/opt['slope_angles']
        batch,self.meta=solve(self.p,ua,opt['slope_degree'],opt['positive'],opt['negative'],opt['vertical_limit'],
                              opt['slope_temperature'],self.nz,opt['slope_gauss'])
        if batch is None:return self.meta
        h,d1,d2,self.normal_controls,self.mix=batch
        bp=BPoly.from_derivatives(self.raw_breaks,list(np.stack((h,d1,d2),axis=1)))
        table=np.r_[bp.c.transpose(2,0,1),bp.c.transpose(2,0,1)[:1]]
        us=np.r_[ua,PER]
        spl=make_interp_spline(us,table,k=5,bc_type='periodic',axis=0)
        self.coeff=spl.c;self.angular_knots=spl.t;self.ready()
        return self.meta
    def ready(self):
        self.angular=BSpline(self.angular_knots,self.coeff,5,axis=0,extrapolate='periodic')
    def raw(self,z,u):
        idx=np.clip(np.searchsorted(self.raw_breaks,z,side='right')-1,0,self.nz-1)
        L=np.diff(self.raw_breaks)[idx];x=(z-self.raw_breaks[idx])/L
        bb=[bern(i,x) for i in (5,4,3)];Y=np.empty((6,len(z)))
        # Each evaluation uses the six radial Bernstein controls in its own cell.
        for k in np.unique(idx):
            active=idx==k
            unique,inv=np.unique(np.mod(u[active],PER),return_inverse=True)
            b0=BSpline(self.angular_knots,self.coeff[:,:,k],5,axis=0,extrapolate='periodic')
            c,ca,caa=[b0(unique,nu=j)[inv] for j in (0,1,2)]
            def dot(a,j):return np.einsum('ij,ij->i',bb[j][active],a)
            Y[0,active]=dot(c,0);Y[1,active]=5*dot(np.diff(c,axis=1),1)/L[active]
            Y[2,active]=20*dot(np.diff(c,n=2,axis=1),2)/L[active]**2
            Y[3,active]=dot(ca,0);Y[4,active]=5*dot(np.diff(ca,axis=1),1)/L[active]
            Y[5,active]=Y[0,active]+dot(caa,0)
        return Y
    def support(self,z,u):
        z,u=np.broadcast_arrays(z,u);V=np.empty((6,len(z)));p=self.p
        lo=z<=p.lo;hi=z>=p.hi;mid=~(lo|hi)
        if lo.any():V[:,lo]=p.left.section(z[lo],u[lo])
        if hi.any():V[:,hi]=p.right.section(z[hi],u[hi])
        if mid.any():V[:,mid]=self.raw(z[mid],u[mid])
        for edge,sg,read in ((p.lo,1,p.left.section),(p.hi,-1,p.right.section)):
            dist=(z-edge)*sg;active=mid&(dist<self.width)
            if not active.any():continue
            x=np.clip((dist[active]/self.width-.18)/.82,0,1);dx=sg/(.82*self.width)
            w=1-x**3*(10+x*(-15+6*x));dw=-30*x*x*(1-x)**2*dx;dd=-60*x*(1-x)*(1-2*x)*dx**2
            D=read(z[active],u[active])-V[:,active]
            V[:,active]+=w*D;V[1,active]+=dw*D[0];V[2,active]+=2*dw*D[1]+dd*D[0];V[4,active]+=dw*D[3]
        for k in range(self.nseg):
            active=(z>self.z[k])&(z<self.z[k+1])
            if active.any() and np.any(self.extra[k]):V[:,active]+=self.bump(z[active],u[active],k)@self.extra[k].ravel()
        return V
