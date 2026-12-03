"""Continue authenticated q151 numerical fields returned by production batches 14 and 15."""
import argparse
import gc
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2
from fold_source_center_4f20805d import PLANS,SCHEMA,trusted_parent
from fold_source_checkpoint_4f20805d import load_state


SPACE='47024586442/1/source-H060-full90-native-seed-K21-K25/15690975048/db8abccf2d10fa1b76b17165cc451292c42c4b3ed7da165eeed6e599b8fd3b22'
FOLD='47036070638/1/fold-source-a90-K25-G3-center/15690587643/c2b4ddab27c9660e8de52dbbf93d9a25dceb1b8a6321f247973b27f6c8041ffd'
PARENT='abcd611456b015aa0e0439eb629cacf8cfe69b713b8b6bb6f859669a4e5b5bf2'
K25='796ae8a841e781fc26ecd46d752d57a2b5e0edea9f86f50be395a7555408c40c'
SPACE_DOC='fc0e88d8a69e6e25af3449852d77459c4bb9824ad6fef227125d1e1501afb12b'
SPACE_RECEIPT='774b94f32867939047f5cdb1dd38c6b679c050373941063deeaa25e6f29c7232'
SPECTRA_SHA='75a6d0e026e9fcc6a0fd2ea9482570d5110fa5d49679751d07129eaeef2d65b5'


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def previous(a,tmp):
    if not a.resume:
        return None
    staged,identity=spectra.fetch_members(a,a.resume,[],tmp)
    run,attempt,case,num,_=a.resume.split('/')
    receipt=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
    require(receipt['script_sha256']==v1.sha(Path(__file__)) and receipt['job']['args'][receipt['job']['args'].index('--task')+1]==a.task,
            'Previous numerical artifact has a different calculation or solver')
    return staged/num,receipt['outputs'],identity


def member(prior,name):
    root,outputs,_=prior
    path=(root/name).resolve()
    require(path.is_relative_to(root.resolve()) and path.is_file() and
            v1.sha(path)==outputs[name]['sha256'] and path.stat().st_size==outputs[name]['bytes'],
            'Unverified prior numerical member: '+name)
    return path


def copy_member(prior,name,out):
    dest=out/name
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(member(prior,name),dest)
    return dest


def fold_g5(a,tmp):
    name='states/'+PARENT+'.npz'
    folder,proof=spectra.fetch_members(a,FOLD,['progress.json',name],tmp)
    require(proof['receipt_sha256']=='1a396710fde2401afe338cc6f9ec29d5eb8e6b93c7bbb9616ecdadef13eb4ee8'
            and proof['members']['progress.json']=='fbfd1318949968064329a4db26a8e1b9abd3669825e15227e7ab23582dba12a2',
            'Wrong G3 producer manifest or progress')
    signed=json.loads((folder/'progress.json').read_bytes())
    x,m,_=load_state(folder/name,PARENT,SCHEMA,PLANS[90][1])
    trusted_parent(m)
    require(m['K']==25 and m['order']==3 and m['mode']=='fold' and signed['checkpoint_file']==name
            and signed['x_sha256']==m['x_sha256']=='4d6d60b56e05ae36652b84e134d6a087d7579de1b2cd80b9ea2d0e5142334316'
            and signed['checkpoint_sha256']==PARENT and signed['h_mm']==m['h_mm'] and signed['C_mm']==m['C_mm'],
            'Wrong solved center state')
    v1.save(a.out/'actual_G3_parent.json',dict(producer=proof,state_sha256=PARENT,x_sha256=v1.digest(x),
                                               h_mm=m['h_mm'],C_mm=m['C_mm'],order=3))
    script=Path(__file__).with_name('fold_source_center_4f20805d.py')
    require(v1.sha(script)==m['source_sha256'][script.name],'Authenticated fold operator changed')
    start,checksum=folder/name,PARENT
    extras=[]
    prior=previous(a,tmp)
    if prior:
        progress=json.loads(member(prior,'progress.json').read_bytes())
        prior_g3=json.loads(member(prior,'actual_G3_parent.json').read_bytes())
        require(prior_g3['state_sha256']==PARENT and progress['K']==25 and progress['order']==5 and
                progress['mode']=='fold' and progress['source_sha256']==m['source_sha256'],'Wrong prior G5 request')
        checksum=progress['checkpoint_sha256']
        state_name='states/'+checksum+'.npz'
        require(progress['checkpoint_file']==state_name,'Unexpected G5 progress pointer')
        start=member(prior,state_name)
        _,restored,_=load_state(start,checksum,SCHEMA,PLANS[90][1])
        require(restored['x_sha256']==progress['x_sha256'],'G5 numerical field differs')
        v1.save(a.out/'resumed_G5.json',dict(prior=prior[2],checkpoint_sha256=checksum,status=restored['status']))
        if restored['status']=='solved':
            trusted_parent(restored)
            copy_member(prior,state_name,a.out)
            copy_member(prior,'progress.json',a.out)
            return
        require(restored['status'] in ('assembling_source_section','assessed_source_section','outer_iteration_budget'),
                'Prior G5 stopped for a physical reason that needs inspection')
        bank=member(prior,'source_block_receipts.json')
        extras=['--from-block-index',str(bank),'--from-block-sha',v1.sha(bank)]
    subprocess.run([sys.executable,str(script),'--base',str(a.base),'--cache',str(a.cache),'--grid-dir',str(a.grid_dir),
        '--out',str(a.out),'--K','25','--order','5','--mode','fold','--from-state',str(start),
        '--from-sha',checksum,'--minutes','255',*extras],check=True)


