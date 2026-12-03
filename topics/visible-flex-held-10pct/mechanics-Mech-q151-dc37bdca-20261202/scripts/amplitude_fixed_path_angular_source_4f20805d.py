"""Check the material-angle integration of saved positive-amplitude L2 fields on their original 48-ring body."""
import argparse
from copy import copy
import csv
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np
import amplitude_stepwise_positive_fixed_curves_4f20805d as path
import free_shell_source_angular_half_4f20805d as half
from fold_K65_angular_saved_inputs_4f20805d import polynomial

radial,require,signature=path.radial,path.require,path.nested.signature
fetch=path.previous.spectrum.fetch_members
fields,registered=path.fields,path.fields.reg
METRICS=('total_J','membrane_J','bending_J','C_reaction_N','torque_Nm','C_mm',
    'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','B_registered_rms_mm')


def write_json(file,data):
    def scalar(x):
        if isinstance(x,np.generic):return x.item()
        raise TypeError(type(x).__name__)
    file.write_text(json.dumps(data,indent=2,default=scalar,allow_nan=False)+'\n')


def moments(a,b):
    """Combine centered first/second moments before applying the Kabsch rotation to the joined orbit."""
    x,y=registered.restored(a),registered.restored(b)
    require(x.weight>0 and y.weight>0 and x.blocks==y.blocks==556,'Incomplete material registration')
    z=registered.new_moments()
    total=x.weight+y.weight
    harmonic=x.weight*y.weight/total
    db=y.mean_b-x.mean_b
    dd=y.mean_delta-x.mean_delta
    z.weight=.5*total;z.blocks=x.blocks+y.blocks
    z.mean_b=x.mean_b+y.weight/total*db
    z.mean_delta=x.mean_delta+y.weight/total*dd
    z.bb=.5*(x.bb+y.bb+harmonic*np.outer(db,db))
    z.bd=.5*(x.bd+y.bd+harmonic*np.outer(db,dd))
    z.dd=.5*(x.dd+y.dd+harmonic*float(dd@dd))
    return z.result()


def observed(d):
    em,eb=map(float,d['energy'])
    mid,ex,inside=map(float,d['peak'])
    return dict(total_J=em+eb,membrane_J=em,bending_J=eb,quadrature_mid_abs=mid,
        quadrature_exterior_abs=ex,quadrature_interior_abs=inside,maximum_surface_abs=max(ex,inside),
        min_area_ratio=float(d['area'][0]),**registered.restored(d['moments'][0]).result())


def joined(lo,hi):
    v=observed(lo);w=observed(hi)
    for k in ('total_J','membrane_J','bending_J'):v[k]=.5*(v[k]+w[k])
    for k in ('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'):
        v[k]=max(v[k],w[k])
    v['min_area_ratio']=min(v['min_area_ratio'],w['min_area_ratio'])
    v.update(moments(lo['moments'][0],hi['moments'][0]))
    return dict(observables=v,gradient=.5*(lo['gradient']+hi['gradient']))


def read_raw(root,folder,contract,ncoef):
    cur=json.loads((root/folder/'cursor.json').read_bytes())
    require(cur['contract']==contract and cur['blocks']==556 and cur['file']=='source_block_556.npz',
            'Wrong terminal source prefix')
    file=root/folder/cur['file']
    require(radial.sha(file)==cur['sha256'],'Source accumulator member changed')
    with np.load(file,allow_pickle=False) as z:
        shapes={'energy':(2,),'peak':(3,),'area':(1,),'moments':(1,27),'gradient':(ncoef,)}
        out={k:z[k] for k in shapes}
    require(all(out[k].shape==shape and np.isfinite(out[k]).all() for k,shape in shapes.items())
            and np.all(out['energy']>=0) and np.all(out['peak']>=0) and out['area'][0]>0,
            'Invalid complete source measurement')
    return out,cur


