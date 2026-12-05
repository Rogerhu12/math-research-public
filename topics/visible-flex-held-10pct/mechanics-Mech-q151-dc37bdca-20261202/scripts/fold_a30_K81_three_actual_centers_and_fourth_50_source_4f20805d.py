"""Continue the fourth 30-degree coupled-center trial at its actual saved G3 Hessian."""
import inspect
import json
from pathlib import Path

import numpy as np

import fold_a30_measured_middle_and_connected_saddle_coupled_center_4f20805d as measured
import fold_a60_actual_six_G3_centers_and_seventh_192_source_continuation_4f20805d as shared


HERE = Path(__file__).resolve()
REG = ['parameters/fold_a30_K81_three_actual_centers_and_fourth_50_source_4f20805d.json','4f554b25828f5618081cdbfcccfd4eb152fb5f40ea6815fb287df4adee1bc3ec']
center, branch, radial, require = measured.center, measured.branch, measured.radial, measured.require
cp = center.cp


def frame(a, plan, tmp):
    problem = measured.inputs.checked(a, plan['physical_request'])
    code = inspect.getsource(measured.inputs.recover)
    split = "    producer=receipt['source']"
    require(code.count(split)==1,'Different K81 recovery')
    env = dict(measured.inputs.recover.__globals__)
    exec(compile(code.split(split)[0]+'    return setup,reg\n',str(HERE)+'::original_K81_frame','exec'),env)
    setup,registration = env['recover'](a,problem,tmp)
    a.reference_whitening_error = registration['complete_natural_whitening_inf']
    require(a.K==81 and a.angle==30 and a.target_h_mm==.00365 and registration['natural_h_mm']==.05 and
            setup[0].size==4656 and setup[4].shape==(4656,4648) and a.reference_whitening_error<1e-5,
            'Different measured physical chart')
    return setup


def field(a,member,sha,setup):
    model,off,A,L,D,_,rules=setup
    x,m,e=cp.load_state(a.out/member,sha,center.fold.SCHEMA,a.plan_sha)
    require((m['K'],m['M'],m['angle_deg'])==(81,9,30) and m['source_sha256']==a.source_kernels
            and m['axes']==rules[m['order']].meta and x.shape==(4656,) and D.shape==(4656,4648)
            and m['reference_seed_h_mm']==.05, 'Different material rule, physical dimension or reference')
    rows=np.vstack((e['gauge'],e['control_rows']))
    current=np.vstack((model.gauge,A))
    q0,r0=np.linalg.qr((rows/np.linalg.norm(rows,axis=1)[:,None]).T,mode='reduced')
    q1,r1=np.linalg.qr((current/np.linalg.norm(current,axis=1)[:,None]).T,mode='reduced')
    err=max(np.linalg.norm(q0-q1@(q1.T@q0),2),np.linalg.norm(q1-q0@(q0.T@q1),2))
    require(np.linalg.matrix_rank(r0)==np.linalg.matrix_rank(r1)==8 and err<=1e-9 and
            cp.max_relative(e['gauge'],model.gauge)<1e-9 and cp.max_relative(e['control_rows'],A)<1e-10 and
            max(abs(off+A@x-[m['C_mm'],0]))<1e-8 and np.max(abs(rows@D))<1e-8 and
            np.max(abs(rows@L-np.vstack((np.zeros((6,2)),np.eye(2)))))<1e-8, 'Different physical controls')
    witness=branch.inputs.physical_witness(model,x,dict(m=m,e=e),model._reference@cp.reference_probes(model.size))
    return dict(x=x,m=m,member=member,sha=sha),dict(row_projector_difference=float(err),physical_witness=witness)


