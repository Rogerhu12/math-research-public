"""A two-ended physical Cartesian middle with clamped mirror and Cauchy jets.

This module consumes a *single* candidate material and the two complete
physical rings. Numerical end-jet disagreements are measured explicitly.
The optimizer never selects a new material, end translation or collar width.
"""
from math import comb
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator, lsmr
import r938_strong_physical_gram_in_a_fixed_length_quarter_chord as core

ORD=core.ORDERS
VAR=((0,0),(1,0),(0,1),(1,1),(0,2))


def product(a,b,operation=np.multiply):
    """Product of ordinary radial jets, component or cross multiplication."""
    return np.stack([sum(comb(i,j)*operation(a[j],b[i-j]) for j in range(i+1)) for i in range(3)])


def reciprocal(a):
    if np.any(a[0]==0):raise ValueError("Zero scalar jet")
    return np.stack((1/a[0],-a[1]/a[0]**2,2*a[1]**2/a[0]**3-a[2]/a[0]**2))


def scalar_product(a,b):
    return product(a,b).sum(axis=-1,keepdims=True)


def unit(d):
    square=scalar_product(d,d)
    r=np.sqrt(square[0])
    if np.min(r)<=1e-12:raise ValueError("Polar point or degenerate registered horizontal direction")
    rt=square[1]/(2*r)
    radius=np.stack((r,rt,(square[2]-2*rt**2)/(2*r)))
    return product(d,reciprocal(radius)),radius


def axis_geometry(p,positions,theta,ell):
    """p=(nt,4) through p'''; positions=(nt,2,3) actual axis points.
    theta,ell=(nt,2,3) carry value, physical first and second t derivatives.
    Radial jets of position follow the supplied actual unit-speed meridians.
    """
    p=np.asarray(p,float);positions=np.asarray(positions,float)
    theta=np.asarray(theta,float);ell=np.asarray(ell,float)
    nt=len(p)
    if (p.shape!=(nt,4) or positions.shape!=(nt,2,3) or theta.shape!=(nt,2,3)
            or ell.shape!=theta.shape or min(p[:,0])<=0 or
            not all(np.isfinite(x).all() for x in (p,positions,theta,ell))):
        raise ValueError("Require both physical axes and one positive C3 radial material")
    pj=p[:,:3].T[:,:,None];vp=p[:,1:].T[:,:,None]
    logp=product(vp,reciprocal(pj))
    axes=[];circle_k=[];ec=[]
    for j in range(2):
        a,at,att=theta[:,j].T
        sin=np.sin(a);cos=np.cos(a)
        zero=np.zeros(nt)
        def vec(x,z):
            return np.stack((x,zero,z) if j==0 else (zero,x,z),axis=-1)
        t0=vec(sin,cos);normal=vec(-cos,sin)
        T=np.stack((t0,-at[:,None]*normal,-att[:,None]*normal-at[:,None]**2*t0))
        N=np.stack((normal,at[:,None]*t0,att[:,None]*t0-at[:,None]**2*normal))
        axes.append(np.stack((positions[:,j],T[0],T[1])))
        circle_k.append(product(ell[:,j].T[:,:,None],N)-product(logp,T))
        e=np.zeros_like(T);e[0,:,1 if j==0 else 0]=1 if j==0 else -1;ec.append(e)
    A=axes[0];d=axes[1]-A;h,D=unit(d)
    z=np.zeros_like(h);z[0,:,2]=1
    f,_=unit(product(h,z,np.cross));g=product(f,h,np.cross)
    first=[];second=[];min_angle=1.
    for e,k in zip(ec,circle_k,strict=True):
        c=scalar_product(e,h);min_angle=min(min_angle,float(c[0].min()))
        if np.min(c[0])<=0:raise ArithmeticError("An actual endpoint tangent no longer enters the oriented chord chart")
        pref=product(D,reciprocal(c))
        first.append(product(pref,e)-d)
        second.append(product(product(pref,pref),k-product(product(scalar_product(k,h),reciprocal(c)),e)))
    return (A,d,np.stack(first,axis=2),np.stack(second,axis=2),np.stack((f,g),axis=2),
            dict(minimum_axis_direction_cosine=min_angle,minimum_quarter_chord_gap=float(np.min(core.Q*p[:,0]-D[0,:,0]))))


