"""Freeze a new, explicitly embedded fixed metric from the actual spatially quadratic world and compare it on independent material and time grids."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from end_fixed_conformal import receiver,Basis,points,SH,DEN,mix,coordinates,reference
from affine_conformal_rows import rational_jets,time_row
from one_embedded_registered_section_as_reference import ordered_shear
from successive_anisotropic_world import context
from real_quadratic_world_trial import parent
from spatial_quadratic_world import apply_movie
from positive_registered_final_world import FixedMarks,layer
from embedded_affine_candidate import fit,eigs,extrema,target,exact_spd_ticks,PDEN
from constant_area_parallel_repair import report

def load_world():
    p=Path('previous');K,ts,b,proof,cache,number=parent()
    data=json.loads((p/'actual_spatially_quadratic_world_with_true_markers_tube_and_complete_period_spectrum.json').read_text())
    z=np.load(p/'complete_quadratic_world_step_and_all_real_harmonic_matrices.npz')
    if not data['accepted'] or data['trials'][data['selected']]['gain']!=.125:
        raise ArithmeticError('wrong selected quadratic physical parent')
    K=apply_movie(K,z['selected_coefficients']);proof=data['endpoint_proof']
    read=lambda n:np.load(p/n);f,source,_,_,_,_=receiver(read)
    u=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    a=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    frozen=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    g=context(source,f,b,u,a,c,frozen,proof,cache['sites_from_true_pending_cells'])
    g['frozen']=frozen;g['source']=source;g['locks']=FixedMarks(proof)
    rz=read('positive_anchored_material_layers_on_the_actual_returned_torus.npz')
    if list(rz['labels'])!=g['locks'].labels or float(rz['mask_radius'])!=g['locks'].radius:
        raise ArithmeticError('mismatch in the actually certified anchor disk table')
    n=sum(k.startswith('coefficients_') for k in rz.files)
    g['extra']=[(rz[f'knots_{i}'],rz[f'coefficients_{i}']) for i in reversed(range(n))]
    g['chart_den']=int(rz['denominator']);g['selected_layers']=n;g['proof']=proof
    return K,ts,g,rz['held']

def material(q,t,g):
    z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();U=np.zeros((len(q),2,2,2))
    for nodes,coef in g['extra']:
        j,a=time_row(nodes,t);c=np.tensordot(a,coef[j:j+2],axes=1)/g['chart_den']
        layer(z,J,U,c,g['locks'],t)
    for c in g['chart']['layers']:ordered_shear(z,J,U,mix(g['chart']['nodes'],t,c)/g['chart']['denominator'])
    C=g['c'];ordered_shear(z,J,U,mix(C['time'],t,C['chart'][g['ix']])/int(C['chart_denominator']))
    return (z+mix(g['f']['shift_time'],t,g['f']['registered_shift']))%1.,J

def frame(K,ts,t,g,q,A):
    z,J=material(q,t,g);P=mix(ts,t,K)/DEN;origin=g['maps']
    k,a=time_row(origin['knots'],t);b=a@(origin['centers'][k:k+2]/int(origin['denominator']))
    X=A.jets(P);Y=rational_jets(X,b);area=np.linalg.norm(np.cross(Y[:,1],Y[:,2]),axis=1).mean()
    s=np.sqrt(g['astar']/area);W=rational_jets(Basis(z,*SH,1).jets(P),b)
    return s*(J@W[:,1:3]),s*Y[:,1:3]

def bank(K,ts,g,q,A,times):
    out=np.empty((len(times),len(q),2,2))
    for j,t in enumerate(times):
        T,_=frame(K,ts,t,g,q,A);out[j]=T@T.swapaxes(-1,-2)
    return out

def old_reference(g,q):
    C=g['c'];z=g['frozen']
    return reference(g['source'],g['f'],float(z['section']),C['time'],C['chart'][g['ix']]/int(C['chart_denominator']),
                     q,z['layers']/int(z['denominator']),g['astar'],g['BA'])[0]

def costs(G,H):
    lo,hi=eigs(G,H);a=np.max(1-lo,axis=1);b=np.max(hi-1,axis=1)
    return np.stack([a,b],axis=1)

def main():
    ctx.prec=160;o=Path('world');o.mkdir(exist_ok=True);K,ts,g,oldtimes=load_world()
    import zipfile,io,hashlib
    with zipfile.ZipFile(Path('..')/'saved.zip') as ar:
        files={Path(name).name:name for name in ar.namelist()}
        receipt=json.loads(ar.read(files['directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json']))
        for j,sha in receipt['physical_hashes'].items():
            if hashlib.sha256(K[int(j)].astype('<i8').tobytes()).hexdigest()!=sha:raise ArithmeticError('reference world identity')
        geometry=np.load(io.BytesIO(ar.read(files['slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz'])))
    counts=geometry['counts'];closed={int(v[0]) for v in counts if int(v[5])==0 and int(v[-1])==0}
    candidates0=np.unique(np.r_[np.arange(0,len(ts),6),0,24,140,150,len(ts)-1])
    seed=np.asarray([j for j in candidates0 if int(j) in closed or int(j)-1 in closed],dtype=int)
    if not len(seed):raise ArithmeticError('no certified embedded reference sections')
    q=points((23,27),.371);A=Basis(points((67,75),.417),*SH,1)
    times=np.unique(np.r_[ts[seed],np.linspace(0,1,68)])
    G=bank(K,ts,g,q,A,times);used=[]
    for j in seed:
        T,Z=frame(K,ts,ts[j],g,q,A);used.append((float(max(extrema(G,T@T.swapaxes(-1,-2)))),int(j)))
    select=[]
    for _,j in sorted(used):
        if all(abs(j-k)>=4 for k in select):select.append(j)
        if len(select)>=4:break
    candidates=[]
    for j in select:
        T,Z=frame(K,ts,ts[j],g,q,A)
        M,h=fit(T,Z,G)
        candidates.append(dict(index=j,time=ts[j],P=exact_spd_ticks(M).tolist(),training_trace=h,
                               trained=max(extrema(G,target(T,Z,M)[0]))))
    # Select using an independent grid before the final held evaluation.
    q1=points((39,45),.539);A1=Basis(points((83,93),.153),*SH,1)
    probe=np.unique(np.r_[ts[::3],(np.arange(83)+.273)/83,0,1]);G1=bank(K,ts,g,q1,A1,probe)
    for c in candidates:
        T,Z=frame(K,ts,c['time'],g,q1,A1);M=np.asarray(c['P'])/PDEN;H,k=target(T,Z,M)
        c['selection']=max(extrema(G1,H));c['area_factor']=k
    best=min(candidates,key=lambda v:v['selection'])
    q2=np.vstack([g['q'],points((51,59),.827)]);A2=Basis(points((101,111),.281),*SH,1)
    held=np.unique(np.r_[ts,oldtimes,(np.arange(113)+.711)/113])
    GG=bank(K,ts,g,q2,A2,held);i=int(best['index']);T,Z=frame(K,ts,ts[i],g,q2,A2)
    M=np.array(best['P'],np.int64);H,area=target(T,Z,M/PDEN)
    ref=old_reference(g,q2);previous=costs(GG,ref);uncorrected=costs(GG,T@T.swapaxes(-1,-2));new=costs(GG,H)
    info=dict(actual_section=i,time=ts[i],physical_tensor_ticks=M.tolist(),tensor_denominator=PDEN,
              samples=q2.shape[0],times=len(held),material_layers=g['selected_layers'],certified_closed_adjacent_slabs=[j for j in (i-1,i) if j in closed],
              area_factor=area,screened=used,candidates=candidates,
              original_frozen_target=float(previous.max()),identity_at_new_section=float(uncorrected.max()),
              current_new_frozen_target=float(new.max()),physical_endpoints=g['proof'])
    np.savez_compressed(o/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz',
        time=ts[i],section=i,physical_tensor=M,denominator=PDEN,material=q2,held=held,
        prior=previous,identity=uncorrected,selected=new)
    report(o,'fixed_physical_reference_from_one_actual_positive_registered_section_and_one_normalized_affine_world_map.json',info)
    print('original fixed target, section of this actual world, fixed normalized affine image',i,ts[i],
          len(held),len(q2),previous.max(),uncorrected.max(),new.max(),M.tolist(),area,flush=True)
if __name__=='__main__':main()
