"""Keep the two prescribed support meridians and complete all physical horizontal sections."""
from math import comb
import numpy as np
from scipy.interpolate import BPoly,BSpline
from scipy import sparse
from scipy.optimize import linprog
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as graph
import r939_close_the_actual_registered_outer_mirror_lengths_and_every_support_displacement_with_a_decreasing_tilt_between_two_admissible_normal_slope_envelopes as turn

Jet=graph.Jet;PER=2*np.pi

def scalar(h):
    return Jet(h[0],h[1],0.,h[2],0.,0.)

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
    scale=(A*A+B*B).power(.5)
    H=donor.section(z.a[0],theta.a[0]);field=scale*lift(H,z,theta)
    expected=(ax.a[0]*ay.a[0])**2/scale.a[0]**3*H[5]
    return field,expected

def pack(j,rho):
    h,p,b,k,m,hh=j.a
    return np.stack((h,p,k,b,m,rho))

def cutoff(z,lo,hi):
    v=(z-lo)/(hi-lo);x=np.clip(v.a[0],0,1)
    return v.chain(x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x))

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

class Rounded:
    def __init__(self,phase,aspect):
        self.angles=(phase,phase+np.pi/2);self.b=aspect
        self.scale=sum(np.hypot(np.cos(t),aspect*np.sin(t)) for t in self.angles)
    def section(self,z,u):
        h=np.zeros_like(u);hp=h.copy();rho=h.copy()
        for phase in self.angles:
            c=np.cos(u-phase);s=np.sin(u-phase);q=np.hypot(c,self.b*s)
            h+=q;hp+=(self.b**2-1)*s*c/q;rho+=self.b**2/q**3
        return np.stack((h,0*h,0*h,hp,0*h,rho))/self.scale