def hermite(z,width):
    """H[d,e,k,i] multiplies the kth physical derivative at end e to give derivative d at z_i."""
    from numpy.polynomial import Polynomial as P
    polys=[P([1,0,0,-10,15,-6]),P([0,1,0,-6,8,-3]),P([0,0,.5,-1.5,1.5,-.5])]
    H=np.empty((3,2,3,len(z)))
    for d in range(3):
        for k,p in enumerate(polys):
            H[d,0,k]=width**(k-d)*p.deriv(d)(z)
            H[d,1,k]=(-1)**(k+d)*width**(k-d)*p.deriv(d)(1-z)
    return H


def clamped_basis(x,breaks):
    """True homogeneous C2 end traces. x and knots are in physical coordinates."""
    breaks=np.asarray(breaks,float)
    if len(breaks)<3 or np.any(np.diff(breaks)<=0) or np.min(x)<breaks[0] or np.max(x)>breaks[-1]:
        raise ValueError("Invalid full interval or B-spline knots")
    knot=np.r_[[breaks[0]]*5,breaks,[breaks[-1]]*5]
    n=len(knot)-6
    spl=BSpline(knot,np.eye(n)[:,3:-3],5,extrapolate=False)
    return np.stack([spl(x,nu=i) for i in range(3)])