def run(a,plan,tmp):
    reg=shared.registered(a,REG)
    require(a.request_sha==reg['source_request'][1] and
            all(radial.sha(a.base/n)==s for n,s in {**reg['operators'],**plan['operators']}.items()),
            'Different registered K81 section problem')
    both=shared.registered(a,reg['original_archive_registration'])
    original=next(v for v in both['cases'] if v['degree']==30 and v['K']==81 and v['M']==9)
    read=shared.registered(a,reg['source_read'])
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(measured.__file__)),plan['seed_state']])
    require(contract==read['contract']==reg['contract'] and read['archive']['archive_sha256']==original['archive_sha256']
            and read['local_fold_h_mm'] is None and read['centers']=={} and
            len(read['trials'])==3 and read['trials'][-1]['npz_sha256']==reg['last_state'] and
            read['trials'][0]['parent'][0]==plan['seed_state'],'Different true continuation')
    copy_code=shared.replace_once(inspect.getsource(shared.copy_source),"'original_affine_source.json'","'recovered_interior.json'")
    ctx=dict(shared.copy_source.__globals__)
    exec(compile(copy_code,str(HERE)+'::copy_K81_originals','exec'),ctx)
    ctx['copy_source'](a,tmp,original,dict(read,actual_report=read['report']))
    require(radial.sha(a.out/'recovered_interior.json')==read['original_input']['sha256'],'Changed original interior source')
    if a.resume:
        branch.bound(shared.restore_later,HERE=HERE)(a,tmp,contract)
    out=json.loads((a.out/'connected_fold.json').read_bytes())
    require(out['contract']==contract and [v['npz_sha256'] for v in out['trials'][:3]]==
            [v['npz_sha256'] for v in read['trials']], 'Changed original G3 continuation')
    if out.get('local_fold_h_mm') is not None and 'G5' in out['measured_centers']:
        return
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    setup=frame(a,plan,tmp)
    model,off,A,L,D,raw,rules=setup
    src=dict(study=contract,K=81,M=9,angle_deg=30,native_grid=raw,source=a.source_kernels,
             fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    last=out['trials'][-1]
    parent,witness=field(a,last['state'],last['npz_sha256'],setup)
    center.fold.trusted_parent(parent['m'])
    require(parent['m']['profile_contract']==contract and parent['m']['status']=='solved' and
            parent['m']['x_sha256']==last['x_sha256'], 'Changed last accepted section')
    index=(a.out/parent['member']).parent/'blocks/full_section/index.json'
    with center.at_wall(a,model,parent['m']['h_mm'],contract):
        vec=center.responses(index,parent,setup)
    replay=vec[2]['replay']
    require(abs(replay['k_N_per_mm']-last['k_N_per_mm'])<1e-9 and
            abs(replay['relaxed_radial_force_N']-last['relaxed_r_N'])<1e-9 and
            abs(replay['dr_dh_N_per_mm']-last['dr_dh_N_per_mm'])<1e-9,'Different measured parent responses')
    radial.save(a.out/'continued_from_measured_K81_center.json',dict(state=parent['sha'],witness=witness,
                source_index=radial.sha(index),actual_sensitivity=vec[2]))
    delta=np.asarray(last['proposed_h_C_step_mm'])
    factory=branch.bound(center.roots.make_section_solver,section=measured.section,branch=branch,
                         adequate_section_read=center.section_read)
    original_solve=factory()
    preserve=branch.bound(shared.partial,field=field,HERE=HERE)
    def solve(a,z,source,contract,role,order,mode,incoming,cn):
        folder=a.out/'points'/role/('G'+str(order))
        pointer=folder/'progress.json'
        hold=a.fast_inner_steps
        try:
            if pointer.exists():
                actual=json.loads(pointer.read_bytes())
                expected=reg['partial_index'] if role=='center-G3-04' and not a.resume else None
                if expected:
                    require(radial.sha(pointer)==reg['progress_sha256'] and actual['checkpoint_sha256']==reg['partial_state'],
                            'Changed fourth G3 coefficient checkpoint')
                preserve(a,setup,source,folder,role,order,actual,expected)
                if actual['status']=='assembling_source_section':
                    a.fast_inner_steps=0
            return original_solve(a,z,source,contract,role,order,mode,incoming,cn)
        finally:
            a.fast_inner_steps=hold
    a.preferred_inner_read_target=2e-11
    code=inspect.getsource(center.run)
    mark='    for order in (3,5):\n        # G5 checks the actual G3 center'
    require(code.count(mark)==1,'Changed true coupled-center solver')
    code=code[code.index(mark):]
    code=shared.replace_once(code,'        if order==5:delta=np.zeros(2)',
        "        if 'G'+str(order) in out['measured_centers']: continue\n"
        "        counts=sum(r['order']==order for r in out['trials'])\n"
        "        if order==5 and counts==0:delta=np.zeros(2)")
    code=shared.replace_once(code,'for i in range(1,13):','for i in range(counts+1,13):')
    signature='def proceed(a,setup,source,contract,parent,vec,delta,solve,out,save):\n    model,off,A,L,D,raw,rules=setup\n'
    env=dict(center.run.__globals__)
    exec(compile(signature+code,str(HERE)+'::original_K81_fold_steps','exec'),env)
    env['proceed'](a,setup,src,contract,parent,vec,delta,solve,out,lambda:radial.save(a.out/'connected_fold.json',out))


if __name__=='__main__':
    branch.bound(branch.main,__file__=str(HERE),run=run)()
