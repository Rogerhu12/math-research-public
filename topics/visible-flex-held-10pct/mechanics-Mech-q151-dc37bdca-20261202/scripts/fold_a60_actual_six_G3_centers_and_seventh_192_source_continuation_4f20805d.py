"""Continue the actual seventh 60 degree fold trial from its saved material Hessian prefix."""
import inspect
import json
from pathlib import Path
import shutil
from zipfile import ZipFile

import numpy as np
import fold_a60_actual_controlled_branch_coupled_center_4f20805d as physical
import fold_a90_minus_one_percent_original_G5_93_upper_wing_4f20805d as bank
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive

HERE=Path(__file__).resolve()
REG=['parameters/fold_a60_actual_six_G3_centers_and_seventh_192_source_continuation_4f20805d.json','c1d7c9648d3a66fab2a72213e6cd27608077aeadd230f1eef575eb0ddeca3ebb']
center,branch,radial,require=physical.center,physical.branch,physical.radial,physical.require
cp=center.cp


def registered(a,spec):
    return json.loads(archive.original(a.base/spec[0],spec[1]))


def replace_once(text,old,new):
    require(text.count(old)==1,'Changed coupled-center control flow: '+old)
    return text.replace(old,new)


def copy_source(a,tmp,registration,read):
    path=tmp/'sixty_original.zip'
    archive.archive_download(registration,path)
    with ZipFile(path) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Repeated original source entry')
        for name in z.namelist():
            rel=Path(name)
            if name in ('identity.json','connected_fold.json','original_affine_source.json') or (
                rel.parts and rel.parts[0] in ('points','reference_matrices') and rel.suffix in ('.npz','.json')):
                require(not rel.is_absolute() and '..' not in rel.parts,'Unsafe numerical member path')
                destination=a.out/rel
                destination.parent.mkdir(parents=True,exist_ok=True)
                with z.open(name) as incoming, destination.open('wb') as target:
                    shutil.copyfileobj(incoming,target,1024*1024)
        report=a.out/'connected_fold.json'
        require(report.stat().st_size==read['actual_report']['bytes'] and
                radial.sha(report)==read['actual_report']['sha256'],'Different accepted fold history')
        for row in read['trials']:
            require(radial.sha(a.out/row['state'])==row['npz_sha256'],'Changed actual completed G3 state')
        for record in read['source_cursors']:
            require(radial.sha(a.out/record['path'])==record['sha256'],'Changed registered original progress')
            if 'checkpoint' in record:
                require(radial.sha(a.out/record['checkpoint'])==record['checkpoint_sha256'],
                        'Changed numerical checkpoint')
    path.unlink()


def restore_later(a,tmp,contract):
    branch.bound(branch.restore,__file__=str(HERE))(a,contract,tmp)
    run,attempt,case,_,_=a.resume.split('/')
    parent=a.base/'results'/'runs'/run/('extension-'+attempt+'-'+case)
    manifest=json.loads((parent/'run.json').read_bytes())
    keys=['connected_fold.json']+[key for key in manifest['outputs'] if key.startswith('points/') and
                                  key.endswith('/live_partial_coordinate_basis.json')]
    files,proof=branch.inputs.fetch.fetch_members(a,a.resume,keys,tmp)
    for key in keys:
        require(radial.sha(files/key)==proof['members'][key]==manifest['outputs'][key]['sha256'],
                'Different later accepted report or partial basis')
        dest=a.out/key
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(files/key,dest)


