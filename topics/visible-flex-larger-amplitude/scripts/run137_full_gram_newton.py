"""Run137: simultaneous three-Gram Gauss--Newton on one actual strong closed family.

The target and material chart are frozen within the entire coarse/fine chain.
For normalized current derivatives V,U and an actual position increment dF,
Dg(dF)=(2<V,dV>, sqrt(2)(<U,dV>+<V,dU>), 2<U,dU>).
Its exact adjoint is assembled through the same physical radial splines,
rotating Cartesian harmonics and fixed material Jacobian. LSMR solves this
full rectangular system; it does not replace a Gram tensor independently.

Only the proposed direction uses a finite least-squares training set.
Every accepted position is checked on all original 699 x 1447 material sites,
all original additional grids and the full new radial grid, and is consumed
by the original whole-domain two-sign geometry certificate. All terminal
continuous Gram consumers operate on the actual same-runner selected files.
"""
import argparse
import gc
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from types import SimpleNamespace

for _key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_key]="1"

import numpy as np
from scipy.linalg import solve_banded
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator,lsmr

START=time.monotonic()
SB=None
CFG=None
RESULTS=[]
SESSION={}
SOURCE_COMMIT="9325f0563c7193430c038175ebf45067763282dd"
EXPECTED_PARENT="97d2d135fcd4318f8d0cdaa267ccd8e274b5d06d258370eaee653b74947eb6ad"
EXPECTED_TARGET="fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7"
EXPECTED_CHART="f8343af37d7f06d93abc1cd79de263a1a2ba47d225f155ae220bb6f9d6974c23"


def digest(path):
    with Path(path).open("rb") as handle:
        return hashlib.file_digest(handle,"sha256").hexdigest()


def array_digest(value):
    return hashlib.sha256(np.ascontiguousarray(value,dtype="<f8").tobytes()).hexdigest()


def emit(stage,**row):
    SB.emit(stage,**row)


