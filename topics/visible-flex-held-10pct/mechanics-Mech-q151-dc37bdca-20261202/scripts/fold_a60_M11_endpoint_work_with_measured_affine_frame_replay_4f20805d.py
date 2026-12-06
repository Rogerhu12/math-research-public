"""Continue the 60-degree endpoint work with the saved reference, material rows, and true source tangents."""
from copy import copy
import inspect
import json
from pathlib import Path
import subprocess
from zipfile import ZipFile

import numpy as np

import fold_a60_M11_actual_well_and_saddle_material_work_4f20805d as original

inputs,frame,branch,radial,require=original.inputs,original.frame,original.branch,original.radial,original.require
extract=inputs.oldop.extract
rows=frame.own.center


def pinned(a, spec):
    path=a.base/spec['path']
    if path.is_file():
        data=path.read_bytes()
    else:
        data=subprocess.check_output(['git','-C',str(a.base),'show',spec['ref']+':./'+spec['path']])
    require(len(data)==spec['bytes'] and inputs.oldop.prior.receiver.archive_source.digest(data)==spec['sha256'],
            'Different original '+spec['path'])
    return json.loads(data)


def recover_native(a,p,tmp,mf,identity):
    reg=p['archive']
    path=tmp/'actual-60-native.zip'
    inputs.oldop.prior.receiver.archive_source.archive_download(reg,path)
    with ZipFile(path) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Repeated original source member')
        def put(name):
            spec=mf['outputs'][name]
            require(z.getinfo(name).file_size==spec['bytes'],'Different original member size')
            return extract(z,a.out,name,spec['sha256'])
        ci=p['coordinates']
        rec=json.loads(put(ci).read_bytes())
        npz=str(Path(ci).with_suffix('.npz'))
        require(rec['contract']==identity and rec['sha256']==mf['outputs'][npz]['sha256'],
                'Different original M11 coordinates')
        with np.load(put(npz),allow_pickle=False) as data:
            require(radial.digest(data['D'])==p['physical_D'] and radial.digest(data['L'])==p['physical_L'] and
                    data['D'].shape==(4525,4516) and data['L'].shape==(4525,2),
                    'Changed saved native M11 displacement coordinates')
        index=p['native_index']
        head=json.loads(put(index).read_bytes())
        matrix=head['matrices']['direct']
        require(matrix['dimension']==4525 and len(matrix['upper_parts'])==142 and
                matrix['matrix_sha256']==rec['natural_sha256'] and head['audit']['reference_h_mm']==.028,
                'Different saved reference thickness or material matrix')
        for part in matrix['upper_parts']:
            member=str(Path(index).parent/part['file'])
            require(mf['outputs'][member]['sha256']==part['sha256'],'Different registered natural shard')
            put(member)
    path.unlink()


def changed(fn,edits,**environment):
    body=inspect.getsource(fn)
    for before,after in edits:
        require(body.count(before)==1,'Changed source interface at '+before[:85])
        body=body.replace(before,after)
    ns=dict(fn.__globals__,**environment)
    exec(compile(body,inspect.getsourcefile(fn)+'::registered_affine_frame','exec'),ns)
    return ns[fn.__name__]


def physical_rows(a,m,e,setup,x,ob,pair,order,role,record):
    model,off,A,L,D,grid,rules=setup
    comparisons={
        'contract':[m['profile_contract'],record['contract']], 'status':[m['status'],'solved'],
        'space':[[m[k] for k in ('K','M','angle_deg','order','mode')],[65,9,60,order,'section']],
        'wall':[m['h_mm'],pair['h_mm']], 'amplitude':[m['C_mm'],ob['C_mm']],
        'axes':[m['axes'],rules[order].meta], 'source':[m['source_sha256'],a.source_kernels],
        'field':[radial.digest(x),ob['x_sha256']], 'chord':[float(x[-1]),pair['affine_chord_coordinate']]}
    failed=[key for key,(v,u) in comparisons.items() if v!=u]
    out=dict(role=role,order=order,original_D=m['fixed_section_D_sha256'],current_D=radial.digest(D),
             original_L=m['one_mm_radial_lift_sha256'],current_L=radial.digest(L[:,0]),
             failed_physical_fields={key:comparisons[key] for key in failed})
    path=a.out/(role+'_G'+str(order)+'_affine_frame_replay.json')
    radial.save(path,out)
    require(not failed and x.shape==(3745,) and D.shape==(3745,3736) and L.shape==(3745,2),
            'Different physical state or owner: '+','.join(failed))
    chord=np.zeros(3745);chord[-1]=1.
    old_R=np.vstack((e['gauge'],e['control_rows'],chord))
    R=np.vstack((model.gauge,A,chord))
    require(old_R.shape==R.shape==(9,3745),'Different constrained physical dimension')
    def basis(B):
        scales=np.linalg.norm(B,axis=1)
        require(np.all(scales>0),'Missing constraint')
        Q,T=np.linalg.qr((B/scales[:,None]).T,mode='reduced')
        return Q,int(np.linalg.matrix_rank(T))
    saved,rs=basis(old_R);live,rl=basis(R)
    err=max(np.linalg.norm(saved-live@(live.T@saved),ord=2),np.linalg.norm(live-saved@(saved.T@live),ord=2))
    target=np.vstack((np.zeros((6,2)),np.eye(2),np.zeros((1,2))))
    out.update(original_rank=rs,current_rank=rl,projector_error=float(err),
               saved_rows_times_D=float(np.max(abs(old_R@D))),saved_rows_times_L=float(np.max(abs(old_R@L-target))),
               gauge_relative=rows.cp.max_relative(e['gauge'],model.gauge),
               angular_rows_relative=rows.cp.max_relative(e['control_rows'],A),
               fixed_chord=float(x[-1]),radial_chord_change=float(L[-1,0]))
    radial.save(path,out)
    require(rs==rl==9 and err<=1e-9 and out['gauge_relative']<=1e-9 and out['angular_rows_relative']<=1e-10 and
            max(out['saved_rows_times_D'],out['saved_rows_times_L'])<1e-8 and not np.any(D[-1]) and not np.any(L[-1]),
            'Different original pose, harmonic tangent or fixed chord')
    return path,out


