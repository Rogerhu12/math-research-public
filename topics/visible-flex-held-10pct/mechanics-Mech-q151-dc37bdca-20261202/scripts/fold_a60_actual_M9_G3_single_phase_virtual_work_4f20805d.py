"""Read a single feasible true-phase virtual work at the archived 60-degree M9 G3 center."""
import argparse
import json
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import amplitude_local_angular_order_4f20805d as angular
import amplitude_nested_spectrum_4f20805d as fetch
import amplitude_multithickness_registered_sweeps_4f20805d as saved
import amplitude_radial_finish_4f20805d as pieces
import fold_actual_wall_angular_first_variation_4f20805d as signed
import fold_a60_original48_actual_M7_to_M9_center_4f20805d as source
import fold_actual_single_phase_virtual_work_4f20805d as probe
from fold_source_checkpoint_4f20805d import atomic_json

fold,cp,radial,require=source.fold,source.cp,source.radial,source.require

def recover(a,p,tmp):
    s=p['metric']; code=s['source']
    mf,mfsha=signed.header(a,code)
    names=p['members']
    prefix='reference_matrices/'+s['identity']+'/'
    use=[n for n in mf['outputs'] if n.startswith(prefix)]
    root,proof=fetch.fetch_members(a,code['producer'],use+list(names),tmp)
    require(proof['receipt_sha256']==mfsha and all(proof['members'][n]==v for n,v in names.items()) and
            proof['members'][prefix+'index.json']==s['index_sha256'],'Wrong signed original member')
    Hparts,hr=saved.take_metric(root,s['identity'],3720)
    require(hr['source_K']==65 and hr['source_M']==9 and hr['done']==464 and
            set(Hparts)==set(s['component_sha256'])=={'membrane_per_h','bending_per_h3'} and
            all(radial.digest(Hparts[k])==v for k,v in s['component_sha256'].items()),'Wrong saved native components')
    rec=json.loads((root/'rule_pair.json').read_bytes())
    center=rec['centers']['G3']
    require(rec['angle_deg']==60 and rec['native_grid']==[48,128,21,5] and rec['reference_seed_h_mm']==.028 and
            center['status']=='solved' and center['x_sha256']==p['x_sha256'] and center['h_mm']==p['h_mm'] and
            center['C_mm']==p['C_mm'] and center['K']==65 and center['M']==9 and center['order']==3,'Different recorded center')
    x,m,e=cp.load_state(root/center['checkpoint_file'],center['checkpoint_sha256'],fold.SCHEMA,p['fold_plan_sha256'])
    fold.trusted_parent(m)
    require(m['x_sha256']==p['x_sha256'] and m['latest_observation']['x_sha256']==center['observation']['x_sha256'] and
            all(m[k]==center[k] for k in ('status','K','M','order','C_mm','h_mm')) and
            m['angular_extension_contract']==rec['contract'] and m['reference_seed_h_mm']==.028 and len(x)==3720,
            'Incorrect signed G3 state')
    idx=p['full_index']
    ix=json.loads((root/idx).read_bytes())
    nc=m['source_block_coverage']['full_section']
    require(ix['phase']=='full_section' and ix['completed']==ix['total']==nc['completed_blocks']==328 and
            ix['contract_sha256']==nc['contract_sha256'] and names[idx]==nc['index_sha256'],'Different source center gradient')
    part,=ix['members']['force']
    name=str(Path(idx).parent/part['file'])
    require(part['start']==0 and part['stop']==3720 and part['sha256']==names[name] and
            mf['outputs'][center['checkpoint_file']]['npy_raw_payload_sha256']['x.npy']==p['x_sha256'],'Gradient or x incomplete')
    with np.load(root/name,allow_pickle=False) as z:
        g=z['values'].copy()
    require(g.dtype==np.float64 and g.shape==x.shape and np.isfinite(g).all(),'Wrong stored gradient')
    return x,m,e,g,.028*Hparts['membrane_per_h']+.028**3*Hparts['bending_per_h3'],mfsha

