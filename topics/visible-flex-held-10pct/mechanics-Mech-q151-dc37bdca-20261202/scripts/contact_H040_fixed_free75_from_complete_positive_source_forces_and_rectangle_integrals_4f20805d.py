"""Continue the 75-degree held field from its two completed positive material sources."""
from copy import copy
from hashlib import sha256
from io import BytesIO
import argparse
import json
import os
from pathlib import Path
import sys
from unittest.mock import patch
from zipfile import ZipFile

import contact_H040_fixed_free75_positive_material_sources_on_the_registered_numerical_dispatch_4f20805d as dispatch

if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in dispatch.PROFILE.items()):
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],dict(os.environ,**dispatch.PROFILE))

import numpy as np
import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as physical

ROOT,check,raw=physical.BASE,physical.check,physical.raw


def inputs(a,p):
    request=physical.signed(p['original_plan'])
    result=physical.signed(p['measured_result'])
    manifest=physical.signed(p['original_manifest'])
    archive=p['original_archive'];expected=p['original_dispatch']
    check(physical.digest(Path(dispatch.__file__))==expected[1]==manifest['script_sha256'] and
          physical.digest(dispatch.WORKER)==dispatch.WORKER_DIGEST==p['positive_worker'][1]
          and Path(physical.__file__).resolve()==dispatch.WORKER.resolve() and
          dispatch.PLAN_DIGEST==p['original_plan'][1] and dispatch.PLAN.resolve()==(ROOT/p['original_plan'][0]).resolve()
          and physical.digest(Path(physical.panels.__file__))==request['panel_kernel_sha256'],
          'Different native dispatch, positive material rule or original field request')
    args=manifest['job']['args']
    check(manifest['solver_step']=='success' and manifest['case']==manifest['job']['name'] and
          manifest['job']['script']==Path(dispatch.__file__).name and args[args.index('--plan-sha256')+1]==dispatch.PLAN_DIGEST
          and str(manifest['run_id'])==str(archive['run_id']) and str(manifest['attempt'])=='1'
          and manifest['source_sha']==archive['source_commit'] and manifest['request_sha256']==p['run_request_sha256']
          and archive['archive_name']=='q151-extension-'+str(archive['run_id'])+'-1-'+manifest['case'],
          'Different measured source archive')
    check(request['case']==result['case']=='fixed_free75' and request['correct'] is False
          and request['fixture']==[.4,'fixed','free',15] and request['angular_background']==512
          and request['W_shape']==[1830,1824] and request['A_shape']==[6,1830] and len(request['sites'])==1
          and result['stage']=='actual positive rules at the retained material field' and len(result['accepted_updates'])==0
          and result['original_field']==request['endpoint'] and result['endpoint_x']==result['original_x']==request['x']
          and result['endpoint_d']==result['original_d']==request['d'] and result['operator']==request['operator']
          and result['current']==result['primary']['orders']['8']['actual'] and result['current']['projected_inf']>2e-5
          and result['positive_source_stationarity']=={'G34':False,'G38':False,'G54':False,'G58':False},
          'Different positive material sources, physical coordinates, direction set or starting residual')
    return request,result,manifest


