"""Design a clamped radial symmetric-matrix metric, freeze it, and refine the physical position."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("physical",HERE/"3f95_strong_c218_constant_full_xyz.py")
B=importlib.util.module_from_spec(sp);sp.loader.exec_module(B)
J,T,C,S=B.J,B.T,B.C,B.S


def project(x):
    return x-x.mean(axis=1,keepdims=True)


def projected_operator(op):
    # Multiplication by the active spatial weight is outside the self-adjoint
    # angular projector on both sides. Target normalization is radial.
    def mv(z):
        coeff=op.riesz.apply(z.reshape(op.field.shape))
        return (op.weight*project(op.columns(*op.field.jets(coeff)))).ravel()
    def rmv(z):
        before=project(z.reshape(op.residual.shape)*op.weight)
        return op.rmv(before/op.weight)
    linear=LinearOperator(op.op.shape,matvec=mv,rmatvec=rmv,dtype=float)
    return linear

def solve(op,variable,iterations,damp):
    if not variable:return op.solve(iterations,damp)[0]
    linear=projected_operator(op)
    rhs=-(op.weight*project(op.residual)).ravel()
    fit=lsmr(linear,rhs,atol=1e-8,btol=1e-8,maxiter=iterations,damp=damp)
    T.emit("radial-target-design-physical-normal-equation",residual=float(fit[3]),adjoint_residual=float(fit[4]),
           iterations=int(fit[2]),stopping_code=int(fit[1]))
    return op.riesz.apply(fit[0].reshape(op.field.shape))


def reference(old,H):
    e,g=old.T
    a=np.sqrt(e*(1+H[:,0]));cross=np.sqrt(e*g)*H[:,1]
    d=np.sqrt(g*(1+H[:,2])-cross*cross/(a*a))
    v=np.column_stack((a,0*a,0*a))
    w=np.column_stack((cross/a,d,0*d))
    return v[:,None,:],w[:,None,:]


def forms(v,w):
    return np.stack((T.dot(v,v),T.dot(v,w),T.dot(w,w)),axis=-1)


def control_bound(H):
    # The largest infinity row sum bounds the symmetric operator norm.
    return float(np.nextafter(np.max(np.maximum(abs(H[:,0])+abs(H[:,1]),abs(H[:,1])+abs(H[:,2]))),np.inf))


class Fitting:
    def __init__(self,data,n,m,target_spans):
        self.data=data
        self.t=np.unique(np.r_[np.linspace(0,1,n+1),np.linspace(.00002,.19,113),T.HOT,.025806652806652806])
        nu=6*m+132
        self.u=2*np.pi*(np.arange(nu)+.191)/nu
        self.base=data.tensor(self.t,self.u)
        F=data.F
        self.old=np.concatenate([F.fixed(F.reference,F.ref,self.t[i:i+10]) for i in range(0,len(self.t),10)])
        self.rh=F.br.radial(self.t,target_spans,0)
        self.shape=B.radial_tables(T.Shapes(n,m,self.t,self.u,F.L),F.br)
        self.riesz=T.Riesz(n,m,F.L)

    def physical(self,W):
        a,b=self.shape.jets(W)
        return self.base[0]+a,self.base[1]+b

    def direction(self,W,H,variable,iterations):
        v,w=self.physical(W)
        tv,tw=reference(self.old,self.rh@H)
        # Broadcasting on the angular axis is literal, while the metric
        # remains one radial matrix at each material s.
        op=J.ActualJacobian(self.shape,self.riesz,v,w,tv,tw,ratio=14.)
        return solve(op,variable,iterations,.0025)

    def fit_metric(self,W,absolute=False):
        v,w=self.physical(W)
        # Evaluate I_new-I_parent by polarization to keep the complete
        # original mean residual visible. Fit a clamped matrix profile.
        dv,du=v-self.base[0],w-self.base[1]
        d=np.stack((2*T.dot(self.base[0],dv)+T.dot(dv,dv),
                    T.dot(self.base[0],du)+T.dot(self.base[1],dv)+T.dot(dv,du),
                    2*T.dot(self.base[1],du)+T.dot(du,du)),axis=-1)
        e,g=self.old.T
        wanted=d.mean(axis=1)/np.column_stack((e,np.sqrt(e*g),g))
        if absolute:
            parent=forms(*self.base).mean(axis=1)/np.column_stack((e,np.sqrt(e*g),g))
            parent[:,[0,2]]-=1
            wanted+=parent
        H=np.linalg.lstsq(self.rh,wanted,rcond=1e-12)[0]
        return H,float(np.max(abs(self.rh@H-wanted)))

    def diagnosis(self,W,H):
        v,w=self.physical(W)
        tv,tw=reference(self.old,self.rh@H)
        c,d,*_=J.X.coordinates(v,w,tv,tw)
        raw=forms(c,d);raw[:,:,[0,2]]-=1
        mean=raw.mean(axis=1)
        e,g=self.old.T
        original_frame=forms(v,w)/np.column_stack((e,np.sqrt(e*g),g))[:,None,:]
        projected=project(original_frame)
        nonradial=T.spectrum(*np.moveaxis(projected,-1,0))
        x,y,z=np.moveaxis(original_frame,-1,0)
        schur=x-y*y/z
        top=schur.max(axis=1);low=schur.min(axis=1)
        witness=(top-low)/(top+low)
        wi=int(np.argmax(witness));j=int(np.argmax(schur[wi]));k=int(np.argmin(schur[wi]))
        ring_bound=dict(peak=float(witness[wi]),t=float(self.t[wi]),angles=[float(self.u[j]),float(self.u[k])],
                        relative_schur=[float(top[wi]),float(low[wi])])
        peak=T.spectrum(*np.moveaxis(raw,-1,0))
        p=np.max(peak,axis=1)
        ids=np.argsort(-p)[:8]
        return dict(nonradial_all=float(nonradial.max()),sampled_all_radial_metrics_and_ring_charts=ring_bound,details=[dict(t=float(self.t[i]),peak=float(p[i]),mean=mean[i].tolist(),
                    nonradial_peak=float(nonradial[i].max())) for i in ids])


class Observe:
    def __init__(self,D,F,target_spans):
        self.D=D
        self.ts,self.inv=np.unique(D.t,return_inverse=True)
        self.rad=F.br.radial(self.ts,target_spans,0)

    def delta(self,W):
        return B.heterogeneous(self.D,W,np.arange(len(self.D.t)))
    def score(self,dv,du,H):
        h=(self.rad@H)[self.inv]
        e=1+h[:,0];f=h[:,1];g=1+h[:,2]
        v,w=self.D.V0+dv,self.D.U0+du
        a=v/np.sqrt(e[:,None]);b=(w-(f/e)[:,None]*v)/np.sqrt(g-f*f/e)[:,None]
        return self.D.scores(S.legacy.components(a,b))



def independent_mean(data,W,H,t,nodes):
    F=data.F;n,m=len(W)+1,(W.shape[1]-1)//2
    u=2*np.pi*(np.arange(nodes)+.347)/nodes
    v,w=data.tensor(t,u)
    shapes=B.radial_tables(C.evaluation_shapes(n,m,t,u,F.L),F.br)
    p,q=shapes.jets(W)
    old=np.concatenate([F.fixed(F.reference,F.ref,t[i:i+6]) for i in range(0,len(t),6)])
    e,g=old.T;basis=np.column_stack((e,np.sqrt(e*g),g))
    full=forms(v+p,w+q).mean(axis=1)/basis
    full[:,[0,2]]-=1
    original=forms(v,w).mean(axis=1)/basis
    original[:,[0,2]]-=1
    fitted=F.br.radial(t,len(H)+1,0)@H
    return dict(nodes=nodes,parent_bias=float(abs(original).max()),chosen_bias=float(abs(full-fitted).max()),
                fitted_delta_defect=float(abs(full-original-fitted).max()),measured_target=full)


def receipt_metric(meta,H,path):
    with path.open("xb") as fp:
        np.savez(fp,radialControls=H,spanEdges=np.linspace(0,1,len(H)+2))
    identity=dict(formula="D0(s)(identity + sum_j Bj5(t) Hj)D0(s), D0=positive diagonal square root of original 2d9 metric",
                  bridge_base=meta["frozen"],complete_base=meta["complete_fixed_metric"],coefficient_sha256=S.digest(path),
                  base_position=meta["physical_sha"],unchanged_complement="two actual c70 sleeves, two actual f674 disks, original R327 shoulders and shortened arms",
                  reflected_bridge="pull back from upper via reflection in z=0, using the same outward s and angular u on both copies; shear changes sign in a signed axial coordinate",
                  derivatives="three clamped controls at each end, on the original material coordinates and closed seam identifications")
    return T.identifier(identity),identity


def run(o):
    o.work.mkdir(parents=True,exist_ok=False)
    data=T.Actual(o.manifest,None)
    meta,inp,files,F,D=B.bind(o)
    field=F.clock;n,m=field.nw,field.M
    fit=Fitting(data,n,m,o.metric_spans)
    grid=Observe(D,F,o.metric_spans)
    W=np.zeros(fit.shape.shape);H=np.zeros((o.metric_spans-1,3))
    dv0=np.zeros_like(D.V0);du0=np.zeros_like(D.U0)
    peaks,_=grid.score(dv0,du0,H)
    T.emit("true-complete-old-static-mean-diagnosis",parent=meta["physical_sha"],metric=B.FIXED,
           full_angles=len(fit.u),rings=fit.diagnosis(W,H),original_grids=peaks)
    frozen=None;design_stalled=False;fixed_count=0
    for i in range(1,o.design_steps+o.fixed_steps+1):
        variable=i<=o.design_steps and not design_stalled
        if not variable:
            fixed_count+=1
            if fixed_count>o.fixed_steps:break
        if not variable and frozen is None:
            if not np.any(W) or not np.any(H):
                T.emit("radial-profile-search-unchanged",field=meta["physical_sha"]);return
            frozen,spec=receipt_metric(meta,H,o.work/"frozen-full-radial-matrix.npz")
            T.emit("new-complete-metric-frozen-for-all-later-positions",identity=frozen,definition=spec,
                   relative_symmetric_row_sum_bound=control_bound(H))
        d=fit.direction(W,H,variable,o.iterations)
        dv,du=grid.delta(d)
        oldscore=grid.score(dv0,du0,H)[0]
        before_nonradial=fit.diagnosis(W,H)["nonradial_all"]
        good=[]
        for alpha in (.015625,.03125,.0625,.125,.25,.5,1.,1.5):
            trial=W+alpha*d
            for kind in (("delta-mean","absolute-mean") if variable else ("frozen",)):
                if variable:new,defect=fit.fit_metric(trial,absolute=kind=="absolute-mean")
                else:new,defect=H,0.
                spd=control_bound(new)
                if spd>=.15:continue
                parent_on_new=grid.score(dv0,du0,new)[0]
                scores,_=grid.score(dv0+alpha*dv,du0+alpha*du,new)
                if max(scores)>=max(oldscore)-2e-13 or max(scores)>=max(parent_on_new)-2e-13 or scores[0]>=parent_on_new[0]-2e-13:continue
                rough=fit.diagnosis(trial,new)
                if variable and rough["nonradial_all"]>=before_nonradial-2e-13:continue
                good.append((max(scores),alpha,kind,new,spd,defect,rough))
        chosen=None
        for c,alpha,kind,new,spd,defect,rough in sorted(good,key=lambda q:q[0]):
            trial=W+alpha*d
            # Re-evaluate the rounded literal physical coefficient group, its
            # independent complete-grid tangent peaks, and all six position jets.
            dv,du=grid.delta(trial)
            tested,sites=grid.score(dv,du,new)
            parent_new=grid.score(dv0,du0,new)[0]
            if max(tested)>=max(parent_new)-2e-13 or tested[0]>=parent_new[0]-2e-13:continue
            ok,shape=B.owned_geometry(data,trial)
            if not ok:continue
            last_parent=W
            W,H,dv0,du0,peaks=trial,new,dv,du,tested
            path=o.work/f"physical-{i:02d}.npz"
            with path.open("xb") as fp:np.savez_compressed(fp,coefficients=W)
            code=S.digest(path)
            tt=np.unique(np.r_[0.,1.,[p["t"] for p in rough["details"]],np.linspace(.001,.999,16)])
            a=independent_mean(data,W,H,tt,1024);b=independent_mean(data,W,H,tt,2048)
            qgap=np.max(abs(a.pop("measured_target")-b.pop("measured_target")))
            chosen=dict(step=i,design=variable,kind=kind,full_physical_group=code,
                        frozen_metric=frozen,multiplier=float(alpha).hex(),previous_on_new=parent_new,
                        after=peaks,own_geometry_samples=shape,sites=sites,rings=rough,radial_fit_residual=defect,
                        relative_symmetric_row_sum_bound=spd,independent_mean=[a,b],two_grid_difference=float(qgap))
            T.emit("actual-radial-metric-design-or-fixed-refinement",**chosen)
            break
        if chosen is None:
            if variable and np.any(H):
                design_stalled=True
                continue
            break
    if np.any(W):
        if frozen is None:frozen,_=receipt_metric(meta,H,o.work/"final-frozen-radial-matrix.npz")
        folder=o.work/"final-geometry";folder.mkdir()
        # The final closed object is the literal rounded even center plus
        # separate literal odd coefficients. Price this exact representation
        # again, independently of the design search's raw increment.
        def literal_score(add):
            even,symmetric=B.old_space(add,field)
            ev,eu=D.delta((field.W+even)-field.W)
            ov,ou=grid.delta(add-symmetric)
            return grid.score(ev+ov,eu+ou,H)
        terminal,sites=literal_score(W)
        prior,_=literal_score(last_parent)
        improved=max(terminal)<max(prior)-2e-13 and terminal[0]<prior[0]-2e-13
        report=B.verify_general(meta,inp,files,F.clock,W,dict(peaks=terminal,sites=sites,previous_on_final_metric=prior,
            physical_same_target_grid_descent=improved,original_search_peaks=peaks,metric=frozen),folder)
        # Geometry is intrinsic to the physical surface and the arm/input
        # identity. Rebind the same geometric object to its genuinely new g.
        result=dict(complete_metric=frozen,physical_source_geometry=report,
                    complete_family=T.identifier(dict(metric=frozen,spatial=report["position_identity"])),
                    uniform_positive_definite=True,relative_spd_loss=control_bound(H),
                    scope="whole shape if marked true; metric error from finite physical observer grids")
        T.emit("distinct-radial-metric-complete-physical-candidate",**result)


def fixture():
    rng=np.random.default_rng(8)
    A=rng.normal(size=(12,31,3));B0=rng.normal(size=A.shape)
    err=abs(np.sum(project(A)*B0)-np.sum(A*project(B0)))
    metric=np.array([[2.,.1,.75],[.41,-.09,1.21]])
    h=np.array([[.008,-.014,.02],[.07,.009,-.011]])
    v,w=reference(metric[:,[0,2]],h)
    d=forms(v,w)[:,0]
    expect=metric[:,[0,2]];e,g=expect.T
    want=np.column_stack((e*(1+h[:,0]),np.sqrt(e*g)*h[:,1],g*(1+h[:,2])))
    diff=np.max(abs(d-want))
    br=B.H.R.mod("3f95_short_bridge")
    controls=rng.normal(size=(47,3))*.018
    seams=max(np.max(abs(br.radial(np.array([0.,1.]),48,k)@controls)) for k in range(3))
    mats=br.radial(np.linspace(0,1,115),48,0)@controls
    phys=T.Synthetic();t=np.linspace(0,1,23);u=2*np.pi*(np.arange(72)+.21)/72
    vv,ww=phys.tensor(t,u);tv,tw=phys.tensor(t,u-.31)
    vv=vv+.42*ww;tv=tv+.42*tw
    field=T.Shapes(16,4,t,u,phys.L)
    op=J.ActualJacobian(field,T.Riesz(16,4,phys.L),vv,ww,tv,tw)
    kernel=projected_operator(op)
    yy=rng.normal(size=kernel.shape[1]);zz=rng.normal(size=kernel.shape[0])
    l=np.dot(kernel.matvec(yy),zz);r=np.dot(yy,kernel.rmatvec(zz))
    adj=abs(l-r)/max(1.,abs(l),abs(r))
    if adj>1e-11 or err>1e-11 or diff>2e-15 or seams>1e-14 or control_bound(mats)>control_bound(controls)+1e-14:
        raise ArithmeticError(("Radial full-circle projector, SPD lifting or seam clamp failed",err,diff,seams))
    T.emit("actual-radial-matrix-and-full-angle-projection-fixture",angular_adjoint=err,weighted_xyz_adjoint=adj,full_matrix_interpolation=diff,endpoint_displacement=seams)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--fixture",action="store_true");p.add_argument("--manifest",type=Path);p.add_argument("--work",type=Path)
    p.add_argument("--iterations",type=int,default=300);p.add_argument("--design-steps",type=int,default=4)
    p.add_argument("--fixed-steps",type=int,default=3);p.add_argument("--metric-spans",type=int,default=80)
    o=p.parse_args()
    if o.fixture:fixture()
    elif o.manifest and o.work:run(o)
    else:p.error("Supply the actual complete original c218 material target and a new output folder")

