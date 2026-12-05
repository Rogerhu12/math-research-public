"""Search on the retained Gram, then evaluate independent true paths and exact-rational short-chord certificates."""
import hashlib,json,sys,time
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.interpolate import CubicSpline
import r939_restore_just_the_bounded_initial_spindle_and_its_original_material_registration_from_ten_retained_arrays as lean
import r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift as motion
import r939_refine_true_initial_spindle_paths_and_bound_their_lengths_by_short_reach_chains_against_both_moving_rim_tangent_planes as paths


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['free_paths']
    folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter();rows=[]
    def emit(kind,data):
        rows.append(dict(kind=kind,**data));z=dict(rows=rows)
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(z,default=motion.coupled.root.scalar,allow_nan=False));tmp.replace(out/'summary.json')
        print('TRUE_MATERIAL_PATH',kind,json.dumps(data,default=motion.coupled.root.scalar,allow_nan=False),flush=True)
    init=lean.restore_initial(cfg,folder);M=motion.Motion(init,cfg['single_movie'])
    with np.load(folder/'whole-interval-tangent-screened-polar-definition.npz') as d:p={k:float(d[k]) for k in ('h','lift','phase','yaw')}
    noheight=dict(p,lift=0.)
    with np.load(folder/'bounded-reference-fine-mesh-0.npz') as d:
        metric=paths.Metric(d);xgrid=d['radial_grid']
    knots=op['shape_knots'];family=paths.Paths(metric,knots,xgrid,op['search_order'])
    angle=paths.TAU*np.arange(op['angle_samples'])/op['angle_samples']
    def rim(x,u):
        Z=M.eval(1.,np.full(len(u),x),u,noheight)
        return np.column_stack([Z['X'],Z['N']])
    def table(x):
        v=rim(x,angle);return CubicSpline(np.r_[angle,paths.TAU],np.r_[v,v[:1]],bc_type='periodic')
    search=paths.Search(family,table(0),table(1),op['r'],op['epsilon'])
    A,D=np.meshgrid(np.linspace(0,paths.TAU,op['seeds'],endpoint=False),op['angle_bows']);V=[]
    for a,d in zip(A.ravel(),D.ravel()):
        c,v,it=search.fit(float(a),float(d));V.append((v,c,it))
    V.sort(key=lambda r:r[0]);chosen=[]
    for val,c,it in V:
        if all(np.linalg.norm(np.angle(np.exp(1j*np.r_[c[0]-o[1][0],c[:2].sum()-o[1][:2].sum()])))>.055
               or np.linalg.norm(c[2:family.B.shape[1]]-o[1][2:family.B.shape[1]])>.26 for o in chosen):
            chosen.append((val,c,it))
        if len(chosen)==op['rank']:break
    emit('search',dict(new_spline_paths=len(V),separate_path_count=len(chosen),grid_minimum=V[0][0],
         original_lift=p['lift'],curvature_radius=op['r'],shape_knots=knots))
    exact=[]
    for k,(estimate,v,it) in enumerate(chosen):
        c=v[:-2];stereo=v[-2:];w=paths.direction(stereo)
        angles=np.array([c[0],c[0]+c[1]])
        lo=rim(0,angles[:1])[0];hi=rim(1,angles[1:])[0]
        normals=np.array([lo[3:],hi[3:]])
        hdot=abs(normals@w);turnloss=op['r']*sum(np.arcsin(np.clip(hdot,0,1))-hdot)
        zero=w@(hi[:3]-lo[:3])
        lengths=[];ceilings=[];fields={}
        for order in op['orders']:
            x,wt=family.nodes(order);B,D=family.table(x);u=B@c;du=D@c
            F=motion.stack_read(init,x,u,M.chunk);speed=np.linalg.norm(F['T'][:,0]+du[:,None]*F['T'][:,1],axis=1)
            length=float(wt@speed);lengths.append(length)
            ceilings.append(float((np.sqrt(1+op['epsilon'])*length-zero-turnloss)/w[2]))
            fields[f'x_{order}']=x;fields[f'u_{order}']=u;fields[f'du_{order}']=du
            fields[f'w_{order}']=wt;fields[f'speed_{order}']=speed
            if order==op['orders'][-1]:
                for label in ('X','T','acc','N','I','K'):fields['true_'+label]=F[label]
        row=dict(index=k,material_endpoints=angles.tolist(),projection=w.tolist(),approximate_grid=estimate,
            true_gauss_lengths=lengths,fixed_gauss_lift_ceilings=ceilings,
            projected_zero=float(zero),turn_loss=float(turnloss),iterations=it)
        np.savez_compressed(out/f'actual-new-material-path-{k}.npz',controls=c,stereographic=stereo,knots=knots,
                           initial_angles=angles,lower=lo,upper_zero_lift=hi,**fields)
        exact.append((ceilings[-1],k,c,stereo,lo,hi));emit('actual_path',row)
    exact.sort(key=lambda v:v[0]);best={}
    r=Fraction(str(op['r']));eps=Fraction(str(op['epsilon']))
    for _,index,c,stereo,lo,hi in exact[:op['chains']]:
        n=op['max_segments'];x=np.linspace(0,1,n+1);u=family.table(x)[0]@c
        F=motion.stack_read(init,x,u,M.chunk)
        np.savez_compressed(out/f'ordered-material-chain-{index}.npz',x=x,u=u,**F)
        for seg in op['segment_counts']:
            if n%seg:raise ValueError('Nonnested chain sizes')
            pos=F['X'][::n//seg]
            for eta in op['position_errors']:
                cert=paths.certificate(pos,lo[:3],hi[:3],np.stack([lo[3:],hi[3:]]),stereo,r,eps,Fraction(str(eta)),Fraction(str(op['normal_error'])))
                row={k:float(v) for k,v in cert.items()}
                row.update(path=index,segments=seg,point_error=eta,normal_error=op['normal_error'])
                if p['lift']<row['disjoint_above']:raise ValueError('The true turn windows might overlap')
                if eta not in best or best[eta][0]>cert['fixed']:best[eta]=(cert['fixed'],row)
                # Fractions document the exact result independently of the decimal logging conversion.
                (out/f'rational-{index}-{seg}-{eta}.json').write_text(json.dumps({k:[str(v.numerator),str(v.denominator)] for k,v in cert.items()}))
        emit('chain',dict(path=index,binary_endpoints=[lo.tolist(),hi.tolist()],size=n+1))
    leaves=[z[1] for _,z in sorted(best.items())]
    new=min(p['lift'],leaves[0]['fixed']-op['new_margin']) if leaves[0]['fixed']<p['lift'] else p['lift']
    proposed=dict(p,lift=new)
    np.savez_compressed(out/'retained-whole-pose-after-new-spline-paths.npz',**proposed)
    emit('certificate',dict(best_by_position_error=leaves,original=p,proposed=proposed,
         unmarked_lower=max(0,M.H+new-M.initial_radius),
         endpoint_curve_gauss_upper_estimate=exact[0][0],physical_analytic_point_transfer='not interval-enclosed'))
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':
    main()
