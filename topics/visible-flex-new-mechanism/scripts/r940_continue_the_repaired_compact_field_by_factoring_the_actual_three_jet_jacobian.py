"""Continue the actual repaired 7dc603 compact state, never the old failed input.

At each radial foot the full nonlinear Jacobian factors through just V,Vy,Vyy
per mode. Evaluate those three columns in the original 113-bit polar/waist
formulas, then contract the true nonzero spline jets in extended precision.
The derivative of every construction parameter and the complete nonlinear
acceptance test remain the literal ones used by the preceding four steps.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
import r940_continue_the_actual_enriched_three_step_endpoint_with_a_regularized_complete_nonlinear_corrector as damped
released=damped.released;prior=damped.prior;ext=damped.ext;LD=damped.LD
original=prior.original;CD=prior.CD

class FactoredProblem(damped.PClass):
    def sparse_complete_jacobian(self,z):
        ny=len(self.y);K=self.K;N=self.N
        values=self.values(z);m,Ms=self.material(z[-1])
        fields=original.coefficient_fields(self.y,*(v[:,:,None] for v in values))
        L=self.linear_coefficients(Ms);weights=self.physical_weights(z,True)
        # Every merged or ordinary degree-seven basis has at most eight
        # live raw splines per foot. Do not omit endpoint derivative-only jets.
        p,j=np.nonzero((self.B!=0)|(self.D!=0)|(self.D2!=0))
        bp=np.column_stack([a[p,j] for a in (self.B,self.D,self.D2)])
        data=[];rows=[];cols=[]
        test=np.zeros((K+1,ny,3,3),dtype=LD)
        for mode in range(K+1):
            test[mode]=np.eye(3,dtype=LD)
            jets=original.coefficient_fields(self.y,*(test[:,:,r,:] for r in range(3)))
            partial=-original.nonlinear_bilinear(self.y,m,Ms,fields,jets)
            partial-=original.nonlinear_bilinear(self.y,m,Ms,jets,fields)
            partial[mode]+=np.column_stack([a[mode] for a in L])
            partial*=weights[:,:,None]
            for lo in range(0,2*K+1,16):
                hi=min(lo+16,2*K+1)
                block=np.einsum("ijk,jk->ij",partial[lo:hi,p,:],bp,optimize=False)
                b=np.asarray(block,float);a,h=np.nonzero(b)
                data.append(b[a,h]);rows.append(((a+lo)*ny+p[h]).astype(np.int32))
                cols.append((mode*N+j[h]).astype(np.int32))
            test[mode]=0
        h=LD("1e-27");shift=np.asarray(z,dtype=CD);shift[-1]+=CD(1j)*h
        beta=np.asarray(self.all_rows(shift).imag/h,float);ids=np.flatnonzero(beta)
        data.append(beta[ids]);rows.append(ids);cols.append(np.full(len(ids),len(z)-1))
        matrix=coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),
                          shape=((2*K+1)*ny,len(z))).tocsr()
        del data,rows,cols
        if not getattr(self,"checked_actual_factoring",False):
            # Real full action against an independent complex-step evaluation,
            # with random-sign amplitudes scaled by the actual column norms.
            scale=np.sqrt(np.asarray(matrix.power(2).sum(axis=0)).ravel())
            trial=(np.sin(.318237*np.arange(len(z))+.72413)/np.maximum(scale,1e-100)).astype(LD)
            c=self.controlled.controls.copy()
            real=self.actual_differential(z,trial,c,np.zeros(len(c),dtype=LD))
            lin=(matrix@np.asarray(trial,float)).astype(LD)
            relative=ext.norm(lin-real)/max(LD("1e-100"),ext.norm(real))
            ext.emit("FACTORED_ACTUAL_COMPLETE_JET_GATE",dict(ny=ny,shape=list(matrix.shape),
                nnz=matrix.nnz,relative=float(relative),live_entries=len(p)))
            if not np.isfinite(relative) or relative>LD("3e-8"):
                raise ArithmeticError(("actual factored jet action",relative))
            self.checked_actual_factoring=True
        return matrix

PClass=FactoredProblem
correct=damped.correct
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    if np.finfo(LD).nmant<112:raise ArithmeticError("113-bit defining equations required")
    f=Path(cfg["repair_state"]);ancestor=hashlib.sha256(f.read_bytes()).hexdigest()
    if ancestor!=cfg["repair_state_sha256"]:raise ArithmeticError("wrong repaired four-step endpoint")
    data=np.load(f,allow_pickle=False);K,N=int(data["K"]),int(data["N"])
    if (K,N)!=(48,260):raise ArithmeticError("the retained actual basis changed")
    strings=data["background_integral_parameters_decimal"]
    kn=data["radial_knots_decimal"].astype(LD)
    y,w=prior.quadrature(kn,cfg["radial_gauss_order"])
    P=PClass(ext.Profile(),K,N,data["controls"],str(data["amplitude"]),strings.astype(LD),kn,y)
    P.background_decimal=strings
    z=data["local_state_decimal"].astype(LD)
    if abs(P.pole_amplitude(z)-P.amplitude)>LD("1e-28"):raise ArithmeticError("actual amplitude not restored")
    nh=cfg["held_count"];yy=(1-np.cos(np.pi*(np.arange(nh)+.381)/nh))/2
    held=P.current_held(yy)
    identity=dict(actual_repair_input=ancestor,retained_good_baseline=cfg["retained_good_baseline"],
        K=K,N=N,old_nonlinear_steps_repeated=0,
        original_input_gate="7dc603 passed the unchanged sampled Cartesian gate at 1.864432282812434e-7; its complete connection residual remains unpaid",
        scope="literal four-step endpoint continuation; full three-jet Jacobian factoring leaves the defining equations unchanged")
    ext.emit("FACTORED_COMPACT_INPUT",identity);began=time.monotonic()
    actual,c,history=correct(P,z,w,held,cfg,out,"actual-K48-factored-continuation",ancestor)
    work=released.prices(P,actual);check=released.prices(held,actual)
    aa=(1-np.cos(np.pi*(np.arange(cfg["independent_count"])+.619)/cfg["independent_count"]))/2
    audit=released.prices(P.current_held(aa),actual)
    geometry=prior.actual_geometry(P,actual)
    good=geometry["closed"] is not None and geometry["closed"]["Gram"]<=cfg["maximum_sample_cartesian_gram"]
    good=bool(good and geometry["Gauss"].get("physical_Gauss_absolute_defect_max",1e99)<=cfg["maximum_physical_gauss_defect"])
    state=prior.save(out,"actual-final-factored-continuation-state",P,actual,ancestor)
    report=dict(input=identity,new_internal_steps=sum("accepted" in a for a in history),
        work=work,held=check,independent=audit,geometry=geometry,
        controls=np.asarray(c,float).tolist(),beta=str(actual[-1]),final=state,
        construction_geometry_gate_passed=good,
        complete_corrector_closed=max(work["physical"],check["physical"],audit["physical"])<cfg["all_mode_tolerance"]
            and max(work["connection"],check["connection"],audit["connection"])<cfg["connection_tolerance"],
        elapsed_seconds=time.monotonic()-began,
        scope="The final file is always the actual last internally accepted field, even if the Cartesian gate fails. The external good baseline remains unchanged. No frozen common-g movie or macroscopic success.")
    prior.write(out,"actual-complete-factored-continuation-result",dict(report,history=history))
    ext.emit("FACTORED_COMPACT_FINAL",report)
if __name__=="__main__":main()