def restore(a,sig,tmp):
    if not a.resume:return
    run,att,case,_,_=a.resume.split('/')
    manifest=json.loads((a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json').read_bytes())
    require(manifest['script_sha256']==radial.sha(Path(__file__)),'Different angular readback implementation')
    need=['angular_source.json']+[k for k in manifest['outputs'] if k.startswith('odd128/') and
            (k.endswith('/cursor.json') or k.endswith('/first_block_validation.json'))]
    root,_=fetch(a,a.resume,need,tmp)
    require(json.loads((root/'angular_source.json').read_bytes())['contract']==sig,'Different readback request')
    more=[str(Path(n).parent/json.loads((root/n).read_bytes())['file']) for n in need if n.endswith('/cursor.json')]
    if more:fetch(a,a.resume,more,tmp)
    for n in need+more:
        target=a.out/n;target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/n,target)


def original(a,p,model,rule,tmp):
    source=p['parent']
    run,att,case,_,_=source['producer'].split('/')
    mf_file=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(mf_file)==source['manifest_sha256'],'Different path producer')
    mf=json.loads(mf_file.read_bytes());locks=mf['outputs']
    require(mf['solver_step']=='success' and mf['source_sha']==source['revision'] and mf['case']==case and
            mf['script_sha256']==source['entry_sha256'],'Different physical path computation')
    take=lambda n:fetch(a,source['producer'],sorted(set(n)),tmp)[0]
    root=take(['source.json','path_summary.json'])
    meta=json.loads((root/'source.json').read_bytes());summary=json.loads((root/'path_summary.json').read_bytes())
    require(radial.sha(root/'source.json')==source['source_sha256'] and radial.sha(root/'path_summary.json')==source['summary_sha256']
        and meta['parameter_sha256']==p['physical_plan_sha256'] and summary['contract']==meta['contract'] and
        meta['native_grid']==[48,128],'Wrong path contract or material ring')
    names=sorted(k for k,v in summary['states'].items() if v['chain_source_qualified'])
    require(names==sorted(p['point_receipts']) and len(names)==p['expected_measured_fields'] and names,'Different registered path station inventory')
    targets={n:summary['states'][n] for n in names};stage='G5_corrected'
    take([t['result'] for t in targets.values()]+['points/'+n+'/progress.json' for n in names])
    exact=signature(dict(contract=meta['contract'],rule=rule.meta,geometry=meta['source_layout']))
    old={}
    files=[]
    for label,t in targets.items():
        file=root/t['result'];d=json.loads(file.read_bytes());pr=json.loads((root/'points'/label/'progress.json').read_bytes())
        f=t['field']
        require(radial.sha(file)==t['result_sha256']==p['point_receipts'][label] and label==d['label'] and d['n_coeff']==model.size==2985 and
            d['contract']==meta['contract'] and d['node_contract']==pr['contract'] and d['field']==pr['field']==f and
            d['source_stationarity_both'] and d['G5_source_blocks']==556 and d['chain_source_qualified'] and
            d['control']['target_mm'] is not None and d['scale']==model.scale and
            max(abs(model.grid.q[model.rings]-d['material_ring_q']))<1e-12 and
            abs(d['C0_mm']-model.natural_C)<1e-9,'Changed signed physical field, material control or history')
        bank=signature(dict(layout=exact,x=f['x_sha256'],h=d['h_mm']))
        folder=Path(stage)/bank
        members=[f['member'],pr['sample_witness']['file'],str(folder/'cursor.json'),str(folder/'source_block_556.npz')]
        require(all(n in locks for n in members) and locks[f['member']]['sha256']==f['npz_sha256'] and
            locks[pr['sample_witness']['file']]['sha256']==pr['sample_witness']['sha256'],
            'Original G5 physical coordinates or field-bank membership do not match the registered rule')
        files.extend(members)
        old[label]=(d,pr,bank,folder,file)
    take(files)
    result={}
    for label,(d,pr,bank,folder,file) in old.items():
        f=d['field'];x=path.nested.checked_x(root/f['member'],f['x_sha256'],d['node_contract'])
        path.corrector.verify_witness(SimpleNamespace(out=root),pr,model,d['control'],x)
        raw,cursor=read_raw(root,folder,bank,model.size)
        o=observed(raw)
        for k,v in o.items():
            require(abs(v-d['G5'][k])<=max(2e-12,abs(v)*2e-9),'Original G5 positive-source readback changed '+k)
        result[label]=dict(x=x,h=d['h_mm'],row=d['control'],d=d,even=raw,
            even_contract=bank,even_cursor=locks[str(folder/'cursor.json')]['sha256'],
            even_npz_sha256=cursor['sha256'],witness=max(pr['resume_six_jet_relative']))
    return result,meta


