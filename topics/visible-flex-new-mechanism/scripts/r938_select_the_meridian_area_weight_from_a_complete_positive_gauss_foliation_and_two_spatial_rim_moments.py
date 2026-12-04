"""Choose a radial metric from the registered projected area and the circumference of two physical rims."""
from math import comb
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy.optimize import linprog


TAU=2*np.pi
def norm(x):return np.linalg.norm(x,axis=-1)
def unit(x):return x/norm(x)[...,None]
def dtheta(y):
    n=len(y);k=np.arange(n//2+1,dtype=float)
    if n%2==0:k[-1]=0
    return np.fft.irfft(1j*k.reshape((-1,)+(1,)*(y.ndim-1))*np.fft.rfft(y,axis=0),n=n,axis=0)
def pspline(x,y):
    return CubicSpline(np.r_[x,x[0]+TAU],np.concatenate((y,y[:1])),bc_type='periodic',extrapolate='periodic')
def bern(n,v):
    v=np.atleast_1d(v)
    return np.column_stack([comb(n,i)*v**i*(1-v)**(n-i) for i in range(n+1)])
def card(C,theta,der=0):
    n=len(C);s=np.asarray(theta)*(n/TAU);ii=np.floor(s).astype(int);f=s-ii
    if der==0:b=[(1-f)**3,3*f**3-6*f*f+4,-3*f**3+3*f*f+3*f+1,f**3]
    else:b=[-3*(1-f)**2,9*f*f-12*f,-9*f*f+6*f+3,3*f*f]
    return sum(w[:,None]*C[(ii+i-1)%n] for i,w in enumerate(b))*(n/TAU)**der/6
def hard_rims(native,core,state,left):
    X,N,u,th=[native[k] for k in ('X','N','u','theta')]
    theta=np.unwrap(np.arctan2(N[:,1],N[:,0]));dp=1+dtheta(theta-th);du=1+dtheta(u-th)
    if min(np.diff(np.r_[theta,theta[0]+TAU]))<=0 or min(dp)<=0 or min(du)<=0:raise ValueError('Native Gauss or material longitude folds')
    A=.5*np.cross(X,dtheta(X)).mean(axis=0);p=float(native['P'])
    a=dict(f=pspline(theta,N[:,2]),j=pspline(theta,du/dp),P=p,t=-float(state['v']),area=A,
           flux=p*left['left'][1,0].mean(axis=0),center=X.T@(du/len(du)),
           c=float(pspline(theta,u-theta)(0.)),hard_derivative_min=float(dp.min()))
    # The four mirror rows supplement this uniform shifted grid in the archived polar donor.
    allu=core['u'];keep=np.array([min(abs((x-np.arange(4)*TAU/4+np.pi)%TAU-np.pi))>2e-11 for x in allu])
    z=allu[keep];W=core['six_physical_jets'][:,-1][:,keep];PR=float(core['P'])
    if len(z)!=389 or np.max(abs(np.diff(np.r_[z,z[0]+TAU])-TAU/len(z)))>1e-11:raise ValueError('Unexpected original polar quadrature')
    Y,T,U,A2,B2,C2=W;n=unit(np.cross(U,T));q=np.cross(C2,T)+np.cross(U,B2)
    nu=(q-n*np.sum(n*q,axis=1)[:,None])/norm(np.cross(U,T))[:,None]
    ang=np.unwrap(np.arctan2(n[:,1],n[:,0]));ds=(n[:,0]*nu[:,1]-n[:,1]*nu[:,0])/(1-n[:,2]**2)
    if min(np.diff(np.r_[ang,ang[0]+TAU]))<=0 or min(ds)<=0:raise ValueError('Polar Gauss longitude folds')
    b=dict(f=pspline(ang,n[:,2]),j=pspline(ang,1/ds),P=PR,t=float(core['t']),area=.5*np.cross(Y,U).mean(axis=0),
           flux=PR*T.mean(axis=0),center=Y.mean(axis=0),c=float(pspline(ang,z-ang)(0.)),hard_derivative_min=float(ds.min()))
    for row,eu,uu in [(a,unit(left['left'][0,1]),left['u']),(b,unit(U),z)]:
        f0=float(row['f'](0.));fr=unit(pspline(uu,eu)(row['c']))
        row['phase']=float(np.arctan2(fr@np.array([-f0,0.,np.sqrt(1-f0*f0)]),fr[1]))
    return a,b


class PositiveGraph:
    """Every angular coefficient has positive radial derivative; the periodic cubic basis is nonnegative."""
    def __init__(self,ends,n,degree,contrast,mode,tilt,split):
        self.ends=ends;self.n=n;self.degree=degree;self.th=TAU*np.arange(n)/n
        a,b=ends;th=self.th;f=a['f'](th);g=b['f'](th)
        jl=a['j'](th);jr=b['j'](th);jl/=jl.mean();jr/=jr.mean()
        self.shifts=[float(a['t']-f.mean()),float(b['t']-g.mean())]
        f=f+self.shifts[0];g=g+self.shifts[1]
        span=g-f
        if min(np.r_[jl,jr,span])<=0:raise ValueError('Unordered measured raw angular coefficients')
        m=degree
        dl=min(b['t']-a['t'],.22*(m+1)*min(span/jl))*jl
        dr=min(b['t']-a['t'],.22*(m+1)*min(span/jr))*jr
        gap=(m+1)*span-dl-dr
        # Distribute each longitude's positive remaining height among finite radial Bernstein controls.
        # Contrast changes the physical normal-height variance at interior latitudes.
        z=np.arange(1,m)/m
        angle=np.cos(mode*th);second=np.cos(2*mode*th)
        radial=np.tanh((z-split)/.20)
        logits=contrast*angle[:,None]*radial+tilt*second[:,None]*np.sin(TAU*z)
        q=np.exp(logits-logits.max(axis=1)[:,None]);q/=q.sum(axis=1)[:,None]
        D=np.column_stack((dl,gap[:,None]*q,dr))
        self.H=np.column_stack((f,f[:,None]+np.cumsum(D/(m+1),axis=1)))
        if np.max(abs(self.H[:,-1]-g))>4e-15 or np.min(np.diff(self.H,axis=1))<=0:raise ValueError('Broken nested controls')
        self.mean=self.H.mean(axis=0);self.D=(m+1)*np.diff(self.H,axis=1);self.dv=self.D.mean(axis=0)
        ga,gw=np.polynomial.legendre.leggauss(4)
        qth=(self.th[:,None]+(ga+1)*np.pi/n).ravel();ww=np.tile(gw/(2*n),n)
        vals=card(self.H,qth);dv=(m+1)*np.diff(vals,axis=1);self.cross=vals.T@(ww[:,None]*dv)
        self.cubic_endpoint_error=[]
        hh=np.linspace(0.,TAU,3*n,endpoint=False)+.0037
        leftj=card(self.D[:,:1],hh)[:,0]/self.dv[0];rightj=card(self.D[:,-1:],hh)[:,0]/self.dv[-1]
        for i,j0,ref in [(0,leftj,a),(-1,rightj,b)]:
            self.cubic_endpoint_error.append(dict(gauss_height=float(max(abs(card(self.H[:,i:i+1] if i==0 else self.H[:,-1:],hh)[:,0]-ref['f'](hh)))),
                                                       density=float(max(abs(j0-ref['j'](hh))))))
    def radial(self,x):
        x=np.atleast_1d(x);v=x**3;m=self.degree
        h=bern(m+1,v);d=bern(m,v);t=h@self.mean;dv=d@self.dv;tx=3*x*x*dv
        mz=np.einsum('si,ij,sj->s',h,self.cross,d)/dv
        return t,tx,mz
    def finite_field(self,x,th):
        m=self.degree;v=x**3;hh=bern(m+1,[v])[0];d=bern(m,[v])[0];d2=m*(bern(m-1,[v])[0]@np.diff(np.eye(m+1),axis=0))
        hv=self.H@hh;zv=self.D@d;zvv=self.D@d2;mv=zv.mean();mvv=zvv.mean()
        jc=zv/mv;jx=3*x*x*(zvv*mv-zv*mvv)/mv**2
        J=card(jc[:,None],th)[:,0];Z=card(hv[:,None],th)[:,0];Zth=card(hv[:,None],th,1)[:,0]
        b=np.sqrt(1-Z*Z);nu=np.hypot(b,Zth/b)/J
        return Z,J,nu,hv,jc,jx


class AreaClock:
    def __init__(self,graph,S,panels,sites,angular,B,D):
        self.G=graph;self.S=S;self.B=B;self.ends=graph.ends
        self.stop=.965;self.knots=np.r_[[0.]*3,np.linspace(0,self.stop,panels+1),[self.stop]*3]
        self.basis=BSpline(self.knots,np.eye(len(self.knots)-4)[:,:-3],3,extrapolate=False)
        self.count=self.basis.c.shape[1]
        self.sites=np.unique(np.r_[np.linspace(0,1,sites),self.knots,.925,self.stop,1.])
        self.g,self.gw=np.polynomial.legendre.leggauss(30)
        self.endS=107*D*D/300 # necessary whole upper-half area per turn for D/10 reach
        self.caparea=S*S*(1-self.ends[1]['t'])
        self.P0,self.PR=[e['P'] for e in self.ends]
        self.A=(self.ends[0]['area']-self.ends[1]['area'])
        self.M=(self.ends[0]['flux']-self.ends[1]['flux'])
        self.R=(self.P0**2-self.PR**2)/2
        self.prefix=self.integrals(self.sites)
        self.theta=TAU*(np.arange(angular)+.37)/angular
        self.nu=np.array([max(graph.finite_field(x,self.theta)[2]) for x in self.sites])
    def eta(self,x):
        x=np.atleast_1d(x);t,tx,z=self.G.radial(x);s=np.clip((x-.925)/(self.stop-.925),0.,1.)
        w=s**3*(10+s*(-15+6*s))
        base=tx*((1-w)/self.B**2+w*self.S**2)
        b=np.nan_to_num(self.basis(np.minimum(x,self.stop)))*(x<self.stop)[:,None]
        return np.column_stack((base,b))
    def integrals(self,edges):
        l,r=edges[:-1],edges[1:];x=((l+r)[:,None]+(r-l)[:,None]*self.g)/2;t,tx,mz=self.G.radial(x.ravel())
        eta=self.eta(x.ravel());w=((r-l)[:,None]*self.gw/2).ravel()
        a=(eta[:,None,:]*(w[:,None]*np.column_stack((t,mz,np.ones_like(t))))[:,:,None]).reshape(len(l),len(self.g),3,-1).sum(axis=1)
        return np.concatenate((np.zeros((1,3,a.shape[-1])),np.cumsum(a,axis=0)))
    def solve(self,cap,angular_gate=True):
        # Coefficients multiply nonnegative clamped functions. A positive first coefficient gives an open finite clock at x=0.
        I=self.prefix;B=self.B
        ub=list(2*I[:,0,1:]) if angular_gate else [];rhs=list(self.P0**2-(self.nu/B)**2-2*I[:,0,0]) if angular_gate else []
        ub.append(I[-1,2,1:]);rhs.append(self.endS-self.caparea-I[-1,2,0])
        A0=I[-1,0];A1=I[-1,1];q=np.zeros(self.count+1);q[-1]=1
        ineq=np.column_stack((np.array(ub),np.zeros(len(ub))))
        ineq=np.vstack((ineq,np.r_[A1[1:],-1.],np.r_[-A1[1:],-1.]))
        bounds=[(.003,cap)]+[(0,cap)]*(self.count-1)+[(0,None)]
        aa=np.r_[A0[1:],0.][None,:];yy=np.r_[rhs,self.A[2]-A1[0],A1[0]-self.A[2]]
        sol=linprog(q,A_ub=ineq,b_ub=yy,A_eq=aa,b_eq=[self.R-A0[0]],bounds=bounds,method='highs')
        out=dict(success=bool(sol.success),solver_status=int(sol.status),reason=sol.message,angular_gate=angular_gate)
        if sol.success:
            # Refine the genuine moment optimum by the smallest maximum adjacent control change.
            # The original angular/radius constraints stay in force. This is a new secondary LP.
            m=self.count;dif=np.diff(np.eye(m),axis=0)
            C=np.hstack((ineq[:,:-1],np.zeros((len(ineq),1))))
            rr=yy.copy();rr[-2:]+=sol.x[-1]+2e-9
            mat=np.vstack((C,np.column_stack((dif,-np.ones(m-1))),np.column_stack((-dif,-np.ones(m-1)))))
            opt=linprog(q,A_ub=mat,b_ub=np.r_[rr,np.zeros(2*(m-1))],A_eq=aa,b_eq=[self.R-A0[0]],bounds=bounds,method='highs')
            out['secondary_lp']=dict(success=bool(opt.success),message=opt.message)
            c=(opt.x if opt.success else sol.x)[:-1];Q=np.r_[1.,c];end=I[-1]@Q
            out.update(area_defect=float(end[1]-self.A[2]),radius_residual=float(end[0]-self.R),annular_area_per_turn=float(end[2]),
                       minimum_sampled_angular_budget=float(np.min(self.P0**2-2*(I[:,0]@Q)-(self.nu/B)**2)),
                       coefficient_max=float(c.max()),span=cap)
            return out,c
        return out,None

def prim(C,theta):
    C=np.atleast_2d(C);n=len(C);cells=np.arange(n)*TAU/n;h=TAU/n;g=1/np.sqrt(3.)
    lo=card(C,cells+h*(1-g)/2);hi=card(C,cells+h*(1+g)/2)
    pref=np.vstack((np.zeros(C.shape[1]),np.cumsum((lo+hi)*h/2,axis=0)))
    q=np.asarray(theta)%TAU;k=np.floor(q/h).astype(int).clip(max=n-1);a=cells[k];l=q-a
    return pref[k]+l[:,None]*(card(C,a+l*(1-g)/2)+card(C,a+l*(1+g)/2))/2


def phase_parameters(G):
    a,b=G.ends;dc=(b['c']-a['c']+np.pi)%TAU-np.pi
    z,w=np.polynomial.legendre.leggauss(48);x=(1+z)/2
    t,tx,_=G.radial(x);I=(w/2)@(t*30*x*x*(1-x)**2)
    mass=(w/2)@(tx*64*x**3*(1-x)**3);raw=b['phase']-a['phase']-dc*I
    return dc,-((raw+np.pi)%TAU-np.pi)/mass


def frames(G,x,th,phase_args):
    dc,bump=phase_args;z,w=np.polynomial.legendre.leggauss(32)
    q=(1+z)*x/2;qt=G.radial(q)[0]
    der=lambda q:dc*30*q*q*(1-q)**2+bump*192*q*q*(1-q)**2*(1-2*q)
    phi=G.ends[0]['phase']+x/2*w@(qt*der(q));t,tx,_=G.radial([x]);t=t[0];tx=tx[0]
    Z,J,Nu,h,j,jx=G.finite_field(x,th);P=prim(np.column_stack((h,j,jx)),th)
    ang=phi+t*P[:,1]-P[:,0];b=np.sqrt(1-Z*Z);ct=np.cos(th);st=np.sin(th)
    N=np.column_stack((b*ct,b*st,Z));az=np.column_stack((-st,ct,0*ct));bz=np.column_stack((-Z*ct,-Z*st,b))
    e=np.cos(ang)[:,None]*az+np.sin(ang)[:,None]*bz;T=np.cross(N,e)
    zth=card(h[:,None],th,1)[:,0]
    U=(b[:,None]*az+(zth/b)[:,None]*bz)/J[:,None]
    X=(tx*J/b)[:,None]*bz-(der(x)+P[:,2])[:,None]*U
    return N,J,e,T,U,X


def measure(C,c,nr,na):
    G=C.G;a,b=G.ends;Q=np.r_[1.,c];B=C.B
    E=np.unique(np.r_[C.sites,np.linspace(0,1,nr),.925,C.stop]);I=C.integrals(E)
    # Include all actual angular spline intervals at offset probes, separately from the LP's sites.
    theta=TAU*(np.arange(na)+.714)/na
    eta=C.eta(E)@Q;t,tx,mz=G.radial(E);p2=C.P0**2-2*(I[:,0]@Q)
    if min(p2)<=0 or min(eta)<=0:raise ValueError('Degenerate recovered metric')
    p=np.sqrt(p2);ds=eta/p;K=tx/eta;ang=phase_parameters(G)
    height=[];period=[];cur=[];sp=[];roots=[];Mlo=[];Mhi=[]
    for i,x in enumerate(E):
        N,J,e,T,U,X=frames(G,x,theta,ang)
        ut=U/p[i];ss=X/ds[i];a0=np.sum(ut*ut,axis=1);d0=np.sum(ss*ss,axis=1);b0=np.sum(ut*ss,axis=1)
        kval=np.sqrt((a0+d0)/2+np.hypot((a0-d0)/2,b0))
        curl=np.sum(U*T,axis=1)*ds[i]-p[i]*np.sum(X*e,axis=1)
        height.append(np.mean(J[:,None]*T,axis=0));period.append(norm(np.mean(J[:,None]*e,axis=0)))
        cur.append(float(np.max(kval)));sp.append(float(np.max(abs(curl))));roots.append(float(np.min(J)))
        z=N[:,2];up=B+K[i]/B;dn=2*np.sqrt(K[i]);jp=J*np.maximum(z,0);jm=J*np.minimum(z,0)
        Mlo.append(eta[i]*np.mean(jp*dn+jm*up));Mhi.append(eta[i]*np.mean(jp*up+jm*dn))
    h=np.array(height)
    preferred=a['center']+np.trapezoid(ds[:,None]*h,E,axis=0)-b['center']
    return dict(radial_stations=len(E),longitudes=na,regular_radius_min=float(min(p)),regular_speed_min=float(min(ds)),
            radius_endpoint=float(p[-1]),maximum_intrinsic_K=float(max(K)),angular_density_min=float(min(roots)),
            actual_foliation_normal_speed=float(max(cur)),normal_peak_x=float(E[np.argmax(cur)]),
            full_period_sample=float(max(period)),max_curl=float(max(sp)),length=float(np.trapezoid(ds,E)),
            translation_needed_for_hard_center=preferred.tolist(),
            projected_area_residual=float((I[-1,1]@Q)-C.A[2]),
            radial_moment_residual=float(I[-1,0]@Q-C.R),
            mean_curvature_flux_target=float(C.M[2]),mean_curvature_flux_interval=[float(np.trapezoid(Mlo,E)),float(np.trapezoid(Mhi,E))],
            radial_profile=np.column_stack((E,p,ds,K,mz,cur,sp,h[:,2])).tolist(),angular_phase_constants=list(ang))
