"""Continue the returned K41 fixed-amplitude source equilibrium in its nested K49 trial space."""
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

PARENT='47054153314/1/source-H060-full90-K33-to-K41/15694886655/19e345ed05d3eedec2c732184f1a4758629560979d8645d49e44b8bcffd879e2'
COEFFICIENTS='e1cbc0cfc8d6e98f1678f0c286fe42967b9b6c765a992ebbab561c04e024e3f0'
RESULT='full90_K49_equilibrium.json'


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def recover(a,tmp,contract):
    if not a.resume:
        return None
    run,attempt,case,_,_=a.resume.split('/')
    source=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    manifest=json.loads(source.read_bytes())
    require(manifest['script_sha256']==v1.sha(Path(__file__)) and manifest['case']=='source-H060-full90-K41-to-K49',
            'This is not an earlier K49 calculation made by this entry')
    names=[p for p in [RESULT,'K49_progress.json','states/K49_corrected.npz'] if p in manifest['outputs']]
    if 'K49_progress.json' in names:
        pointer=json.loads((source.parent/'output/K49_progress.json').read_bytes())
        require(v1.sha(source.parent/'output/K49_progress.json')==manifest['outputs']['K49_progress.json']['sha256']
                and pointer['state_name']==f"K49_step{int(pointer['iteration']):03d}.npz",'Unknown partial step')
        names.append('states/'+pointer['state_name'])
    root,proof=spectra.fetch_members(a,a.resume,names,tmp)
    result=None
    if RESULT in names:
        result=json.loads((root/RESULT).read_bytes())
        require(result['contract_sha256']==contract,'Different parent or fixed material controls')
    if 'K49_progress.json' in names:
        require(pointer['contract']==contract and v1.sha(root/'states'/pointer['state_name'])==pointer['checkpoint_sha256'],
                'Invalid K49 partial coefficient checkpoint')
        nested.checked_x(root/'states'/pointer['state_name'],pointer['x_sha256'],contract)
    if result and (result.get('complete') or result.get('status')=='checking_G5'):
        state=root/'states/K49_corrected.npz'
        require(v1.sha(state)==result['checkpoint_sha256'],'Unverified final G3 coefficient file')
        nested.checked_x(state,result['x_sha256'],contract)
    for name in names:
        dst=a.out/name
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/name,dst)
    v1.save(a.out/'K49_recovery.json',proof)
    return result


def run(a,tmp):
    state='states/K41_corrected.npz'
    result41='full90_K41_equilibrium.json'
    root,proof=spectra.fetch_members(a,PARENT,[result41,state],tmp)
    require(proof['receipt_sha256']=='e71d9394626b72a6aec4fc6a0dcf744f220ce4b0efdf193109f8cfc168baf097'
            and proof['members'][result41]=='f378e1dee070c216c0d86b991434699fef38d605a573b0fe9d7cfbe31a0ccc8d'
            and proof['members'][state]=='2dd45f937702774d4804ef8ee4abcafda93fd8c3b65026bddbdfc84de0b1a4b6',
            'Unexpected K41 producer')
    r=json.loads((root/result41).read_bytes())
    parent=r['level']
    require(r['complete'] and r['status']=='evaluated' and parent['K']==41 and parent['M']==5
            and parent['radial_pass'] and v2.material_gates(parent) and parent['x_sha256']==COEFFICIENTS
            and parent['checkpoint_sha256']==proof['members'][state],'Previous K41 field is not qualified')
    x=nested.checked_x(root/state,COEFFICIENTS,parent['contract_sha256'])
    for name,value in r['inputs']['source_files'].items():
        require(v1.sha(Path(__file__).with_name(name))==value,'Different source operator '+name)
    a.case='full90'
    doc,row,_,source,physical=v1.signed_source(a,tmp)
    require(source==r['inputs']['source'] and physical['input_sha256']==r['inputs']['inputs'],'Changed original material model')
    base=nested.make_shell(a,doc,17)
    base._geom=v1.Q151Geometry.from_cache(a.cache)
    old=nested.nested_shell(base,41)
    new=nested.nested_shell(old,49)
    y,transfer=nested.transfer(old,new,x,row)
    require(transfer['old_x_sha256']==COEFFICIENTS and new.size==1632,'Incorrect K41 to K49 nested transfer')
    del old,base
    gc.collect()
    rules=[v1.RadialRule(new._geom,*spec) for spec in v1.RULES]
    require([g.meta for g in rules]==r['inputs']['rules'] and new.grid.q[new.rings].tolist()==r['inputs']['ring_q'],
            'Different source integration or rings')
    solver=v1.PathSolver(new,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    new._reference=None
    new.s._last=None
    sig=nested.signature(dict(producer=proof,embedding=transfer['embed_x_sha256'],source=r['inputs'],K=49,
                              solver_sha256=v1.sha(Path(__file__))))
    filename=a.out/RESULT
    last=recover(a,tmp,sig) or {}
    if last.get('complete'):
        return
    result=dict(schema='q151-source-full90-K41-to-K49-v1',producer=proof,inputs=r['inputs'],parent=parent,
        exact_embedding=transfer,contract_sha256=sig,status='starting_G3',complete=False,
        full_displacement_space_converged=False)
    if last.get('status')=='checking_G5':
        state=a.out/'states/K49_corrected.npz'
        z=nested.checked_x(state,last['x_sha256'],sig)
        lo,history,conditioning=(last[k] for k in ('coarse','history','compact_preconditioner_range'))
    else:
        v1.save(filename,result)
        coarse=v1.SplitQuadrature(new,rules[0],not a.stream)
        z,history,state,conditioning=nested.relax(a,new,solver,coarse,row,y,49,sig)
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
    level=dict(K=49,M=5,n_coeff=new.size,tangent_dimension=solver.control(90.,True)[6].shape[1],
        parent_x_sha256=COEFFICIENTS,x_sha256=v1.digest(z),contract_sha256=sig,checkpoint_sha256=v1.sha(state),
        coarse=lo,fine=hi,adjacent_2pct=diffs,all_six_quadrature_metrics_2pct=passed,
        compact_preconditioner_range=conditioning,history=history)
    level['radial_pass']=v2.material_gates(level) and passed is True
    spatial=nested.reduced_comparison(parent,level)
    result.update(level=level,space_comparison=spatial,complete=True,status='evaluated',
        adjacent_energy_strain_reaction_passed=bool(level['radial_pass'] and spatial['all_six_pass'] is True
            and spatial['C_reaction_N']['passes_fine_2pct'] is True),
        scope='Fixed alpha=90 full amplitude, nested K41/K49, fixed M=5. Full Hessians, angular displacement order and pointwise strain extrema have separate qualification.')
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
