"""Primal and stream Ritz response matrices for the actual marked ends of a spatial polar annulus."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve,eigh
from scipy.optimize import minimize

TAU=2*np.pi


def angular(angle,n):
    freq=np.r_[0,np.arange(1,n+1),np.arange(1,n+1)]
    arg=angle[:,None]*freq
    cos=np.cos(arg);sin=np.sin(arg)
    cos[:,n+1:]=sin[:,n+1:]
    slope=-freq*np.sin(arg);slope[:,n+1:]=freq[n+1:]*np.cos(arg[:,n+1:])
    return cos,slope


def quadrature(x,u,radials,angles):
    """Use observed complete working latitudes with their own true periodic angular spacing."""
    xs,inverse,counts=np.unique(np.round(x,12),return_inverse=True,return_counts=True)
    cand=np.flatnonzero(counts>=max(12,angles//4))
    if not len(cand) or abs(xs[cand[0]])>1e-9 or abs(xs[cand[-1]]-1)>1e-9:
        raise ValueError(('Incomplete working boundary circles',len(x),xs[cand[:3]],xs[cand[-3:]]))
    ix=np.unique(cand[np.argmin(abs(xs[cand,None]-np.linspace(0,1,radials)[None,:]),axis=0)])
    rr=xs[ix];mass=np.r_[.5*(rr[1]-rr[0]),.5*(rr[2:]-rr[:-2]),.5*(rr[-1]-rr[-2])]
    inds=[];weights=[];layers=[]
    for n,(i,m) in enumerate(zip(ix,mass)):
        group=np.flatnonzero(inverse==i)
        us,idx=np.unique(np.round(u[group]%TAU,12),return_index=True)
        # Equally spaced target angles only choose existing points. The actual spacings provide weights.
        far=np.arange(angles)*TAU/angles
        lag=(us[:,None]-far+np.pi)%TAU-np.pi
        select=np.unique(np.argmin(abs(lag),axis=0))
        chosen=group[idx[select]];v=u[chosen]%TAU
        if len(v)<10:raise ValueError('Insufficient distinct periodic samples')
        dv=(np.r_[v[1:],v[0]+TAU]-np.r_[v[-1]-TAU,v[:-1]])/2
        if np.any(dv<=0):raise ValueError('Working angular order changed')
        layers.append((np.arange(sum(map(len,inds)),sum(map(len,inds))+len(v)),dv))
        inds.append(chosen);weights.append(m*dv)
    return np.concatenate(inds),np.concatenate(weights),layers


class BoundaryForms:
    """The same finite trial and stream spaces serve all traces at the two rims."""
    def __init__(self,st,radials,angles,radial_breaks,angular_modes,trace_order):
        _,Q,A,x,u=st
        self.ids,self.mass,layer=quadrature(x,u,radials,angles)
        self.st=[v[:,self.ids] for v in st[:3]]+[v[self.ids] for v in st[3:]]
        self.Q=Q[:,self.ids];self.A=A[:,self.ids];x=x[self.ids];u=u[self.ids]
        knots=np.r_[np.zeros(3),np.linspace(0,1,radial_breaks),np.ones(3)]
        spline=BSpline(knots,np.eye(len(knots)-4),3)
        b=spline(x);db=spline(x,1)
        t,dt=angular(u,angular_modes);nang=t.shape[1]
        self.G=[np.einsum('ni,nj->nij',db,t).reshape(len(x),-1),
                np.einsum('ni,nj->nij',b,dt).reshape(len(x),-1)]
        n=self.G[0].shape[1]
        self.ii=np.arange(n)[nang:-nang]
        self.degree_basis=np.einsum("ni,nj->nij",b,t).reshape(len(x),-1)
        self.capacity_basis=self.degree_basis[:,self.ii]
        self.working_angle=u.copy()
        self.capacity_lift=x.copy()
        self.full=np.arange(1,n)
        self.order=trace_order;self.count=1+4*trace_order
        traces=[x];dx=[np.ones_like(x)];du=[np.zeros_like(x)]
        au=self.A[0]
        for side in (0,1):
            w=(1-x) if side==0 else x
            dw=-1 if side==0 else 1
            for k in range(1,trace_order+1):
                for f,df in ((np.cos(k*au),-k*np.sin(k*au)),(np.sin(k*au),k*np.cos(k*au))):
                    traces.append(w*f);dx.append(dw*f+w*df*self.A[1]);du.append(w*df*self.A[2])
        traces=np.stack(traces,axis=1)
        self.lift=[np.stack(dx,axis=1),np.stack(du,axis=1)]
        self.G=[np.c_[self.G[0],np.zeros(len(x))],np.c_[self.G[1],np.ones(len(x))]]
        # Include the stream u for its nonzero radial flux, fixing the constant additive gauge once.
        self.full=np.arange(1,n+1)
        self.B=np.zeros((n+1,self.count))
        for sg,(ids,weight) in ((-1,layer[0]),(1,layer[-1])):
            self.B+=sg*self.G[1][ids].T@(weight[:,None]*traces[ids])
        # For the constant-difference trace the boundary pairing is exactly the winding period.
        self.B[:,0]=0.
        self.B[-1,0]=TAU
        self.interior_count=len(self.ii)

    def solve(self,W):
        # The input has six Cartesian derivatives in the actual working x,u coordinates.
        T=W[1:3].transpose(1,0,2)
        g=T@T.transpose(0,2,1);det=np.linalg.det(g)
        if det.min()<=1e-15:raise ValueError('Degenerate physical immersion')
        inv=np.linalg.inv(g);area=np.sqrt(det);A=inv*area[:,None,None]
        X=np.column_stack((self.G[0],self.lift[0]));Y=np.column_stack((self.G[1],self.lift[1]))
        H=X.T@((self.mass*A[:,0,0])[:,None]*X+(self.mass*A[:,0,1])[:,None]*Y)
        H+=Y.T@((self.mass*A[:,1,0])[:,None]*X+(self.mass*A[:,1,1])[:,None]*Y)
        H=.5*(H+H.T);n=self.G[0].shape[1];li=np.arange(n,H.shape[0])
        factor=cho_factor(H[np.ix_(self.ii,self.ii)],lower=True)
        h=cho_solve(factor,-H[np.ix_(self.ii,li)])
        s=cho_solve(cho_factor(H[np.ix_(self.full,self.full)],lower=True),self.B[self.full])
        hi=H[np.ix_(li,li)]+H[np.ix_(li,self.ii)]@h
        lo=self.B[self.full].T@s
        gradH=np.stack([v[:,self.ii]@h+w for v,w in zip(self.G,self.lift)],axis=1)
        gradL=np.stack([v[:,self.full]@s for v in self.G],axis=1)
        return dict(high=(hi+hi.T)/2,low=(lo+lo.T)/2,gradient_high=gradH,gradient_low=gradL,
                    tangent=T,inverse=inv,measure=self.mass*area,capacity_trial=self.capacity_lift+self.capacity_basis@h[:,0],
                    stiffness_factor=factor,angle=self.working_angle+self.degree_basis[:,1:]@(s[:-1,0]/s[-1,0]),
                    angle_grad=gradL[:,:,0]/s[-1,0],angle_energy=float((s[:,0]@self.B[self.full,0])/s[-1,0]**2),
                    degree_free=cho_factor(H[np.ix_(self.full[:-1],self.full[:-1])],lower=True))

    def reference(self,T,delta):
        if T<=0:raise ValueError('Nonpositive conformal cylinder modulus')
        H=np.zeros((self.count,self.count));H[0,0]=TAU/T
        for i in range(self.order):
            k=i+1;x=k*T
            a=1+2*i;b=a+2*self.order
            D=np.eye(2)*np.pi*k/np.tanh(x)
            c=np.cos(k*delta);s=np.sin(k*delta)
            # Upper traces written in the common angle are f_R(u-delta).
            R=np.array([[c,-s],[s,c]])*(-np.pi*k/np.sinh(x))
            H[a:a+2,a:a+2]=H[b:b+2,b:b+2]=D
            H[a:a+2,b:b+2]=R;H[b:b+2,a:a+2]=R.T
        return H

    def extremes(self,sol,T,delta):
        ref=self.reference(T,delta)
        low,vl=eigh(sol['low'],ref,check_finite=False)
        high,vh=eigh(sol['high'],ref,check_finite=False)
        if min(high)<=0:raise ArithmeticError('Invalid positive primal form')
        return low,vl,high,vh

    def rotation(self,angles):
        S=np.eye(self.count)
        for i,angle in enumerate(angles):
            c=np.cos(angle);v=np.sin(angle);Q=np.array([[c,-v],[v,c]])
            for start in (1,1+2*self.order):
                off=start+2*i;S[off:off+2,off:off+2]=Q
        return S

    def strongest_rotation(self,sol):
        # A different simultaneous rotation at the two rims is allowed for each Fourier order.
        # Every rotational reference commutes with all of them at every terminal phase.
        trial=[np.pi*np.asarray([(i>>k)&1 for k in range(self.order)]) for i in range(1,2**self.order)]
        shifts=(np.sqrt(np.arange(2,self.order+2))[None,:]*np.arange(1,38)[:,None])%1
        trial.extend(TAU*shifts)
        best=(-np.inf,None,None,None)
        for angles in trial:
            S=self.rotation(angles)
            top,vec=eigh(sol['low'],S.T@sol['high']@S,subset_by_index=[self.count-1,self.count-1],check_finite=False)
            if top[0]>best[0]:best=(float(top[0]),angles,S,vec[:,0])
        return best

    def report(self,sol,T,delta):
        low,vl,high,vh=self.extremes(sol,T,delta)
        ref=self.reference(T,delta)
        gap=eigh(sol['high']-sol['low'],ref,eigvals_only=True)
        ratio,ph,_,_=self.strongest_rotation(sol)
        split=[]
        for at in range(1,self.count,2):
            v=eigh(sol['low'][at:at+2,at:at+2],eigvals_only=True).max()
            w=eigh(sol['high'][at:at+2,at:at+2],eigvals_only=True).min()
            split.append(float((v-w)/(v+w)))
        return dict(modulus=float(T),relative_phase=float(delta),excess=float(max(low[-1]-1,1/high[0]-1,np.sqrt(max(0.,ratio))-1)),
                    all_clocks_rotation_ratio=ratio,all_clocks_epsilon_lower=float((ratio-1)/(ratio+1)),independent_rotations=ph.tolist(),
                    maximal_lower=float(low[-1]),minimal_upper=float(high[0]),
                    primal_dual_gap=[float(gap[0]),float(gap[-1])],single_rim_phase_lower_epsilon=float(max(split)),
                    primal_capacity=float(sol['high'][0,0]),dual_capacity=float(sol['low'][0,0]))

    def fit_phase_modulus(self,sol,T0):
        def f(y):
            lo,_,hi,_=self.extremes(sol,np.exp(y[0]),y[1])
            return max(lo[-1]-1,1/hi[0]-1)
        lo=max(.1,.30*T0);hi=min(20.,3.5*T0)
        ys=[(f((np.log(v),p)),v,p) for v in np.geomspace(lo,hi,9) for p in np.arange(24)*TAU/24]
        _,T,p=min(ys)
        r=minimize(f,[np.log(T),p],method='Nelder-Mead',
                   bounds=[(np.log(lo),np.log(hi)),(p-np.pi/4,p+np.pi/4)],
                   options=dict(maxiter=160,xatol=1e-8,fatol=1e-9))
        return self.report(sol,np.exp(r.x[0]),(r.x[1]+np.pi)%TAU-np.pi)

    def linear(self,sol,T,delta):
        lo,vl,hi,vh=self.extremes(sol,T,delta)
        k=len(lo);ids=np.unique(np.r_[np.arange(min(4,k)),np.arange(max(0,k-4),k)])
        vals=[];stresses=[]
        for target,ev,V,gr,sign in (('dual',lo,vl,sol['gradient_low'],-1.),('primal',hi,vh,sol['gradient_high'],1.)):
            for j in ids:
                if target=='dual' and j<k-4:continue
                if target=='primal' and j>=4:continue
                grad=gr@V[:,j];g=np.einsum('nij,nj->ni',sol['inverse'],grad)
                energy=(g*grad).sum(axis=1);frame=sol['tangent'];ray=np.einsum('ni,nic->nc',g,frame)
                stress=energy[:,None,None]*(sol['inverse']@frame)-2*g[:,:,None]*ray[:,None,:]
                stress*=sign*sol['measure'][:,None,None]
                if target=='dual':v=ev[j]-1
                else:v=1/ev[j]-1;stress*=-1/ev[j]**2
                vals.append(float(v));stresses.append(stress)
        ratio,_,S,f=self.strongest_rotation(sol)
        def stress(grad):
            a=np.einsum('nij,nj->ni',sol['inverse'],grad)
            s=(a*grad).sum(axis=1);frame=sol['tangent'];ray=np.einsum('ni,nic->nc',a,frame)
            return (s[:,None,None]*(sol['inverse']@frame)-2*a[:,:,None]*ray[:,None,:])*sol['measure'][:,None,None]
        vl=sol['gradient_low']@f;vh=sol['gradient_high']@(S@f)
        vals.append(np.sqrt(ratio)-1)
        stresses.append((-stress(vl)-ratio*stress(vh))/(2*np.sqrt(ratio)))
        return np.asarray(vals),np.stack(stresses)


def capacity_tests(value):
    value=np.asarray(value)
    a=np.pi*np.arange(1,5)
    clipped=np.clip(value,0.,1.)
    theta=clipped[:,None]*a
    tests=(np.cos(theta)-np.cos(a/2))/a
    slopes=-np.sin(theta)*((value>0)&(value<1))[:,None]
    return tests,slopes


def balanced_distribution_error(x,wm,f,wg):
    points=np.r_[np.clip(x,0.,1.),f,.5]
    mass=np.r_[wm,-wg,wg.sum()-wm.sum()]
    order=np.argsort(points,kind='stable')
    return float(np.dot(abs(np.cumsum(mass[order])[:-1]),np.diff(points[order])))


class CapacityArea:
    def __init__(self,metric,edges,gauss,w):
        mid=(edges[1:]+edges[:-1])/2
        half=(edges[1:]-edges[:-1])/2
        q=(mid[:,None]+half[:,None]*gauss).ravel()
        P,L,*_=metric.first(q)
        P=P.reshape(-1,len(gauss));L=L.reshape(P.shape)
        # The cumulative conformal coordinate on each interval uses the exact primitive of
        # its degree-(n-1) Legendre interpolant, including at nonuniform quadrature nodes.
        from numpy.polynomial.legendre import legvander,legint,legval
        v=legvander(gauss,len(gauss)-1)
        a=legint(np.linalg.solve(v,np.eye(len(gauss))),lbnd=-1,axis=0)
        primitives=legval(gauss,a).T
        speed=L/P
        full=half*(speed@w)
        self.T=float(full.sum())
        self.f=((np.r_[0.,np.cumsum(full)[:-1]][:,None]+half[:,None]*(speed@primitives.T))/self.T).ravel()
        self.mass=(TAU*half[:,None]*L*P*w).ravel()
        self.area=float(self.mass.sum())
        self.target=self.mass@capacity_tests(self.f)[0]/self.area
        self.c=float(TAU*np.sqrt(self.T*np.sum(half[:,None]*w*L*P**3)))
        self.pmax=float(P.max())

    def read(self,sol,eps=1e-6):
        w=sol['capacity_trial'];m=sol['measure']
        vals=m@capacity_tests(w)[0]/self.area
        arc=balanced_distribution_error(w,m,self.f,self.mass)
        hi=float(sol['high'][0,0]);lo=float(sol['low'][0,0]);k=np.sqrt((1+eps)/(1-eps))
        # The exact proof allows the reference capacity as an additional conditional bound.
        # Use the physical lower estimate alone in this diagnostic and report inversion separately.
        gap=max(0.,hi-lo)
        b=(k-1+np.sqrt(k*self.T*gap/TAU))/np.pi
        limit=eps*self.area/2+self.c*b
        stations=np.arange(1,20)/20
        return dict(moment_residual=(vals-self.target).tolist(),moment_max=float(max(abs(vals-self.target))),
             relative_distribution=arc/self.area,relative_limit=limit/self.area,relative_excess=(arc-limit)/self.area,
             energy_pair=[lo,hi],energy_inversion=max(0.,lo-hi),trial_range=[float(w.min()),float(w.max())],
             reference_area_fractions=[float(self.mass[self.f<=z].sum()/self.area) for z in stations],
             physical_area_fractions=[float(m[np.clip(w,0,1)<=z].sum()/self.area) for z in stations])

    def rows(self,form,sol):
        m=sol['measure'];phi,dphi=capacity_tests(sol['capacity_trial'])
        moments=m@phi/self.area-self.target
        adj=cho_solve(sol['stiffness_factor'],form.capacity_basis.T@(m[:,None]*dphi))
        z=np.stack([v[:,form.ii]@adj for v in form.G],axis=1)
        inv=sol['inverse'];T=sol['tangent'];frame=inv@T
        grad=sol['gradient_high'][:,:,0]
        raised=np.einsum('nij,nj->ni',inv,grad)
        tangent=np.einsum('ni,nic->nc',raised,T)
        result=[]
        for j in range(phi.shape[1]):
            rz=np.einsum('nij,nj->ni',inv,z[:,:,j]);tz=np.einsum('ni,nic->nc',rz,T)
            pair=np.sum(raised*z[:,:,j],axis=1)
            # Polarized conductivity variation subtracted by the harmonic interior adjoint.
            S=(phi[:,j]-pair)[:,None,None]*frame+raised[:,:,None]*tz[:,None,:]+rz[:,:,None]*tangent[:,None,:]
            result.append(S*m[:,None,None]/self.area)
        return moments,np.stack(result)
