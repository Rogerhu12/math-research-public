"""Two-rim SE(3) development, actual spline/Fourier surface and its complete Cartesian two-jet."""
from copy import copy
import numpy as np
from scipy.interpolate import CubicHermiteSpline, CubicSpline
import codazzi_global_potential as p


def extended(space,n):
    s=copy(space);s.N=n;s.n=np.arange(1,n+1)
    s.kernel=s.e[:,None]*(s.c[:,None]-s.n**2);s.den=np.trapz(s.kernel*s.bump[:,None],s.x,axis=0)
    s.angular=np.stack([p.angular(s.n,k,s.fam) for k in range(1,s.sp["modes"]+1)])
    return s


class Frozen:
    def __init__(self,s,z,max_tail):
        op=s.operators(z);self.s=s;self.z=z.copy();self.op=op
        high=extended(s,max_tail)
        q=high.raw(z)
        ctl=op["control"];j=s.control_mode-1
        rec=s.reserve[0 if ctl["before"]>0 else 1]
        q[:,:,j]+=ctl["packet_multiplier"]*rec[3]
        V,Vx,B=q;self.n=np.arange(max_tail+1)
        ah=np.column_stack((op["mx"]-s.wx,s.eta[:,None]*(Vx+V)))
        bh=np.column_stack((op["m"]-s.w,B))
        yh=np.column_stack((0*s.w,-V*high.n))
        # The same nodal fields, projected constants, signed correction and
        # positive-mean primitive remain frozen through all refinements.
        # Hermite slopes pay Codazzi at the nodes. Interior defects are measured.
        bx=ah+s.e[:,None]*yh*self.n
        yx=-s.e[:,None]*ah*self.n-yh
        self.aspl=CubicSpline(s.x,ah,axis=0)
        self.bspl=CubicHermiteSpline(s.x,bh,bx,axis=0)
        self.yspl=CubicHermiteSpline(s.x,yh,yx,axis=0)
        self.max_tail=max_tail

    def eval(self,x,phi,N,full=False):
        x=np.atleast_1d(x);phi=np.atleast_1d(phi);n=self.n[:N+1]
        co=np.cos(n[:,None]*phi);si=np.sin(n[:,None]*phi)
        a=self.aspl(x)[:,:N+1];b=self.bspl(x)[:,:N+1];y=self.yspl(x)[:,:N+1]
        e,eta,ex,etax,w,wx,c=p.metric(self.s.mat,x)
        A=a@co+wx[:,None];B=b@co+w[:,None];Y=y@si
        if not full:return e,ex,A,Y
        bx=self.bspl(x,1)[:,:N+1];yx=self.yspl(x,1)[:,:N+1]
        AP=-(a*n)@si;BP=-(b*n)@si;YP=(y*n)@co
        G=A*B-Y*Y-(w*wx)[:,None];GP=AP*B+A*BP-2*Y*YP
        D1=bx@co+wx[:,None]-A-e[:,None]*YP
        D2=yx@si-e[:,None]*AP+Y
        D1p=-(bx*n)@si-AP+e[:,None]*((y*n*n)@si)
        D2p=(yx*n)@co+e[:,None]*((a*n*n)@co)+YP
        K=np.sqrt((e[:,None]*G)**2+D1**2+D2**2)
        Kp=np.sqrt((e[:,None]*GP)**2+D1p**2+D2p**2)
        return dict(G=G,Gp=GP,codazzi_b=D1,codazzi_y=D2,connection=K,connection_phi=Kp,
                    curvature=.5*(abs(A+B)+np.sqrt((A-B)**2+4*Y*Y))/(p.A*np.exp(x[:,None])))


def skew(w):
    o=np.zeros(w.shape[:-1]+(3,3))
    o[...,0,1]=-w[...,2];o[...,0,2]=w[...,1]
    o[...,1,0]=w[...,2];o[...,1,2]=-w[...,0]
    o[...,2,0]=-w[...,1];o[...,2,1]=w[...,0]
    return o