def load_module(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    sys.modules[name]=module
    spec.loader.exec_module(module)
    return module


class RightSobolev:
    """P=L^{-T}, so ||P^{-1}dC||^2=dC^T H dC for H=L L^T."""
    def __init__(self,F,channels,smoothing):
        riesz=SB.kernel.RadialRiesz(F,smoothing)
        self.shape=(len(F.W),len(channels))
        self.groups=[]
        frequencies=np.asarray(F.desc,dtype=int)[channels,1]
        for frequency in np.unique(frequencies):
            at=np.flatnonzero(frequencies==frequency)
            lower=riesz.chol[frequency]
            upper=np.zeros_like(lower)
            for diagonal in range(6):
                upper[5-diagonal,diagonal:]=lower[diagonal,:len(F.W)-diagonal]
            self.groups.append((at,lower,upper))

    def forward(self,z):
        z=np.asarray(z,dtype=float).reshape(self.shape)
        out=np.empty_like(z)
        for at,lower,upper in self.groups:
            out[:,at]=solve_banded((0,5),upper,z[:,at],check_finite=False)
        return out

    def adjoint(self,c):
        out=np.empty_like(c)
        for at,lower,upper in self.groups:
            out[:,at]=solve_banded((5,0),lower,c[:,at],check_finite=False)
        return out.ravel()


class FullGramJacobian:
    """One exact matrix-free derivative of the actual finite position tensor."""
    def __init__(self,D,q,indices,modes,power,smoothing):
        self.D=D
        self.indices=np.asarray(indices,dtype=np.int64)
        self.channels=np.flatnonzero(np.asarray(D.F.desc)[:,1]<=3*modes)
        self.radial=len(D.F.W)
        self.shape=(self.radial,len(self.channels))
        self.V=D.V[self.indices].copy()
        self.U=D.U[self.indices].copy()
        self.J=D.J[self.indices].copy()
        self.ph=D.ph[self.indices].copy()
        count=len(self.indices)
        rows=np.repeat(np.arange(count),6)
        columns=(D.lo[self.indices,None]+np.arange(6)).ravel()
        self.R=csr_matrix((D.r[self.indices].ravel(),(rows,columns)),shape=(count,self.radial))
        self.R1=csr_matrix((D.dr[self.indices].ravel(),(rows,columns)),shape=(count,self.radial))
        self.RT=self.R.transpose().tocsr()
        self.R1T=self.R1.transpose().tocsr()
        desc=np.asarray(D.F.desc,dtype=int)[self.channels]
        self.comp=desc[:,0]
        self.frequency=desc[:,1]
        phase=self.ph[:,None]*self.frequency-(self.comp==1)*np.pi/2
        self.angular=np.cos(phase)
        self.angular_d=-self.frequency*np.sin(phase)
        self.axis=[np.flatnonzero(self.comp==i) for i in range(3)]
        self.pre=RightSobolev(D.F,self.channels,smoothing)
        wall=SB.kernel.wall(q[self.indices])
        peak=max(float(SB.kernel.wall(q).max()),np.finfo(float).tiny)
        weights=np.sqrt(.08+.92*(wall/peak)**power) if power else np.ones(count)
        self.weight=weights/np.linalg.norm(weights)
        target=q[self.indices].copy()
        target[:,1]*=np.sqrt(2.)
        self.rhs=-(self.weight[:,None]*target).ravel()
        self.nmatvec=0
        self.nrmatvec=0
        self.operator=LinearOperator((3*count,int(np.prod(self.shape))),
            matvec=self.matvec,rmatvec=self.rmatvec,dtype=np.float64)

    def physical_derivatives(self,C):
        value=self.R@C
        radial=self.R1@C
        P=np.column_stack([np.einsum("ij,ij->i",radial[:,at],self.angular[:,at]) for at in self.axis])
        Q=np.column_stack([np.einsum("ij,ij->i",value[:,at],self.angular_d[:,at]) for at in self.axis])
        # Actual Cartesian derivative of the moving cylindrical basis:
        # d e_r/du=e_theta and d e_theta/du=-e_r.
        Q[:,1]+=np.einsum("ij,ij->i",value[:,self.axis[0]],self.angular[:,self.axis[0]])
        Q[:,0]-=np.einsum("ij,ij->i",value[:,self.axis[1]],self.angular[:,self.axis[1]])
        dv=self.J[:,0,None]*P+self.J[:,1,None]*Q
        du=self.J[:,2,None]*P+self.J[:,3,None]*Q
        return dv,du

    def matvec(self,z):
        self.nmatvec+=1
        dv,du=self.physical_derivatives(self.pre.forward(z))
        values=np.column_stack((2*np.einsum("ij,ij->i",self.V,dv),
            np.sqrt(2.)*(np.einsum("ij,ij->i",self.U,dv)+np.einsum("ij,ij->i",self.V,du)),
            2*np.einsum("ij,ij->i",self.U,du)))
        return (self.weight[:,None]*values).ravel()

    def rmatvec(self,y):
        self.nrmatvec+=1
        Y=np.asarray(y,dtype=float).reshape(-1,3)*self.weight[:,None]
        a=2*Y[:,0,None]*self.V+np.sqrt(2.)*Y[:,1,None]*self.U
        b=np.sqrt(2.)*Y[:,1,None]*self.V+2*Y[:,2,None]*self.U
        physical_r=self.J[:,0,None]*a+self.J[:,2,None]*b
        physical_u=self.J[:,1,None]*a+self.J[:,3,None]*b
        radial=physical_r[:,self.comp]*self.angular
        angular=physical_u[:,self.comp]*self.angular_d
        angular[:,self.axis[0]]+=physical_u[:,1,None]*self.angular[:,self.axis[0]]
        angular[:,self.axis[1]]-=physical_u[:,0,None]*self.angular[:,self.axis[1]]
        return self.pre.adjoint(self.R1T@radial+self.RT@angular)

    def full_coefficients(self,z):
        result=np.zeros_like(self.D.F.W)
        result[:,self.channels]=self.pre.forward(z)
        return result


def training_indices(D,q,modes):
    # The penultimate grid is the complete [0,1] knot-and-midpoint product
    # appended by the fixed full-group source; the final block is the original
    # compulsory material points. Keep every radial point of that true grid.
    left,right=int(D.bounds[-3]),int(D.bounds[-2])
    block=np.arange(left,right,dtype=np.int64)
    angles=np.unique(D.u[block])
    half=np.pi/3
    # The immutable background still has all eighty Fourier indices even when
    # the free correction starts at twenty. Retain every original angle in a
    # full fundamental half-sector; do not undersample that background.
    actual=angles[angles<=half+8*np.finfo(float).eps]
    lattice=block[np.isin(D.u[block],actual)]
    mandatory=np.arange(D.bounds[-2],D.bounds[-1],dtype=np.int64)
    active=np.asarray([i for i,sign in D.witnesses(q,CFG.active)],dtype=np.int64)
    indices=np.unique(np.r_[lattice,mandatory,active])
    emit("Run137-complete-radial-three-Gram-system",
         radial_spans=D.F.nw,free_angular_index=modes,
         full_radial_nodes=len(np.unique(D.t[block])),selected_material_angles=len(actual),
         complete_lattice_rows=len(lattice),mandatory_rows=len(mandatory),
         active_rows=len(active),distinct_rows=len(indices),
         index_SHA256=hashlib.sha256(indices.astype("<i8").tobytes()).hexdigest(),
         domain="all knots and midpoints of the actual full-length position group; complete original material grids remain the acceptance domain")
    return indices


def directions(D,q,base,modes,level):
    indices=training_indices(D,q,modes)
    proposals=[]
    for power,damping in ((0.,.01),(4.,.003)):
        matrix=FullGramJacobian(D,q,indices,modes,power,CFG.smoothing)
        begin=time.monotonic()
        emit("Run137-LSMR-actual-start",level=level,spans=D.F.nw,modes=modes,
             power=power,damping=damping,shape=list(matrix.operator.shape),
             maxiter=CFG.lsmr_iterations,atol=1e-9,btol=1e-9,conlim=1e8,
             smoothing=CFG.smoothing,source=digest(__file__))
        solution=lsmr(matrix.operator,matrix.rhs,damp=damping,atol=1e-9,btol=1e-9,
                      conlim=1e8,maxiter=CFG.lsmr_iterations,show=False)
        coefficients=matrix.full_coefficients(solution[0])
        raw=float(abs(coefficients).max())
        scale=min(1.,2e-4/max(raw,np.finfo(float).tiny))
        coefficients*=scale
        parameters=dict(method="all-three-Gram-matrix-free-Gauss-Newton-LSMR",
            radial_spans=D.F.nw,angular_index=modes,irls_power=power,
            smoothing=CFG.smoothing,damping=damping,maxiter=CFG.lsmr_iterations,
            atol=1e-9,btol=1e-9,conlim=1e8,
            training_index_sha256=hashlib.sha256(indices.astype("<i8").tobytes()).hexdigest(),
            rhs_sha256=array_digest(matrix.rhs),right_preconditioner="band-Cholesky L^-T of the actual full physical Sobolev form",
            coefficient_scale_hex=scale.hex(),direction_sha256=array_digest(coefficients))
        emit("Run137-LSMR-actual-finished",level=level,parameters=parameters,
             stop=int(solution[1]),iterations=int(solution[2]),normr=float(solution[3]),
             normar=float(solution[4]),normA=float(solution[5]),condA=float(solution[6]),
             normx=float(solution[7]),matvecs=matrix.nmatvec,adjoints=matrix.nrmatvec,
             raw_coefficient_peak=raw,coefficient_peak=float(abs(coefficients).max()),
             seconds=time.monotonic()-begin)
        if np.isfinite(coefficients).all() and np.any(coefficients):
            proposals.append((parameters,coefficients))
        del matrix,solution
        gc.collect()
    return proposals


def descending_lines(D,q,old,proposals):
    candidates=[]
    base=max(old)
    fractions=(2.**-10,2.**-8,2.**-6,2.**-4,.12,.22,.36,.55,.75,.90,1.,1.22,1.5)
    for index,(parameters,P) in enumerate(proposals):
        dv,du=D.delta(P)
        _,linear,quadratic=SB.legacy.quadratics(D.V,D.U,dv,du)
        best=None
        for alpha in fractions:
            peaks,sites=D.scores(q+alpha*linear+alpha*alpha*quadratic)
            if peaks[0]<old[0]*(1-1e-8) and max(peaks)<base*(1-1e-8):
                row=(max(peaks),peaks[0],index,float(alpha),peaks,sites)
                candidates.append(row)
                if best is None or row[:2]<best[:2]:
                    best=row
        emit("Run137-all-original-grids-nonlinear-line",direction=index,
             parameters=parameters,actual_descending=best is not None,
             best=None if best is None else dict(peaks=best[4],alpha=best[3],sites=best[5]))
    return sorted(candidates,key=lambda row:row[:4])


def save_result(o,F,D,selected,started,accepted,geometry,initial):
    files={key:str(getattr(o,key).resolve()) for key in
           ("collar","port","frozen","seed","core","chart")}
    files["physical"]=str(selected.resolve())
    files["background"]=str(o.background.resolve())
    # When fine, initial is the same exact coarse position before Boehm insertion.
    comparison=dict(physical=str(initial.resolve()),chart=str(o.chart.resolve()),
                    background=str(o.background.resolve()),nest_parent=None)
    record=dict(parent=started,physical_sha=digest(selected),frozen=F.ids[2],
        chart_sha=F.ids[-1],files=files,sha256={k:digest(v) for k,v in files.items()},
        history=accepted,terminal_accepted_count=len(accepted),
        terminal_common_grid_peak=float(D.scores(SB.legacy.components(D.V,D.U))[0][0]),
        terminal_whole_geometry=digest(geometry),terminal_geometry_path=str(geometry.resolve()),
        comparison_parent=comparison,
        comparison_parent_sha256={k:digest(v) if v else None for k,v in comparison.items()},
        exact_nest_parent=str(o.nest_parent.resolve()) if o.nest_parent else None,
        exact_nest_parent_sha256=digest(o.nest_parent) if o.nest_parent else None,
        rational_vs_nominal_jets=o.rational_bounds,
        own_source=digest(__file__),fixed_scientific_source_commit=SOURCE_COMMIT,
        science_elapsed_minutes=(time.monotonic()-START)/60,
        requested_maximum_steps=o.steps,radial_spans=F.nw,
        qualification="Finite actual position chain with its own complete geometry; a finite-grid metric peak is not a continuous metric certificate or a proof of convergence.")
    (o.work/"run137-actual-result.json").write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
    emit("Run137-actual-result",**record)
    RESULTS.append(record)
    return record


def solve(o):
    o.work.mkdir(parents=True,exist_ok=True)
    if getattr(o,"background",None) is None:
        o.background=o.physical
        o.physical=o.work/"same-position-zero-full-group.npz"
        SB.full.create(o.background,o.chart,o.physical)
        emit("Run137-identical-origin-full-length-group",background=digest(o.background),
             physical=digest(o.physical),frozen=digest(o.frozen),chart=digest(o.chart))
    SB.full.group(o.physical,o.background)
    SB.prod.verify_disk(o.port)
    SB.current_collar(o)
    initial=o.physical
    if o.nest192:
        if o.nest_parent is not None:
            raise ValueError("The exact fine ancestor was already assigned")
        o.nest_parent=o.physical
        nested=o.work/"exact-same-position-W192.npz"
        o.rational_bounds=SB.nest.create(o.physical,o.chart,1.23,nested)
        o.physical=nested
        emit("Run137-exact-physical-refinement",coarse=digest(o.nest_parent),
             fine=digest(nested),target=digest(o.frozen),chart=digest(o.chart),
             rational_minus_nominal_jets=o.rational_bounds)
    else:
        o.rational_bounds=SB.nest.validate(o.physical,o.nest_parent,1.23)
    SB.full.install_quadrature(SB.prod.step)
    F=SB.actual_field(o)
    D=SB.prod.independent_observer(F)
    selected=o.physical
    started=digest(selected)
    for key,value in (("frozen",F.ids[2]),("chart",F.ids[-1]),("background",digest(o.background))):
        if key in SESSION and SESSION[key]!=value:
            raise ArithmeticError("The physical refinement changed its fixed "+key)
        SESSION[key]=value
    emit("Run137-actual-immutable-family",frozen=F.ids[2],chart=F.ids[-1],
         background=digest(o.background),historical_frozen_equal=F.ids[2]==EXPECTED_TARGET,
         historical_chart_equal=F.ids[-1]==EXPECTED_CHART,
         radial_spans=F.nw,active_shape=list(F.W.shape),
         all_grid_counts=np.diff(D.bounds).tolist(),source=digest(__file__))
    W=F.W.copy()
    geometry=o.work/"entire-initial-position.json"
    if not SB.certify(o,selected,geometry):
        raise ArithmeticError("The actual initial entire geometry has unresolved regions")
    meter=SB.prod.step.PhysicalTrials(F,o)
    accepted=[]
    fine=F.nw==192
    for level in range(o.steps):
        if (time.monotonic()-START)/60>=o.budget_minutes:
            emit("Run137-original-budget-exhausted",completed_steps=len(accepted),
                 scheduled_steps=o.steps,spans=F.nw,elapsed_minutes=(time.monotonic()-START)/60)
            break
        modes=80 if fine else (40 if level>=2 or getattr(CFG,"coarse_failed_low",False) else 20)
        q=SB.legacy.components(D.V,D.U)
        old,sites=D.scores(q)
        base=max(old)
        padding=SB.nest.spectral_roundoff(D,o.rational_bounds,base)
        prior,_=meter.prepare(W)
        emit("Run137-actual-Newton-parent",level=level+1,physical=digest(selected),
             target=F.ids[2],chart=F.ids[-1],peaks=old,sites=sites,
             active_modes=modes,signed_observations=prior.tolist(),
             rational_vs_nominal_spectral_bound=padding)
        proposals=directions(D,q,base,modes,level+1)
        lines=descending_lines(D,q,old,proposals)
        accepted_now=False
        attempts=0
        failed={}
        for _,_,index,alpha,peaks,line_sites in lines:
            if attempts>=o.geometry_attempts:
                break
            if index in failed and alpha>.8*failed[index]:
                continue
            parameters,P=proposals[index]
            C=W+alpha*P
            signed=meter.trial_values(C)
            if not meter.allowed(signed,prior):
                emit("Run137-signed-necessary-condition-rejected",level=level+1,
                     direction=index,alpha=alpha,prior=prior.tolist(),actual=signed.tolist())
                continue
            attempts+=1
            path=o.work/f"newton-{level+1}-{attempts}.npz"
            proof=o.work/f"newton-{level+1}-{attempts}-whole-geometry.json"
            SB.full.save_child(F,path,C,digest(selected),digest(__file__),o.nest_parent,SB.nest)
            complete=SB.certify(o,path,proof)
            emit("Run137-new-actual-entire-geometry",level=level+1,direction=index,
                 alpha=alpha,position=digest(path),receipt=digest(proof),whole=complete)
            if not complete:
                failed[index]=alpha
                continue
            with np.load(path,allow_pickle=False) as archive:
                actual=archive["overlapC"].copy()
            dv,du=D.delta(actual-F.W)
            V,U=D.V0+dv,D.U0+du
            actual_peaks,actual_sites=D.scores(SB.legacy.components(V,U))
            if np.max(abs(np.asarray(actual_peaks)-peaks))>3e-12:
                raise ArithmeticError("The saved true position differs from the full nonlinear Gram line")
            if actual_peaks[0]+2*padding>=old[0]*(1-1e-8) or max(actual_peaks)+2*padding>=base*(1-1e-8):
                continue
            record=dict(level=level+1,position=digest(path),previous=digest(selected),
                target=F.ids[2],chart=F.ids[-1],frozen_spatial_group=digest(o.background),
                geometry=digest(proof),direction=parameters,external_alpha_hex=alpha.hex(),
                peaks=actual_peaks,sites=actual_sites,actual_signed_observations=signed.tolist(),
                exact_nest_parent=digest(o.nest_parent) if o.nest_parent else None,
                rational_vs_nominal_spectral_bound=padding,
                coefficient_sha256=array_digest(actual),
                reproduction="rerun this fixed-source, fixed-runtime production and the recorded deterministic all-three-Gram solves; raw arrays and reproducible certificates remain in this runner")
            emit("Run137-true-accepted-position",**record)
            accepted.append(record)
            W=actual
            D.V,D.U=V,U
            selected=path
            geometry=proof
            accepted_now=True
            break
        del proposals,lines
        gc.collect()
        if not accepted_now:
            emit("Run137-no-accepted-physical-update",level=level+1,spans=F.nw,
                 whole_geometry_attempts=attempts,qualification="No accepted new position at this level; no metric convergence is inferred.")
            # A subsequent step changes the free frequency space at level 3;
            # it is a genuinely different solve, not a rerun of this failure.
            if fine or modes==40:
                break
            emit("Run137-advance-free-frequency-after-no-update",from_modes=20,to_modes=40)
            # The remaining scheduled coarse attempts now use the larger space.
            CFG.coarse_failed_low=True
    result=save_result(o,F,D,selected,started,accepted,geometry,initial)
    if o.fine_steps and not fine:
        opts=SimpleNamespace(**o.__dict__)
        opts.work=o.work/"same-fixed-g-W192-M80"
        opts.steps=o.fine_steps
        opts.fine_steps=0
        opts.nest192=True
        opts.nest_parent=None
        opts.physical=selected
        if o.collar_proof is None and F.ids[0]!=SB.prod.HISTORICAL[0]:
            opts.collar_proof=o.work/"current-quartic/whole-collar-summary.json"
        del F,D,W,meter
        gc.collect()
        return solve(opts)
    return result


def main():
    global SB,CFG
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir",type=Path)
    parser.add_argument("work",type=Path)
    parser.add_argument("--legacy-source",type=Path,required=True)
    parser.add_argument("--frame-source",type=Path,required=True)
    parser.add_argument("--receipt",type=Path,required=True)
    parser.add_argument("--coarse-steps",type=int,default=4)
    parser.add_argument("--fine-steps",type=int,default=4)
    parser.add_argument("--lsmr-iterations",type=int,default=220)
    parser.add_argument("--smoothing",type=float,default=.02)
    parser.add_argument("--budget-minutes",type=float,default=260.)
    parser.add_argument("--geometry-attempts",type=int,default=5)
    parser.add_argument("--active",type=int,default=240)
    parser.add_argument("--gram-angles",type=int,default=256)
    parser.add_argument("--gram-radial",type=int,default=500)
    parser.add_argument("--gram-depth",type=int,default=2)
    CFG=parser.parse_args()
    CFG.source_dir=CFG.source_dir.resolve()
    SB=load_module(CFG.source_dir/"3f95_strong_99958_sobolev_continuation.py","run137_fixed_strong_source")
    controls=load_module(CFG.source_dir/"3f95_strong_99958_d1_controls.py","run137_fixed_d1_controls")
    SB.solve=solve
    opts=SimpleNamespace(mode="production",work=CFG.work,legacy_source=CFG.legacy_source,
        frame_source=CFG.frame_source,receipt=CFG.receipt,expect=EXPECTED_PARENT,
        new_physical=True,continuation_steps=0,open_full=True,background=None,
        nest192=False,nest_parent=None,fine_steps=CFG.fine_steps,gram_whole=False,
        compare_initial=True,gram_pilot=None,gram_angles=CFG.gram_angles,
        gram_radial=CFG.gram_radial,gram_depth=CFG.gram_depth,steps=CFG.coarse_steps,
        budget_minutes=CFG.budget_minutes,active=CFG.active,probes=18000,
        geometry_attempts=CFG.geometry_attempts,collar_proof=None,radial_degree=4,
        energy_angles=379,energy_modes=list(SB.prod.step.shape.DEFAULT_MODES),
        marker_angles=91,momenta=[0.,.22,-.22],mark_limit=4,minimum_violation=7.5e-7)
    emit("Run137-full-original-production-budget",source_commit=SOURCE_COMMIT,
         source=digest(__file__),coarse_steps=CFG.coarse_steps,fine_steps=CFG.fine_steps,
         maximum_lsmr_iterations=CFG.lsmr_iterations,budget_minutes=CFG.budget_minutes,
         exact_radial_refinement=[96,192],free_frequency_indices=[20,40,80],
         target_policy="One actual initial frozen target and one initial material chart, invariant at every true position and exact nested stage.")
    with controls.attach(SB,None):
        SB.main(opts)
    if not RESULTS:
        raise ArithmeticError("No actual physical stage completed")
    final=RESULTS[-1]
    selected=CFG.work/"run137-selected-actual-manifest.json"
    selected.write_text(json.dumps(final,indent=2,allow_nan=False)+"\n")
    consumer=load_module(CFG.source_dir/"3f95_strong_99958_whole_manifest.py","run137_whole_manifest")
    consumer.checked(final)
    emit("Run137-selected-actual-whole-geometry-field",manifest=digest(selected),
         physical=final["physical_sha"],frozen=final["frozen"],chart=final["chart_sha"],
         accepted=sum(r["terminal_accepted_count"] for r in RESULTS),
         peak=final["terminal_common_grid_peak"],fine=bool(final["exact_nest_parent"]))
    consumer.proof(SimpleNamespace(manifest=selected,work=CFG.work/"continuous-whole-Gram",
        angles=CFG.gram_angles,radial=CFG.gram_radial,depth=CFG.gram_depth))
    emit("Run137-production-terminal",selected_manifest=digest(selected),
         selected_physical=final["physical_sha"],actual_science_exit=0,
         elapsed_minutes=(time.monotonic()-START)/60,
         completion_claim=False)


if __name__=="__main__":
    main()