def collect_space(a,tmp,names):
    folder,proof=spectra.fetch_members(a,SPACE,['nested_full90.json',*names],tmp)
    require(proof['receipt_sha256']==SPACE_RECEIPT and proof['members']['nested_full90.json']==SPACE_DOC,
            'Wrong full-amplitude equilibrium collection')
    d=json.loads((folder/'nested_full90.json').read_bytes())
    require(d['schema']==nested.SCHEMA and d['complete'] and all(r['radial_pass'] for r in d['levels'])
            and d['levels'][-1]['x_sha256']==K25 and d['levels'][-1]['K']==25,'Incomplete producer source states')
    for name,value in d['inputs']['source_files'].items():
        require(v1.sha(Path(__file__).with_name(name))==value,'Parent source differs: '+name)
    return folder,proof,d


def k33(a,tmp):
    member='states/K25_corrected.npz'
    folder,proof,r=collect_space(a,tmp,[member])
    parent=r['levels'][-1]
    require(v1.sha(folder/member)==parent['checkpoint_sha256']=='054d83859cb9ecedd3fe1f31c9f28bf4a332426d6adc73c0a5158e14836a2323',
            'K25 coefficient file differs from its producer')
    x=nested.checked_x(folder/member,K25,parent['contract_sha256'])
    a.case='full90'
    doc,row,_,source,physical=v1.signed_source(a,tmp)
    require(source==r['inputs']['source'] and physical['input_sha256']==r['inputs']['inputs'],
            'Original fixed material model differs')
    base=nested.make_shell(a,doc,17)
    base._geom=v1.Q151Geometry.from_cache(a.cache)
    old=nested.nested_shell(base,25)
    new=nested.nested_shell(old,33)
    y,transfer=nested.transfer(old,new,x,row)
    require(transfer['old_x_sha256']==K25 and new.size==1104,'Hierarchical K25→33 transfer changed the input')
    del base,old
    gc.collect()
    rules=[v1.RadialRule(new._geom,*spec) for spec in v1.RULES]
    require([g.meta for g in rules]==r['inputs']['rules'] and
            new.grid.q[new.rings].tolist()==r['inputs']['ring_q'],'Different integration rules or physical rings')
    solver=v1.PathSolver(new,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    new._reference=None
    new.s._last=None
    sig=nested.signature(dict(producer=proof,transfer=transfer,source=r['inputs'],K=33,
                              continuation_sha256=v1.sha(Path(__file__))))
    result=dict(schema='q151-source-full90-K25-to-K33-v1',producer=proof,inputs=r['inputs'],
                parent=parent,exact_embedding=transfer,contract_sha256=sig,status='starting_G3',
                complete=False,full_displacement_space_converged=False)
    target=a.out/'full90_K33_equilibrium.json'
    v1.save(target,result)
    prior=previous(a,tmp)
    old_result={}
    if prior:
        if 'full90_K33_equilibrium.json' in prior[1]:
            old_result=json.loads(member(prior,'full90_K33_equilibrium.json').read_bytes())
            require(old_result['contract_sha256']==sig,'Prior K33 result has different source fields or numerical rules')
        if old_result.get('complete'):
            name='states/K33_corrected.npz'
            state=member(prior,name)
            level=old_result['level']
            require(v1.sha(state)==level['checkpoint_sha256'],'Prior completed K33 file differs')
            nested.checked_x(state,level['x_sha256'],sig)
            copy_member(prior,name,a.out)
            copy_member(prior,'full90_K33_equilibrium.json',a.out)
            return
    if old_result.get('status')=='checking_G5':
        name='states/K33_corrected.npz'
        checkpoint=copy_member(prior,name,a.out)
        require(v1.sha(checkpoint)==old_result['checkpoint_sha256'],'Completed G3 state differs')
        z=nested.checked_x(checkpoint,old_result['x_sha256'],sig)
        lo,history,native_range=(old_result[k] for k in ('coarse','history','compact_preconditioner_range'))
    else:
        if prior and 'K33_progress.json' in prior[1]:
            item=json.loads(member(prior,'K33_progress.json').read_bytes())
            require(item['contract']==sig and item['state_name']==f"K33_step{int(item['iteration']):03d}.npz",
                    'A K33 partial with the original contract is required')
            state=copy_member(prior,'states/'+item['state_name'],a.out)
            require(v1.sha(state)==item['checkpoint_sha256'],'Continued K33 coefficient member differs')
            copy_member(prior,'K33_progress.json',a.out)
        coarse=v1.SplitQuadrature(new,rules[0],not a.stream)
        z,history,checkpoint,native_range=nested.relax(a,new,solver,coarse,row,y,33,sig)
        lo,gl,_=coarse.evaluate(z)
        lo.update(v1.assess(new,solver,row,z,gl))
        del coarse
        gc.collect()
    result.update(status='checking_G5',x_sha256=v1.digest(z),checkpoint_sha256=v1.sha(checkpoint),
                  coarse=lo,history=history,compact_preconditioner_range=native_range)
    v1.save(target,result)
    hi,gh,_=v1.SplitQuadrature(new,rules[1],False).evaluate(z)
    hi.update(v1.assess(new,solver,row,z,gh))
    diff,passed=v2.compare_metrics(lo,hi)
    level=dict(K=33,M=5,n_coeff=new.size,tangent_dimension=solver.control(90.,True)[6].shape[1],
        parent_x_sha256=K25,x_sha256=v1.digest(z),contract_sha256=sig,checkpoint_sha256=v1.sha(checkpoint),
        coarse=lo,fine=hi,adjacent_2pct=diff,all_six_quadrature_metrics_2pct=passed,
        compact_preconditioner_range=native_range,history=history)
    level['radial_pass']=v2.material_gates(level) and passed is True
    spatial=nested.reduced_comparison(parent,level)
    result.update(level=level,space_comparison=spatial,complete=True,status='evaluated',
        adjacent_energy_strain_reaction_passed=bool(level['radial_pass'] and spatial['all_six_pass'] is True
            and spatial['C_reaction_N']['passes_fine_2pct'] is True),
        scope='Registered fixed-C K25→K33 at M=5, same original material ring. Peak strains are sampled integration-node values. Full stability and angular space remain independent.')
    v1.save(target,result)


def tangents(a,tmp):
    # Each child uses the original producer identifier in its own physical receipt.
    require(v1.sha(Path(spectra.__file__))==SPECTRA_SHA,'Full spectrum operator changed')
    folders=[]
    statuses=[]
    prior=previous(a,tmp)
    expected={21:'7bc3d3d12613a361021944f3fa5cbb47156196326f2a044aace67ca4e5873309',25:K25}
    for K in (21,25):
        for order in (3,5):
            name=f'full90_K{K}_G{order}'
            target=a.out/(name+'.json')
            start=time.monotonic()
            args=[sys.executable,str(Path(spectra.__file__)),'--base',str(a.base),'--cache',str(a.cache),
              '--grid-dir',str(a.grid_dir),'--out',str(a.out),'--K',str(K),'--order',str(order),
              '--producer',SPACE,'--kernel','separable','--chunk','16','--batch','8','--minutes','52']
            restored=False
            if prior and target.name in prior[1]:
                old=json.loads(member(prior,target.name).read_bytes())
                require(old['K']==K and old['order']==order and old['x_sha256']==expected[K] and
                        old['producer_document_sha256']==SPACE_DOC and old['readback_source_sha256']==SPECTRA_SHA
                        and old['assembly_kernel']=='separable','Prior spectrum belongs to a different state or rule')
                if old.get('complete'):
                    copy_member(prior,target.name,a.out)
                    neg='states/'+name+'_negative_mode.npz'
                    if old.get('negative_mode_npz_sha256'):
                        require(v1.sha(copy_member(prior,neg,a.out))==old['negative_mode_npz_sha256'],'Prior mode changed')
                    restored=True
                else:
                    partial='states/'+name+'_partial.npz'
                    if partial in prior[1]:
                        copy_member(prior,partial,a.out)
            code=0 if restored else subprocess.run(args,check=False).returncode
            out=json.loads(target.read_bytes()) if target.exists() else {}
            row=dict(K=K,order=order,returncode=code,seconds=time.monotonic()-start,
                     complete=out.get('complete',False),restored_completed=restored,classification=out.get('classification'),
                     state_sha256=out.get('x_sha256'),result_sha256=v1.sha(target) if target.is_file() else None)
            statuses.append(row)
            v1.save(a.out/'spectrum_stages.json',dict(producer=SPACE,stages=statuses))
            if code==0 and row['complete']:
                folders.append(target)
    if len(folders)==4:
        spectra.summarize(folders,a.out/'full90_K21_K25_spectrum_comparison.json')
    require(all(r['returncode']==0 for r in statuses),'A readback stage failed; inspect its saved state or partial')
    # A partial remains resumable using the original spectrum entry's --resume and exact stage name.


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archive',type=Path,help='Original native full90 archive, only for K33')
    p.add_argument('--task',choices=('fold-G5','full90-K33','full90-tangents'),required=True)
    p.add_argument('--max-steps',type=int,default=50)
    p.add_argument('--stream',action='store_true')
    p.add_argument('--resume',help='Previous same-task run/attempt/case/artifact/SHA; restore signed completed work and current partial')
    a=p.parse_args()
    if a.max_steps<1:
        p.error('Positive K33 step budget required')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'states').mkdir(exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
        {'fold-G5':fold_g5,'full90-K33':k33,'full90-tangents':tangents}[a.task](a,Path(temp))


if __name__=='__main__':
    main()