def step(w,v):
    n=np.linalg.norm(w,axis=-1);n2=n*n;small=n<.001
    a=np.sinc(n/np.pi)
    b=.5*np.sinc(n/(2*np.pi))**2
    c=np.where(small,1/6-n2/120+n2**2/5040,(1-a)/np.maximum(n2,1e-30))
    U=skew(w);U2=U@U;I=np.eye(3)
    R=I+a[...,None,None]*U+b[...,None,None]*U2
    trans=((I+b[...,None,None]*U+c[...,None,None]*U2)@v[...,None])[...,0]
    return R,trans


def product(A,B):
    R,p0=A;S,q=B
    return R@S,p0+(R@q[...,None])[...,0]


def inverse(A):
    R,x=A;R=R.swapaxes(-1,-2)
    return R,-(R@x[...,None])[...,0]


def rim(r,phi,theta,center):
    c=np.cos(phi);s=np.sin(phi);one=np.ones_like(c);zero=0*c
    C=np.stack((c*np.cos(theta),s,-c*np.sin(theta)),axis=-1)
    T=np.stack((-s*np.cos(theta),c,s*np.sin(theta)),axis=-1)
    N=np.stack((one*np.sin(theta),zero,one*np.cos(theta)),axis=-1)
    return np.stack((C,T,N),axis=-1),r*C+center


def cut(x):
    lo=np.log((p.A+.024)/p.A);hi=np.log((p.B-.024)/p.A)
    t=np.clip((x-lo)/(hi-lo),0.,1.)
    val=t**3*(10+t*(-15+6*t))
    first=30*t*t*(1-t)**2/(hi-lo);second=60*t*(1-t)*(1-2*t)/(hi-lo)**2
    return val[:,None,None],first[:,None,None],second[:,None,None]


def transform(v):
    c=np.fft.rfft(v,axis=1)/v.shape[1]
    if v.shape[1]%2==0:c[:,-1]*=.5
    return c