class TwoEndedMiddle:
    def __init__(self,t,mesh,p,axis_xyz,theta,ell,lower,upper,rt_breaks,q_breaks,
                 fixed_width,corner_tolerances):
        self.t=t=np.asarray(t,float);self.mesh=mesh;self.p=np.asarray(p,float)
        q=mesh.z
        if (len(t)<3 or np.any(np.diff(t)<=0) or not np.array_equal(np.asarray(rt_breaks)[[0,-1]],t[[0,-1]])
                or not np.array_equal(np.asarray(q_breaks)[[0,-1]],[0.,1.])):
            raise ValueError("True radial and angular endpoints must be included in all spaces")
        A,d,U,V,F,axes=axis_geometry(self.p,axis_xyz,theta,ell)
        self.F=F # (jet,nt,2,3)
        self.comparison=core.short_reference(mesh,A.transpose(1,0,2),d.transpose(1,0,2),
            U.transpose(1,2,0,3),V.transpose(1,2,0,3),fixed_width)
        Hq=hermite(q,1.)
        width=t[-1]-t[0];Ht=hermite((t-t[0])/width,width)
        broad=np.zeros((3,3,len(t),len(q),3))
        for i in range(3):
            for j in range(3):
                value=(A[i,:,None]+q[None,:,None]*d[i,:,None] if j==0 else
                       d[i,:,None] if j==1 else np.zeros_like(d[i,:,None]))
                broad[i,j]=value+np.einsum("eq,tej->tqj",Hq[j,:,1],U[i])+np.einsum("eq,tej->tqj",Hq[j,:,2],V[i])
        residual=np.empty((2,3,3,len(q),2));corners=[];self.original=[]
        self.native_u=[];self.registrations=[]
        for side,(end,r) in enumerate(((0,lower),(-1,upper))):
            full,registration=r.chord_jets(q)
            self.original.append(full);self.native_u.append(r.inverse(q)[0])
            self.registrations.append(registration)
            raw=full-broad[:,:,end]
            # Difference components in the *moving* orthonormal chord plane.
            # Their physical t derivatives contain the corresponding frame derivatives.
            for j in range(3):
                scalar=product(raw[:,j,:,None,:],F[:,end,None]).sum(axis=-1)
                residual[side,:,j]=scalar
            # Every prescribed transverse corner position, first and second q
            # derivative must agree with the two true axes. Never hide the
            # mismatch created by using a finite, independently restored ring.
            corners.append(np.max(abs(raw[:,:,[0,-1]]),axis=(2,3)))
            corner=np.take(residual[side],[0,-1],axis=2).transpose(2,0,1,3)
            if corner.shape!=(2,3,3,2):raise RuntimeError("Unexpected corner tensor")
            for j in range(3):
                residual[side,:,j]-=np.einsum("ekq,eikc->iqc",Hq[j],corner)
        cap=np.asarray(corner_tolerances,float)
        if cap.shape!=(3,3) or not np.isfinite(cap).all() or np.min(cap)<0:
            raise ValueError("Require explicit ordinary-jet discrepancies allowed by the supplied boundary data")
        self.corner=np.asarray(corners)
        if np.any(self.corner>cap):
            raise ArithmeticError(f"The two whole rings and the prescribed mirror axes disagree at a corner: {self.corner.tolist()}")
        trial=np.zeros_like(self.comparison)
        for a,(i,j) in enumerate(ORD):
            value=broad[i,j].copy()
            for h in range(i+1):
                sc=np.einsum("ekt,ekqc->tqc",Ht[i-h],residual[:,:,j])
                value+=comb(i,h)*np.einsum("tqc,tcd->tqd",sc,F[h])
            trial[:,:,a]=value
        self.initial_delta=trial-self.comparison
        self.R=clamped_basis(t,rt_breaks);self.S=clamped_basis(q,q_breaks)
        self.shape=(self.R.shape[-1],self.S.shape[-1],2)
        self.geometry=dict(**axes,fixed_comparison_collar_width=float(fixed_width),
              maximum_raw_corner_discrepancy=self.corner.tolist(),end_data=self.registrations)

    def perturb(self,coeff,orders):
        c=np.asarray(coeff).reshape(self.shape);out=[]
        for i,j in orders:
            z=0.
            for h in range(i+1):
                sc=np.einsum("ta,qb,abc->tqc",self.R[i-h],self.S[j],c,optimize=True)
                z=z+comb(i,h)*np.einsum("tqc,tcd->tqd",sc,self.F[h])
            out.append(z)
        return out

    def pull(self,duals,orders):
        out=np.zeros(self.shape)
        for (i,j),val in zip(orders,duals,strict=True):
            for h in range(i+1):
                src=comb(i,h)*np.einsum("tqd,tcd->tqc",val,self.F[h])
                out+=np.einsum("ta,qb,tqc->abc",self.R[i-h],self.S[j],src,optimize=True)
        return out.ravel()

    def state(self,c):
        add=np.stack(self.perturb(c,ORD),axis=2)
        return core.LatitudeMap(self.mesh,self.p[:,:3],self.comparison,self.initial_delta+add)

    def end_readings(self,state):
        """Actual audits after length normalization, independently of corner clamping."""
        base,M=self.comparison,state.M
        out=[]
        for i,ie in enumerate((0,-1)):
            lam=state.lam[ie,0];lt=state.lt[ie,0];ltt=state.ltt[ie,0]
            C=base[ie]+lam*M[ie]
            fixed=[C[:,core.I],state.ct[ie],
                   C[:,core.TT]+2*lt*M[ie,:,core.T]+ltt*M[ie,:,core.I],
                   C[:,core.V],C[:,core.TV]+lt*M[ie,:,core.V],C[:,core.VV]]
            ij=((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))
            out.append(dict(maximum_same_q_cartesian_jet_gaps=[
                float(np.max(np.linalg.norm(v-self.original[i][a,b],axis=-1))) for v,(a,b) in zip(fixed,ij,strict=True)],
                fixed_q_jet_order=[list(o) for o in ij],physical_label_gap=float(np.max(abs(state.physical_u[ie]-self.native_u[i]))),
                length_root_and_two_derivatives=[lam,float(lt),float(ltt)]))
        return out