def restore_measured(a,p,request,r,manifest):
    archive=a.grid_dir/'completed_positive_sources_at_75.zip'
    physical.download(p['original_archive'],archive)
    stem='material_fields/'+request['x']+'_'+request['d']+'/'
    catalog=manifest['outputs']
    used={}
    with ZipFile(archive) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate material source archive member')
        def member(name,install=False):
            item=catalog[name]
            check(z.getinfo(name).file_size==item['bytes'],'Different size of original material record')
            b=physical.extract(z,a.out if install else None,name,item['sha256'])
            if install:used[name]=item
            return b
        check(json.loads(member('positive_material_rules_and_measured_held_field.json'))==r and
              json.loads(member('actual_75_material_frame_dispatch.json'))['dispatch']==dispatch.PROFILE,
              'Different original source output or numerical dispatch')
        for order,block in [(3,r['radial_comparison']),(5,r['primary'])]:
            tag='g%dt512'%order
            check(json.loads(member(stem+tag+'_measured.json',True))==block,'Different retained source comparison')
            folder=stem+tag+'/'
            with np.load(BytesIO(member(folder+'material_rectangles.npz',True)),allow_pickle=False) as f:
                meta=json.loads(f['metadata'].item());owner=json.loads(meta['field'])
                e,g,c=(f[k].copy() for k in ('energy','gradient','counters'))
            check((owner['x'],owner['d'],owner['model'])==(request['x'],request['d'],request['operator'])
                  and owner['sites']==request['sites'] and owner['orders']==[4,8]
                  and owner['rule']['order']==order and owner['rule']['nt']==512
                  and meta['done']==meta['total']==block['meridional_spans'] and meta['done']>0
                  and [raw(y) for y in (e,g,c)]==meta['payload'] and e.shape==(3,2) and g.shape==(3,1830)
                  and c.shape==(5,) and c[1:3].tolist()==block['new_rectangle_nodes'],'Different complete material rectangle cursor')
            for n in (4,8):
                sec=block['orders'][str(n)]
                obs=sec['actual']
                check(obs['source_rule']==tag+'_rect'+str(n) and obs['operator_identity']==request['operator'] and
                      (obs['x_sha256'],obs['d_sha256'])==(request['x'],request['d']) and not sec['allowed'],
                      'Different retained order or measured field')
                for k,size in [('projected_total',1824),('shell_gradient',1830)]:
                    dep=sec['arrays'][k];name=folder+'order_'+str(n)+'/'+dep['path']
                    check(catalog[name]['sha256']==dep['npz_sha256'],'Different retained '+k+' archive link')
                    with np.load(BytesIO(member(name,True)),allow_pickle=False) as f:v=f['values'].copy()
                    check(raw(v)==dep['raw_sha256'] and list(v.shape)==dep['shape']==[size] and np.isfinite(v).all(),
                          'Different retained complete '+k)
        check(set(used)=={name for name in catalog if name.startswith(stem)} and len(used)==12,
              'Incomplete signed starting material source')
    physical.save(a.out/'restored_complete_1824_material_sources.json',dict(original_archive=p['original_archive'],
        x=request['x'],d=request['d'],operator=request['operator'],members=used,current=r['current'],
        original_projected_differences=r['projected_differences'],new_initial_source_integrations=0))


def run(a):
    p=physical.signed([str(a.request),a.request_sha])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    req,r,manifest=inputs(a,p)
    restore_measured(a,p,req,r,manifest)
    initial=physical.after
    def correct(parent,case,ctrl,make,x,d,previous,g,origin,contract,guard,stored):
        check(case==req and parent.plan_sha256==dispatch.PLAN_DIGEST and r['origin']==origin and
              r['operator']==ctrl.operator_identity and (raw(x),raw(d))==(r['original_x'],r['original_d']),
              'Different held control before the positive correction')
        # Use the new request for subsequent accepted-state checkpoints and keep the material rule from the measured source.
        current=copy(parent);current.plan=a.request;current.plan_sha256=a.request_sha
        return initial(current,dict(case,correct=True),ctrl,make,x,d,previous,g,origin,contract,guard,stored)
    old=copy(a);old.plan=dispatch.PLAN;old.plan_sha256=dispatch.PLAN_DIGEST
    with patch.object(physical,'after',correct):
        return physical.run(old)

if __name__=='__main__':
    import traceback
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('request','cache','grid-dir','out'):cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    cli.add_argument('--minutes',type=float,default=270.);cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        physical.save(a.out/'actual_1824_positive_correction_stop.json',dict(type=type(exc).__name__,error=str(exc),
            trace=traceback.format_exc()[-5500:]))
        raise