def keep_frame(a,oldsetup,embedded,keep):
    old,off,A,L,D,grid,rules=oldsetup
    archived=embedded[4][keep,:3736]
    native=old._reference
    err=float(np.linalg.norm(archived.T@(native@archived)-np.eye(3736),ord=np.inf))
    feas=float(max(np.max(abs(old.gauge@archived)),np.max(abs(A@archived))))
    radial.save(a.out/'retained_60_basis_replay.json',dict(current=radial.digest(D),retained=radial.digest(archived),
        native=radial.digest(native),whitening_infinity=err,physical_rows_max=feas))
    require(err<1e-5 and feas<1e-8 and not np.any(archived[-1]),
            'The saved retained basis differs from this full 3736-dimensional affine space')
    return (old,off,A,L,archived,grid,rules),archived


def run(a,p,tmp):
    parent=frame.own.inputs.checked(a,p['original_request'])
    mf=pinned(a,p['manifest'])
    ident=pinned(a,p['identity'])
    failure=pinned(a,p['failure'])
    require(failure['reason']=='Different original physical state, quadrature or eight-row affine frame' and
            mf['solver_step']=='failure' and mf['script_sha256']==radial.sha(Path(original.__file__)) and
            p['original_request'][1] in mf['job']['args'] and
            ident['contract']==branch.nested.signature([p['original_request'][1],mf['script_sha256'],parent['pair']]),
            'Different previous calculation or stopping state')
    if a.resume:
        run,attempt,case,_,_=a.resume.split('/')
        receipt=json.loads((a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
        require(receipt['script_sha256']==radial.sha(Path(__file__)) and a.request_sha in receipt['job']['args'],
                'Different resumed endpoint-work calculation')
        branch.bound(branch.restore,__file__=__file__)(a,ident['contract'],tmp)
    else:
        recover_native(a,p,tmp,mf,ident['contract'])
    before="""                require(m['profile_contract']==record['contract'] and m['status']=='solved' and
                        (m['K'],m['M'],m['angle_deg'],m['order'],m['mode'])==(65,9,60,order,'section')
                        and m['h_mm']==pair['h_mm'] and m['C_mm']==ob['C_mm'] and m['axes']==rules[order].meta
                        and m['source_sha256']==a.source_kernels and radial.digest(x)==ob['x_sha256']
                        and m['fixed_section_D_sha256']==radial.digest(D0) and m['one_mm_radial_lift_sha256']==radial.digest(L0[:,0])
                        and x.shape==(3745,) and x[-1]==pair['affine_chord_coordinate'],
                        'Different original physical state, quadrature or eight-row affine frame')"""
    fields=changed(inputs.fields,[(before,'                path_out,report=physical_rows(a,m,e,oldsetup,x,ob,pair,order,role,record)'),
                  ("for name in ('H','force'):","for name in ('H','force','force_bend','totals','strain','probe_fd'):"),
                  ("                out[role,order]=dict", """                state=dict(x=x,m=m,sha=ob['state_sha256'],member=ob['state'])
                w,vh,response=physical.center.responses(index,state,oldsetup)
                require(w[-1]==vh[-1]==0.,'The recovered true source tangent moved the fixed chord')
                report.update(response=response,original_state=state['sha'],source_index=coverage['index_sha256'],
                              six_jet_and_reference_witness=witness)
                radial.save(path_out,report)
                out[role,order]=dict""")],physical_rows=physical_rows)
    setup=changed(frame.setup,[('    require(np.array_equal(D[keep,:3736],D0)',
            '    oldsetup,D0=keep_frame(a,oldsetup,enlarged,keep)\n    require(np.array_equal(D[keep,:3736],D0)')],
            keep_frame=keep_frame)
    science=changed(original.run,[
        ('    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)',
         "    require(ident==actual_contract,'Different original numerical identity')"),
        ('oldsetup,setup,keep,add,proof,initial=frame.setup(', 'oldsetup,setup,keep,add,proof,initial=checked_setup('),
        ('fields=inputs.fields(', 'fields=checked_fields(')],actual_contract=ident['contract'],
            checked_fields=fields,checked_setup=setup)
    physical=copy(a); physical.request_sha=p['original_request'][1]
    science(physical,parent,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