def accumulated(a,p,rule,new,x,v,ident):
    steps=np.asarray(p['steps'])
    blocks=[(chart,side,i,min(i+16,len(rule.axes[chart][0]))) for side in (1,-1)
            for chart in ('shoulder','cap') for i in range(0,len(rule.axes[chart][0]),16)]
    require(len(blocks)==328 and len(rule.u)==128,'Different source block coverage')
    dest=a.out/'virtual_work_prefix.npz'
    done=0; sums=np.zeros(4+len(steps)); areas=np.full(len(steps),np.inf)
    if dest.exists():
        with np.load(dest,allow_pickle=False) as z:
            require(str(z['identity'])==ident,'Changed phase direction or material nodes in scalar prefix')
            done=int(z['done']);sums=z['sums'];areas=z['areas']
        require(0<=done<=328 and len(sums)==4+len(steps) and len(areas)==len(steps) and np.isfinite(sums).all(),
                'Incomplete scalar prefix')
    first=done
    for j in range(done,len(blocks)):
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Saved scalar virtual-work prefix')
        chart,side,lo,hi=blocks[j]
        tile=pieces.ChartBlock(rule,chart,side,slice(lo,hi))
        (block,jac,_),=radial.SplitQuadrature(new,tile,False).blocks()
        inc,area=probe.work(block,x,v,jac,steps)
        sums+=inc
        areas=np.minimum(areas,area)
        if (j+1)%4==0 or j+1==len(blocks):
            temp=dest.with_suffix('.tmp')
            with temp.open('wb') as f:
                np.savez(f,identity=ident,done=j+1,sums=sums,areas=areas)
            temp.replace(dest)
    return sums,areas,first

