"""Correct the 90-degree compliant synchronous fixture from its complete material and spring forces."""
import argparse
from copy import copy
from io import BytesIO
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as physical

check, digest, raw = physical.check,physical.digest,physical.raw


def sources(a, p):
    req=physical.signed(p['physical_plan'])
    doc=physical.signed(p['measured_document'])
    mf=physical.signed(p['original_manifest'])
    arc=p['original_archive']
    check(digest(Path(physical.__file__))==mf['script_sha256']==p['producer'][1] and
          Path(physical.__file__).resolve()==(physical.BASE/p['producer'][0]).resolve() and
          digest(Path(physical.panels.__file__))==req['panel_kernel_sha256'] and
          mf['job']['script']==Path(physical.__file__).name and mf['job']['name']==mf['case'] and
          mf['solver_step']=='success' and str(mf['run_id'])==str(arc['run_id']) and str(mf['attempt'])=='1' and
          mf['source_sha']==arc['source_commit'] and mf['request_sha256']==p['run_request_sha256'] and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+mf['case'] and
          mf['job']['args'][mf['job']['args'].index('--plan-sha256')+1]==p['physical_plan'][1],
          'Different measured 90-degree material calculation')
    check(req['case']==doc['case']=='soft_sync90' and req['fixture']==[.8,'compliant','sync',18] and
          req['correct'] is False and req['W_shape']==[651,644] and req['A_shape']==[7,651] and len(req['sites'])==4 and
          req['angular_background']==512 and doc['stage']=='actual positive rules at the retained material field' and
          doc['accepted_updates']==[] and doc['origin']['index']==18 and doc['origin']['theta_deg']==90 and
          doc['original_field']==req['endpoint'] and doc['operator']==req['operator'] and
          doc['endpoint_x']==doc['original_x']==req['x'] and doc['endpoint_d']==doc['original_d']==req['d'] and
          doc['current']==doc['primary']['orders']['8']['actual'] and
          doc['positive_source_stationarity']=={'G34':False,'G38':False,'G54':False,'G58':False},
          'Different physical state, two springs or recorded positive sources')
    return req,doc,mf