class PhysicalRows:
    """Two true local equations and their exact discrete projected transpose.

    B_q=aH/p has zero integral on a real registered latitude. Use the density
    (not H) before removing its one mean. Report that mean on every grid.
    A scalar multiple of the trial delta is a genuine length-root gauge. The
    linearizations below remove it on each latitude before solving. No physical
    direction is lost: Phi(M)=Phi(c(t) M) for every positive smooth c(t).
    """
    def __init__(self,middle,state):
        self.middle=middle;self.s=state;m=state.mesh
        self.w=m.weights
        X=middle.t
        r=np.empty_like(X);r[0]=(X[1]-X[0])/2;r[-1]=(X[-1]-X[-2])/2;r[1:-1]=(X[2:]-X[:-2])/2
        self.weight=np.sqrt(r[:,None]*self.w[None,:]/(X[-1]-X[0]))
        self.interior=np.ix_(np.arange(1,len(X)-1),np.arange(1,len(self.w)-1))
        mq,mtq=state.M[:,:,core.V],state.M[:,:,core.TV]
        self.squared=m.total(core.dot(mq,mq))[:,None]
        self.squared_t=2*m.total(core.dot(mq,mtq))[:,None]
        if np.min(self.squared)<=0:raise ArithmeticError("Unresolved fibre gauge")
        density=state.a*state.local_geometric/state.p
        self.removed_mean=m.total(density)
        self.values=self.pack(density,state.strong_rank)

    def pack(self,density,rank):
        mean=self.s.mesh.total(density)[:,None]
        out=np.stack((self.weight*(density-mean),self.weight*rank),axis=-1)
        return out[self.interior].ravel()

    def unpack(self,row):
        out=np.zeros((*self.weight.shape,2))
        loc=out[self.interior].shape
        out[self.interior]=np.asarray(row).reshape(loc)
        d=self.weight*out[:,:,0];r=self.weight*out[:,:,1]
        return d-d.sum(axis=1,keepdims=True)*self.w[None,:],r

    def gauge(self,values):
        s=self.s;D,Dt,Dq,Dtq,Dqq=values;M=s.M;m=s.mesh
        c=m.total(core.dot(M[:,:,core.V],Dq))[:,None]/self.squared
        ct=(m.total(core.dot(M[:,:,core.TV],Dq)+core.dot(M[:,:,core.V],Dtq))[:,None]-c*self.squared_t)/self.squared
        return (D-core.times(c,M[:,:,core.I]),
                Dt-core.times(c,M[:,:,core.T])-core.times(ct,M[:,:,core.I]),
                Dq-core.times(c,M[:,:,core.V]),
                Dtq-core.times(c,M[:,:,core.TV])-core.times(ct,M[:,:,core.V]),
                Dqq-core.times(c,M[:,:,core.VV]))

    def gauge_transpose(self,duals):
        A,At,Aq,Atq,Aqq=duals;M=self.s.M
        cd=-sum(core.dot(z,M[:,:,k]).sum(axis=1,keepdims=True)
                for z,k in zip(duals,(core.I,core.T,core.V,core.TV,core.VV),strict=True))
        td=-(core.dot(At,M[:,:,core.I])+core.dot(Atq,M[:,:,core.V])).sum(axis=1,keepdims=True)
        td=td/self.squared
        cd=(cd-td*self.squared_t)/self.squared
        return (A,At,Aq+core.times(self.w*cd,M[:,:,core.V])+core.times(self.w*td,M[:,:,core.TV]),
                Atq+core.times(self.w*td,M[:,:,core.V]),Aqq)

    def forward(self,coeff):
        s=self.s
        v=self.gauge(self.middle.perturb(coeff,VAR))
        h,j=np.moveaxis(s.geometric_forward(v),-1,0)
        normalized=core.dot(s.tau,v[2])
        dl=-s.lam*s.mesh.total(normalized)[:,None]/s.root_slope
        da=s.lam*normalized+dl*core.dot(s.tau,s.M[:,:,core.V])
        return self.pack((s.a*h+s.local_geometric*da)/s.p,j)

    def transpose(self,row):
        s=self.s
        den,j=self.unpack(row)
        h=den*s.a/s.p;da=den*s.local_geometric/s.p
        v=list(s.geometric_transpose(np.stack((h,j),axis=-1)))
        adj=(da-self.w*np.sum(da*core.dot(s.tau,s.M[:,:,core.V]),axis=1,keepdims=True)/s.root_slope)
        v[2]+=core.times(s.lam*adj,s.tau)
        return self.middle.pull(self.gauge_transpose(v),VAR)


