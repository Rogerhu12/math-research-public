"""Continue the returned K33 fixed-amplitude source equilibrium in its nested K41 trial space."""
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

PARENT='47049154422/1/source-H060-full90-K25-to-K33/15691133438/f1f0a32b0057e2099d986e9f32b3e83b9f5635dd92d2a91c484c6f158eb8e7dd'
COEFFICIENTS='8de1c937bbd46f2353ef737b1e571de494b27687feb805cb8d1702da171560ec'
RESULT='full90_K41_equilibrium.json'


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def recover(a,tmp,contract):
    if not a.resume:
        return None
    run,attempt,case,_,_=a.resume.split('/')
    source=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    manifest=json.loads(source.read_bytes())
    require(manifest['script_sha256']==v1.sha(Path(__file__)) and manifest['case']=='source-H060-full90-K33-to-K41',
            'This is not an earlier K41 calculation made by this entry')
    names=[p for p in [RESULT,'K41_progress.json','states/K41_corrected.npz'] if p in manifest['outputs']]
    if 'K41_progress.json' in names:
        pointer=json.loads((source.parent/'output/K41_progress.json').read_bytes())
        require(v1.sha(source.parent/'output/K41_progress.json')==manifest['outputs']['K41_progress.json']['sha256']
                and pointer['state_name']==f"K41_step{int(pointer['iteration']):03d}.npz",'Unknown partial step')
        names.append('states/'+pointer['state_name'])
    root,proof=spectra.fetch_members(a,a.resume,names,tmp)
    result=None
    if RESULT in names:
        result=json.loads((root/RESULT).read_bytes())
        require(result['contract_sha256']==contract,'Different parent or fixed material controls')
    if 'K41_progress.json' in names:
        require(pointer['contract']==contract and v1.sha(root/'states'/pointer['state_name'])==pointer['checkpoint_sha256'],
                'Invalid K41 partial coefficient checkpoint')
        nested.checked_x(root/'states'/pointer['state_name'],pointer['x_sha256'],contract)
    if result and (result.get('complete') or result.get('status')=='checking_G5'):
        state=root/'states/K41_corrected.npz'
        require(v1.sha(state)==result['checkpoint_sha256'],'Unverified final G3 coefficient file')
        nested.checked_x(state,result['x_sha256'],contract)
    for name in names:
        dst=a.out/name
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/name,dst)
    v1.save(a.out/'K41_recovery.json',proof)
    return result


def run(a,tmp):
    state='states/K33_corrected.npz'
    result33='full90_K33_equilibrium.json'
    root,proof=spectra.fetch_members(a,PARENT,[result33,state],tmp)
    require(proof['receipt_sha256']=='5aa01def120f077f9872b42080f5a9c04a544630cfdcf586fefc423be03953d6'
            and proof['members'][result33]=='ff3a1699050a21981320bea411dd482f0668df4d5ad8b0f444d194e93a979c25'
            and proof['members'][state]=='76f7de1043b7cbd6d06e56116479d89d0b7087801fac432b90473555a4469b7a',
            'Unexpected K33 producer')
    r=json.loads((root/result33).read_bytes())
    parent=r['level']
    require(r['complete'] and r['status']=='evaluated' and parent['K']==33 and parent['M']==5
            and parent['radial_pass'] and v2.material_gates(parent) and parent['x_sha256']==COEFFICIENTS
            and parent['checkpoint_sha256']==proof['members'][state],'Previous K33 field is not qualified')
    x=nested.checked_x(root/state,COEFFICIENTS,parent['contract_sha256'])
    for name,value in r['inputs']['source_files'].items():
        require(v1.sha(Path(__file__).with_name(name))==value,'Different source operator '+name)
    a.case='full90'
    doc,row,_,source,physical=v1.signed_source(a,tmp)
    require(source==r['inputs']['source'] and physical['input_sha256']==r['inputs']['inputs'],'Changed original material model')
    base=nested.make_shell(a,doc,17)
    base._geom=v1.Q151Geometry.from_cache(a.cache)
    old=nested.nested_shell(base,33)
    new=nested.nested_shell(old,41)
    y,transfer=nested.transfer(old,new,x,row)
    require(transfer['old_x_sha256']==COEFFICIENTS and new.size==1368,'Incorrect K33 to K41 nested transfer')
    del old,base
    gc.collect()
    rules=[v1.RadialRule(new._geom,*spec) for spec in v1.RULES]
    require([g.meta for g in rules]==r['inputs']['rules'] and new.grid.q[new.rings].tolist()==r['inputs']['ring_q'],
            'Different source integration or rings')
    solver=v1.PathSolver(new,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    new._reference=None
    new.s._last=None
    sig=nested.signature(dict(producer=proof,embedding=transfer['embed_x_sha256'],source=r['inputs'],K=41,
                              solver_sha256=v1.sha(Path(__file__))))
    filename=a.out/RESULT
    last=recover(a,tmp,sig) or {}
    if last.get('complete'):
        return
    result=dict(schema='q151-source-full90-K33-to-K41-v1',producer=proof,inputs=r['inputs'],parent=parent,
        exact_embedding=transfer,contract_sha256=sig,status='starting_G3',complete=False,
        full_displacement_space_converged=False)
    if last.get('status')=='checking_G5':
        state=a.out/'states/K41_corrected.npz'
        z=nested.checked_x(state,last['x_sha256'],sig)
        lo,history,conditioning=(last[k] for k in ('coarse','history','compact_preconditioner_range'))
    else:
        v1.save(filename,result)
        coarse=v1.SplitQuadrature(new,rules[0],not a.stream)
        z,history,state,conditioning=nested.relax(a,new,solver,coarse,row,y,41,sig)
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
    level=dict(K=41,M=5,n_coeff=new.size,tangent_dimension=solver.control(90.,True)[6].shape[1],
        parent_x_sha256=COEFFICIENTS,x_sha256=v1.digest(z),contract_sha256=sig,checkpoint_sha256=v1.sha(state),
        coarse=lo,fine=hi,adjacent_2pct=diffs,all_six_quadrature_metrics_2pct=passed,
        compact_preconditioner_range=conditioning,history=history)
    level['radial_pass']=v2.material_gates(level) and passed is True
    spatial=nested.reduced_comparison(parent,level)
    result.update(level=level,space_comparison=spatial,complete=True,status='evaluated',
        adjacent_energy_strain_reaction_passed=bool(level['radial_pass'] and spatial['all_six_pass'] is True
            and spatial['C_reaction_N']['passes_fine_2pct'] is True),
        scope='Fixed alpha=90 full amplitude, nested K33/K41, fixed M=5. Full Hessians, angular displacement order and pointwise strain extrema have separate qualification.')
    v1.save(filename,result)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--archive',type=Path)
    parser.add_argument('--max-steps',type=int,default=50)
    parser.add_argument('--stream',action='store_true')
    parser.add_argument('--resume',help='Prior K41 run/attempt/case/artifact/SHA-256')
    a=parser.parse_args()
    if a.max_steps<=0:
        parser.error('Positive iteration budget required')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temporary:
        run(a,Path(temporary))


if __name__=='__main__':
    main()
