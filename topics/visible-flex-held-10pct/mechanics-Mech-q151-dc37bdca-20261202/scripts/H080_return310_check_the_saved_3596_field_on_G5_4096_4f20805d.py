"""Test the old 3596-direction point on G5/4096. No equilibrium update or new face evaluation."""
import argparse
import ast
import hashlib
from io import BytesIO
import json
import os
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile
import time

os.environ['OPENBLAS_CORETYPE']='Zen'
os.environ['NPY_DISABLE_CPU_FEATURES']='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'
import H080_return310_read_fifteenth_endpoint_then_apply_original_rules_4f20805d as parent

np,io,raw,check=parent.np,parent.io,parent.raw,parent.check
HERE=Path(__file__).resolve()
OUT='H080_return310_saved_3596_on_G5_4096.json'
BASE_PLAN=['parameters/H080_return310_supplementary_3599_g3t4096_4f20805d.json',
           '08bf4b07850b1a9a097115f0632beede9ed92d0d8913db4ba339f86a093268bf']
OLD=['parameters/contact_H080_fixed_sync_return310_half_radius_from_signed_four_peak_windows_4f20805d.json',
     '47dfa46ea4aefb6d6fc0a4894b7b5e452afe8675cd120b5b8d733ce41ff5ca37']
FINE=['results/runs/48610810184/extension-1-H080-return310-replay-the-current-contact-only-in-AVX2/output/'
      'actual_H080_return310_step15_original_contact_and_columns.json',
      '4bf46102ddeac859758d3bacca58707a9cd47ae7bfdfd332e4ab5f1ba1c5bd88']


def read_low(stage,plan):
    """Take the exact original load_field routine, binding its ZIP to the already materialized 606 member."""
    name='scripts/contact_H080_fixed_sync_return310_half_radius_at_common_surface_extremum_4f20805d.py'
    path=io.signed([name,plan['operators'][name]])
    spec=plan['archive']
    saved=stage.grid_dir/'original_peak_inputs'/'15987570927.zip'
    check(spec['archive_id']==15987570927 and saved.stat().st_size==spec['archive_bytes']
          and io.digest(saved)==spec['archive_sha256'],'Different 3596 donor')
    root=stage.grid_dir/'low3596'
    root.mkdir(exist_ok=True)
    io.write(root/'actual_3596.zip',saved.read_bytes())
    body=ast.parse(path.read_bytes())
    fn,=[f for f in body.body if isinstance(f,ast.FunctionDef) and f.name=='load_field']
    def no_download(*args):
        raise ValueError('Expected original 3596 ZIP in the checked material inputs')
    ns=dict(np=np,BASE=io.BASE,digest=io.digest,check=check,raw=raw,hashlib=hashlib,
            ZipFile=ZipFile,BytesIO=BytesIO,json=json,
            retained=SimpleNamespace(transport=SimpleNamespace(archive_download=no_download)))
    exec(compile(ast.Module(body=[fn],type_ignores=[]),str(path),'exec'),ns)
    return ns['load_field'](SimpleNamespace(grid_dir=root),plan,root)


def lower_control(frame,blocks,stream,contract,out):
    from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
    original=frame.ctrl
    w=parent.fill(frame,blocks,out)
    W=w[:3603,:3596].copy()
    A=original.ex.constraint_rows[:,:3603].copy()
    H=frame.model_H[:3603,:3603].copy()
    H[:3555,3555:3591]=blocks['cross']
    H[3555:3591,:3555]=blocks['cross'].T
    H[3555:3591,3555:3591]=blocks['small']
    ids=parent.direct.matrix_ids((A,W,H))
    check(ids=={k:contract[k] for k in ids} and contract['source']=='g5t2048'
          and not np.any(w[3603:,:3596]) and not np.any(original.A[:,3603:]),
          'Different original lower constrained space')
    out['lower_matrices']=ids
    bulk,foot=stream.old,stream.foot.old
    owner=contract['parent']
    check(bulk.size==3555 and len(bulk.basis.extra)==27 and stream.size==3606 and
          foot.size==48 and stream.foot.added.size==3 and foot.old.patches==owner['original_windows']
          and foot.added.patches==owner['added_windows'],'Different two pressure or four peak windows')
    stream.foot=foot
    stream.size=3603
    sh=augmented_shell(bulk,foot)
    cp=augmented_contact(type(original.cp)(bulk,96,3072,10.),sh,foot)
    sh._reference=H
    def whiten(rows):
        expected=A if len(rows)==7 else A[:6]
        check(rows.shape==expected.shape and
              max(np.linalg.norm(rows-expected,axis=1)/np.linalg.norm(expected,axis=1))<2e-10,
              'Different original six upper rows or lower synchronous yaw')
        return W if len(rows)==7 else None
    sh.whitener=whiten
    try:
        ex=type(original.ex)(sh,None,original.p)
    finally:
        del sh.whitener
    ex.W=W
    ex.Wrel=None
    ex.constraint_rows=A
    identity=hashlib.sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
    ctrl=type(original)(sh,ex,cp,W,original.p,original.theta,identity)
    ctrl.refine_contact_switch=True
    return ctrl