def run(a,p,tmp):
    starter=path.geom.load_signed(a.base,p['physical_plan'],p['physical_plan_sha256'])
    anchor=path.geom.load_signed(a.base,starter['original_anchor_plan'],starter['original_anchor_plan_sha256'])
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Changed angular or physical input implementation')
    _,_,model,basis=path.geom.hierarchy(a,anchor)
    current=[radial.RadialRule(model._geom,*q) for q in radial.RULES]
    numeric,outline=path.previous.axes(model,basis,current)
    source_axis=path.geom.load_signed(a.base,p['G5_coordinates'],p['G5_coordinates_sha256'])
    rule,rule_receipt=polynomial(current[1],model._geom,source_axis['axes'])
    odd=half.half_rule(rule)
    jobs,old=original(a,p,model,rule,tmp)
    hs=sorted(c['h_mm'] for c in anchor['cases'])
    require(set(v['h'] for v in jobs.values())<=set(hs) and
            old['physical_rules']==outline,'Different body or radial Gauss partition')
    sig=signature(dict(request=a.plan_sha,solver=radial.sha(Path(__file__)),signed_G5=rule.meta,
        signed_fields={n:v['d']['field']['x_sha256'] for n,v in jobs.items()}))
    restore(a,sig,tmp)
    write_json(a.out/'angular_source.json',dict(contract=sig,request_sha256=a.plan_sha,parent=p['parent'],
        source_rule=rule_receipt,even_rule=rule.meta,odd_rule=odd.meta,
        first_variation_at_same_field=True,original_even_source_blocks_reintegrated=0))
    q3=radial.SplitQuadrature(model,current[0],False)
    cm,cb,metric=path.inputs.saved_metric(a,starter,starter['original_anchor_plan_sha256'],model,q3,numeric,outline,hs,tmp)
    high=fields.physical(a,a.out/'odd128',model,odd,sig,jobs)
    rows=[]
    for h in sorted({v['h'] for v in jobs.values()}):
        shell,solver,lower=path.shared.make_solvers(model,h,cm,cb)
        for label,v in jobs.items():
            if v['h']!=h:continue
            one=high[label]
            halfraw,ptr=read_raw(a.out,Path('odd128')/one['accumulator'],one['accumulator'],model.size)
            ev=v['even'];mix=joined(ev,halfraw)
            before,ok0=path.shared.row_status(shell,lower,solver,v,v['x'],dict(observables=observed(ev),gradient=ev['gradient']))
            after,ok1=path.shared.row_status(shell,lower,solver,v,v['x'],mix)
            original_obs=v['d']['G5']
            for k in ('C_reaction_N','torque_Nm','C_mm','S_mm'):
                require(abs(before[k]-original_obs[k])<=max(1e-9,abs(original_obs[k])*2e-7),
                    'Same-field original reaction or control did not replay '+k)
            row=dict(point=label,h_mm=h,alpha_deg=v['d']['degree'],index=v['d']['index'],x_sha256=v['d']['field']['x_sha256'],
                original_point_sha256=p['point_receipts'][label],six_jet_relative=v['witness'],even_accumulator_sha256=v['even_npz_sha256'],
                odd_accumulator_sha256=ptr['sha256'],combined_gradient_sha256=radial.digest(mix['gradient']),
                original_signed_stationary=v['d']['source_stationarity_both'],even_replay_stationary=ok0,combined_stationary=ok1,
                even_full_grad_inf=before['projected_inf'],combined_full_grad_inf=after['projected_inf'],
                even_retained_grad_inf=before['old_L1_reference_projected_inf'],combined_retained_grad_inf=after['old_L1_reference_projected_inf'])
            for k in METRICS:
                u,w=before[k],after[k];delta=abs(w-u);fraction=delta/abs(w) if w else None
                row[k+'_128']=u;row[k+'_256']=w;row[k+'_absdiff']=delta;row[k+'_relative_to_256']=fraction
            rows.append(row)
    require(len(rows)==len(jobs),'A registered material read is missing')
    f=a.out/'angular_path_fields.csv'
    with f.open('w',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    report={}
    for k in METRICS:
        rel=[r[k+'_relative_to_256'] for r in rows]
        nonzero=[v for v in rel if v is not None]
        report[k]=dict(fine_nonzero=len(nonzero),passed_2pct=sum(v<=.02 for v in nonzero),
            maximum_relative_to_abs_256=max(nonzero,default=None),zero_denominator_absolute_differences=[
                dict(label=r['point'],absolute=r[k+'_absdiff']) for r in rows if r[k+'_relative_to_256'] is None])
    write_json(a.out/'angular_path_summary.json',dict(contract=sig,points=len(rows),passing_combined_stationarity=sum(bool(r['combined_stationary']) for r in rows),
        numerical_comparisons=report,fields_csv_sha256=radial.sha(f),source_natural_coordinate_metric=metric,
        new_equilibria=0,new_deformed_hessians=0,radial_displacement_space_convergence_measured=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for arg in ('cache','grid-dir','out','plan'):parser.add_argument('--'+arg,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True);parser.add_argument('--resume')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=parser.parse_args()
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0,'Different readback parameters')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as d:run(a,json.loads(a.plan.read_bytes()),Path(d))
    except TimeoutError as e:write_json(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        write_json(a.out/'incomplete.json',dict(status='failed',exception=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':main()