def field(a,member,sha,setup):
    model,off,A,L,D,_,rules=setup
    x,m,e=cp.load_state(a.out/member,sha,center.fold.SCHEMA,a.plan_sha)
    require((m['K'],m['M'],m['angle_deg'])==(65,9,60) and m['source_sha256']==a.source_kernels
            and m['axes']==rules[m['order']].meta and model.size==3745 and D.shape==(3745,3736) and
            not np.any(D[-1]) and not np.any(L[-1]) and x[-1]==a.chord_coordinate,
            'Changed chord, physical chart or active source')
    rows=np.vstack((e['gauge'],e['control_rows']))
    actual=np.vstack((model.gauge,A))
    q0,r0=np.linalg.qr((rows/np.linalg.norm(rows,axis=1)[:,None]).T,mode='reduced')
    q1,r1=np.linalg.qr((actual/np.linalg.norm(actual,axis=1)[:,None]).T,mode='reduced')
    err=max(np.linalg.norm(q0-q1@(q1.T@q0),2),np.linalg.norm(q1-q0@(q0.T@q1),2))
    require(np.linalg.matrix_rank(r0)==np.linalg.matrix_rank(r1)==8 and err<=1e-9 and
            cp.max_relative(e['gauge'],model.gauge)<1e-9 and cp.max_relative(e['control_rows'],A)<1e-10 and
            max(abs(off+A@x-[m['C_mm'],0]))<1e-8 and np.max(abs(rows@D))<1e-8 and
            np.max(abs(rows@L-np.vstack((np.zeros((6,2)),np.eye(2)))))<1e-8,
            'Different eight-row physical tangent or radial lift')
    witness=branch.inputs.physical_witness(model,x,dict(m=m,e=e),model._reference@cp.reference_probes(model.size))
    return dict(x=x,m=m,member=member,sha=sha),dict(row_projector_difference=float(err),physical_witness=witness)


def frame(a,plan,tmp):
    # The original initializer recovers this shell's .028 metric, exact chord and unit source rules.
    # The six converged G3 fields already bind the later branch; no earlier flank is recomputed.
    code=inspect.getsource(physical.source_frame)
    split='    measured = report["sections"]["adaptive_flank"]'
    require(code.count(split)==1,'Different sixty-degree coordinate recovery')
    env=dict(physical.source_frame.__globals__)
    exec(compile(code.split(split)[0]+'    return setup, info\n',str(HERE)+'::sixty_frame','exec'),env)
    return env['source_frame'](a,plan,tmp)


def restored_parent(a,setup,out):
    last=out['trials'][-1]
    parent,check=field(a,last['state'],last['npz_sha256'],setup)
    require(parent['m']['status']=='solved' and parent['m']['x_sha256']==last['x_sha256'] and
            parent['m']['profile_contract']==out['contract'],'Missing last accepted fixed section')
    center.fold.trusted_parent(parent['m'])
    index=(a.out/parent['member']).parent/'blocks/full_section/index.json'
    with physical.at_wall(a,setup[0],parent['m']['h_mm'],out['contract']):
        vec=center.responses(index,parent,setup)
    require(vec[0][-1]==vec[1][-1]==0. and
            abs(vec[2]['replay']['k_N_per_mm']-last['k_N_per_mm'])<1e-9 and
            abs(vec[2]['replay']['relaxed_radial_force_N']-last['relaxed_r_N'])<1e-9 and
            abs(vec[2]['replay']['dr_dh_N_per_mm']-last['dr_dh_N_per_mm'])<1e-9,
            'Different measured amplitude and wall sensitivities')
    radial.save(a.out/'continued_from_measured_sixty_degree_center.json',
                dict(state=parent['sha'],witness=check,source_index=radial.sha(index),sensitivity=vec[2]))
    return parent,vec,np.asarray(last['proposed_h_C_step_mm'])


def partial(a,setup,current,folder,role,order,record,expected):
    member=str((folder/record['checkpoint_file']).relative_to(a.out))
    state,witness=field(a,member,record['checkpoint_sha256'],setup)
    m=state['m']
    require(m['status']==record['status'] and m['profile_contract']==current['study'],'Changed active fold stage')
    idx=folder/'states/blocks/full_section/index.json'
    if m['status']!='assembling_source_section' or not idx.exists():
        return
    head=json.loads(idx.read_bytes())
    original=dict(current,native_grid=m['native_grid'],fixed_section=m['fixed_section_D_sha256'],
                  radial_lift=m['one_mm_radial_lift_sha256'])
    ledger=folder/'live_partial_coordinate_basis.json'
    if ledger.exists():
        previous=json.loads(ledger.read_bytes())
        if previous['physical_x']==m['x_sha256'] and previous['target_contract']==head['contract_sha256']:
            original=previous['material_source']
            m=dict(m,fixed_section_D_sha256=original['fixed_section'],one_mm_radial_lift_sha256=original['radial_lift'])
            state=dict(state,m=m)
    code=inspect.getsource(bank.partial_probe)
    changes=[("ROLE/'G5'","ROLE/('G'+str(ORDER))"),('rule=rules[5]','rule=rules[ORDER]'),
             ('==len(terms)==556','==len(terms)==COUNT'),("<=556","<=COUNT"),
             ("==expected['completed']==93","==expected['completed']")]
    for old,new in changes:
        code=replace_once(code,old,new)
    env=dict(bank.partial_probe.__globals__,ROLE=role,ORDER=order,COUNT=(328 if order==3 else 556))
    exec(compile(code,str(HERE)+'::actual_chart_prefix','exec'),env)
    audit=env['partial_probe'](a,setup,state,original,current,expected)
    radial.save(ledger,dict(physical_x=m['x_sha256'],state=state['sha'],target_contract=audit['current_contract'],
                           material_source=current,frame_witness=witness,retained_prefix=audit))