def run(a,p,tmp):
    if a.resume:
        res,proof=fetch.fetch_members(a,a.resume,['virtual_work_prefix.npz'],tmp)
        src=res/'virtual_work_prefix.npz'
        import shutil
        shutil.copyfile(src,a.out/src.name)
    oldplan=json.loads((a.base/p['fold_plan']).read_bytes())
    require(oldplan['original_grid']==[48,128,21,5] and oldplan['seed_h_mm']==.028 and oldplan['angle_deg']==60,
            'Original 48-ring base changed')
    x,m,e,g,H,mfsha=recover(a,p,tmp)
    base=fold.FreeShell(a.cache,*oldplan['original_grid'],oldplan['seed_h_mm'],grid_dir=a.grid_dir/'native')
    m5=fold.nested_shell(base,65);m5._geom=fold.Q151Geometry.from_cache(a.cache)
    m7,_=angular.build(m5,7);old,_=angular.build(m7,9)
    old._reference=H
    solver=fold.PathSolver(old,SimpleNamespace(maxiter=0,stationarity=radial.GATE))
    off,rows,_,_,_,lift,D,_=solver.control(60,True)
    require(D.shape==(3720,3712),'Different allowed M9 section')
    prior=source.evidence(old,x,off,rows,e,m,cp.grid_identity(old),oldplan)
    oldp=D.T@g
    require(np.max(abs(oldp))<=m['solver_tolerances']['inner'] and
            abs(lift[:,0]@g-m['latest_observation']['force_N'])<1e-9,'Stored original first variation differs')
    rule,axes=source.original.polynomial(radial.RadialRule(old._geom,3,128,16),old._geom,m['axes'])
    new,jet=probe.extend(old,x)
    v,identification=probe.orthogonal_direction(old,new,D,x,g)
    result=dict(actual_source=p['metric']['source'],source_receipt_sha256=mfsha,plan_sha256=a.plan_sha,
        actual_center=dict(K=65,M=9,reference_h_mm=.028,degree=60,h_mm=m['h_mm'],C_mm=m['C_mm'],x_sha256=m['x_sha256']),
        original_stationarity=dict(saved_inf=m['latest_observation']['projected_inf'],observed_inf=float(np.max(abs(oldp))),
            observed_l2=float(np.linalg.norm(oldp)),inner_tolerance=m['solver_tolerances']['inner']),
        original_registered_field=prior,source_axes=axes,material_jets=jet,orthogonalization=identification,
        new_source_directions_measured=0,relaxed_new_center=False,contained_G5_read=False)
    atomic_json(a.out/'one_phase_virtual_work.json',result)
    if v is None:
        return
    source.fold.wall(new,m['h_mm'])
    vhash=radial.digest(v)
    digest=source.nested.signature([a.plan_sha,vhash,rule.meta,m['x_sha256'],p['steps']])
    vals,mins,restored=accumulated(a,p,rule,new,np.r_[x,0.],v,digest)
    em,eb,work,raw=vals[:4];changes=vals[4:]
    split=float(g@v[:-1]+raw*v[-1])
    obs=m['latest_observation']
    require(all(abs(obs[k]-w/1000)<=max(2e-18,1e-7*abs(obs[k])) for k,w in [('membrane_J',em),('bending_J',eb)]),
            'New independent source scan did not reproduce both old positive energy parts')
    steps=np.asarray(p['steps'])
    require(np.array_equal(steps,np.array([1.e-4,-1.e-4,5.e-5,-5.e-5])) and np.min(mins)>0 and
            np.isfinite(changes).all(),'Unusable feasible finite test')
    values=[float((changes[i]-changes[i+1])/(2*steps[i])) for i in (0,2)]
    uncertainty=float(max(abs(work-split),abs(values[1]-work),abs(values[0]-values[1]))+
                      identification['finite_orthogonality_old_work_bound'])
    finite_pose=[float(new.strains(np.r_[x,0.]+t*v)['registration_min_eigen_mm2']) for t in steps]
    finite_material=[(new.projected_equator(np.pi/3)[0]+new.projected_equator(np.pi/3)[1]@(np.r_[x,0.]+t*v)).tolist() for t in steps]
    finite_gauge=[float(np.max(abs(new.gauge@(np.r_[x,0.]+t*v)))) for t in steps]
    require(min(finite_pose)>0 and max(finite_gauge)<1e-8 and
            np.max(abs(np.asarray(finite_material)-[m['C_mm'],0.]))<1e-8,'Finite trials left signed section')
    result.update(actual_trial_C_S_mm=finite_material,trial_gauge_inf=finite_gauge,
        trial_registration_min_eigen_mm2=finite_pose,new_source_directions_measured=1,source_blocks=328,blocks_restored=restored,direction_sha256=vhash,
        actual_membrane_J=float(em/1000),actual_bending_J=float(eb/1000),natural_normalized_virtual_work=float(work),
        original_gradient_and_new_coordinate_work=split,normalized_raw_new_coordinate_work=float(raw),
        centered_feasible_energy_derivatives=values,observed_derivative_disagreement=uncertainty,
        original_inner_tolerance=m['solver_tolerances']['inner'],engineering_stationarity_tolerance=radial.GATE,
        single_new_coordinate_exceeds_inner_margin=bool(abs(work)-uncertainty>m['solver_tolerances']['inner']),
        single_new_coordinate_exceeds_engineering_margin=bool(abs(work)-uncertainty>radial.GATE),
        actual_trial_steps=steps.tolist(),same_control_trial_energy_changes_J=(changes/1000).tolist(),
        trial_min_area_ratio=mins.tolist(),source_coverage='Original G3/128 at the signed M9 center only',
        classification_scope='One admissible extra coordinate; a small derivative does not test the complete material phase span.')
    atomic_json(a.out/'one_phase_virtual_work.json',result)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    ap.add_argument('--plan-sha',required=True);ap.add_argument('--resume');ap.add_argument('--minutes',type=float,default=260.)
    a=ap.parse_args();a.deadline=time.monotonic()+60*a.minutes
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha,'Different one-direction request')
    p=json.loads(a.plan.read_bytes())
    require(radial.sha(a.base/p['fold_plan'])==p['fold_plan_sha256'] and
        all(radial.sha(a.base/k)==v for k,v in p['sources'].items()),'Different reconstruction or scalar-work source')
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:run(a,p,Path(tmp))
    except TimeoutError as exc:
        atomic_json(a.out/'incomplete.json',dict(status='partial',reason=str(exc)))
    except Exception as exc:
        atomic_json(a.out/'incomplete.json',dict(status='failed',reason=str(exc)));raise

if __name__=='__main__':
    main()