class World:
    def __init__(self,field,radial,angles,N):
        self.field=field
        x=np.unique(np.r_[field.s.x,np.linspace(0,p.L,radial+1)])
        x=x[np.r_[True,np.diff(x)>3e-11]];x[-1]=p.L
        v=2*np.pi*np.arange(angles)/angles;self.knots=x
        h=np.diff(x);mid=.5*(x[1:]+x[:-1]);q=np.sqrt(3)/6
        def generator(t):
            e,ex,a,y=field.eval(t,v,N)
            om=np.stack((e[:,None]*y,-e[:,None]*a,0*y),axis=-1)
            vel=0*om;vel[...,0]=p.A*np.exp(t)[:,None]*e[:,None]
            return om,vel
        w0,t0=generator(mid-q*h);w1,t1=generator(mid+q*h)
        c0=.25+q;c1=.25-q;d=h[:,None,None]
        left=step(d*(c0*w0+c1*w1),d*(c0*t0+c1*t1))
        right=step(d*(c1*w0+c0*w1),d*(c1*t0+c0*t1))
        path=product(left,right)
        osh=(len(x),len(v),3,3);psh=(len(x),len(v),3)
        OR=np.empty(osh);OF=np.empty(psh);IR=np.empty(osh);IF=np.empty(psh)
        OR[-1],OF[-1]=rim(p.B,v,0.,np.zeros(3))
        for i in range(len(x)-2,-1,-1):
            OR[i],OF[i]=product((OR[i+1],OF[i+1]),inverse((path[0][i],path[1][i])))
        C=OR[0,0,:,0];theta=np.arctan2(-C[2],C[0])
        self.theta=float(theta)
        ref=np.array([np.cos(theta),0.,-np.sin(theta)])
        self.center=OF[0,0]-p.A*ref
        IR[0],IF[0]=rim(p.A,v,theta,self.center)
        for i in range(len(x)-1):
            IR[i+1],IF[i+1]=product((IR[i],IF[i]),(path[0][i],path[1][i]))
        e,ex,a,y=field.eval(x,v,N)
        r=p.A*np.exp(x);re=(r*e)[:,None,None];dre=(r*(e+ex))[:,None,None]
        def deriv(R):
            c=R[...,0];n=R[...,2]
            return re*c,dre*c+(r*e**2)[:,None,None]*a[:,:,None]*n
        ix,ixx=deriv(IR);ox,oxx=deriv(OR)
        g,gx,gxx=cut(x);pos=IF+g*(OF-IF)
        dx=ix+g*(ox-ix)+gx*(OF-IF)
        dxx=ixx+g*(oxx-ixx)+2*gx*(ox-ix)+gxx*(OF-IF)
        pos,dx,dxx=transform(pos),transform(dx),transform(dxx)
        # Specify the actual two analytic plane-circle endpoint jets in Fourier form.
        for row,ang,ctr,rad in ((0,theta,self.center,p.A),(-1,0.,np.zeros(3),p.B)):
            co=rad*.5*np.array([np.cos(ang),-1j,-np.sin(ang)])
            for c in (pos,dx,dxx):
                c[row]=0.;c[row,1]=co
            pos[row,0]=ctr
        length=np.diff(x)[:,None,None];c0=pos[:-1];c1=length*dx[:-1];c2=.5*length**2*dxx[:-1]
        A=pos[1:]-c0-c1-c2;B=length*dx[1:]-c1-2*c2;C=length**2*dxx[1:]-2*c2
        self.coefficients=np.stack((c0,c1,c2,10*A-4*B+.5*C,-15*A+7*B-C,6*A-3*B+.5*C),axis=1)
        pp=np.unique(np.r_[x,mid]);extra=field.eval(pp,2*np.pi*np.arange(4*N+3)/(4*N+3),N,True)
        self.geometry_controls={k:float(np.max(abs(q))) for k,q in extra.items()}
        kk=np.max(extra["connection"],axis=1);self.geometry_controls["integrated_frame_curvature"]=float(np.trapz(kk,pp))
        self.geometry_controls.update(radii=len(x),angles=angles,physical_shape_tail=N,
            maximum_actual_forward_backward_world_gap=float(np.max(np.linalg.norm(OF-IF,axis=-1))),
            true_spoke_tilt=self.theta,minimum_sampled_inner_axis_cosine=float(np.cos(theta)))

    def read(self,r,phi):
        r,phi=np.broadcast_arrays(np.asarray(r),np.asarray(phi));sh=r.shape
        r=r.ravel();phi=phi.ravel();x=np.clip(np.log(r/p.A),0.,p.L)
        i=np.clip(np.searchsorted(self.knots,x,side="right")-1,0,len(self.knots)-2)
        dz=self.knots[i+1]-self.knots[i];t=(x-self.knots[i])/dz
        k=np.arange(self.coefficients.shape[2]);ex=np.exp(1j*phi[:,None]*k);ex[:,1:]*=2
        jets=[]
        def jet(c,t,e,dr,dp):
            c=c[:,dr:]
            powers=np.arange(dr,6);factor=np.ones(len(powers))
            for j in range(dr):factor*=powers-j
            scale=t[:,None]**(powers-dr)*factor
            d=np.einsum("ij,ijkl->ikl",scale,c)
            return np.einsum("ik,ikv->iv",e*(1j*k)**dp,d).real
        # Chunk the outer evaluation to keep the actual high-mode fields compact.
        for lo in range(0,len(r),64):
            idx=slice(lo,min(len(r),lo+64));cc=self.coefficients[i[idx]]
            ts=t[idx];e=ex[idx];dd=dz[idx,None];rr=r[idx,None]
            f=jet(cc,ts,e,0,0);fx=jet(cc,ts,e,1,0)/dd;fp=jet(cc,ts,e,0,1)
            fxx=jet(cc,ts,e,2,0)/dd**2;fxp=jet(cc,ts,e,1,1)/dd;fpp=jet(cc,ts,e,0,2)
            jets.append(np.stack((f,fx/rr,fp,(fxx-fx)/(rr*rr),fxp/rr,fpp),axis=1))
        return np.concatenate(jets).reshape(sh+(6,3))
