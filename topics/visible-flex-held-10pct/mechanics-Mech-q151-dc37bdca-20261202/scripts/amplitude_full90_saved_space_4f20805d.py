"""Continue an authenticated H060 full-amplitude source equilibrium in one larger nested K."""
import argparse
import gc
import json
from pathlib import Path
import shutil
import tempfile
from types import SimpleNamespace

import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2



def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def recover(a,tmp,contract):
    if not a.resume:
        return None
    run,attempt,case,_,_=a.resume.split('/')
    source=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    manifest=json.loads(source.read_bytes())
    require(manifest['script_sha256']==v1.sha(Path(__file__)) and manifest['case']==f'source-H060-full90-K{a.parent_K}-to-K{a.K}',
            'This is not an earlier matching source calculation made by this entry')
    names=[p for p in [a.result_name,f'K{a.K}_progress.json',f'states/K{a.K}_corrected.npz'] if p in manifest['outputs']]
    if f'K{a.K}_progress.json' in names:
        pointer=json.loads((source.parent/f'output/K{a.K}_progress.json').read_bytes())
        require(v1.sha(source.parent/f'output/K{a.K}_progress.json')==manifest['outputs'][f'K{a.K}_progress.json']['sha256']
                and pointer['state_name']==f"K{a.K}_step{int(pointer['iteration']):03d}.npz",'Unknown partial step')
        names.append('states/'+pointer['state_name'])
    root,proof=spectra.fetch_members(a,a.resume,names,tmp)
    result=None
    if a.result_name in names:
        result=json.loads((root/a.result_name).read_bytes())
        require(result['contract_sha256']==contract,'Different parent or fixed material controls')
    if f'K{a.K}_progress.json' in names:
        require(pointer['contract']==contract and v1.sha(root/'states'/pointer['state_name'])==pointer['checkpoint_sha256'],
                'Invalid partial coefficient checkpoint')
        nested.checked_x(root/'states'/pointer['state_name'],pointer['x_sha256'],contract)
    if result and (result.get('complete') or result.get('status')=='checking_G5'):
        state=root/f'states/K{a.K}_corrected.npz'
        require(v1.sha(state)==result['checkpoint_sha256'],'Unverified final G3 coefficient file')
        nested.checked_x(state,result['x_sha256'],contract)
    for name in names:
        dst=a.out/name
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/name,dst)
    v1.save(a.out/f'K{a.K}_recovery.json',proof)
    return result


