"""Strong Gauss and single-spindle seam Newton on one archived Codazzi bridge.

The full lower outlet, the two metric coefficients, spindle, old angular field
and all its terminal pulses are read from one signed parent snapshot. The new
unknown is a clamped scalar potential plus its angular mean. No fitting of a
metric, disk, lower collar or old coefficient occurs in this program.
"""
import argparse
import hashlib
import json
import time
import traceback
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline
from scipy.linalg import solve
from scipy.signal import resample

import r938_the_mild_physical_outlet_and_full_spindle_disk_with_matched_mixed_bridge as old


A, B = old.A, old.B
W = B-A


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def payload(path, expected):
    if digest(path) != expected:
        raise ValueError("The archived parent content differs at "+path.name)
    with np.load(path,allow_pickle=False) as z:
        return {k:z[k] for k in z.files}


class Frozen(old.Matched):
    """Only construct radial integrals of the archived field, for new evaluation points."""
    def __init__(self, arr, saved, row):
        self.basis=old.Basis(arr["u"],arr["t500000_state"],arr["t500000_shape"],row["settings"])
        self.waist_points=arr["t000000_state"][:,12:15]
        self.design=saved["design"]
        self.profile=old.Bridge(self.design[:2])
        self.sigma=float(saved["spindle_sigma"])
        x=saved["coefficients"]
        if not (np.array_equal(self.profile.poly.coef,saved["metric_polynomial_ascending"])
                and np.array_equal(arr["u"],saved["inlet_u"])
                and np.array_equal(self.design,row["design"]) and self.sigma==self.design[2]
                and np.array_equal(x,row["coefficients"])
                and np.array_equal(saved["ids"],np.array(self.basis.ids,dtype=str))):
            raise ValueError("The supplied states do not reconstruct the same complete parent")
        self.sol=self.basis.antiderivatives(self.profile)
        self.h1,self.h2,self.h3=saved["three_terminal_controls"]
        weights=np.r_[1.,x]
        k=self.basis.k
        self.amp=np.zeros((5+self.basis.ra,len(k)))
        self.amp[0]=self.basis.N0
        self.amp[1,0]=1.
        self.amp[2:5]=weights@saved["three_terminal_controls"]
        for coefficient,(_,name,j) in zip(x,self.basis.ids,strict=True):
            self.amp[5+j]+=coefficient*self.basis.atoms[name]
        self.old_field_check=max(float(np.max(abs(self.modal(t)-np.stack([weights@r for r in self.ann(t)]))))
                                 for t in (A,A+.413*W,B))
        if self.old_field_check>2e-8:
            raise ArithmeticError("Old-field reconstruction no longer agrees with all saved columns")

    def modal(self,t):
        k=self.basis.k
        p=self.profile.at(t)[0]
        z=self.sol(t)
        J,I,H=np.split(z[1:],3)
        return np.stack(((self.basis.L0+k*self.basis.M0*z[0]+I@self.amp-k**2*(H@self.amp))/p,
                         (self.basis.M0-k*(J@self.amp))/p**2,
                         self.basis.radial_sources(t,self.profile)@self.amp))