class Normalized:
    def __init__(self,w,opt):
        self.base=w;self.p=w.p;self.r=w.p.r;self.z=w.z;self.smooth=w.smooth;self.raw_breaks=w.raw_breaks
        self.width=w.width;self.rk=w.rk;self.stops=w.stops;self.nseg=w.nseg
        self.d=min(opt['stop'],.55*w.p.reserve);self.fade=opt['fade']
        if self.d<=0 or self.fade<=0:raise ValueError('Positive true donor stopping distances required')
        self.freeze=[Fixed(w.p.left,w.p.lo+1.5*self.d,opt['samples']),Fixed(w.p.right,w.p.hi-1.5*self.d,opt['samples'])]
        self.profiles=[Rounded(0.,1.),Rounded(0.,opt['rounding']),Rounded(np.pi/4,opt['rounding'])]
        self.knots=np.r_[np.zeros(6),opt['knots'],np.ones(6)]
        self.spline=BSpline(self.knots,np.eye(len(self.knots)-6),5)
        n=len(self.knots)-6;self.weights=np.zeros((n,5))
        xx=np.mean(np.stack([self.knots[k:k+n] for k in range(1,6)]),axis=0)
        smooth=xx**3*(10-15*xx+6*xx**2)
        self.weights[:,0]=1-smooth;self.weights[:,1]=smooth
        self.weights[:6]=[1,0,0,0,0];self.weights[-6:]=[0,1,0,0,0]
    def mirror(self,z):
        uniq,ids=np.unique(z,return_inverse=True)
        return [scalar(self.base.support(uniq,np.full_like(uniq,v))[:,ids]) for v in (0.,np.pi/2)]
    def donor(self,j,z,phi,axes):
        p=self.p;sign=1 if j==0 else -1;start=p.lo if j==0 else p.hi
        dist=sign*(z.a[0]-start);f=self.freeze[j];exact=p.left if j==0 else p.right
        zero=Jet(np.zeros_like(dist))
        finite,rc=pull(f,zero,phi,axes[0]/f.axes[0],axes[1]/f.axes[1])
        use=dist<2*self.d+self.fade
        if use.any():
            v,dp,dd=turn.sl.broad.hard.stopped(dist[use],self.d)
            station=Jet(start+sign*v,dp,0.,sign*dd,0.,0.)
            sub=Jet.array(phi.a[:,use]);q,idx=np.unique(station.a[0],return_inverse=True)
            denom=[lift(exact.section(q,np.full_like(q,t))[:,idx],station,Jet(0*station.a[0])) for t in (0.,np.pi/2)]
            native,rb=pull(exact,station,sub,Jet.array(axes[0].a[:,use])/denom[0],Jet.array(axes[1].a[:,use])/denom[1])
            D=Jet(dist[use],sign);eta=cutoff(D,2*self.d,2*self.d+self.fade)
            finite.a[:,use]=(native*(1-eta)+Jet.array(finite.a[:,use])*eta).a
            rc[use]=rb*(1-eta.a[0])+rc[use]*eta.a[0]
        return pack(finite,rc)
    def components(self,z,u):
        Z=Jet(z,1.);P=Jet(u,0.,1.);axes=self.mirror(z)
        if min(a.a[0].min() for a in axes)<=0:raise ArithmeticError('The prescribed center mirror radius is nonpositive')
        rows=[self.donor(j,Z,P,axes) for j in (0,1)]
        for donor in self.profiles:
            f,r=pull(donor,Z,P,*axes);rows.append(pack(f,r))
        return np.asarray(rows)
    def design(self,z,u):
        H=self.components(z,u);L=self.p.hi-self.p.lo;t=(z-self.p.lo)/L
        B=[self.spline(t,nu=j)/L**j for j in range(3)]
        def f(k,j):return B[j][:,:,None]*H[:,k].T[:,None,:]
        return [a.reshape(len(z),-1) for a in (f(0,0),f(1,0)+f(0,1),f(2,0)+2*f(1,1)+f(0,2),
                f(3,0),f(4,0)+f(3,1),f(5,0))]
    def support(self,z,u):
        z,u=np.broadcast_arrays(z,u);out=np.empty((6,len(z)));p=self.p
        a=z<=p.lo;b=z>=p.hi;i=~(a|b)
        if a.any():out[:,a]=p.left.section(z[a],u[a])
        if b.any():out[:,b]=p.right.section(z[b],u[b])
        if i.any():
            t=(z[i]-p.lo)/(p.hi-p.lo);H=self.components(z[i],u[i])
            lam,dl,ddl=[(self.spline(t,nu=k)@self.weights/(p.hi-p.lo)**k).T for k in range(3)]
            def dot(a,b):return np.sum(a*b,axis=0)
            V=np.stack([dot(lam,H[:,k]) for k in range(6)])
            V[1]+=dot(dl,H[:,0]);V[2]+=2*dot(dl,H[:,1])+dot(ddl,H[:,0]);V[4]+=dot(dl,H[:,3])
            out[:,i]=V
        return out

    def bump(self,z,u,k):
        # The inherited bearing evaluator exposes legacy shape columns, which this field does not use.
        return np.zeros((6,len(z),9))
    def variable(self):
        return np.arange(6,len(self.weights)-6)
    @property
    def delta(self):
        P=self.weights[self.variable()]
        return np.log(np.maximum(1e-15,P[:,1:])/np.maximum(1e-15,P[:,:1]))
    @delta.setter
    def delta(self,value):
        L=np.column_stack((np.zeros(len(value)),value));E=np.exp(L-L.max(axis=1,keepdims=True))
        self.weights[self.variable()]=E/E.sum(axis=1,keepdims=True)
    def variation(self,z,u):
        C=self.design(z,u);ii=self.variable();wt=self.weights[ii]
        out=[]
        for V in C:
            g=V.reshape(len(z),len(self.weights),5)[:,ii];base=np.sum(g*wt[None,:,:],axis=2,keepdims=True)
            out.append(((g[:,:,1:]-base)*wt[None,:,1:]).reshape(len(z),-1))
        return out
    def bending_fit(self,opt):
        w=self;p=w.p;idx=self.variable();n=w.weights.size
        tx=np.unique(np.r_[np.linspace(0,1,opt['fit_z']),w.knots,[.001,.003,.007,.011,.021,.048,.96,.975,.988,.994,.997,.999]])
        z,u=np.meshgrid(p.lo+(p.hi-p.lo)*tx,np.linspace(0,np.pi/2,opt['fit_angles']),indexing='ij')
        z=z.ravel();u=u.ravel();A=self.design(z,u)
        RR=opt['r0']*(1-p.t)+opt['r1']*p.t-p.r
        limit=np.sqrt(np.maximum(.00001,RR*RR-z*z))
        simplex=np.repeat(np.eye(len(self.weights)),5,axis=1)
        bounds=[(opt['min_weight'],1.) if i in idx else (self.weights[i,j],self.weights[i,j]) for i in range(len(self.weights)) for j in range(5)]
        self.weights[idx]=(1-5*opt['min_weight'])*self.weights[idx]+opt['min_weight']
        logs=[]
        def score(a):
            h,pz,k=(A[j]@a for j in (0,1,2));turn=k/np.hypot(1,pz)**3
            return float(max(0.,turn.max()-opt['B'])+13*max(0.,(h-limit).max()))
        for i in range(opt['passes']):
            prev=self.weights.ravel().copy();s=A[1]@prev;g=np.hypot(1,s);m=3*opt['B']*s*g
            base=opt['B']*g**3-m*s;K=A[2]-m[:,None]*A[1]
            def rows(a,j):
                s=np.zeros((len(a),3));s[:,j]=-1
                return sparse.hstack((sparse.csr_matrix(a),sparse.csr_matrix(s)))
            st=np.r_[np.zeros(n),1.,13.,.007]
            # L-infinity motion and small positive mixing leave every live donor direction available.
            U=sparse.vstack((rows(K,0),rows(A[0],1),rows(np.eye(n),2),rows(-np.eye(n),2)))
            rhs=np.r_[base,limit,prev,-prev]
            sol=linprog(st,A_ub=U,b_ub=rhs,A_eq=np.c_[simplex,np.zeros((len(simplex),3))],b_eq=np.ones(len(simplex)),
                        bounds=bounds+[(0,None)]*3,method='highs')
            if not sol.success:raise ArithmeticError(sol.message)
            new=sol.x[:n];best=min((score(prev+a*(new-prev)),a) for a in (0.,.12,.33,.66,1.))
            self.weights[:]=(prev+best[1]*(new-prev)).reshape(self.weights.shape)
            logs.append(dict(iteration=i,rate=best[1],merit=best[0],raw_slacks=sol.x[n:].tolist(),minimum=float(self.weights.min()),
                             sum_error=float(np.max(abs(self.weights.sum(axis=1)-1)))))
            if best[1]==0:break
        return logs
