"""A C2 polar world with one integrated velocity per mirror and one bounded angular acceleration extension."""
import numpy as np
from scipy.interpolate import BPoly, PchipInterpolator
import r938_redistribute_the_central_gauss_curvature_at_fixed_pole_height_and_radius_moments_while_closing_both_spatial_curves as bound

a,m=bound.a,bound.m
sp=m.d.old.spatial
TAU=2*np.pi
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def separated(values,scale):
    y=np.sort(np.asarray(values))
    return y[np.r_[True,np.diff(y)>max(2e-12,scale*1e-12)]]


class Polar:
    def __init__(self,disk,ruling,opt):
        self.opt=opt;self.ruling=ruling
        self.H,self.R,self.B,self.Pj,self.vj=map(float,[disk[k] for k in ('H','R','B','Pj','vj')])
        self.pole=disk['pole_n'];self.ell=disk['ell'];self.angles=disk['angles'];self.target=disk['D']
        self.param=disk['root_parameters'];cs=disk['base_controls'];self.control=disk['redistribution']
        self.radius=bound.Redistribution(a.Radius(self.R,self.Pj,self.vj,cs[3],float(disk['terminal_slope']),*cs[:3]),self.control)
        self.hard_distance=opt['true_seam_distance'];self.band=np.array(opt['frequency_edges'],dtype=int)
        self.widths=self.R*np.array(opt['width_fractions'])
        angles=TAU*np.arange(opt['native_sampling'])/opt['native_sampling']
        # Only the three primary radial traces are transformed; all their angular
        # derivatives below belong to the same finite functions.
        hard=ruling.rectangle(self.hard_distance,angles)[0]
        self.mir=np.arange(4)*np.pi/2;self.axis_side=np.array([0,1,0,1])
        R=self.R;self.heading=[];self.vel=[];self.intvel=[]
        self.integration_error=[];self.old_n=[]
        self.trace_s=separated(np.r_[0,R*np.geomspace(2e-8,.06,75),np.linspace(0,R,opt['source_stations']),self.radius.breaks,R],R)
        for i in range(2):
            arg=a.Heading(self.radius,self.angles[i],self.target[i],self.pole[i],self.ell[i],self.B,opt['root_integral_stations'],opt['root_integral_order'])
            self.heading.append(arg)
            # Include all smooth switching intervals and the actual end-collar transitions.
            dmax=arg.DR;delta=arg.delta;spare=arg.spare;z,t,eps=self.param[i]
            width=4*eps*z*(1-z);v0=delta*z;b=spare*(1-z)
            changes=np.array([c+sg*h for c,h in ((v0,width*delta),(v0+spare,width*delta),(b,width*spare),(b+delta,width*spare)) for sg in [-1.,1.]])
            probe=np.linspace(0,R,1025);_,d=arg.cumulative(probe)
            points=np.interp(changes,d,probe)
            self.trace_s=separated(np.r_[self.trace_s,arg.grid[[0,-1]],arg.width/3,arg.width,R-arg.width,R-arg.width/3,points],R)
        for i,arg in enumerate(self.heading):
            s=self.trace_s;th,n=arg.physical(s,self.param[i])
            T=np.stack((np.cos(th),-np.sin(th)),axis=1)
            N=np.stack((np.sin(th),np.cos(th)),axis=1)
            nprime=np.gradient(n,s,edge_order=2);nprime[0]=0.
            t1=-n[:,None]*N;t2=-nprime[:,None]*N-n[:,None]**2*T
            records=np.stack((T,t1,t2),axis=1)
            velocity=BPoly.from_derivatives(s,records)
            self.vel.append(velocity);self.intvel.append(velocity.antiderivative())
            self.old_n.append(n)
            position=self.intvel[-1](R)*[1.,-1.]
            self.integration_error.append(position-self.target[i])
        self.rim_cache={}
        base=self.low(np.array([R]),angles)[:,:,0]
        residual=np.asarray(hard)*np.array([1.,-1.,1.])[:,None,None,None]-base
        count=len(angles);co=np.fft.rfft(residual[:,0],axis=1)/count;co[:,1:-1]*=2
        self.fourier=[(np.arange(lo,hi),co[:,lo:hi]) for lo,hi in zip(np.r_[0,self.band[:-1]],self.band)]
        self.axis_rim=self.rim_data(self.mir)
        # The signed forcing is defined by one continuous function of log radius.
        # Its two primitives, including their constants, are integrated from that function.
        y=np.log(self.trace_s[1:]/R);d=self.forcing(self.trace_s[1:])
        self.force_pre_closure=d[-1].copy()
        # Define this correction at all radii including between grid points. Subtraction
        # enforces the same hard angular acceleration even for a finite registered donor.
        correction=sp.cutoff(R-self.trace_s[1:],self.widths[0])[0]
        d-=correction[:,None,None]*d[-1:].copy();d[-1]=0.
        self.y=y;self.dtab=d;self.forces=PchipInterpolator(y,d,axis=0,extrapolate=False)
        self.F=self.forces.antiderivative(2);self.F1=self.F.derivative()
        self.joins=np.exp(y)*R

    def curve(self,s):
        out=np.empty((3,len(s),2,2))
        for i in range(2):
            out[0,:,i]=self.intvel[i](s);out[0,:,i,1]+=self.H
            out[1,:,i]=self.vel[i](s);out[2,:,i]=self.vel[i].derivative()(s)
        return out

    def low(self,s,u):
        curve=self.curve(s);p,v,k=self.radius.evaluate(s);pd=[p,v,-p*k]
        res=np.zeros((3,3,len(s),len(u),3));u=np.asarray(u)
        for j in range(3):
            c1=np.cos(u+j*np.pi/2);s1=np.sin(u+j*np.pi/2)
            c3=3**j*np.cos(3*u+j*np.pi/2);s3=3**j*np.sin(3*u+j*np.pi/2)
            c2=2**j*np.cos(2*u+j*np.pi/2)
            const=float(j==0)
            for i in range(3):
                r0,z0=curve[i,:,0].T;r1,z1=curve[i,:,1].T;p=pd[i]
                res[i,j,:,:,0]=(r0[:,None]*(3*c1+c3)+p[:,None]*(c1-c3))/4
                res[i,j,:,:,1]=(r1[:,None]*(3*s1-s3)+p[:,None]*(s1+s3))/4
                res[i,j,:,:,2]=(z0[:,None]*(const+c2)+z1[:,None]*(const-c2))/2
        # Angular differentiation annihilates the constant pole height. Form its
        # small variation before adding H to avoid cancellation of two O(H) terms.
        dz=np.stack([q(s)[:,1] for q in self.intvel],axis=1)
        for j in (1,2):
            c2=2**j*np.cos(2*u+j*np.pi/2)
            res[0,j,:,:,2]=((dz[:,0]-dz[:,1])/2)[:,None]*c2
        return res

    def rim_data(self,u):
        u=np.asarray(u);key=u.tobytes()
        if key in self.rim_cache:return self.rim_cache[key]
        true=self.ruling.rectangle(self.hard_distance,u)[0]*np.array([1.,-1.,1.])[:,None,None,None]
        remains=true-self.low(np.array([self.R]),u)[:,:,0]
        blocks=[]
        for k,co in self.fourier:
            basis=np.exp(1j*np.outer(k,u))
            comp=np.stack([np.einsum('ikc,ku->iuc',co,(1j*k[:,None])**j*basis).real for j in range(3)],axis=1)
            blocks.append(comp);remains-=comp
        blocks.append(remains);self.rim_cache[key]=blocks
        return blocks

    def base(self,s,u,blocks=None):
        res=self.low(s,u)
        for w,trace in zip(self.widths,self.rim_data(u) if blocks is None else blocks):
            coeff=sp.cardinal(s-self.R,w,1)
            res+=np.einsum('ikr,kjuc->ijruc',coeff,trace,optimize=True)
        return res

    def forcing(self,s):
        Y=self.base(s,self.mir,self.axis_rim);T=Y[1,0]
        T=T/np.maximum(1e-25,np.linalg.norm(T,axis=-1,keepdims=True))
        et=np.column_stack((-np.sin(self.mir),np.cos(self.mir),np.zeros(4)))
        N=np.cross(T,et[None]);p,v,k=self.radius.evaluate(s)
        ell=np.empty((len(s),2))
        for i,arg in enumerate(self.heading):
            n=arg.physical(s,self.param[i])[1];ell[:,i]=self.ell[i]
            np.divide(k,n,out=ell[:,i],where=n>1e-14)
        return -p[:,None,None]*v[:,None,None]*T-(p**2)[:,None,None]*ell[:,self.axis_side,None]*N-Y[0,2]

    def prim(self,x,i,which):
        x=np.asarray(x);z=np.clip(x,self.y[0],0.);bank=(self.F,self.F1,self.forces)[which]
        out=bank(z)[...,i,:].copy();below=x<self.y[0]
        if below.any():
            h=x[below]-self.y[0];d=self.dtab[0,i];k=np.array([3.,3.,4.])
            t=np.exp(h[:,None]*k)
            if which==0:out[below]+=d*((t-1)/k**2-h[:,None]/k)+h[:,None]*self.F1(self.y[0])[i]
            if which==1:out[below]+=d*(t-1)/k
            if which==2:out[below]=d*t
        if np.any(x>8e-15):raise ValueError('Angular acceleration extension crosses genuine shoulder')
        return out

    def evaluate(self,s,u,scale,cap):
        s=np.asarray(s);u=np.asarray(u);R=self.R;Q=np.pi/2
        if min(s)<=0 or max(s)>R+2e-14:raise ValueError('Positive polar radius required for regular coordinates')
        whole=self.base(s,u);six=np.stack([whole[i,j] for i,j in ORD])
        x=np.minimum(np.log(s/R),0.)
        z=-x/(2*scale*cap);tanh=np.tanh(z);w=cap*tanh
        wp=-(1-tanh*tanh)/(2*scale);wpp=-(1-tanh*tanh)*tanh/(2*scale*scale*cap)
        for i,u0 in enumerate(self.mir):
            t=(u-u0+np.pi)%TAU-np.pi
            rows,cols=np.nonzero(abs(t[None,:])<w[:,None])
            if len(rows)==0:continue
            X=x[rows];T=t[cols];r=s[rows];W=w[rows]
            f=self.prim(X,i,0);f1=self.prim(X,i,1);d0=self.prim(X,i,2)
            h=scale*T;fp=self.prim(X+h,i,0);fm=self.prim(X-h,i,0)
            pp=self.prim(X+h,i,1);pm=self.prim(X-h,i,1)
            dp=self.prim(X+h,i,2);dm=self.prim(X-h,i,2)
            g=(fp+fm-2*f)/(2*scale**2);gx=(pp+pm-2*f1)/(2*scale**2);gt=(pp-pm)/(2*scale)
            gxx=(dp+dm-2*d0)/(2*scale**2);gxt=(dp-dm)/(2*scale);gtt=(dp+dm)/2
            lo=np.minimum(X-h,X+h);hi=np.maximum(X-h,X+h)
            below=hi<self.y[0]
            if below.any():
                k=np.array([3.,3.,4.]);dd=d0[below];hh=h[below,None]*k
                g[below]=dd*(2*np.sinh(hh/2)**2)/(k*scale)**2
                gx[below]=k*g[below];gxx[below]=k*k*g[below]
                gt[below]=dd*np.sinh(hh)/(k*scale);gxt[below]=k*gt[below];gtt[below]=dd*np.cosh(hh)
            same=(lo>=self.y[0])&(np.searchsorted(self.y,lo,side='right')==np.searchsorted(self.y,hi,side='right'))
            if same.any():
                xx=X[same];hh=h[same,None];tt=T[same,None];d=d0[same]
                d1=self.forces(xx,nu=1)[:,i];d2=self.forces(xx,nu=2)[:,i];d3=self.forces(xx,nu=3)[:,i]
                g[same]=tt**2/2*(d+hh**2*d2/12);gx[same]=tt**2/2*(d1+hh**2*d3/12)
                gt[same]=tt*(d+hh**2*d2/6);gxx[same]=tt**2*d2/2
                gxt[same]=tt*(d1+hh**2*d3/6);gtt[same]=d+hh**2*d2/2
            center=(T==0.)
            if center.any():
                for val in (g,gx,gt,gxx,gxt):val[center]=0
                gtt[center]=d0[center]
            q=abs(T)/W;sg=np.sign(T);chi,chi1,chi2=sp.cutoff(q,1.)
            qx=-q*wp[rows]/W;qt=sg/W
            qxx=q*(2*(wp[rows]/W)**2-wpp[rows]/W);qxt=-qt*wp[rows]/W
            cx=chi1*qx;ct=chi1*qt;cxx=chi2*qx*qx+chi1*qxx;ctt=chi2*qt*qt;cxt=chi2*qx*qt+chi1*qxt
            def times(z,v):return z[:,None]*v
            v=times(chi,g);vx=times(cx,g)+times(chi,gx);vt=times(ct,g)+times(chi,gt)
            vxx=times(cxx,g)+2*times(cx,gx)+times(chi,gxx)
            vxt=times(cxt,g)+times(cx,gt)+times(ct,gx)+times(chi,gxt);vtt=times(ctt,g)+2*times(ct,gt)+times(chi,gtt)
            for k,delta in enumerate((v,vx/r[:,None],vt,(vxx-vx)/r[:,None]**2,vxt/r[:,None],vtt)):
                six[k,rows,cols]+=delta
        return six