def run(a,plan,tmp):
    reg=registered(a,REG)
    require(a.request_sha==reg['source_request'][1] and all(radial.sha(a.base/n)==s for n,s in
            {**reg['operators'],**plan['operators']}.items()),'Changed source for the continued sixty-degree fold')
    read=registered(a,reg['measured_source_read'])
    registration=registered(a,reg['source_archive_registration'])
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(physical.__file__)),plan['seed_state']])
    require(contract==reg['physical_contract']==read['archive_contract'] and read['centers']=={} and
            read['local_fold_h_mm'] is None and read['actual_report']['path']=='connected_fold.json' and
            len(read['trials'])==reg['accepted_trial_count']==6 and read['trials'][-1]['npz_sha256']==reg['last_complete'],
            'Different original fold continuation')
    copy_source(a,tmp,registration,read)
    if a.resume:
        restore_later(a,tmp,contract)
    out=json.loads((a.out/'connected_fold.json').read_bytes())
    require(out['contract']==contract and [r['npz_sha256'] for r in out['trials'][:6]]==
            [r['npz_sha256'] for r in read['trials']], 'Different original chronological prefix')
    if 'G5' in out['measured_centers'] and out.get('local_fold_h_mm') is not None:
        return
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    setup,_=frame(a,plan,tmp)
    model,off,A,L,D,raw,rules=setup
    source=dict(study=contract,K=65,M=9,angle_deg=60,native_grid=raw,source=a.source_kernels,
                fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    parent,vec,delta=restored_parent(a,setup,out)
    solver=physical.make_solver()
    def solve(a,z,source,contract,role,order,mode,incoming,cn):
        folder=a.out/'points'/role/('G'+str(order))
        pointer=folder/'progress.json'
        old_fast=a.fast_inner_steps
        try:
            if pointer.exists():
                r=json.loads(pointer.read_bytes())
                expected=reg['partial_index'] if role=='center-G3-07' and not a.resume else None
                if expected:
                    require(r['checkpoint_sha256']==reg['partial_field'],'Different seventh actual coefficient state')
                partial(a,setup,source,folder,role,order,r,expected)
                if r['status']=='assembling_source_section':
                    a.fast_inner_steps=0
            return solver(a,z,source,contract,role,order,mode,incoming,cn)
        finally:
            a.fast_inner_steps=old_fast
    a.preferred_inner_read_target=2e-11
    code=inspect.getsource(center.run)
    mark='    for order in (3,5):\n        # G5 checks the actual G3 center'
    require(code.count(mark)==1,'Changed original measured center corrector')
    code=code[code.index(mark):]
    code=replace_once(code,'        if order==5:delta=np.zeros(2)',
        "        if 'G'+str(order) in out['measured_centers']: continue\n"
        "        counts=sum(r['order']==order for r in out['trials'])\n"
        "        if order==5 and counts==0:delta=np.zeros(2)")
    code=replace_once(code,'for i in range(1,13):','for i in range(counts+1,13):')
    env=dict(center.run.__globals__,at_wall=physical.at_wall)
    signature='def proceed(a,setup,source,contract,parent,vec,delta,solve,out,save):\n    model,off,A,L,D,raw,rules=setup\n'
    exec(compile(signature+code,str(HERE)+'::original_coupled_steps','exec'),env)
    env['proceed'](a,setup,source,contract,parent,vec,delta,solve,out,
                   lambda:radial.save(a.out/'connected_fold.json',out))


if __name__=='__main__':
    branch.bound(branch.main,__file__=str(HERE),run=run)()