def compare_spaces(low,high,left,right):
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    fields=parent.observables(low)
    target=parent.observables(high)
    for key in ('contact_J','finger_J','total_potential_J','amplitude_ratio',
                'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'):
        fields[key],target[key]=low[key],high[key]
    for key in ('finger_N','finger_travel_mm'):
        for i in range(2):
            name=key+'_'+str(i)
            fields[name],target[name]=low[key][i],high[key][i]
    scalar={k:compare(v,target[k],near_zero=k.endswith('_Nm')) for k,v in fields.items()}
    def face(row):
        values=dict(row['envelope'])
        for key,value in row['coordinates'].items():
            values[key]=value['strain']
        check(len(row['envelope'])==11 and len(row['coordinates'])==6 and len(values)==17,
              'Different common 96 by 512 face quantities')
        return values
    f,g=face(left),face(right)
    mesh={k:compare(v,g[k]) for k,v in f.items()}
    adjacent={k:mesh[k] if k.endswith('_max_abs_strain') else v for k,v in scalar.items()}
    return dict(source=scalar,common_face_96_512=mesh,original_adjacent=adjacent,
                failed=[k for k,v in adjacent.items() if v['within_two_percent'] is False],
                failed_face=[k for k,v in mesh.items() if v['within_two_percent'] is False],
                failed_source=[k for k,v in scalar.items() if v['within_two_percent'] is False])


def measure(a,p,out):
    check(p['inputs']==[BASE_PLAN,OLD,FINE] and p['mode']=='g5t4096' and
          p['dimensions']==[3596,3599],'Unexpected lower-space request')
    q,b,high=map(io.doc,p['inputs'])
    for ref in q['implementation'].values():
        io.signed(ref)
    fine=high['observation']
    check(q['physical']==p['physical'] and q['frame']==p['frame'] and
          high['complete'] and high['passes_this_source'] and high['replay_identical'] and
          high['stationary_on_this_rule'] and high['accepted']==15 and
          high['point']==[fine['x_sha256'],fine['d_sha256']] and
          high['mode']==fine['source_rule']=='g5t4096' and
          fine['projected_inf']<=p['threshold'] and fine['constraint_residual']<1e-7 and fine['proper_pose'],
          'Different fine reference')
    physical=io.doc(p['physical'])
    blocks=parent.original_pressure(a,q['reference'])
    stage=SimpleNamespace(cache=a.cache,grid_dir=a.grid_dir/'build',out=a.grid_dir/'build'/'output',
                          minutes=a.minutes,tile_rings=4,kernel_cache_mib=0.)
    stage.out.mkdir(exist_ok=True,parents=True)
    deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>deadline:
            raise TimeoutError('3596 material measurement stopped')
    out.pop('passes_this_source',None)
    out.update(inputs=p['inputs'],mode=p['mode'],threshold=p['threshold'],new_face_evaluations=0,
               stationary_on_this_rule=None,original_adjacent_supported=None)
    with parent.src.measured_frame(stage,physical['measured_archive'],guard) as frame:
        t,ptr,x,d,old=read_low(stage,b)
        rule=frame.make(5,4096,32,0.)
        dest=a.out/'sources'/'g5t4096'
        dest.mkdir(exist_ok=True,parents=True)
        try:
            ctrl=lower_control(frame,blocks,rule.stream,ptr['model_contract'],out)
            check(out['original_matrices']==high['original_matrices'] and
                  t['operator']==ctrl.operator_identity and not ctrl.soft and ctrl.p.gtol==p['threshold']
                  and ctrl.theta==np.deg2rad(310) and t['origin']['direction']=='decreasing'
                  and raw(d)==fine['d_sha256'] and
                  [rule.stream.rule[k] for k in ('order','nt','cap_panels')]==[5,4096,32],
                  'Different registered 3596 operator, fixture or source')
            out.update(point=[raw(x),raw(d)],lower_endpoint=t['endpoint_sha256'],
                       lower_operator=t['operator'],fine_point=high['point'],
                       original_lower_2048_residual=t['final']['projected_inf'],
                       source_rule=rule.stream.rule,tiles=len(rule.stream.schedule))
            parent.probe.save(a.out/OUT,out)
            import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as common
            from contact_F15_native_frame_replay_4f20805d import preserve_arrays
            common.radial(dest,ctrl,x,d,rule,t['origin'])
            _,proj,obs=ctrl.read(rule,x,d)
            gs=rule(x)[1]
            check(rule.traversals==1 and obs['source_rule']==p['mode'] and
                  [obs['x_sha256'],obs['d_sha256']]==out['point'] and
                  proj.shape==(3596,) and gs.shape==(3603,) and np.isfinite(proj).all(),
                  'Different original low field or integration')
            out.update(new_shell_integrations=rule.traversals,observation=obs,
                       stationary_on_this_rule=ctrl.allowed(obs),governing_index_zero_based=int(np.argmax(abs(proj))))
            arrays=dict(shell_gradient=gs,projected_total=proj)
            out['arrays']=preserve_arrays(dest,arrays)
            parent.probe.save(a.out/OUT,out)
            ec,gc,gd,_,_=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
            check(raw(ctrl.W.T@(gs+gc))==raw(proj) and abs(ec/1000-obs['contact_J'])<1e-14,
                  'Different repeated same-point contact')
            out['arrays'].update(preserve_arrays(dest,dict(contact_gradient=gc,contact_travel_gradient=gd)))
            out['contact_vs_saved_2048']={k:dict(identical=raw(v)==raw(old[k]),
                  max_abs=float(np.max(abs(v-old[k])))) for k,v in
                  [('contact_gradient',gc),('contact_travel_gradient',gd)]}
            from contact_H040_strain_peak_material_windows_4f20805d import compare
            fresh=parent.observables(obs)
            out['same_point_2048_to_4096']={k:compare(v,fresh[k])
                for k,v in parent.observables(t['final']).items()}
            out['comparison']=compare_spaces(obs,fine,t['face'],high['faces']['96x512'])
            out.update(complete=True,original_adjacent_supported=bool(ctrl.allowed(obs) and not out['comparison']['failed']))
        finally:
            rule.stream.close()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    with patch.multiple(parent,HERE=HERE,OUT=OUT,measure=measure):
        parent.run(parser.parse_args())
