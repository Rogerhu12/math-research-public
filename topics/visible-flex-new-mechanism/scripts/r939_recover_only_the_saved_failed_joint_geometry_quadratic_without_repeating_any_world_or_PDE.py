"""Recover only the saved failed second quadratic from47472404134.
No geometry, old derivative, old trial, or PDE is recomputed.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from r939_solve_the_actual_shape_quadratic_by_whitening_and_checked_nonnegative_projection import solve_many_curvature_qp
from r939_exchange_true_finite_bending_and_ordered_chord_supports_inside_the_checked_quadratic_shape_step import first_new_nonlinear_reference_check

def info(path):
    raw=path.read_bytes()
    return dict(name=path.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True)
    start=time.perf_counter_ns()
    doc=dict(status='starting',scope=c['scope'],old_geometry_evaluations=0,old_PDE_solves=0,
        old_derivatives_or_successful_quadratic_steps_repeated=0)
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,indent=2)+'\n')
    try:
        inp=Path(c['restore_directory'])/c['failed_subproblem']
        doc['exact_restored_input']=info(inp)
        with np.load(inp,allow_pickle=False) as z:d={k:z[k] for k in z.files}
        H=d['hessian'];g=d['gradient'];C=d['boundary_jacobian'];upper=d['boundary_upper']
        hard=int(np.sum(d['selected_boundary_terms'][:,1]>=0))
        diag=np.linalg.eigvalsh((H+H.T)/2)
        doc['input_read']=dict(variables=len(g),rows=len(upper),hard_rows=hard,
            hessian_eigenvalue_interval=[float(diag[0]),float(diag[-1])],
            row_norm_interval=[float(np.min(np.linalg.norm(C,axis=1))),float(np.max(np.linalg.norm(C,axis=1)))])
        write()
        x,read=solve_many_curvature_qp(H,g,C,upper,hard,c['feasibility_tolerance'],c['stationarity_tolerance'])
        target=out/'recovered-failed-joint-geometry-quadratic.npz'
        np.savez_compressed(target,quadratic_step=x,actual_direction=d['scale']*x,
            parent_normal_coefficients=d['parent_normal_coefficients'],scale=d['scale'],
            original_linear_values=C@x,original_requested_upper=upper,
            original_multipliers=np.asarray(read['multipliers']))
        doc['new_recovered_quadratic']=dict(definition=info(target),read=read,
            actual_finite_shape_has_not_been_evaluated=True);write()
        doc['new_nonlinear_disk_reference']=first_new_nonlinear_reference_check(out)
        doc['status']='complete';write()
    except BaseException as e:
        doc['status']='partial';doc['error']=repr(e);write();raise
    finally:
        write();print('RECOVERED_SHAPE_QUADRATIC_RESULT',json.dumps(doc),flush=True)

if __name__=='__main__':main()
