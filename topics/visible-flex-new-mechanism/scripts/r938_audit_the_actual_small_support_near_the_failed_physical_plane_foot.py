"""Independent local position/jet and support-branch audit at the failed small physical foot."""
import json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r938_build_the_retained_small_radius_shape_in_true_two_collar_coordinates as K
import r938_continuous_rim_support_and_actual_height_coordinates_for_a_complete_small_core_world as C
from r938_build_complete_cartesian_annuli_on_the_new_supported_core_with_exact_saved_open_collars import info,plain

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_complete_worlds_repeated=0,old_clock_calibrations_repeated=0,
        old_physical_section_chunks_repeated=0,old_ball_programs_repeated=0,old_optimizations_repeated=0,
        finite_difference_reads=[],support_peaks=[],retained_height_coordinate_statistics=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for folder,key in [('world','paid_world'),('shape','paid_shape')]:
            if info(tmp/folder/cfg[key]['name'])!=cfg[key]:raise ValueError('Changed retained definition '+key)
        with np.load(tmp/'world'/cfg['paid_world']['name'],allow_pickle=False) as f:z={k:f[k].copy() for k in f.files}
        r=float(z['radius'])
        rims=[K.RegisteredRim(z['left_X'],z['left_N'],z['left_u'],r),K.RegisteredRim(z['right_X'],z['right_N'],z['right_u'],r)]
        curves=[C.Circle(z['left_theta'],z['left_X']-r*z['left_N'],int(z['coarse_circle_angles'])),
                C.Circle(z['right_u'],z['right_X']-r*z['right_N'],int(z['coarse_circle_angles']))]
        model=C.Model(SimpleNamespace(r=r,rims=rims),curves,dict(cross_width=float(z['cross_width']),same_width=float(z['same_width'])))
        with np.load(tmp/'shape'/cfg['paid_shape']['name'],allow_pickle=False) as f:co=f['coefficients'].copy()
        graphs,_=K.G.rim_graphs(tmp/'world'/cfg['paid_world']['name']);raw=K.ActualRadius(model,graphs,co,cfg)
        center=np.asarray(cfg['failed_raw_coordinate']);points=[center];index=[]
        for h in cfg['difference_steps']:
            ids=[]
            for d in ((h,0),(-h,0),(0,h),(0,-h),(h,h),(h,-h),(-h,h),(-h,-h)):
                ids.append(len(points));points.append(center+np.array(d))
            index.append((h,ids))
        points=np.asarray(points);base=model.geometry(points[:,0],points[:,1])[2];actual=raw.geometry(points[:,0],points[:,1])[2]
        f=out/'local-small-support-position-and-six-jets.npz'
        np.savez_compressed(f,raw_coordinates=points,original_six_jets=base,actual_spherical_radius_six_jets=actual)
        doc['local_definition']=info(f);doc['actual_minus_original_center_jet_norms']=np.linalg.norm(actual[:,0]-base[:,0],axis=1).tolist()
        S=K.R.spherical_geometry(base);_,band=K.G.jet_columns(S['n'],graphs,cfg);doc['physical_spherical_control_band']=band
        for name,W in [('original_support',base),('actual_radius_shape',actual)]:
            scale=np.maximum(1,np.linalg.norm(W[:,0],axis=1));rows=[]
            for h,ids in index:
                ap,am,bp,bm,pp,pm,mp,mm=ids
                derivatives=np.stack(((W[0,ap]-W[0,am])/(2*h),(W[0,bp]-W[0,bm])/(2*h),
                    (W[0,ap]-2*W[0,0]+W[0,am])/h**2,
                    (W[0,pp]-W[0,pm]-W[0,mp]+W[0,mm])/(4*h**2),
                    (W[0,bp]-2*W[0,0]+W[0,bm])/h**2))
                first_jet_derivatives=np.stack(((W[1,ap]-W[1,am])/(2*h),
                    (W[1,bp]-W[1,bm])/(2*h),(W[2,bp]-W[2,bm])/(2*h)))
                rows.append(dict(step=h,first_position_absolute_errors=np.linalg.norm(derivatives[:2]-W[1:3,0],axis=1).tolist(),
                    first_position_relative_errors=(np.linalg.norm(derivatives[:2]-W[1:3,0],axis=1)/scale[1:3]).tolist(),
                    second_position_absolute_errors=np.linalg.norm(derivatives[2:]-W[3:,0],axis=1).tolist(),
                    differentiated_first_jet_absolute_errors=np.linalg.norm(first_jet_derivatives-W[3:,0],axis=1).tolist(),
                    position_jump_max=float(np.max(np.linalg.norm(W[0,ids]-W[0,0],axis=1)))))
            doc['finite_difference_reads'].append(dict(shape=name,center_six_jet_norms=np.linalg.norm(W[:,0],axis=1).tolist(),rows=rows))
        doc['status']='new_local_jets_and_difference_reads_saved';save()
        N,_=model.normal(points[:,0],points[:,1]);normals=C.vals(N)
        for side,curve in enumerate(curves):
            scores=normals@curve.points.T
            mask=(scores>=np.roll(scores,1,axis=1))&(scores>np.roll(scores,-1,axis=1))
            records=[]
            for i in range(len(points)):
                candidates=np.flatnonzero(mask[i]);order=candidates[np.argsort(scores[i,candidates])[::-1]][:6]
                ns=np.repeat(normals[i:i+1],len(order),axis=0);q=curve.maximize(ns,order)
                P=curve.field(q);supports=np.einsum('ij,ij->i',ns,P)
                records.append(dict(point=i,raw_coordinate=points[i].tolist(),coarse_indices=order.tolist(),
                    coarse_scores=scores[i,order].tolist(),station=q.tolist(),refined_scores=supports.tolist(),
                    negative_second=(-np.einsum('ij,ij->i',ns,curve.field(q,nu=2))).tolist()))
            f=out/('local-support-peaks-'+str(side)+'.json');f.write_text(json.dumps(plain(records),allow_nan=False)+'\n')
            doc['support_peaks'].append(dict(side=side,definition=info(f),center=records[0],
                distinct_top_three_coarse_indices=sorted(set(tuple(q['coarse_indices'][:3]) for q in records))))
            save()
        for rec in cfg['paid_material_layouts']:
            path=tmp/'completed'/rec['name']
            if info(path)!=rec:raise ValueError('Changed retained complete world '+rec['name'])
            with np.load(path,allow_pickle=False) as f:x,u,W=(f[k] for k in ('x','u','six_physical_jets'))
            Y=W[1,:,:,2];idx=np.unravel_index(np.argmin(Y),Y.shape)
            doc['retained_height_coordinate_statistics'].append(dict(input=rec,min_physical_height_derivative=float(Y.min()),
                max_physical_height_derivative=float(Y.max()),nonpositive_count=int(np.count_nonzero(Y<=0)),
                minimum_at=[float(x[idx[0]]),float(u[idx[1]])],point=W[0,idx[0],idx[1]].tolist()))
        doc['status']='local_position_jet_support_peak_and_retained_height_audit_complete'
        doc['scope']='Finite differences are local numerical diagnostics, not a continuous derivative certificate. All old complete worlds, thin-section chunks, calibrations, optimizations and signed-ball calculations are retained without reevaluation.'
    finally:
        save();print('SMALL_SUPPORT_LOCAL_AUDIT_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