def refine(middle,seed,steps,damp,linear_steps,persist=None):
    """Fixed-material Gauss-Newton. The callback receives *each* accepted state.

    The two physical end rings contain no free middle coefficients; their
    unavoidable differences are recorded independently of the optimization.
    Candidate re-evaluation at a new quadrature uses the same stored spline
    coefficients, breaks, true rings, physical axes and fixed comparison width.
    """
    c=np.asarray(seed,float).reshape(middle.shape).copy()
    if damp<=0 or linear_steps<1 or steps<0:raise ValueError("Invalid iteration controls")
    history=[]
    for j in range(steps+1):
        state=middle.state(c);rows=PhysicalRows(middle,state)
        f=rows.values
        rec=dict(step=j,weighted_strong_rms=float(np.linalg.norm(f)),geometry=state.readings(),
                 raw_zero_mean_identity=float(np.max(abs(rows.removed_mean))),
                 physical_ring_jets=middle.end_readings(state))
        history.append(rec)
        if persist is not None:persist(c,state,rec)
        if j==steps:break
        n=c.size;A=LinearOperator((len(f),n),matvec=rows.forward,rmatvec=rows.transpose,dtype=float)
        # Verify the two projections and length-root pullback at the actual
        # new geometry, independently of any least-squares convergence status.
        probe=np.cos(np.arange(n)*1.57+.2);probe/=np.linalg.norm(probe)
        dual=np.sin(np.arange(len(f))*.71-.17);dual/=np.linalg.norm(dual)
        jprobe=rows.forward(probe);lhs=float(dual@jprobe);rhs=float(probe@rows.transpose(dual))
        rec["adjoint_absolute_difference"]=abs(lhs-rhs)
        if abs(lhs-rhs)>2e-9*max(1.,abs(lhs),abs(rhs)):raise ArithmeticError("Physical strong-row transpose failed")
        if j==0:
            for h in (3e-6,3e-7):
                plus=PhysicalRows(middle,middle.state(c+h*probe.reshape(c.shape))).values
                minus=PhysicalRows(middle,middle.state(c-h*probe.reshape(c.shape))).values
                rec.setdefault("real_centered_direction_errors",[]).append(
                    float(np.linalg.norm((plus-minus)/(2*h)-jprobe)/max(1.,np.linalg.norm(jprobe))))
        sol=lsmr(A,-f,damp=damp,atol=2e-9,btol=2e-9,maxiter=linear_steps)
        rec["linear"]=[int(sol[1]),int(sol[2]),float(sol[3]),float(sol[4]),float(sol[6])]
        delta=sol[0].reshape(c.shape);rec["step_norm"]=float(np.linalg.norm(delta))
        accepted=False
        for power in range(13):
            scale=2.**(-power)
            try:
                trial=c+scale*delta
                size=np.linalg.norm(PhysicalRows(middle,middle.state(trial)).values)
            except (ArithmeticError,ValueError):continue
            if size<np.linalg.norm(f)*(1.-1e-12):
                c=trial;accepted=True;rec["accepted_fraction"]=scale;break
        if not accepted:
            rec["accepted_fraction"]=0.
            if persist is not None:persist(c,state,rec)
            break
    return c,history
