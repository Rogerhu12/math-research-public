"""Use the actual moderate polar pair in a complete shared-turn cylindrical annulus."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import Rim
from r938_build_a_full_inverse_smyth_world_from_a_registered_curve_its_quarter_reverse_and_one_clock import axisread
from r938_measure_the_full_quarter_swapped_radial_smyth_annulus_and_its_true_polar_geodesics import rings,pairs,seam,public
from r938_trace_geodesic_polar_labels_and_jacobi_fields_on_one_inverse_smyth_world import trace
from r938_close_the_moderate_reverse_smyth_mirrors_by_positive_dwell_lengths_and_a_shared_central_bend import Turns
from r938_attach_the_changed_smyth_rims_to_a_full_cylindrical_position_around_both_integrated_mirrors import Cylinder,Labels


def main():
    start=time.perf_counter_ns();cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    src=Path('restored-moderate-rim.npz')
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg['donor_sha256']
    data=np.load(src);r=Rim(data,cfg['spectrum']);ax=Turns(data)
    low=np.array([.96,-.35,1.8,1.2,1.8,-.7,.004])
    high=np.array([1.56,.92,5.,4.8,5.,.7,.19])
    warm=[];candidates=[]
    def shape(z):
        d=ax.read(z,129)
        pos=lambda a:np.maximum(a,0)
        return np.r_[125*pos(.025-d['dwell']),40*pos(.28-d['overlap']),10*pos(.20-d['den']),
                40*d['closure'],.4*pos(np.max(abs(d['n']))-3.30),.5*pos(np.max(abs(d['ell']))-3.3),
                .06*(z-[1.37,.48,3.05,2.8,3.05,0.,.04])]
    for vector in cfg['seeds']:
        trial=least_squares(shape,vector,bounds=(low,high),max_nfev=cfg['warm_steps'],
                           x_scale='jac',ftol=1e-8,xtol=1e-8,diff_step=3e-5)
        d=ax.read(trial.x,257)
        rec=dict(params=trial.x.tolist(),nfev=trial.nfev,njev=trial.njev,
                 dwell=d['dwell'].tolist(),overlap=float(d['overlap']),den=float(d['den']),
                 raw_center_v=float(d['raw_vmid']),closure=float(d['closure']),cost=float(trial.cost))
        warm.append(rec)
        if min(d['dwell'])>0 and d['den']>1e-4:candidates.append((float(trial.cost),trial.x))
    print('MODERATE_TRUE_TURNS',json.dumps(warm),flush=True)
    (out/'warm-turn-checkpoint.json').write_text(json.dumps(warm,indent=2)+'\n')
    hard=None;history=[]
    if candidates:
        _,z=min(candidates,key=lambda a:a[0])
        # Every candidate below will have actually positive station
        # lengths and a positive shared curvature moment before use.
        for count,hardstep,limit in cfg['fits']:
            def residual(v):
                d=ax.read(v,count)
                return np.r_[ax.residual(v,count,hardstep),100*np.maximum(0,.005-d['dwell']),
                             10*max(0.,.05-d['den'])]
            before=float(np.linalg.norm(residual(z)))
            sol=least_squares(residual,z,bounds=(low,high),max_nfev=limit,loss='soft_l1',
                      x_scale='jac',xtol=1e-7,ftol=1e-7,diff_step=2e-5)
            d=ax.read(sol.x,257)
            valid=min(d['dwell'])>0 and d['den']>1e-4 and d['closure']<1e-8
            history.append(dict(initial_norm=before,final_norm=float(np.linalg.norm(sol.fun)),
                        used=bool(valid),nfev=sol.nfev,njev=sol.njev,trial=sol.x.tolist()))
            if valid:z=sol.x
            (out/'joint-fit-checkpoint.json').write_text(json.dumps(dict(parameters=z.tolist(),history=history),indent=2)+'\n')
        diag=[]
        for n in cfg['axis_held']:
            d=ax.read(z,n);row=axisread(ax,d,max(1,n//170))
            row.pop('min_k',None)
            row.update(positive_dwells=d['dwell'].tolist(),shared_central_length=float(d['overlap']),
                actual_terminal_error=float(d['closure']))
            diag.append(row)
        hard=dict(axis=diag,parameters=z.tolist())
    cases=[]
    if hard is not None and min(d['P'])>.2 and d['closure']<1e-8 and abs(d['raw_vmid'])<.02:
        # These are finite physical-density data, not an assertion
        # that the common clock has passed every positive-latitude test.
        np.savez_compressed(out/'changed-true-physical-mirrors-and-clock.npz',parameters=z,**d)
        for amount,spread,cut in cfg['physical_lifts']:
            w=Cylinder(r,d,amount,spread,cut);mat=Labels(w)
            answers=[]
            for j,(nx,nu,nr,steps,shift) in enumerate(cfg['held']):
                t=np.linspace(0,1,nx)
                g=w.geometry(t,nu);xx=t.copy();xx[1:-1]+=shift/(nx-1)
                mm=mat.measure(g,xx,2*nr,shift);axgram=mat.measure(g,xx,4,0.)
                shape_row=public(g)
                shape_row.pop('min_k')
                shape_row.update(min_cylindrical_radius=g['min_radius'],minimum_area=g['min_area'],
                                  largest_vertical_derivative=g['max_z_t'])
                if g['min_area']>1e-7 and g['min_radius']>1e-4:
                    rays,_,fields=trace(w.mouth,g,nr,steps,cfg['arc_limit'],shift,True)
                else:rays=None;fields=None
                answers.append(dict(world=shape_row,registered_metric=mm,four_axis_metric=axgram,geodesics=rays))
                if j+1==len(cfg['held']):
                    if fields is not None:np.savez_compressed(out/('moderate-actual-rays-'+str(len(cases))+'.npz'),**fields)
                    pos,N=rings(r,g,cfg['balls']);bb=pairs(pos,N,.29)
                    np.savez_compressed(out/('moderate-physical-cloud-'+str(len(cases))+'.npz'),X=pos,N=N)
            e=w.geometry(np.array([0.,1.]),4096);boundary=seam(w.mouth,e)
            state=dict(base_curve=w.axis.c,base_knots=w.axis.x,hard_correction=w.left,
                 rho=w.P.c,angular_mass=np.stack([a.c for a in mat.reg]),angle_degree=mat.k,
                 chart_width=mat.c.d,amount=amount,spread=spread,radial_mask=cut,parameters=z)
            if amount:state.update(correction=w.C.c,correction_grid=w.C.x)
            np.savez_compressed(out/('moderate-cylindrical-world-'+str(len(cases))+'.npz'),**state)
            cases.append(dict(transverse_strength=amount,spread=spread,cutoff=cut,peak_C=w.peakC,
                           held=answers,balls=bb,hard_jet=boundary))
            print('MODERATE_CYLINDRICAL_WORLD',json.dumps(cases[-1],allow_nan=False),flush=True)
    report=dict(scope='First actual free annulus on the changed disks; finite positions, tracers and clock tests. Directed hard-disk certificate inherited only for the two true disks.',
        inputs=cfg['donor_sha256'],warm=warm,new_joint_fits=history,complete_axis=hard,whole_cases=cases,
        withheld_reason=None if cases else 'The required positive-dwell and shared-moment input did not close.',
        previous_scientific_repeats=0,new_pole_integrations=0,elapsed_ns=time.perf_counter_ns()-start)
    (out/'summary.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print('MODERATE_SMYTH_WHOLE',json.dumps(report,allow_nan=False),flush=True)


if __name__=='__main__':main()
