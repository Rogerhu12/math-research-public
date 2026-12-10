"""Use all actual compact equations with high-precision mode-block preconditioning.

Only the accepted .076 decimal field is restored. Exact zero padding precedes
the new solve. Independent radial addresses and all angular modes enter every
nonlinear merit decision, so collocation reduction alone cannot accept the
large between-address defects seen in the prior enriched run.
"""
import json,sys
import numpy as np
import r940_continue_the_actual_extended_compact_field_with_smaller_amplitude_steps_and_exact_nested_angular_radial_spaces as driver
from r940_precondition_every_compact_angular_mode_and_the_beta_pole_block_in_extended_precision import complete_mode_block_step

parent=driver.parent
LD=parent.LD

def correct(P,start,cfg,out,label,audit=False):
    z=np.asarray(start,dtype=LD).copy();history=[]
    tolerance=LD(str(cfg["construction_tolerance"]))
    ny=2*P.N+43
    yy=(1-np.cos(np.pi*(np.arange(ny)+.381)/ny))/2
    held=parent.ExtendedProblem(P.controlled.base,P.K,P.N,P.controlled.controls,str(P.amplitude),yy)
    scale=LD(P.N)/LD(ny)
    for iteration in range(cfg["corrector_steps"]):
        v=P.physical_rows(z);hv=held.physical_rows(z,True)
        nv=parent.norm(v);nh=parent.norm(hv.ravel())
        merit=np.sqrt(nv*nv+scale*nh*nh)
        peak=abs(v).max();hpeak=abs(hv).max()
        item={"iteration":iteration,"physical_peak":float(peak),
              "independent_all_mode_peak":float(hpeak),"combined_merit":str(merit),"beta":str(z[-1])}
        history.append(item);parent.emit("BLOCK_COMPACT_CORRECTOR",dict(label=label,**item))
        if peak<tolerance:return z,True,history
        J=P.physical_jacobian(z)
        # The Jacobian source and the exact nested transfer are unchanged from the
        # completed K20 run. Each new inverse block and complete Krylov residual
        # below is evaluated on the actual new state; no artificial test is run.
        try:
            step,linear=complete_mode_block_step(J,v,P.N,
                restart=cfg["block_restart"],cycles=cfg["block_cycles"],
                linear_tolerance=str(cfg["block_linear_tolerance"]))
        except Exception as error:
            item["linear_failure"]=str(error);driver.write(out,label+"-progress",history)
            parent.emit("BLOCK_COMPACT_LINEAR_FAILURE",item);return z,False,history
        item["linear"]=linear
        parent.emit("BLOCK_COMPACT_LINEAR",{"label":label,"iteration":iteration,**linear})
        if not np.isfinite(step).all():
            item["stop"]="nonfinite complete-equation proposal"
            driver.write(out,label+"-progress",history);return z,False,history
        attempts=[];accepted=False
        for power in range(cfg["line_halvings"]):
            fraction=LD(2)**(-power);candidate=z+fraction*step
            if not np.isfinite(candidate).all() or abs(candidate[-1])>60:continue
            with np.errstate(over="ignore",invalid="ignore",divide="ignore"):
                value=P.physical_rows(candidate);hv1=held.physical_rows(candidate,True)
            if not np.isfinite(value).all() or not np.isfinite(hv1).all():continue
            vnorm=parent.norm(value);hnorm=parent.norm(hv1.ravel())
            next_merit=np.sqrt(vnorm*vnorm+scale*hnorm*hnorm)
            limit=max(LD(str(cfg["held_peak_floor"])),LD(str(cfg["held_peak_growth"]))*hpeak)
            ok=next_merit<merit*(1-LD("1e-5")*fraction) and abs(hv1).max()<=limit
            row={"fraction":float(fraction),"physical_peak":float(abs(value).max()),
                 "independent_all_mode_peak":float(abs(hv1).max()),
                 "combined_merit_ratio":float(next_merit/merit),"accepted":bool(ok)}
            attempts.append(row)
            if ok:
                z=candidate;accepted=True
                item["selected"]=row
                item["actual_state"]=parent.save(out,label+"-block-iteration-"+str(iteration),P,z)
                parent.emit("BLOCK_COMPACT_STEP",{"label":label,"iteration":iteration,**row,"state":item["actual_state"]})
                break
        item["attempts"]=attempts
        if not accepted:item["stop"]="no complete nonlinear decrease with independent all-mode control"
        driver.write(out,label+"-progress",history)
        del J
        if not accepted:return z,False,history
    return z,bool(abs(P.physical_rows(z)).max()<tolerance),history

driver.correct=correct
if __name__=="__main__":driver.main()
