"""Fit a new entire Cartesian middle latitude after two different necessary metric comparisons."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import ctx
from scipy.optimize import least_squares
import r938_design_the_wide_meridian_radius_from_the_two_mean_shape_fluxes_and_the_original_hard_metric_jets as reference
import r938_join_two_genuine_wide_ports_through_a_free_horizontal_latitude_with_one_common_spatial_two_jet as bridge
import r938_choose_the_actual_nonround_cap_height_and_cut_from_bounded_turning_fields_on_an_earlier_wide_shoulder as prior

phase=reference.phase
build=reference.build


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,required=True,type=Path)
    args=ap.parse_args()
    cfg=json.loads(args.config.read_bytes());o=cfg['middle']
    out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns()
    result=dict(status='validating the genuine lower rim',old_LPs=0,old_widths=0,old_shapes=0,physical_families=[],accepted=[])
    def read(k):
        pin=cfg['native'][k];p=args.input/'native'/pin['name'];raw=p.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Different lower donor')
        with np.load(p,allow_pickle=False) as f:return {n:f[n] for n in f.files}
    def save():
        result['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(result,allow_nan=False)+'\n')
    def archive(name,**fields):
        path=out/name;np.savez_compressed(path,**fields);raw=path.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    save()
    try:
        ctx.prec=132
        native,definition=read('samples'),read('definition');ring=50;lo=1/512;hi=1.;M=o['angle_cells']
        source,end_error=build.trace_table(native,1.,ring,lo)
        result['native_trace_residual']=end_error.tolist()
        result['old_reference_and_spatial_obstructions']=o['previous_results']
        nodes=np.asarray(o['profile_lengths'])
        hard_rows=native['jets'][:ring+1,:,::o['shoulder_stride']]
        hardF=np.moveaxis(hard_rows,1,0).reshape(6,-1,3)
        leftN,_,_,leftK,_=prior.diam.fit.W.geometry(hardF)
        belt=hardF[0,:hard_rows.shape[2]].copy();belt[:,2]=0.
        for i,parameters in enumerate(o['caps']):
            cap=(*map(float,parameters),1.)
            S,H,cut,h,axis,_=cap
            if not 0<cut<h*np.pi/2 or not 0<h<1:raise ValueError('Invalid genuinely nonround polar cap')
            row=dict(cap=list(cap),metrics=[],fits=[])
            result['physical_families'].append(row);save()
            raw,scale,info=phase.geom_envelope(native,cap,ring,lo,hi,M)
            row['physical_envelope']=info
            row['envelope_archive']=archive(f'new-cap-{i}-hard-angular-envelopes.npz',cap=cap,upper_integer=raw,denominator=scale)
            selected=None
            for length in nodes:
                prof,state,r=reference.design(definition['controls'],native['t'][ring],cap,float(length))
                r['geometric_phase_tested']=False;row['metrics'].append(r)
                if r['actual_signed_mean']['strict']:save();continue
                table=phase.cells(prof,state,5,Q(1,5))
                valid,margin,measured=phase.certificate(table,Q(0),Q(1042,100))
                r.update(K_passed=valid,K_margin=margin,registered_length=measured)
                if not valid:save();continue
                ok,gap,site=reference.lower_by_phase(table,prof.bounds[1][1][0],M,raw,scale,49)
                r.update(geometric_phase_tested=True,full_phase=ok,phase_gap=gap,weak_offset=site)
                save()
                if ok:
                    selected=(prof,state,float(length));row['choice']=len(row['metrics'])-1
                    break
            if selected is None:continue
            prof,state,length=selected
            row['reference']=archive(f'new-cap-{i}-phase-and-mean-reference.npz',state=state,knots=prof.x,cap=cap,length=length)
            work_u=2*np.pi*(np.arange(o['work_angles'])+.219)/o['work_angles']
            work=bridge.Bridge(source,cap,lo,hi,work_u);work.L=length
            work_y=np.linspace(0.,1.,o['work_rows'])
            def P(x):return prof.read(x,state)[1]
            def objective(c):return bridge.loss(work,P,c,work_y,H)
            edges=np.asarray(o['bounds'])
            best=None
            for initial in o['starts']:
                ans=least_squares(objective,np.asarray(initial),bounds=(edges[:,0],edges[:,1]),x_scale='jac',
                                  ftol=3e-6,xtol=3e-6,gtol=3e-6,max_nfev=o['max_nfev'])
                actual=float(np.linalg.norm(ans.fun)/np.sqrt(len(ans.fun)))
                row['fits'].append(dict(cost=actual,nfev=int(ans.nfev),optimality=float(ans.optimality),controls=ans.x.tolist()))
                if best is None or actual<best[0]:best=(actual,ans.x.copy())
                save()
            selected_shape=best[1];row['selected_controls']=selected_shape.tolist();row['independent']=[]
            tu,uu=np.meshgrid(np.linspace(0,cut,o['cap_rows']),2*np.pi*np.arange(o['cap_angles'])/o['cap_angles'],indexing='ij')
            X,N=prior.old.old.actual_disk(S,H,h,int(axis),tu,uu)
            fixed=(np.vstack((hardF[0],belt,X.reshape(-1,3))),np.vstack((leftN,leftN[:len(belt)],N.reshape(-1,3))))
            capK=np.sqrt(1-h*h*np.sin(cut)**2)/(S*h*np.cos(cut))
            for layer,(nx,nu,shift) in enumerate(o['held']):
                u=2*np.pi*(np.arange(nu)+shift)/nu;y=(1-np.cos(np.linspace(0,np.pi,nx)))/2
                w=bridge.Bridge(source,cap,lo,hi,u);w.L=length;t,F=w.field(selected_shape,y)
                E,Fsu,G,k,trans,J=bridge.measurements(F)
                rel=bridge.spectral(E,Fsu,G,P(t))
                stats=prior.physical(F,t,u,fixed,max(abs(leftK).max(),capK))
                actual=bridge.chains(F[0],min(H/5,.279),9)
                target=length*np.sqrt(1-1e-6)
                def end_res(values,data):
                    order=np.stack([data[i,j] for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
                    return abs(values-order).max(axis=(1,2)).tolist()
                row['independent'].append(dict(physical=stats,material_error=float(rel.max()),
                    material_rms=float(np.sqrt(np.mean(rel**2))),minimum_height_azimuth_determinant=float(J.min()),
                    smallest_radial_transverse_speed=float(trans.min()),
                    sampled_integral_angular_minimum_transverse_speed=float(length*np.trapezoid(trans.min(axis=1),t)),
                    nine_point_upper_chain=actual,required_one_ppm_distance=float(target),
                    endpoint_six=[end_res(F[:,0],w.left),end_res(F[:,-1],w.right)],
                    archive=archive(f'new-cap-{i}-middle-latitude-actual-world-{layer}.npz',x=t,u=u,
                           physical_six=F,cap=cap,length=length,knots=prof.x,metric=state,controls=selected_shape)))
                save()
            result['accepted'].append(i)
        result.update(status='complete',scope='Different physical caps, a new two-piece Cartesian surface, a co-designed clamped rotational reference, and signed hard-mean necessary comparisons. Full angular phase bounds and full radial curvature bounds are directed. Surface bending, normal balls, transverse speeds and nine-point chain values in the two complete layouts are finite observations. Neither the shape-mean feasibility nor the finite surface samples certify an exact isometry or a closed surface tube.')
        save()
    except BaseException as e:
        result.update(status='partial',error=repr(e),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