def run(a,tmp):
    state=f'states/K{a.parent_K}_corrected.npz'
    parent_doc=f'full90_K{a.parent_K}_equilibrium.json'
    root,proof=spectra.fetch_members(a,a.producer,[parent_doc,state],tmp)
    require(proof['receipt_sha256']==a.receipt_sha
            and proof['members'][parent_doc]==a.document_sha
            and proof['members'][state]==a.npz_sha,
            'Unexpected signed source producer')
    r=json.loads((root/parent_doc).read_bytes())
    parent=r['level']
    require(r['complete'] and r['status']=='evaluated' and parent['K']==a.parent_K and parent['M']==5
            and parent['radial_pass'] and v2.material_gates(parent) and parent['x_sha256']==a.field_sha
            and parent['checkpoint_sha256']==proof['members'][state],'Previous coefficient field is not qualified')
    x=nested.checked_x(root/state,a.field_sha,parent['contract_sha256'])
    for name,value in r['inputs']['source_files'].items():
        require(v1.sha(Path(__file__).with_name(name))==value,'Different source operator '+name)
    a.case='full90'
    doc,row,_,source,physical=v1.signed_source(a,tmp)
    require(source==r['inputs']['source'] and physical['input_sha256']==r['inputs']['inputs'],'Changed original material model')
    base=nested.make_shell(a,doc,17)
    base._geom=v1.Q151Geometry.from_cache(a.cache)
    old=nested.nested_shell(base,a.parent_K)
    new=nested.nested_shell(old,a.K)
    y,transfer=nested.transfer(old,new,x,row)
    require(transfer['old_x_sha256']==a.field_sha and new.size==33*a.K+15,'Incorrect source-space nested transfer')
    del old,base
    gc.collect()
    rules=[v1.RadialRule(new._geom,*spec) for spec in v1.RULES]
    require([g.meta for g in rules]==r['inputs']['rules'] and new.grid.q[new.rings].tolist()==r['inputs']['ring_q'],
            'Different source integration or rings')
    solver=v1.PathSolver(new,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    new._reference=None
    new.s._last=None
    sig=nested.signature(dict(producer=proof,embedding=transfer['embed_x_sha256'],source=r['inputs'],K=a.K,
                              solver_sha256=v1.sha(Path(__file__))))
    filename=a.out/a.result_name
    last=recover(a,tmp,sig) or {}
    if last.get('complete'):
        return
    result=dict(schema='q151-source-full90-saved-K-refinement-v1',producer=proof,inputs=r['inputs'],parent=parent,
        exact_embedding=transfer,contract_sha256=sig,status='starting_G3',complete=False,
        full_displacement_space_converged=False)
    if last.get('status')=='checking_G5':
        state=a.out/f'states/K{a.K}_corrected.npz'
        z=nested.checked_x(state,last['x_sha256'],sig)
        lo,history,conditioning=(last[k] for k in ('coarse','history','compact_preconditioner_range'))
    else:
        v1.save(filename,result)
        coarse=v1.SplitQuadrature(new,rules[0],not a.stream)
        z,history,state,conditioning=nested.relax(a,new,solver,coarse,row,y,a.K,sig)
        lo,g,_=coarse.evaluate(z)
        lo.update(v1.assess(new,solver,row,z,g))
        del coarse
        gc.collect()
    result.update(status='checking_G5',x_sha256=v1.digest(z),checkpoint_sha256=v1.sha(state),coarse=lo,
                  history=history,compact_preconditioner_range=conditioning)
    v1.save(filename,result)
    hi,g,_=v1.SplitQuadrature(new,rules[1],False).evaluate(z)
    hi.update(v1.assess(new,solver,row,z,g))
    diffs,passed=v2.compare_metrics(lo,hi)
    level=dict(K=a.K,M=5,n_coeff=new.size,tangent_dimension=solver.control(90.,True)[6].shape[1],
        parent_x_sha256=a.field_sha,x_sha256=v1.digest(z),contract_sha256=sig,checkpoint_sha256=v1.sha(state),
        coarse=lo,fine=hi,adjacent_2pct=diffs,all_six_quadrature_metrics_2pct=passed,
        compact_preconditioner_range=conditioning,history=history)
    level['radial_pass']=v2.material_gates(level) and passed is True
    spatial=nested.reduced_comparison(parent,level)
    def primary(a,b):
        keys=('membrane_J','bending_J','total_J','quadrature_mid_abs','C_reaction_N')
        values={name:(a[name],b[name]) for name in keys}
        values['maximum_surface_abs']=(max(a['quadrature_exterior_abs'],a['quadrature_interior_abs']),
                                       max(b['quadrature_exterior_abs'],b['quadrature_interior_abs']))
        return {name:dict(coarse=x,fine=y,absolute_difference=abs(x-y),
                    relative_to_abs_fine=abs(x-y)/abs(y) if y else None,
                    passes_fine_2pct=bool(abs(x-y)<=.02*abs(y)) if y else None)
                for name,(x,y) in values.items()}
    result['primary_compared_on_fixed_section']=primary(parent['fine'],hi)
    result['primary_compared_across_radial_rules']=primary(lo,hi)
    result['primary_spatial_numerical_pass']=bool(level['radial_pass'] and all(
        row['passes_fine_2pct'] is True for row in result['primary_compared_on_fixed_section'].values()))
    result.update(level=level,space_comparison=spatial,complete=True,status='evaluated',
        adjacent_energy_strain_reaction_passed=bool(level['radial_pass'] and spatial['all_six_pass'] is True
            and spatial['C_reaction_N']['passes_fine_2pct'] is True),
        scope='Fixed alpha=90 full amplitude, one adjacent nested-K step, fixed M=5. Full Hessians, angular displacement order and pointwise strain extrema have separate qualification.')
    v1.save(filename,result)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--archive',type=Path)
    parser.add_argument('--max-steps',type=int,default=50)
    parser.add_argument('--stream',action='store_true')
    parser.add_argument('--resume',help='Prior K49 run/attempt/case/artifact/SHA-256')
    parser.add_argument('--parent-K',type=int,required=True)
    parser.add_argument('--K',type=int,required=True)
    for name in ('producer','receipt-sha','document-sha','npz-sha','field-sha'):
        parser.add_argument('--'+name,required=True)
    a=parser.parse_args()
    if not a.K>a.parent_K>=25 or any(len(x)!=64 for x in (a.receipt_sha,a.document_sha,a.npz_sha,a.field_sha)):
        parser.error('Expected nested K and signed numerical source hashes')
    a.result_name=f'full90_K{a.K}_equilibrium.json'
    if a.max_steps<=0:
        parser.error('Positive iteration budget required')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temporary:
        run(a,Path(temporary))


if __name__=='__main__':
    main()