def restore(a,p,req,result,manifest):
    path=a.grid_dir/'complete_positive_sources_at_90.zip'
    arc=p['original_archive']
    physical.download(arc,path)
    check(path.stat().st_size==arc['archive_bytes'] and digest(path)==arc['archive_sha256'],'Different completed material archive')
    catalog=manifest['outputs'];stem='material_fields/'+req['x']+'_'+req['d']+'/';recovered={}
    with ZipFile(path) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate archive member')
        def member(name,install=True):
            record=catalog[name]
            check(z.getinfo(name).file_size==record['bytes'],'Different material member size')
            b=physical.extract(z,a.out if install else None,name,record['sha256'])
            if install:recovered[name]=record
            return b
        check(json.loads(member('positive_material_rules_and_measured_held_field.json',False))==result,
              'Different measured source sums and spring loads')
        for order,source in [(3,result['radial_comparison']),(5,result['primary'])]:
            tag='g%dt512'%order;folder=stem+tag+'/'
            check(json.loads(member(stem+tag+'_measured.json'))==source,'Different radial or angular material comparison')
            with np.load(BytesIO(member(folder+'material_rectangles.npz')),allow_pickle=False) as f:
                meta=json.loads(f['metadata'].item());owner=json.loads(meta['field'])
                e,g,c=(f[k].copy() for k in ('energy','gradient','counters'))
            check((owner['x'],owner['d'],owner['model'])==(req['x'],req['d'],req['operator']) and
                  owner['sites']==req['sites'] and owner['orders']==[4,8] and owner['rule']['order']==order and
                  owner['rule']['nt']==512 and meta['done']==meta['total']==source['meridional_spans']==95 and
                  e.shape==(3,2) and g.shape==(3,651) and c.shape==(5,) and [raw(a) for a in (e,g,c)]==meta['payload'] and
                  c[1:3].tolist()==source['new_rectangle_nodes'],'Different completed positive source rectangles')
            for n in (4,8):
                section=source['orders'][str(n)];obs=section['actual']
                check(obs['source_rule']==tag+'_rect'+str(n) and not section['allowed'] and
                      (obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])==(req['x'],req['d'],req['operator']) and
                      len(obs['finger_N'])==len(obs['finger_travel_mm'])==2,'Different finger-supported field')
                for key,size in [('shell_gradient',651),('projected_total',646)]:
                    ref=section['arrays'][key];name=folder+'order_'+str(n)+'/'+ref['path']
                    check(catalog[name]['sha256']==ref['npz_sha256'] and
                          catalog[name]['npy_raw_payload_sha256']['values.npy']==ref['raw_sha256'],'Different signed material force member')
                    with np.load(BytesIO(member(name)),allow_pickle=False) as f:v=f['values'].copy()
                    check(v.shape==(size,) and list(v.shape)==ref['shape'] and raw(v)==ref['raw_sha256'] and
                          np.isfinite(v).all(),'Different physical or projected force')
        bg=stem+'g3t512/original_uniform_tiles/current_source_partial.npz'
        with np.load(BytesIO(member(bg)),allow_pickle=False) as f:
            meta=json.loads(f['metadata'].item());who=json.loads(meta['identity'])
            sums,grad,peaks=(f[k].copy() for k in ('sums','gradient','peaks'))
        check(meta['next_tile']==who['tiles']>0 and
              (who['x'],who['travel'],who['operator'])==(req['x'],req['d'],req['operator']) and
              who['size']==651 and who['source']['order']==3 and who['source']['nt']==512 and who['origin']==result['origin'] and
              [raw(a) for a in (sums,grad,peaks)]==meta['payload'] and
              sums.shape==(3,) and grad.shape==(651,) and peaks.shape==(3,2),'Different independent original radial background')
        check(len(recovered)==13 and set(recovered)=={name for name in catalog if name.startswith(stem)},
              'Incomplete original 90-degree field acquisition')
    physical.save(a.out/'received_complete_soft_sync_90_positive_sources.json',dict(original_archive=arc,origin=result['origin'],
        x=req['x'],d=req['d'],source_stationarity=result['positive_source_stationarity'],current=result['current'],members=recovered,
        completed_background_tiles=meta['next_tile'],new_integrations_at_starting_field=0))


def run(a):
    p=physical.signed([str(a.request),a.request_sha])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    req,result,manifest=sources(a,p)
    restore(a,p,req,result,manifest)
    advance=physical.after
    def correct(original,case,ctrl,make,x,d,previous,g,origin,contract,guard,stored):
        check(case==req and original.plan_sha256==p['physical_plan'][1] and origin==result['origin'] and
              ctrl.soft and ctrl.stiffness==1. and ctrl.p.gtol==2e-5 and ctrl.p.end=='sync' and
              ctrl.operator_identity==req['operator'] and (raw(x),raw(d))==(req['x'],req['d']) and
              np.array_equal(np.asarray(result['current']['finger_travel_mm']),d) and
              g.shape==(651,) and ctrl.W.shape==(651,644) and ctrl.A.shape==(7,651),
              'Different actual source, spring displacements or synchronous 90-degree constraint')
        child=copy(original);child.plan=a.request;child.plan_sha256=a.request_sha
        return advance(child,dict(case,correct=True),ctrl,make,x,d,previous,g,origin,contract,guard,stored)
    prior=copy(a);prior.plan=physical.BASE/p['physical_plan'][0];prior.plan_sha256=p['physical_plan'][1]
    with patch.object(physical,'after',correct):
        return physical.run(prior)


if __name__=='__main__':
    import traceback
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('request','grid-dir','cache','out'):cli.add_argument('--'+k,required=True,type=Path)
    cli.add_argument('--request-sha',required=True)
    cli.add_argument('--minutes',type=float,default=270.);cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        physical.save(a.out/'actual_soft_sync_90_positive_correction_stop.json',dict(type=type(exc).__name__,reason=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