class Potential:
    """L=pl,M=p²m,N=pn. For k>0 use Psi=(k²+c)z and M=V_u.
    V=p²(z_t+c' z/(k²+c)), L=aV-Psi, N=V_t.
    Thus M_t=N_u and L_t=M_u/p²+aN exactly. z,z_t,z_tt vanish
    at both ends. The mean has M=0 and integral(a N)=0.
    """
    def __init__(self, parent, count, top):
        if count<3 or top<2 or top%2 or top>parent.basis.k[-1]:
            raise ValueError("Invalid spatial potential space")
        self.parent=parent
        self.profile=parent.profile
        self.modes=np.arange(0,top+1,2)
        self.knots=np.unique(np.r_[0.,1.,np.arange(1,count)/count,.015,.22,.47,.53,.985])
        knots=np.r_[[0.]*5,self.knots,[1.]*5]
        n=len(knots)-6
        self.spl=BSpline(knots,np.eye(n),5,extrapolate=False)
        self.d3=self.profile.d2.deriv()/W
        self.d4=self.d3.deriv()/W
        self.width=n-6
        self.sections=[]
        # Each mean basis element vanishes at both ends. Eliminate one weighted
        # integral by its largest absolute entry, including through zeros of p'.
        self.quadratures={}
        b=self.integral([1.],32)[-1]
        self.pivot=int(np.argmax(abs(b)))
        if abs(b[self.pivot])<=1e-10:
            raise ArithmeticError("Unresolved angular-mean transfer on the selected p")
        keep=np.delete(np.arange(len(b)),self.pivot)
        self.mean_matrix=np.eye(len(b))[:,keep]
        self.mean_matrix[self.pivot]=-b[keep]/b[self.pivot]
        self.mean_check=float(np.max(abs(self.integral([1.],48)[0]@self.mean_matrix)))
        if self.mean_check>1e-12:
            raise ArithmeticError("The independent mean integral does not close")
        offset=0
        for k in self.modes:
            width=self.width if k else len(keep)
            self.sections.append(slice(offset,offset+width))
            offset+=width
        self.n=offset

    def integral(self,xs,order=32):
        """Integral from t=A through every genuine radial spline subinterval."""
        if order not in self.quadratures:
            self.quadratures[order]=[*leggauss(order),None]
        x,w,partial=self.quadratures[order]
        def piece(lo,hi):
            z=(lo+hi)/2+(hi-lo)*x/2
            p,dp,_=self.profile.at(A+W*z)
            return W*(hi-lo)/2*((w*dp/p)@self.spl(z)[:,1:-1])
        if partial is None:
            partial=[np.zeros(self.spl.c.shape[0]-2)]
            for lo,hi in zip(self.knots[:-1],self.knots[1:]):
                partial.append(partial[-1]+piece(lo,hi))
            self.quadratures[order][2]=partial
        rows=[]
        for z in np.atleast_1d(xs):
            i=np.clip(np.searchsorted(self.knots,z,side="right")-1,0,len(self.knots)-2)
            rows.append(partial[i]+piece(self.knots[i],z))
        return np.stack(rows)

    def radial(self,ts):
        ts=np.asarray(ts)
        z=np.clip((ts-A)/W,0.,1.)
        p,dp,d2=self.profile.at(ts)
        d3=self.d3(z)
        c=p*d2-dp**2
        dc=p*d3-dp*d2
        ddc=p*self.d4(z)-d2**2
        a=dp/p
        b0=self.spl(z)
        h=b0[:,3:-3]
        dh=self.spl(z,1)[:,3:-3]/W
        ddh=self.spl(z,2)[:,3:-3]/W**2
        def col(v): return v[:,None]
        meanN=b0[:,1:-1]@self.mean_matrix
        meanL=self.integral(z)@self.mean_matrix
        rows=[np.stack((meanL/col(p),0*meanN,meanN/col(p)),axis=1)]
        for k in self.modes[1:]:
            den=k*k+c
            if np.min(den)<=0:raise ArithmeticError("Lost angular inversion on the frozen profile")
            gamma=dc/den
            gprime=ddc/den-gamma**2
            work=dh+col(gamma)*h
            V=col(p**2)*work
            dV=col(2*p*dp)*work+col(p**2)*(ddh+col(gamma)*dh+col(gprime)*h)
            rows.append(np.stack((col(1/p)*(col(a)*V-col(den)*h),
                                  -k*V/col(p*p),dV/col(p)),axis=1))
        return rows

    def bundle(self,ts,u):
        ts=np.asarray(ts);u=np.asarray(u)
        basis=self.parent.basis
        co=np.cos(np.outer(basis.k,u));si=np.sin(np.outer(basis.k,u))
        modal=np.stack([self.parent.modal(t) for t in ts])
        base=np.stack((modal[:,0]@co,modal[:,1]@si,modal[:,2]@co),axis=-1)
        jac=np.zeros((*base.shape,self.n))
        for k,sl,r in zip(self.modes,self.sections,self.radial(ts),strict=True):
            phase=np.stack((co[k//2],si[k//2],co[k//2]),axis=1)
            jac[:,:,:,sl]=r[:,None,:,:]*phase[None,:,:,None]
        return base,jac

    def overlay(self,x):
        pot=self
        class Overlay:
            basis=pot.parent.basis
            profile=pot.profile
            sigma=pot.parent.sigma
            def physical_coeff(self,t,unused,co,si):
                base=pot.parent.modal(t)
                for k,sl,r in zip(pot.modes,pot.sections,pot.radial([t]),strict=True):
                    base[:,k//2]+=r[0]@x[sl]
                return base[0]@co,base[1]@si,base[2]@co
        return Overlay()


def curvature_residual(v,K):
    return v[:,:,0]*v[:,:,2]-v[:,:,1]**2-K[:,None]


def row_dot(c,d):
    return np.einsum("tui,tuij->tuj",c,d,optimize=True)


def angle_grid(n,held):
    phases=(np.arange(n)+(.3721 if held else .53))*2*np.pi/n
    shoulder=old.lower.SWITCH
    shifts=np.array([-.97,-.81,-.51,-.27,.11,.43,.78,.985] if held else [-.88,-.42,0.,.42,.88])
    return np.unique(np.r_[phases,*[s+old.lower.EPS*shifts for s in
                        (shoulder,np.pi-shoulder,np.pi+shoulder,2*np.pi-shoulder)]])


def matrix_field(v):
    K=np.zeros((*v.shape[:-1],4,4))
    m,n=v[...,1],v[...,2]
    K[...,2,0]=m;K[...,0,2]=-m
    K[...,2,1]=n;K[...,1,2]=-n
    K[...,1,3]=1.
    return K


class Seam:
    """All meridians must end on one and the same physical rigid copy."""
    def __init__(self,potential,nt,na):
        if na%4 or nt<4:raise ValueError("Invalid seam audit grid")
        self.dt=W/nt
        u=2*np.pi*np.arange(na)/na
        ts=np.linspace(A,B,2*nt+1)
        self.base,self.design=potential.bundle(ts,u)
        f=resample(potential.parent.basis.pose,na,axis=0)
        self.start=np.zeros((na,4,4))
        self.start[:,:3,:]=f.reshape(na,4,3).transpose(0,2,1)
        self.start[:,3,3]=1.
        X,E,_=old.spindle(old.R,u,potential.parent.sigma,True)
        self.relative=np.zeros((na,4,4))
        self.relative[:,:3,:3]=E[0].T@E
        self.relative[:,:3,3]=(X-X[0])@E[0]
        self.relative[:,3,3]=1.
        self.pick=np.arange(0,na,max(1,na//8))
        waist=resample(potential.parent.waist_points,na,axis=0)
        self.fixed_positions=np.vstack((waist[self.pick],self.start[self.pick,:3,3]))
        points=np.vstack([old.spindle(r,u[self.pick],potential.parent.sigma,True)[0]
                          for r in (old.R,.52*old.R)]+[old.spindle(0.,u[:1],potential.parent.sigma,True)[0]])
        self.cap_hom=np.column_stack(((points-X[0])@E[0],np.ones(len(points))))
        self.unit=[]
        for i in (0,1):
            d=np.zeros((4,4));d[2,i]=1.;d[i,2]=-1.;self.unit.append(d)

    def diameter(self,end,der=None):
        # The fixed actual waist/outlet, independently propagated upper rim
        # and a single anchor-positioned physical disk must fit into one body.
        # The planes below give the actual prescribed reflected lower half.
        pts=np.vstack((self.fixed_positions,end[self.pick,:3,3],self.cap_hom@end[0,:3,:].T))
        plane=np.array([1.,1.,-1.])
        pts=np.vstack((pts,pts*plane))
        i,j=np.triu_indices(len(pts),1)
        delta=pts[i]-pts[j]
        distance=np.linalg.norm(delta,axis=1)
        if der is None:return distance,None
        fixed=np.zeros((len(self.fixed_positions),3,der.shape[-1]))
        cap=np.einsum("ia,jan->ijn",self.cap_hom,der[0,:3],optimize=True)
        tangent=np.concatenate((fixed,der[self.pick,:3,3],cap))
        tangent=np.concatenate((tangent,tangent*plane[None,:,None]))
        unit=delta/np.maximum(distance,1e-14)[:,None]
        return distance,np.einsum("ij,ijn->in",unit,tangent[i]-tangent[j],optimize=True)

    def evaluate(self,x,want_jac):
        field=self.base+self.design@x
        K=matrix_field(field)
        k0,km,k1=K[:-1:2],K[1::2],K[2::2]
        h=self.dt;I=np.eye(4)
        u2=I+h*k0/2
        b=u2@km;u3=I+h*b/2
        c=u3@km;u4=I+h*c
        d=u4@k1
        E=I+h*(k0+2*b+2*c+d)/6
        P=np.empty((len(E)+1,*self.start.shape));P[0]=self.start
        for i in range(len(E)):P[i+1]=P[i]@E[i]
        end=P[-1]
        val=(end-end[0]@self.relative)[1:,:3]
        if not want_jac:return val,None,*self.diameter(end)
        # Differentiate the same discrete RK4 product on six independent
        # controls (m,n at its three abscissae). Prefix and suffix include
        # each meridian's own saved initial placement; the anchor also varies.
        Q=np.empty_like(P);Q[-1]=I
        for i in range(len(E)-1,-1,-1):Q[i]=E[i]@Q[i+1]
        der=np.zeros((*end.shape,len(x)))
        for stage,start in enumerate((0,1,2)):
            for comp,G in enumerate(self.unit,1):
                zero=np.zeros((4,4))
                a=G if stage==0 else zero
                mid=G if stage==1 else zero
                last=G if stage==2 else zero
                db=h*(a@km)/2+u2@mid
                dc=h*(db@km)/2+u3@mid
                dd=h*(dc@k1)+u4@last
                dE=h*(a+2*db+2*dc+dd)/6
                physical=P[:-1]@dE@Q[1:]
                ddx=self.design[start:start+2*len(E):2,:,comp,:]
                der+=np.einsum("tuij,tuk->uijk",physical,ddx,optimize=True)
        anchor=np.einsum("ijc,ujk->uikc",der[0],self.relative,optimize=True)
        return val,(der-anchor)[1:,:3],*self.diameter(end,der)


class Objective:
    def __init__(self,pot,settings,held):
        self.s=settings
        n=settings["radial"];na=settings["angular"]
        offset=.319 if held else .5
        ts=np.unique(np.r_[A,B,A+W*(np.arange(n)+offset)/n,A+W*pot.knots])
        u=angle_grid(na,held)
        self.ts=ts;self.u=u
        self.base,self.design=pot.bundle(ts,u)
        p,_,d2=pot.profile.at(ts);self.K=-d2/p
        self.seam=Seam(pot,settings["seam_steps"],settings["seam_angles"])
        self.scale=np.sqrt(self.base.shape[0]*self.base.shape[1])

    def evaluate(self,x,with_jac=False):
        v=self.base+self.design@x
        l,m,n=v.transpose(2,0,1)
        g=curvature_residual(v,self.K)
        seam,dseam,dist,dist_jac=self.seam.evaluate(x,with_jac)
        w=self.s["seam_weight"]/np.sqrt(len(seam))
        midpoint=(l+n)/2;diff=(l-n)/2;rad=np.sqrt(diff*diff+m*m+1e-30)
        peak=abs(midpoint)+rad
        excess=np.maximum(peak-self.s["curvature_goal"],0.)
        wc=self.s["curvature_weight"]/self.scale
        wd=self.s["diameter_weight"]/np.sqrt(len(dist))
        de=np.maximum(dist-self.s["diameter_goal"],0.)
        r=np.r_[g.ravel()/self.scale,w*seam.ravel(),wc*excess.ravel(),wd*de]
        ii=np.unravel_index(np.argmax(abs(g)),g.shape)
        obs=dict(Gauss_rms=float(np.sqrt(np.mean(g*g))),Gauss_max=float(np.max(abs(g))),
                 reflected_lower_and_single_disk_sampled_D=float(np.max(dist)),
                 diameter_goal=float(self.s["diameter_goal"]),
                 Gauss_max_location=[float(self.ts[ii[0]]),float(self.u[ii[1]])],
                 Gauss_by_radial_quarters=[float(np.max(abs(z))) for z in np.array_split(g,4,axis=0)],
                 rim_orientation_max=float(np.max(abs(seam[:,:,:3]))),
                 rim_X_distance_max=float(np.max(np.linalg.norm(seam[:,:,3],axis=1))),
                 peak_prescribed_principal=float(np.max(peak)),min_circumferential_l=float(np.min(l)),
                 sum_squares=float(r@r),rms_physical_relative_orientation=float(np.sqrt(np.mean(seam[:,:,:3]**2))))
        if not with_jac:return r,None,obs
        co=np.stack((n,-2*m,l),axis=-1)
        cp=np.stack(((np.sign(midpoint)+diff/rad)/2,m/rad,(np.sign(midpoint)-diff/rad)/2),axis=-1)
        J=np.vstack((row_dot(co,self.design).reshape(-1,len(x))/self.scale,
                     w*dseam.reshape(-1,len(x)),
                     wc*((excess>0)[:,:,None]*row_dot(cp,self.design)).reshape(-1,len(x)),
                     wd*(de>0)[:,None]*dist_jac))
        return r,J,obs


def newton(obj,x,num):
    hist=[]
    for it in range(num):
        r,J,d=obj.evaluate(x,True)
        norm=np.maximum(np.linalg.norm(J,axis=0),1e-11)
        N=J/norm
        H=N.T@N
        rhs=-(N.T@r)
        values=np.linalg.eigvalsh(H)
        d.update(iteration=it,column_norm_range=[float(min(norm)),float(max(norm))],
                 normalized_J_singular_range=[float(np.sqrt(max(0.,values[0]))),float(np.sqrt(values[-1]))],
                 near_null_singular_values_count=int(np.count_nonzero(values<1e-12*values[-1])),
                 scaled_gradient_max=float(np.max(abs(rhs))))
        if it==0:
            vec=np.cos(.73+np.arange(len(x))*.83)/norm
            vec/=max(1.,np.linalg.norm(vec))
            step=2e-6
            diff=(obj.evaluate(x+step*vec)[0]-obj.evaluate(x-step*vec)[0])/(2*step)
            exact=J@vec
            ns=int(np.prod(obj.base.shape[:2]))
            ne=(obj.seam.start.shape[0]-1)*12
            def check(a,b):
                return [float(np.max(abs(a-b))),float(np.linalg.norm(a-b)/max(np.linalg.norm(a),np.linalg.norm(b),1e-13))]
            d["central_difference_jacobian"]={"Gauss":check(diff[:ns],exact[:ns]),
                  "single_rigid_rim":check(diff[ns:ns+ne],exact[ns:ns+ne]),
                  "physical_diameter_rows":check(diff[2*ns+ne:],exact[2*ns+ne:])}
        trials=[];accepted=False
        for damping in obj.s["damping"]:
            if damping<=0:raise ValueError("Damping must be positive")
            step=solve(H+damping*np.eye(len(x)),rhs,assume_a="pos")/norm
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                trial=x+alpha*step
                with np.errstate(over="ignore",invalid="ignore"):
                    r2,_,_=obj.evaluate(trial)
                    cost=float(r2@r2)
                trials.append([float(damping),alpha,cost if np.isfinite(cost) else None])
                if np.isfinite(cost) and cost < d["sum_squares"]*(1-1e-11):
                    x=trial;accepted=True;break
            if accepted:break
        d["attempts"]=trials;d["accepted"]=accepted;hist.append(d)
        if not accepted:break
    return x,hist


def audit(pot,x,settings):
    obj=Objective(pot,settings,True)
    _,_,d=obj.evaluate(x)
    del obj
    edge=np.array([A,B])
    nu=settings["angular"]
    u=2*np.pi*np.arange(nu)/nu
    b,j=pot.bundle(edge,u)
    v=b+j@x
    incoming=pot.parent.basis
    co=np.cos(np.outer(incoming.k,u));si=np.sin(np.outer(incoming.k,u))
    pp=pot.profile.at(A)[0]
    original=np.stack((incoming.L0@co/pp,incoming.M0@si/(pp*pp),incoming.N0@co),axis=1)
    target=old.spindle(old.R,u,pot.parent.sigma)
    d.update(incoming_three_trace_error=np.max(abs(v[0]-original),axis=0).tolist(),
             held_spindle_three_trace_error=np.max(abs(v[-1]-target),axis=0).tolist(),
             largest_added_endpoint_coefficient=float(np.max(abs(j))),
             absolute_added_endpoint_shape=float(np.max(abs(j@x))),
             independent_mean_constraint=pot.mean_check)
    # Directly differentiate p*l and p²*m on an independent angular grid
    # using the retained trigonometric coefficients and a centered physical
    # radial stencil. Split around every true polynomial/spline switch.
    h=W*6e-5
    mid=A+W*(pot.knots[1:]+pot.knots[:-1])/2
    radii=np.minimum(h,np.diff(pot.knots)*W/7)
    def modes(ts):
        base=np.stack([pot.parent.modal(t) for t in ts])
        for k,sl,r in zip(pot.modes,pot.sections,pot.radial(ts),strict=True):
            base[:,:,k//2]+=r@x[sl]
        p=pot.profile.at(ts)[0]
        return np.stack((p[:,None]*base[:,0],p[:,None]**2*base[:,1],p[:,None]*base[:,2]),axis=1)
    total=modes(mid)
    p,dp,_=pot.profile.at(mid)
    derivative=(-modes(mid+2*radii)+8*modes(mid+radii)-8*modes(mid-radii)+modes(mid-2*radii))/(12*radii[:,None,None])
    k=incoming.k
    d["independent_Codazzi_scaled_L_M_max"]=[float(np.max(abs((derivative[:,0]-k*total[:,1]/p[:,None]**2-
                                           (dp/p)[:,None]*total[:,2])@co))),
                                            float(np.max(abs((derivative[:,1]+k*total[:,2])@si)))]
    g0,g1=pot.bundle(mid,u)
    field=g0+g1@x
    l,m,n=field.transpose(2,0,1)
    kerr=curvature_residual(field,-pot.profile.at(mid)[2]/p)
    ft=np.abs(np.fft.rfft(kerr,axis=1))/len(u)
    heights=np.max(ft,axis=0)
    ids=np.argsort(-heights)[:8]
    d.update(largest_uniform_Gauss_harmonics=[[int(i),float(heights[i])] for i in ids],
             min_shape_cofactor_norm=float(np.min(np.sqrt(l*l+2*m*m+n*n))),
             measured_principal_symbol_discriminant_range=[float(np.min(m*m-l*n)),float(np.max(m*m-l*n))])
    return d


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config",type=Path,required=True)
    ap.add_argument("--parent",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    args=ap.parse_args()
    cfg=json.loads(args.config.read_bytes());root=args.out;root.mkdir(exist_ok=True,parents=True)
    t0=time.perf_counter_ns()
    ans=dict(status="entered",source_sha256=digest(Path(__file__)),levels=[],science_ns=0,
             frozen_parent=cfg["parent"],whole_space_Gram_certificate=False,
             closed_surface_verified=False,all_time_reach_certificate=False,
             lower_shoulder_or_original_fit_repeated=False)
    def save():
        ans["science_ns"]=time.perf_counter_ns()-t0
        tmp=root/"summary.tmp";tmp.write_text(json.dumps(ans,allow_nan=False)+"\n");tmp.replace(root/"summary.json")
    save()
    try:
        identity=cfg["parent"]
        meta=args.parent/"summary.json"
        if digest(meta)!=identity["summary_sha256"]:raise ValueError("Different parent summary")
        report=json.loads(meta.read_bytes())
        row=report["levels"][identity["level"]]
        if row["level"]!=identity["level"]:raise ValueError("Different selected parent level")
        lower_meta=row["lower"]["checkpoint"];upper_meta=row["field_checkpoint"]
        def get(ref,sha):
            f=args.parent/ref["name"] if "name" in ref else args.parent/ref["file"]
            if f.stat().st_size!=ref["bytes"] or ref["sha256"]!=sha:
                raise ValueError("Different parent archive member identity")
            return payload(f,sha)
        collar=get(lower_meta,identity["lower_sha256"])
        saved=get(upper_meta,identity["bridge_sha256"])
        if str(saved["lower_file_sha256"])!=lower_meta["sha256"]:
            raise ValueError("Upper field refers to a different material shoulder")
        frozen=Frozen(collar,saved,row)
        pot=Potential(frozen,cfg["radial_cells"],cfg["angular_top"])
        x=np.zeros(pot.n)
        ans.update(design=frozen.design.tolist(),spindle_sigma=frozen.sigma,actual_source_row=row["level"],
                   old_field_recovery_error=frozen.old_field_check,correction_dimension=pot.n,
                   incoming_parent_symmetry_defect=frozen.basis.symmetry_error,
                   radial_breakpoints=pot.knots.tolist(),mean_integral_pivot=pot.pivot,
                   modes=pot.modes.tolist(),parent_metric_polynomial_ascending=frozen.profile.poly.coef.tolist())
        if not any(s["iterations"]>0 for s in cfg["levels"]) or cfg["levels"][-1]["iterations"]!=0:
            raise ValueError("This calculation requires a fit followed by fixed-coefficient verification")
        ans["baseline"]=audit(pot,x,cfg["levels"][0]["check"])
        save()
        print("RESTORED_SINGLE_SPINDLE_RIM",json.dumps(dict(design=ans["design"],baseline=ans["baseline"])),flush=True)
        for i,level in enumerate(cfg["levels"]):
            rowout=dict(level=i,specification=level);ans["levels"].append(rowout);save()
            previous=x.copy()
            if level["iterations"]:
                fit=Objective(pot,level["fit"],False)
                x,history=newton(fit,x,level["iterations"])
                del fit
            else:history=[]
            if not level["iterations"] and not np.array_equal(previous,x):
                raise RuntimeError("A fixed verification changed the shape coefficients")
            name=root/f"frozen-bridge-potential-{i}.npz"
            np.savez_compressed(name,correction=x,knots=pot.knots,angular_frequencies=pot.modes,
                      mean_elimination=pot.mean_matrix,original_design=frozen.design,
                      original_lower_hash=identity["lower_sha256"],original_bridge_hash=identity["bridge_sha256"],
                      metric_polynomial_ascending=frozen.profile.poly.coef,spindle_sigma=frozen.sigma)
            rowout.update(fit_history=history,checkpoint=dict(name=name.name,sha256=digest(name),bytes=name.stat().st_size))
            save()
            rowout["held"]=audit(pot,x,level["check"])
            save()
            xyz,pread=old.actual_position(pot.overlay(x),x,collar,level["position"])
            name=root/f"true-bridge-and-disk-positions-{i}.npz";np.savez_compressed(name,**xyz)
            rowout.update(positions=pread,position_checkpoint=dict(name=name.name,sha256=digest(name),bytes=name.stat().st_size))
            save()
            print("STRONG_GAUSS_COMMON_RIM_RETURN",json.dumps({k:rowout[k] for k in (
                "level","held","positions","checkpoint","position_checkpoint")}),flush=True)
        ans["status"]="all requested frozen-metric levels measured";save()
    except Exception as exc:
        ans.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save()
        print("STRONG_GAUSS_COMMON_RIM_FAILURE",ans["traceback"],flush=True)
        raise


if __name__=="__main__":
    main()
