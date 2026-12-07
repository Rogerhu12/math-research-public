"""Continue the retained actual cap with a refined physical hard belt.

The same original metric and fixed raw waist functions are used. The entire
baseline, all free C2 masks, true material point values and the exact actual
six-jet transpose are rebuilt. A single fine replay records RK4 stages needed
for the new independent Jacobian/adjoint check; old optimizations are not run.
"""
from pathlib import Path
from types import MethodType
import argparse,hashlib,json,time,gc,math
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.signal import resample
from scipy.interpolate import BPoly
import joint as previous_joint
import exact_lift as ex
import fixed_refine as fixed
cb=previous_joint.cb
bd=previous_joint.bd
fc=previous_joint.fc
wa=previous_joint.wa
belt=previous_joint.belt
h=fc.h
old=fc.old
norm=lambda a:np.linalg.norm(a,axis=-1)
record=lambda a:float(np.max(np.abs(a)))
joint_normal_equations=previous_joint.joint_normal_equations

# The following initial-frame construction is reused verbatim from the
# independently executed whole-initial-velocity source, blob
# ded0f1632ad472ee17d3e54878416a6efcabb2f6. It never squares the native
# tangent condition number before choosing an orthonormal frame.
def actual_reference(ref):
    # Rectangular, transition and Cartesian polar charts in their original order.
    jref=[ref.raw.reshape(-1,6,3)]
    for name in ('rectangular','actual-transitions','pole'):
        jref.append(np.load('cap/cut-cap-0-'+name+'.npz')['jets'].reshape(-1,6,3))
    J=np.concatenate(jref);N=ref.table[:,9:12]
    Q1=J[:,1]/norm(J[:,1])[:,None];Q2=np.cross(N,Q1)
    Q2/=norm(Q2)[:,None]
    Q=np.stack((Q1,Q2),axis=1)
    A=np.linalg.inv(J[:,1:3]@Q.transpose(0,2,1))
    second=J[:,[3,4,4,5]].reshape(-1,2,2,3)
    coeff=np.einsum('naij,nj->nai',second,N,optimize=True)
    b=A@coeff@A.transpose(0,2,1)
    hess=b[:,[0,0,1],[0,1,1],None]*N[:,None]
    original=np.concatenate((J[:,:1],Q,hess),axis=1)
    j=native_count=len(jref[0]);y=np.repeat(ref.y,len(ref.s))
    mask=np.zeros((len(J),6));mask[:,0]=1
    z=np.clip((y-.30)/.66,0,1);mask[:j,0]=z**3*(10-15*z+6*z*z)
    grad=30*z*z*(1-z)**2/.66
    mask[:j,1:3]=A[:j,:,0]*grad[:,None]
    H=-np.einsum('niab,ncb,nc->nia',second[:j],Q[:j],mask[:j,1:3],optimize=True)
    H[:,0,0]+=60*z*(1-z)*(1-2*z)/.66**2
    H=A[:j]@H@A[:j].transpose(0,2,1)
    mask[:j,3:]=H[:,[0,0,1],[0,1,1]]
    legacy=ref.table[:,3:9].reshape(-1,2,3)
    old=legacy@legacy.transpose(0,2,1);error=np.max(abs(old-np.eye(2)),axis=(1,2))
    iw=int(np.argmax(error));condition=np.linalg.cond(J[:,1:3])
    report=dict(points=len(J),raw_orthogonality=record(Q@Q.transpose(0,2,1)-np.eye(2)),
        legacy_frame_error=float(error[iw]),legacy_row=iw,legacy_material_block=int(ref.labels[iw]),
        legacy_xyz=J[iw,0].tolist(),legacy_native_tangents=J[iw,1:3].tolist(),
        worst_native_tangent_condition=float(max(condition)),legacy_native_tangent_condition=float(condition[iw]),
        frame_recovery=record((A@J[:,1:3])-Q))
    k=int(ref.labels[iw]);local=iw-int(np.sum(ref.labels<k))
    if k==0:
        iy,is0=divmod(local,len(ref.s))
        report['legacy_material_coordinate']=[float(ref.y[iy]),float(ref.s[is0])]
    else:
        arch=np.load('cap/cut-cap-0-'+('rectangular','actual-transitions','pole')[k-1]+'.npz')
        sh=arch['jets'].shape[:-2];loc=np.unravel_index(local,sh)
        report['legacy_chart_multiindex']=[int(i) for i in loc]
        if k==1:report['legacy_material_coordinate']=[float(arch['alpha'][loc[0]]),float(arch['s'][loc[1]])]
        if k==2:
            report['legacy_material_coordinate']=[float(arch[f].ravel()[local]) for f in ['alpha','s'] if f in arch and arch[f].size==int(np.prod(sh))]
    return original,J,A,mask,report


