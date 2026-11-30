"""Generate hard-trace-preserving global spatial columns from the clamped biharmonic problem."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.linalg import lstsq
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN,original_slope
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import TAU2
from r937_twenty_eight_step_internal_rim_distance_and_physical_variations import fields


def harmonic(n,x,L):
    if n==0:
        return 1-x/L,x/L,-np.ones_like(x)/L,np.ones_like(x)/L
    def rise(z):
        e=np.exp(-n*(L-z))
        return e*(-np.expm1(-2*n*z))/(-np.expm1(-2*n*L)),n*e*(1+np.exp(-2*n*z))/(-np.expm1(-2*n*L))
    a,ap=rise(L-x);b,bp=rise(x)
    return a,b,-ap,bp


def green(n,x,y,L):
    lo=np.minimum(x,y);hi=np.maximum(x,y)
    if n==0:return -lo*(L-hi)/L
    return (-np.exp(-n*(hi-lo))*(-np.expm1(-2*n*lo))*(-np.expm1(-2*n*(L-hi)))/
            (2*n*(-np.expm1(-2*n*L))))


class Bending:
    def __init__(self,C,S,M,order=4,angular=80,degree=12):
        # This coordinate table only generates trial columns. The original eight-angle
        # target is read independently in every true trial.
        t=M.nodes;G,_=M.matrix(t,True)
        D=np.sqrt(G[:,1,1]);m=np.sqrt(np.linalg.det(G))/D;c=G[:,0,1]/D**2
        primitive=PchipInterpolator(t,m/D).antiderivative()
        length=PchipInterpolator(t,m).antiderivative();angular_cost=PchipInterpolator(t,m/D**2).antiderivative()
        self.length=lambda w:length(w)-length(LEFT)
        self.angular_cost=lambda w:angular_cost(w)-angular_cost(LEFT)
        angle=PchipInterpolator(t,c).antiderivative()
        self.u=lambda w:primitive(w)-primitive(LEFT)
        self.twist=lambda w:angle(w)-angle(LEFT)
        self.L=float(self.u(RIGHT));self.C=C;self.S=S;self.degree=degree
        gk,w=np.polynomial.legendre.leggauss(order)
        l=t[:-1,None];r=t[1:,None]
        mids=((l+r+(r-l)*gk)/2).ravel()
        self.z=self.u(mids)
        G,_=M.matrix(mids,True);self.mass=((r-l)*w/2).ravel()*np.sqrt(np.linalg.det(G))
        if self.L<=0 or np.any(self.mass<=0):raise ArithmeticError('invalid conformal area quadrature')
        N=self.L
        endpoints=[];raw=np.arange(angular)*2*np.pi/angular
        self.marked_upper_lower=[];self.marked_angles=raw.copy()
        for i,v in enumerate((LEFT,RIGHT)):
            labels=np.full(angular,v)
            theta=raw-self.twist(v)
            X=fields(S,labels,theta)
            # Both triangular maps and their derivatives are the identity on these open rims.
            xy,A=C.field(labels,theta)
            if max(np.max(abs(xy[:,0]-labels)),np.max(abs(xy[:,1]-theta)),np.max(abs(A-np.eye(2))))>1.e-12:
                raise ValueError('nontrivial terminal chart on a prescribed open rim')
            j=0 if i==0 else -1
            dy=D[j]/m[j]*(X[:,1]-c[j]*X[:,2])
            endpoints.append((np.fft.rfft(X[:,0],axis=0)/angular,np.fft.rfft(dy,axis=0)/angular))
            self.marked_upper_lower.append(X[:,0].copy())
        self.data=[];self.modes=[]
        last=np.array([0,len(t)-1]);gp=original_slope(t[last])
        self.total_gauss=-2*np.pi*np.diff(gp[:,1,1]/(2*D[last]*m[last]))[0]
        for n in range(degree+1):
            c0,w0=endpoints[0][0][n],endpoints[0][1][n];c1,w1=endpoints[1][0][n],endpoints[1][1][n]
            v0,v1,_,_=harmonic(n,self.z,N)
            _,_,dl,dr=harmonic(n,np.array([0.,N]),N)
            dh0=dl[0]*c0+dr[0]*c1;dh1=dl[1]*c0+dr[1]*c1
            # Green's identity on both complete physical curves fixes the two harmonic multipliers.
            b=np.stack((dh0-w0,w1-dh1))
            phi=np.stack((v0,v1))
            mat=(phi*self.mass)@phi.T
            coefficients=np.linalg.solve(mat,b)
            f=phi.T@coefficients
            forcing=self.mass[:,None]*f
            replay=np.stack((dh0-v0@forcing,dh1+v1@forcing))
            delta=np.max(abs(replay-np.stack((w0,w1))))
            gram=float(np.sum((coefficients.conjugate()*b).real))*2*np.pi*(1 if n==0 else 2)
            if not np.isfinite(gram) or delta>2.e-8 or np.linalg.eigvalsh(mat)[0]<=0:
                raise ArithmeticError('clamped Fourier reconstruction lost its signed derivatives')
            self.data.append((c0,c1,forcing))
            mult=2*np.pi*(1 if n==0 else 2)
            normal_slope=np.stack((-(dl[0]*coefficients[0]+dr[0]*coefficients[1]),dl[1]*coefficients[0]+dr[1]*coefficients[1]))
            grad=float(mult*np.sum((coefficients.conjugate()*normal_slope).real))
            self.modes.append(dict(n=n,endpoint_derivative_error=float(delta),condition=float(np.linalg.cond(mat)),energy=gram,forcing_Dirichlet=grad))
        self.area=2*np.pi*float(self.mass.sum())
        energy=sum(x['energy'] for x in self.modes);deriv=sum(x['forcing_Dirichlet'] for x in self.modes)
        self.tests=[]
        for eta in (0.,1.e-6):
            curv=2*(1+eta)*self.area/float(TAU2)+2*self.total_gauss
            k=np.sqrt((1+eta)/(1-eta))
            upper=np.sqrt(max(0.,(1+eta)*curv*energy))+(k-1)*np.sqrt(max(0.,2*(1+eta)*self.area*deriv))
            self.tests.append(dict(eta=eta,hard_radius_squared=float(TAU2),lower_moment=energy,right_side=float(upper),
                                   signed_excess=float(energy-upper),certified=False))

    def profile(self,n,u):
        l,r,force=self.data[n];v0,v1,_,_=harmonic(n,u,self.L)
        y=v0[:,None]*l+v1[:,None]*r
        for i in range(0,len(self.z),384):
            y+=green(n,u[:,None],self.z[i:i+384][None,:],self.L)@force[i:i+384]
        return y


def projected_directions(C,S,M,broad,panels,count,offset,B):
    degree=B.degree
    x=np.unique(np.r_[np.linspace(0,1,panels+1),M.nodes[::10]/SPAN-LEFT/SPAN,0.,1.])
    x=x[(x>=0)&(x<=1)]
    t0=LEFT+SPAN*x
    # Endpoints and additional true radial knots participate in the least-squares
    # projection. The spline itself vanishes, with both jets, on each open collar.
    t0[0]=LEFT;t0[-1]=RIGHT
    p0=2*np.pi*(np.arange(count)+offset)/count
    t,p=np.broadcast_arrays(t0[:,None],p0[None,:])
    # Sample on equal conformal angles, then transfer every real displacement
    # back to the original raw point through the full two-dimensional chart.
    theta=p-B.twist(t)
    rt,rp=C.inverse(t.ravel(),theta.ravel());xy,_=C.field(rt,rp)
    err=max(float(np.max(abs(xy[:,0]-t.ravel()))),float(np.max(abs(xy[:,1]-theta.ravel()))))
    if not np.isfinite(err) or err>1.e-9:raise ArithmeticError('material inverse missed a clamped fitting point')
    current=fields(S,rt,rp)[:,0].reshape(len(x),count,3)
    occupied=np.fft.rfft(current,axis=1)/count
    basis=broad.columns((rt-LEFT)/SPAN,rp)
    # Evaluate rest masses on intrinsic length, with no high Fourier coefficients
    # of the existing shape set to zero.
    w=np.empty(len(x));w[1:-1]=(x[2:]-x[:-2])/2;w[0]=(x[1]-x[0])/2;w[-1]=(x[-1]-x[-2])/2
    weights=np.sqrt(np.repeat(w,count))
    columns=[];families=((0,),(1,),(2,),(3,),tuple(range(4,7)),tuple(range(7,degree+1)))
    errors=[]
    for family in families:
        vec=np.zeros(current.shape)
        for n in family:
            current_coeff=occupied[:,n,:]*np.exp(-1j*n*p0[0])
            amp=B.profile(n,B.u(t0))-current_coeff
            vec+=(1 if n==0 else 2)*(amp[:,None,:]*np.exp(1j*n*p0)[None,:,None]).real
        value=vec.reshape(len(rt),3)
        columns.append(value)
    data=np.column_stack(columns)
    q,_,rank,sv=lstsq(basis*weights[:,None],data*weights[:,None],cond=1e-9,lapack_driver='gelsd')
    pred=basis@q
    out=[]
    for i,(family,value) in enumerate(zip(families,columns,strict=True)):
        diff=(pred[:,3*i:3*i+3]-value)*weights[:,None]
        den=max(1.e-30,np.linalg.norm(weights[:,None]*value))
        errors.append(float(np.linalg.norm(diff)/den))
        out.append(q[:,3*i:3*i+3])
    return out,dict(groups=[list(f) for f in families],energy_by_mode=B.modes,area=B.area,
                    degree=degree,finite_bending_test=B.tests,total_gaussian_curvature=B.total_gauss,inverse_error=err,rank=int(rank),singular=sv.tolist(),projection_error=errors)


def hard_lens_rows(g,S,C,harm,eta):
    """Position rows with the registration held fixed. Path lengths are numerical proposals."""
    xy,_=C.field(g.t,g.p);t=xy[:,0];angle=xy[:,1]+harm.twist(t)
    K=S.columns(g.t,g.p,0);X=g.Y[:,0]+K@S.q
    Y=np.concatenate(harm.marked_upper_lower);ls=[];base=np.arange(len(t))
    for end in (LEFT,RIGHT):
        H=abs(harm.length(t)-harm.length(end));J=abs(harm.angular_cost(t)-harm.angular_cost(end))
        a=(harm.marked_angles[None,:]-angle[:,None]+np.pi)%(2*np.pi)-np.pi
        U=H[:,None]**2+(H/np.maximum(J,1.e-25))[:,None]*a**2
        U[H<1.e-8]=np.inf
        ls.append(U)
    U=np.column_stack(ls)
    D=X[:,None,:]-Y[None,:,:]
    defect=(D*D).sum(axis=2)/U-1
    # Keep constraints at each endpoint and at the most restrictive interior labels.
    all_i=[];all_j=[]
    for sub in (np.arange(len(Y)//2),np.arange(len(Y)//2,len(Y)),np.arange(len(Y))):
        j=sub[np.argmax(defect[:,sub],axis=1)]
        gain=defect[base,j];i=np.argsort(gain)[-50:]
        all_i.extend(i);all_j.extend(j[i])
    ids=sorted(set(zip(all_i,all_j)));ii,jj=np.asarray(ids,int).T
    vals=defect[ii,jj];jac=(2*K[ii,:,None]*D[ii,jj,None,:]/U[ii,jj,None,None]).reshape(len(ii),-1)
    if not np.isfinite(vals).all() or not np.isfinite(jac).all():raise ArithmeticError('nonfinite hard lens derivative')
    # Numerically select a shared centre using the concave variance dual over all
    # hard endpoints. Each reported finite convex combination defines its own test.
    best=None
    for i in np.argsort(defect.max(axis=1))[-24:]:
        take=np.flatnonzero(np.isfinite(U[i]))
        y=Y[take];u=(1+1.e-6)*U[i,take]
        w=np.zeros(len(take));w[np.argmin(u)]=1
        for _ in range(70):
            centre=w@y
            gradient=np.sum(y*y,axis=1)-u-2*y@centre
            j=int(np.argmax(gradient));jump=float(gradient[j]-w@gradient)
            if jump<=1.e-13:break
            d=y[j]-centre
            step=min(1.,jump/max(1.e-30,2*(d@d)))
            w*=1-step;w[j]+=step
        centre=w@y
        val=float(w@(np.sum((y-centre)**2,axis=1)-u))
        if best is None or val>best['variance_minus_length_budget']:
            live=np.flatnonzero(w>0.)
            best=dict(raw_label=[float(g.t[i]),float(g.p[i])],registered=xy[i].tolist(),
                      variance_minus_length_budget=val,angles_and_weights=[[int(take[k]),float(w[k])] for k in live],
                      candidate_lens_centre=centre.tolist(),eta=1.e-6,certified=False)
    at=int(np.argmax(vals));diagnostic=dict(largest_physical_length_defect=float(vals[at]),source=[float(g.t[ii[at]]),float(g.p[ii[at]])],
              hard_index=int(jj[at]),target_relative_limit=eta,multi_port=best,quadrature_only=True)
    return ('hard_port',vals,jac,max(eta,float(vals.max()))),diagnostic
