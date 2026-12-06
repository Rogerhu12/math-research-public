"""Measure the 1024-angle source and surface strains at the retained 50-degree free-yaw field."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
from textwrap import dedent
import traceback
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_H080_fixed_free50_quarter_radius_sources_after_freezing_the_actual_shell_4f20805d as frozen

old=frozen.original
BASE,check,digest,raw,save=old.BASE,old.check,old.digest,old.raw,old.save
PROGRAM=Path(__file__).resolve()
NEXT,INDEPENDENT=old.next_space,old.independent


def original_data(a,p,folder):
    name,h=p['manifest']
    check(digest(BASE/name)==h,'Different original run manifest')
    manifest=json.loads((BASE/name).read_bytes())
    src=p['archive']
    check(str(manifest['run_id'])==str(src['run_id']) and str(manifest['attempt'])=='2' and
          manifest['source_sha']==src['source_commit'] and manifest['solver_step']=='success' and
          manifest['job']['script']==Path(frozen.__file__).name and p['original_plan'][1] in manifest['job']['args'] and
          manifest['script_sha256']==digest(Path(frozen.__file__)) and
          src['archive_name']=='q151-extension-'+str(src['run_id'])+'-2-'+manifest['job']['name'],
          'Different signed numerical attempt or source implementation')
    path=a.grid_dir/'accepted_fixed_free_50.zip'
    if not path.is_file() or path.stat().st_size!=src['archive_bytes'] or digest(path)!=src['archive_sha256']:
        old.prior.owner.download.archive_download(src,path)
    check(path.stat().st_size==src['archive_bytes'] and digest(path)==src['archive_sha256'],'Different completed 512-angle archive')
    indexed=manifest['outputs']
    with ZipFile(path) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate scientific member')
        def read(name):
            q=Path(name)
            check(not q.is_absolute() and '..' not in q.parts and q.as_posix()==name,'Unexpected relative member')
            b=z.read(name)
            check(len(b)==indexed[name]['bytes'] and sha256(b).hexdigest()==indexed[name]['sha256'],'Different original '+name)
            return b
        def install(name):
            target=folder/name
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(read(name))
        result_name='out50_quarter_radius_membrane_comparison.json'
        term_name='peak_field/terminal.json'
        check(indexed[result_name]['sha256']==p['report_sha256'] and indexed[term_name]['sha256']==p['terminal_sha256'],
              'Different original measured field and surface records')
        report=json.loads(read(result_name));t=json.loads(read(term_name));ptr=json.loads(read('peak_field/progress.json'))
        goal=p['accepted']
        check(report['stage']=='adjacent displacement space measured' and report['physical_dimensions']==[1872,1875] and
              report['allowed_dimensions']==[1866,1869] and report['source']==ptr['rule']=='g5t512' and
              t['stage']=='real source field' and t['origin']==ptr['origin'] and
              t['origin']['control']['index']==10 and t['origin']['control']['theta_deg']==50 and
              t['origin']['control']['direction']=='increasing' and t['full_allowed']==1869 and
              t['endpoint_sha256']==ptr['state_sha256']==report['endpoint']==goal['endpoint'] and
              t['endpoint']==ptr['file'] and t['operator']==goal['operator'] and
              t['final']==ptr['observed']==report['current'] and report['current_face']['grid']==[48,512] and
              ptr['model_contract']['parent']==report['parent'],'Different quarter-radius equilibrium or grip')
        state=read('peak_field/'+t['endpoint'])
        check(sha256(state).hexdigest()==t['endpoint_sha256'],'Different signed state member')
        with np.load(BytesIO(state),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy();m=json.loads(f['metadata'].item())
        check(m['observed']==t['final'] and m['model_contract']==ptr['model_contract'] and
              x.shape==(1875,) and d.shape==(2,) and not d.any() and raw(x)==goal['x']==ptr['x_sha256']
              and raw(d)==goal['d']==ptr['d_sha256'],'Different final physical displacement')
        force={}
        expected={'shell_gradient':(1875,),'contact_gradient':(1875,),'contact_travel_gradient':(2,),
                  'fixed_gap_travel':(2,),'projected_total':(1869,)}
        check(set(t['gradient_arrays'])==set(expected),'Different original force components')
        for k,v in t['gradient_arrays'].items():
            b=read('peak_field/'+v['path'])
            with np.load(BytesIO(b),allow_pickle=False) as f:g=f['values'].copy()
            check(sha256(b).hexdigest()==v['npz_sha256'] and raw(g)==v['raw_sha256']
                  and g.shape==expected[k] and np.isfinite(g).all(),'Different original '+k)
            force[k]=g
        check(raw(force['shell_gradient'])==goal['shell_gradient'],'Different signed 512-angle material force')
        for group in ('new_material_work','new_natural_frame'):
            n=group+'/identity.json'
            doc=json.loads(read(n))
            check(doc['owner']==report['parent'],'Different saved quarter-radius material window')
            install(n)
            for v in doc['arrays'].values():
                n=group+'/'+v['path']
                check(indexed[n]['sha256']==v['npz_sha256'],'Different reference array')
                install(n)
        for label,n in report['previous_field_independent_source_files'].items():
            check(label in ('g3t512','g5t256') and n=='peak_field/independent_'+report['parent']['x']+'_'+label+'.json',
                  'Different original independent half-radius source')
            install(n);install(str(Path(n).with_suffix('.npz')))
    return report,t,ptr,x,d,force


def source_checks():
    # Imported after the K36 physical loader has frozen the original shell implementation.
    import contact_H040_fixed_sync_return105_650_from_measured_512_source_to_1024_4f20805d as angular
    corrector=old.translated(angular.original_corrector,'free_50_solver',[
        ("N==657 and n==650 and nf==0 and ctrl.p.end=='sync' and ctrl.shell.M==8 and ctrl.shell.K==12 and ctrl.shell.h==.4",
         "N==1875 and n==1869 and nf==0 and ctrl.p.end=='free' and ctrl.shell.M==8 and ctrl.shell.K==36 and ctrl.shell.h==.8")],HERE=PROGRAM)
    faces=old.translated(angular.sample_faces,'free_50_surface_grid',[
        ("[('loaded',123,","[('loaded',10,")])
    text=inspect.getsource(angular.run)
    start='    def solve(unused_folder,'
    stop='    def select(fn,edits,**env):'
    check(text.count(start)==text.count(stop)==1,'Different angular-source comparison interface')
    body=dedent(text[text.index(start):text.index(stop)])
    replacements=[
        ('ctrl.W.shape==(657,650)','ctrl.W.shape==(1875,1869)'),
        ("original.prior.PARTS","MATERIAL_PARTS"),
        ('actual_650_field_512_to_1024.json','actual_H080_fixed_free50_1869_source_and_faces.json'),
        ('accepted 650-coordinate field','accepted 1869-direction field'),
        ('        first=ctrl.read(fine,x0,d0)',
         "        face_origin=folder/'original_50_degree_face';face_origin.mkdir(exist_ok=True)\n"
         "        original_faces=sample_faces(face_origin,ctrl,x0,d0,t['hand'],report)\n"
         "        stage.update(stage='angular face comparison at the signed 512-angle field',parent=t['endpoint_sha256'],"
         "input_x=raw(x0),input_d=raw(d0),reference_512=obs,initial_faces=original_faces)\n"
         "        save(resultFile,stage)\n        first=ctrl.read(fine,x0,d0)"),
        ("faces=sample_faces(folder,ctrl,x,d,term['hand'],report)",
         "faces=original_faces if np.array_equal(x,x0) and np.array_equal(d,d0) else sample_faces(folder,ctrl,x,d,term['hand'],report)")]
    for before,after in replacements:
        check(body.count(before)==1,'Different measured source-check interface '+before)
        body=body.replace(before,after)
    return angular,corrector,faces,body


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different free-yaw source registration')
    p=json.loads(a.plan.read_bytes())
    check(p['plan_path']=='parameters/'+PROGRAM.stem+'.json' and
          all(digest(BASE/name)==v for name,v in p['operators'].items()),'Different registered material operators')
    parent=copy(a)
    parent.out=a.grid_dir/'measured_512';parent.grid_dir=a.grid_dir/'original_grid'
    parent.plan=BASE/p['original_plan'][0];parent.plan_sha256=p['original_plan'][1]
    parent.resume=None;parent.resume_sha256=None
    for d in (a.out,a.grid_dir,parent.out,parent.grid_dir):d.mkdir(parents=True,exist_ok=True)
    report,t,ptr,x0,d0,forces=original_data(a,p,parent.out)
    stage={}
    class Completed(Exception):pass

    def existing_axes(folder,ctrl,build,x,d,obs):
        check(folder==parent.out/'peak_field' and raw(x)==report['parent']['x'] and raw(d)==report['parent']['d'] and
              ctrl.operator_identity==report['parent']['operator'],'Different measured half-radius field')
        def missing(*args):raise ValueError('A completed half-radius source is absent from the archive')
        return INDEPENDENT(folder,ctrl,missing,x,d,obs)

    def replay(args,old_plan,current,control,rule,contract,guard,base_contact,old_axes):
        from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
        import contact_H040_M16_pressure_footprint_correct_4f20805d as blocks
        angular,corrector,faces,body=source_checks()
        env=dict(angular.run.__globals__,HERE=PROGRAM,MATERIAL_PARTS=old.prior.owner.PARTS,report=report,t=t,ptr=ptr,x0=x0,d0=d0,
                 forces=forces,a=a,p=p,stage=stage,Completed=Completed,original_corrector=corrector,sample_faces=faces)
        exec(compile(body,str(PROGRAM)+'::original_source_comparison','exec'),env)
        def intercept(ignored):
            return env['solve']
        def signed_window(bulk,joined,face):
            site=report['sites'];win=site['new_window']
            check(face['coordinates']['middle_min']==site['membrane'] and site['wide'] in joined.added.patches and
                  win['source_peak']==dict(chart=site['membrane']['chart'],side=site['membrane']['side'],
                                           q=site['membrane']['q'],u=site['membrane']['u_rad']) and
                  [win]==report['parent']['material_windows'] and win['radius_mm']==site['wide']['radius_mm']/2.,
                  'Different retained quarter-radius window')
            return PeakWindows([win]),site
        next_space=old.translated(NEXT,'signed_quarter_source',[
            ('with_axes=with_axes,next_edits=next_edits','with_axes=intercept,next_edits=next_edits')],
            HERE=Path(frozen.__file__),quarter_window=signed_window,intercept=intercept)
        actual_saved=blocks.saved
        def signed_block(folder,owner,compute):
            if folder in (parent.out/'new_material_work',parent.out/'new_natural_frame'):
                check(owner==report['parent'],'Different original quarter-radius material block')
                def missing():raise ValueError('Missing completed quarter-radius material or natural block')
                return actual_saved(folder,owner,missing)
            return actual_saved(folder,owner,compute)
        with patch.object(blocks,'saved',signed_block):
            return next_space(args,old_plan,current,control,rule,contract,guard,base_contact,old_axes)

    try:
        with patch.object(old,'independent',existing_axes),patch.object(old,'next_space',replay):
            frozen.run(parent)
    except Completed:pass
    return 0 if stage.get('stage')=='angular source and face comparisons received' else 2


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True);cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--minutes',type=float,default=268.);cli.add_argument('--kernel-cache-mib',type=float,default=12000.)
    cli.add_argument('--tile-rings',type=int,default=4)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        save(a.out/'failure_fixed_free50_source.json',dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-4800:]))
        raise