def scalar_covariant(native,Q,A,jet):
    grad=np.einsum("nij,nj->ni",A,jet[:,1:3])
    second=native[:,[3,4,4,5]].reshape(-1,2,2,3)
    conn=np.einsum("nija,nka->nijk",second,Q)
    H=jet[:,[3,4,4,5]].reshape(-1,2,2)-np.einsum("nijk,nk->nij",conn,grad)
    H=A@H@A.transpose(0,2,1)
    return np.column_stack((jet[:,0],grad,H[:,[0,0,1],[0,1,1]]))

def resample_transpose(load,n):
    # Exact Euclidean transpose of real Fourier interpolation from n to M>=n.
    # scipy.resample(load,n)*(M/n) doubles the even-n Nyquist and is NOT it.
    m=len(load)
    if m<n:raise ValueError("This transpose is only for upsampling.")
    z=np.fft.rfft(load,axis=0)[:n//2+1].copy()
    if n%2==0:z[-1]=z[-1].real
    return np.fft.irfft(z,n=n,axis=0)

def actual_terminal_jet(state,ds):
    p=np.tan(state[:,0]);q=np.tan(state[:,1])
    nn=-2*wa.D*p*q/(p+q)
    X=state[:,2:5];V=state[:,8:11];N=state[:,11:14]
    return np.stack((X,V,ds(X),nn[:,None]*N,ds(V),ds(ds(X))),axis=1)

def actual_terminal_columns(state,delta,ds):
    p=np.tan(state[:,0]);q=np.tan(state[:,1]);den=p+q
    dp=(1+p*p)[:,None]*delta[:,0];dq=(1+q*q)[:,None]*delta[:,1]
    nn=-2*wa.D*p*q/den
    dn=-2*wa.D*(q[:,None]**2*dp+p[:,None]**2*dq)/den[:,None]**2
    return np.stack((delta[:,2:5],delta[:,8:11],ds(delta[:,2:5]),
        dn[:,None]*state[:,11:14,None]+nn[:,None,None]*delta[:,11:14],
        ds(delta[:,8:11]),ds(ds(delta[:,2:5]))),axis=1)

def actual_terminal_pullback(state,load,eta,ds):
    qJ=wa.shift(load,-eta)
    p=np.tan(state[:,0]);q=np.tan(state[:,1]);den=p+q
    nn=-2*wa.D*p*q/den
    value=np.einsum("ni,ni->n",qJ[:,3],state[:,11:14])
    out=np.zeros_like(state)
    out[:,0]=-2*wa.D*q*q*(1+p*p)*value/den**2
    out[:,1]=-2*wa.D*p*p*(1+q*q)*value/den**2
    out[:,2:5]=qJ[:,0]-ds(qJ[:,2])+ds(ds(qJ[:,5]))
    out[:,8:11]=qJ[:,1]-ds(qJ[:,4])
    out[:,11:14]=nn[:,None]*qJ[:,3]
    return out

class AlignedSquaredHard(h.surf.Hard):
    def __init__(self,original,hard):
        self.j=hard.copy();n=len(hard)
        base=resample(original,n,axis=0)
        delta=h.surf.scalar_product(hard)-h.surf.scalar_product(base)
        ds=previous_joint.derivative_operator(n)
        self.func=[]
        for value,first,second in ((delta[:,0],delta[:,2],delta[:,5]),
            (delta[:,1],delta[:,4],ds(delta[:,4])),
            (delta[:,3],ds(delta[:,3]),ds(ds(delta[:,3])))):
            triple=np.column_stack((value,first,second))
            self.func.append(BPoly.from_derivatives(np.linspace(0,belt.PERIOD,n+1),
                np.vstack((triple,triple[:1]))))

class FixedBasis:
    def __init__(self,xi,mask,centers,scale):
        self.cen=centers.copy();self.scale=scale
        core=fc.kernel_operators(xi,mask,self.cen,np.full(len(self.cen),scale))
        x,z=xi.transpose(2,0,1);one=h.const(np.ones(len(xi)))
        poly=np.asarray([h.mul(mask,p) for p in (one,x,z,h.mul(x,x),h.mul(x,z),h.mul(z,z))])
        self.op=[sp.hstack((core[k],sp.csr_matrix(poly[:,:,k].T)),format="csr") for k in range(6)]
        self.dim=self.op[0].shape[1]
    def apply(self,c):
        return np.stack([B@c for B in self.op],axis=1)

def native_world(problem,F):
    n=len(problem.ref.s);native=problem.ref.raw[0]
    A=problem.native_to_orthogonal[:n]
    U=np.linalg.inv(A);Q=problem.j[:n,1:3]
    conn=native[:,3:]@Q.transpose(0,2,1)
    cov=F[:n,[3,4,4,5]].reshape(n,2,2,3)
    hh=np.einsum("nia,njb,nabc->nijc",U,U,cov,optimize=True)[:,[0,0,1],[0,1,1]]
    hh+=conn@F[:n,1:3]
    return np.concatenate((F[:n,:1],U@F[:n,1:3],hh),axis=1)

def corrected_diagnostics(problem,result):
    data,fields=cb.ConvexBranchProblem.diagnostics(problem,result)
    F,N,error,curvature,support,_=fields
    edge=native_world(problem,F)
    target=ex.evaluate_saved_periodic_field(problem.ref.hard.j,len(problem.ref.s))
    data["legacy_lowpass_hard_six"]=data["hard_six"]
    data["hard_six"]=np.max(np.linalg.norm(edge-target,axis=2),axis=0).tolist()
    data["fixed_initial_frame_orthogonality"]=problem.frame_report["raw_orthogonality"]
    return data,(F,N,error,curvature,support,edge)

class RefinedJoint(previous_joint.JointProblem):
    def __init__(self,cfg):
        self.cfg=cfg;self.cap=cb.ConvexBranchProblem(cfg)
        self.original=np.load("actual-hard.npz")
        retained=np.load("joint_previous/actual-joint-waist-cap-state.npz")
        saved_cap=np.load("joint_previous/actual-focal-cap-current.npz")
        raw=fixed.FixedRetainedRawCurve(self.original,retained)
        n=int(cfg["waist_nodes"]);self.ds=previous_joint.derivative_operator(n)
        self.eta=raw.eta;self.s=np.arange(n)*belt.PERIOD/n
        self.initial=resample(raw.base,n,axis=0)
        T=resample(raw.base[:,5:8],n,axis=0)
        C=fixed.primitive(T);C+=raw.anchor-wa.shift(C,self.eta)[0]
        self.initial[:,2:5]=C;self.initial[:,5:8]=T
        self.maker=wa.FourMarks(self.initial,self.s,self.eta,self.ds)
        self.maker.Q=resample(raw.Q,n,axis=1);self.maker.target=raw.target.copy()
        self.controls=resample(raw.controls,n,axis=0)
        self.theta=raw.theta.copy();self.c=retained["radial_coefficients"].copy()
        self.control_reports=[dict(index=i,source="the same retained2048 raw tangent control") for i in range(len(self.theta))]
        self.refined_saved=np.load("refined/actual-retained-joint-waist-"+str(n)+".npz")
        self.aligned_nodes=math.lcm(n,len(self.cap.ref.s))
        self.hard0fine=wa.shift(self.refined_saved["actual_six"][-1],self.eta)
        self.hard0=resample(self.hard0fine,self.aligned_nodes,axis=0)
        belt.D=wa.D;belt.WIDTH=wa.WIDTH
        cap=self.cap
        original,J,A,mask,report=actual_reference(cap.ref)
        cap.frame_report=report;cap.native_to_orthogonal=A
        N=cap.ref.table[:,9:12].copy();Q=original[:,1:3]
        newhard=AlignedSquaredHard(cap.ref.raw[0],self.hard0)
        V=h.surf.scalar_product(J)
        nr=len(cap.ref.y)*len(cap.ref.s)
        V[:nr]+=newhard.correction(np.repeat(cap.ref.y,len(cap.ref.s)),np.tile(cap.ref.s,len(cap.ref.y)))
        F=scalar_covariant(J,Q,A,V)
        second=original[:,3:]@N[:,:,None]
        cap.ref.table=np.concatenate((J[:,0],Q.reshape(-1,6),N,second[:,:,0],F,mask),axis=1)
        cap.ref.hard=newhard
        archive=np.load("stored/full-developed-sphere-2.npz")
        cap.j,cap.xi,cap.r0,scalar_radius=h.reference_fields(cap.ref,archive,"harmonic")
        cap.bound=ex.ExactSixBoundary(cap.ref.raw[0],self.hard0)
        newmask,D=cap.bound.lifts(cap.xi,cap.bound.Zdata,True)
        oldbasis=FixedBasis(cap.xi,newmask,saved_cap["old_centers"],2.7*.115)
        extra=fc.kernel_operators(cap.xi,newmask,saved_cap["extra_centers"],saved_cap["extra_scales"])
        cap.B=fc.CombinedBasis(oldbasis,extra,saved_cap["extra_centers"],saved_cap["extra_scales"])
        if cap.B.dim!=len(self.c):raise ArithmeticError("Retained301 functions changed dimension")
        c14=np.load("previous/actual-global-radial-adjoint-final.npz")["radial_coefficients"]
        cap.rbase=scalar_radius+oldbasis.apply(c14)
        cap.base=cap.xi+np.stack(D,axis=2)
        cap.U,cap.V=cap.B.op[1:3]
        cap.dA,cap.area=h.weights(cap.xi,cap.bound)
        cap.W=.75*cap.dA/sum(cap.dA)
        for label in range(4):
            ids=cap.ref.labels==label;cap.W[ids]+=.25/(4*sum(ids))
        p,q=cap.r0[:,1:3].T;a=np.sqrt(1-p*p-q*q)
        xx=(a+p*p/a)*cap.dA;xy=p*q/a*cap.dA;yy=(a+q*q/a)*cap.dA
        cap.zero_correction=cap.U.T@(xx[:,None]*cap.xi[:,1]+xy[:,None]*cap.xi[:,2])
        cap.zero_correction+=cap.V.T@(xy[:,None]*cap.xi[:,1]+yy[:,None]*cap.xi[:,2])
        cap.diagnostics=MethodType(corrected_diagnostics,cap)
        self.lift=ex.ExactLiftTranspose(cap.bound,cap.xi)
        self.rbase=cap.rbase.copy();self.zbase=cap.base.copy()
        self.hr0,self.hz0=h.stereographic(self.hard0)
        self.belt_calls=0
        self.current=cap.solve(self.c)
        if self.current is None:raise ArithmeticError("The corrected entire-cap baseline is inadmissible")
        changed=h.inverse_map(self.current["Z"].transpose(2,0,1),self.current["r"])
        initial_error=record(cap.j[:,1:3]@cap.j[:,1:3].transpose(0,2,1)-np.eye(2))
        self.restoration=dict(old_point_field_change=float(np.max(np.linalg.norm(changed[:,0]-saved_cap["six"][:,0],axis=1))),
            old_radius_value_change=float(np.max(abs(self.current["r"][:,0]-saved_cap["radial_two_jet"][:,0]))),
            same_retained_interior_coefficients=True,same_retained_raw_waist_coefficients=True,
            full_initial_gram=initial_error,initial_frame=report,
            initial_hard_is_actual_spatial_six=True,aligned_nodes=self.aligned_nodes)
        if initial_error>2.e-12:raise ArithmeticError(("Fixed initial orthonormal frame failed",self.restoration))
        rng=np.random.default_rng(94020261210)
        x=rng.normal(size=(n,6));load=rng.normal(size=(self.aligned_nodes,6))
        a=float(np.sum(resample(x,self.aligned_nodes,axis=0)*load))
        b=float(np.sum(x*resample_transpose(load,n)))
        self.resampling_check=dict(forward=a,transpose=b,relative_error=abs(a-b)/max(abs(a),abs(b),1.))
        if self.resampling_check["relative_error"]>2.e-12:raise ArithmeticError(("Fourier interpolation transpose",self.resampling_check))
        raw.save()
        fc.dump("out/actual-refined-aligned-baseline.json",dict(restoration=self.restoration,resampling=self.resampling_check))
        np.savez_compressed("out/corrected-initial-whole-cap-and-hard-six.npz",
            six=changed,radial_two_jet=self.current["r"],sphere_chart_two_jets=self.current["Z"],
            actual_fine_hard_six=self.hard0fine,aligned_hard_six=self.hard0,
            radial_coefficients=self.c,waist_coefficients=self.theta,
            initial_actual_six=cap.j,labels=cap.ref.labels)
        baseline_diagnostic,_=cap.diagnostics(self.current)
        fc.dump("out/corrected-initial-whole-cap-diagnostic.json",baseline_diagnostic)
        print("ACTUAL_REFINED_BASELINE_REBUILT",json.dumps(dict(
            diagnostics=baseline_diagnostic,restoration=self.restoration,resampling=self.resampling_check)),flush=True)

        gc.collect()

    def evaluate(self,c,theta):
        try:
            variation=np.zeros_like(self.initial)
            variation[:,5:8]=np.einsum("nim,m->ni",self.controls,theta)
            initial,curve=self.maker.make(variation,1.)
            end,history,snaps=wa.march(initial,int(self.cfg["belt_steps"]),self.ds,keep=True,monitor=True)
            self.belt_calls+=1
            if max(a["summary"]["gram"] for a in snaps)>float(self.cfg["maximum_hard_gram"]):
                return None,"actual_hard_metric"
            if max(a["summary"]["peak"] for a in snaps)>1/self.cap.rho:return None,"actual_hard_curvature"
            if min(a["summary"]["support"] for a in snaps)<self.cap.rho:return None,"actual_hard_support"
            hard=wa.shift(actual_terminal_jet(end,self.ds),self.eta)
            aligned=resample(hard,self.aligned_nodes,axis=0)
            rh,zh=h.stereographic(aligned)
            self.cap.rbase=self.rbase+self.lift.forward(rh-self.hr0)
            self.cap.base=self.zbase+np.stack([self.lift.forward(zh[:,:,j]-self.hz0[:,:,j]) for j in range(2)],axis=2)
            self.cap.ref.hard.j=aligned
            value=self.cap.solve(c)
            if value is None:return None,"radial_support"
            determinant=np.linalg.det(value["Z"][:,1:3])*np.sign(np.linalg.det(self.cap.xi[:,1:3]))
            if min(determinant)<=0:return None,"angle_fold"
            # The actual six-jet gate is read from the same whole-cap map.
            F=h.inverse_map(value["Z"][:len(self.cap.ref.s)].transpose(2,0,1),value["r"][:len(self.cap.ref.s)])
            edge=native_world(self.cap,F)
            target=aligned[::self.aligned_nodes//len(self.cap.ref.s)]
            seam=float(np.max(np.linalg.norm(edge-target,axis=2)))
            if seam>float(self.cfg["maximum_actual_hard_six"]):return None,"actual_hard_six:"+str(seam)
            return dict(initial=initial,terminal=end,history=history,snaps=snaps,hard=hard,aligned_hard=aligned,
                curve=curve,c=c.copy(),theta=theta.copy(),cap=value,actual_hard_six=seam),"valid"
        except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as error:
            return None,"actual_curve_or_belt:"+str(error)[:500]

    def restore(self,state):
        rh,zh=h.stereographic(state["aligned_hard"])
        self.cap.rbase=self.rbase+self.lift.forward(rh-self.hr0)
        self.cap.base=self.zbase+np.stack([self.lift.forward(zh[:,:,j]-self.hz0[:,:,j]) for j in range(2)],axis=2)
        self.cap.ref.hard.j=state["aligned_hard"]

    def boundary_columns(self,state):
        started=time.perf_counter()
        dy,dk,dm,checks=previous_joint.corrected_curve_columns(self.maker,state["initial"],state["theta"],
            self.controls,state["curve"],self.ds)
        dend=previous_joint.march_columns(state["history"],dy,self.ds)
        fine=wa.shift(actual_terminal_columns(state["terminal"],dend,self.ds),self.eta)
        dJ=resample(fine,self.aligned_nodes,axis=0)
        dr,dz=previous_joint.stereographic_columns(state["aligned_hard"],dJ)
        drh=np.stack([self.lift.forward(dr[:,:,j]) for j in range(dr.shape[-1])],axis=2)
        dzh=np.stack([np.stack([self.lift.forward(dz[:,:,a,j]) for j in range(dr.shape[-1])],axis=2) for a in range(2)],axis=2)
        qJ,_=bd.full_boundary_cotangent(self.cap,state["cap"],self.lift)
        forward=np.einsum("nka,nkam->m",qJ,dJ)
        fine_load=resample_transpose(qJ,len(self.s))
        terminal_load=actual_terminal_pullback(state["terminal"],fine_load,self.eta,self.ds)
        initial_load=wa.reverse(state["history"],terminal_load,self.ds)
        reverse=np.einsum("ni,nim->m",initial_load,dy)
        checks.update(belt_forward_reverse_relative_error=float(np.linalg.norm(forward-reverse)/
            max(np.linalg.norm(forward),np.linalg.norm(reverse),1.e-14)),
            boundary_column_seconds=time.perf_counter()-started,independent_waist_gradient=reverse.tolist(),
            actual_spatial_six=True,fine_nodes=len(self.s),aligned_nodes=self.aligned_nodes)
        if checks["belt_forward_reverse_relative_error"]>2.e-7:
            raise ArithmeticError(("Complete actual refined belt tangent/reverse disagree",checks))
        state["cap"]["joint_gradient"]=np.r_[state["cap"]["gradient"],reverse]
        return drh,dzh,dy,dk,dm,checks

    def save(self,state,fields,iteration):
        super().save(state,fields,iteration)
        fc.dump("out/actual-refined-aligned-baseline.json",dict(restoration=self.restoration,
            resampling=self.resampling_check,iteration=iteration,actual_hard_six=state["actual_hard_six"]))

def main(cfg):
    started=time.perf_counter();Path("out").mkdir(exist_ok=True)
    joint=RefinedJoint(cfg);problem=joint.cap
    current,reason=joint.evaluate(joint.c,joint.theta)
    if current is None:raise ArithmeticError(("The retained actual waist-cap pair was rejected",reason))
    replay=float(np.max(abs(current["terminal"]-joint.refined_saved["state"])))
    actual_restore=dict(radial=float(np.max(abs(current["cap"]["r"]-joint.current["r"]))),
        sphere=float(np.max(abs(current["cap"]["Z"]-joint.current["Z"]))),
        actual_hard=float(np.max(abs(current["hard"]-joint.hard0fine))),waist_replay=replay)
    if max(actual_restore.values())>2.e-8:raise ArithmeticError(("Baseline actual hard lift changed retained field",actual_restore))
    diag,fields=problem.diagnostics(current["cap"])
    def belt_summary(state):
        return dict(maximum_hard_gram=max(a["summary"]["gram"] for a in state["snaps"]),
            maximum_hard_curvature=max(a["summary"]["peak"] for a in state["snaps"]),
            minimum_hard_support=min(a["summary"]["support"] for a in state["snaps"]),
            four_material_mark_error=state["curve"]["four_material_mark_error"])
    rows=[dict(iteration=0,**diag,**belt_summary(current))]
    checks=[];linear=[];mu=float(cfg["initial_damping"])
    joint.save(current,fields,0)
    print("ACTUAL_REFINED_ALIGNED_JOINT_WAIST_CAP_RESTORED",json.dumps(dict(
        saved_cap=joint.restoration,actual_pair=actual_restore,controls=joint.control_reports,initial=rows[0])),flush=True)
    for iteration in range(1,int(cfg["iterations"])+1):
        joint.restore(current)
        drh,dzh,dy,dk,dm,check=joint.boundary_columns(current)
        checks.append(dict(iteration=iteration,**check))
        np.savez_compressed("out/actual-joint-boundary-columns-current.npz",
            initial_state_columns=dy,relative_curvature_columns=dk,torsion_over_d_columns=dm,
            independent_waist_gradient=np.asarray(check["independent_waist_gradient"]),
            radial_coefficients=current["c"],waist_coefficients=current["theta"],iteration=iteration)
        H,g,scale,info=joint_normal_equations(problem,current["cap"],drh,dzh,int(cfg["chunk"]))
        linear.append(dict(iteration=iteration,**info))
        print("ACTUAL_REFINED_ALIGNED_JOINT_WAIST_CAP_FULL_JACOBIAN",json.dumps(dict(linear=linear[-1],chain=checks[-1])),flush=True)
        np.savez_compressed("out/actual-joint-normal-equations-current.npz",
            H=H,gradient=g,scale=scale,radial_coefficients=current["c"],waist_coefficients=current["theta"],
            damping=mu,iteration=iteration)
        accepted=None;trials=[];m0=problem.B.dim
        for damping_trial in range(4):
            d=-np.linalg.solve(H/scale[:,None]/scale[None,:]+mu*np.eye(len(g)),g/scale)/scale
            dr=problem.B.apply(d[:m0])+np.einsum("nkm,m->nk",drh,d[m0:])
            dki=dk@d[m0:];dmi=dm@d[m0:]
            limiter=max(float(max(abs(dr[:,0])))/float(cfg["maximum_radius_step"]),
                float(max(np.linalg.norm(dr[:,1:3],axis=1)))/float(cfg["maximum_gradient_step"]),
                float(np.max(abs(dki)))/float(cfg["maximum_waist_curvature_fraction"]),
                float(np.max(abs(dmi)))/float(cfg["maximum_waist_torsion_fraction"]),1.)
            d/=limiter;prediction=float(g@d)
            if prediction>=0:raise ArithmeticError("Nonnegative joint full physical direction")
            step=1.
            for trial in range(12):
                candidate,reason=joint.evaluate(current["c"]+step*d[:m0],current["theta"]+step*d[m0:])
                if candidate is not None:
                    reason="actual_objective"
                    if candidate["cap"]["objective"]<=current["cap"]["objective"]+1.e-4*step*prediction:
                        accepted=candidate;break
                trials.append(dict(damping=mu,step=step,reason=reason,
                    objective=None if candidate is None else candidate["cap"]["objective"]))
                del candidate
                step*=.5
            if accepted is not None:break
            mu*=10
        del drh,dzh,dy,dk,dm
        if accepted is None:
            fc.dump("out/actual-joint-no-step.json",dict(iteration=iteration,trials=trials))
            print("ACTUAL_REFINED_ALIGNED_JOINT_WAIST_CAP_NO_STEP",json.dumps(dict(iteration=iteration,trials=trials)),flush=True)
            joint.restore(current);break
        decrease=-step*float(g@d)-.5*step**2*float(d@H@d)
        ratio=(current["cap"]["objective"]-accepted["cap"]["objective"])/max(decrease,1.e-30)
        current=accepted;gc.collect()
        diag,fields=problem.diagnostics(current["cap"])
        row=dict(iteration=iteration,step=step,damping=mu,failed_trials=len(trials),trial_rejections=trials,
            actual_to_model_decrease=float(ratio),waist_coefficient_norm=float(np.linalg.norm(current["theta"])),
            **diag,**belt_summary(current))
        rows.append(row);joint.save(current,fields,iteration)
        np.savez_compressed(Path("out")/("accepted-actual-joint-"+str(iteration)+".npz"),
            six=fields[0],N=fields[1],labels=problem.ref.labels,
            radial_two_jet=current["cap"]["r"],sphere_chart_two_jets=current["cap"]["Z"],
            radial_coefficients=current["c"],waist_coefficients=current["theta"],
            initial_state=current["initial"],state=current["terminal"],hard_six=current["hard"],
            jets=np.asarray([a["jets"] for a in current["snaps"]]),
            actual_six=np.asarray([a["actual_six"] for a in current["snaps"]]))
        fc.dump("out/actual-joint-waist-cap-progress.json",dict(steps=rows,linearizations=linear,chain_checks=checks))
        print("ACTUAL_REFINED_ALIGNED_JOINT_WAIST_CAP_ACCEPTED",json.dumps(row),flush=True)
        mu=max(mu*.4,1.e-9) if ratio>.75 else min(mu*4,1.e4) if ratio<.25 else mu
        if diag["gram"]<=1.e-6 and diag["curvature"]<=1/problem.rho and diag["support"]>=problem.rho and diag["upper_positive_B_max"]<=1.e-8:break
    F,N,err,k,support,edge=fields
    samples=np.r_[np.flatnonzero(problem.ref.labels==0)[::6],
        np.flatnonzero(problem.ref.labels==1)[::3],np.flatnonzero(problem.ref.labels==2)[::2],
        np.flatnonzero(problem.ref.labels==3)]
    bf=np.asarray([wa.shift(a["actual_six"],joint.eta)[::max(1,len(joint.s)//192)] for a in current["snaps"]])
    balls=h.surf.pair_gates(np.vstack((F[samples,0],bf[:,:,0].reshape(-1,3))),
        np.vstack((N[samples],h.surf.unpack(bf.reshape(-1,6,3)))),.946346)
    summary=dict(restoration=joint.restoration,actual_pair_restoration=actual_restore,
        resampling_transpose=joint.resampling_check,controls=joint.control_reports,steps=rows,linearizations=linear,chain_checks=checks,
        balls=balls,physical_cap_evaluations=problem.calls,actual_belt_evaluations=joint.belt_calls,
        seconds=time.perf_counter()-started,previous_scalar_optimization_steps_repeated=0,
        previous_positive_amplitude_trials_repeated=0,retained_fine_replay_for_RK_stages=1,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="A new actual317-column joint solve after fixing the whole initial orthonormal frame, all hard baseline traces, the mixed C2 lift, and the fine actual spatial belt. The original metric and raw2048 waist functions are fixed. Only one phase; not yet a closed common-metric family or a continuous tube proof.")
    fc.dump("out/actual-joint-waist-cap-summary.json",summary)
    print("ACTUAL_REFINED_ALIGNED_JOINT_WAIST_CAP_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    args=p.parse_args();main(json.loads(args.config.read_text()))
