"""Read two measured H040 compliant/free endpoints and their signed Ritz frame for the common material-phase test."""
import json
from pathlib import Path
from types import MethodType

import numpy as np

from contact_F15_30deg_fine_4f20805d import check,digest,raw
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def read_parents(q,folder):
    run,pack=archive(q,folder)
    with pack as z:
        def doc(k):return json.loads(member(z,run,k))
        def read(prefix,ref):
            name=prefix+ref['path'];a=raw_arrays(z,run,name)['values']
            check(raw(a)==ref['raw_sha256'] and a.shape==tuple(ref['shape']) and
                  run['outputs'][name]['sha256']==ref['npz_sha256'],'Changed measured array '+name)
            return a
        sm=doc('soft_history_summary.json');references=sm['reference_arrays']
        F={k:read('',references[k]) for k in ('H0','A','W')}
        check(sm['stage']=='complete' and sm['producer_sha256']==run['script_sha256']==q['producer_sha256'] and
              sm['plan_sha256']==q['producer_plan_sha256'] and run['outputs']['soft_history_summary.json']['sha256']==q['summary_sha256'] and
              (F['H0'].shape,F['A'].shape,F['W'].shape)==((627,627),(6,627),(627,621)), 'Different measured native fixture')
        fields={}
        for key,identity in q['branches'].items():
            pre='branches/'+key+'/';s=doc(pre+'branch_summary.json');details=doc(pre+'branch_details.json')
            sp=doc(pre+'spectrum.json');grid=doc(pre+'same_grid_physics.json')
            for nm,h in identity['members'].items():
                check(run['outputs'][pre+nm]['sha256']==h,'Different measured field member '+nm)
            endpoint=pre+s['last_field']['file'];a=raw_arrays(z,run,endpoint);m=json.loads(a['metadata'].item())
            x,d=a['x'],a['d'];meas=s['final'];parent=m['model_contract']
            check(s['stage']==details['stage']=='complete' and
                  sm['branches'][key]['summary_sha256']==run['outputs'][pre+'branch_summary.json']['sha256'] and
                  run['outputs'][endpoint]['sha256']==s['last_field']['state_sha256']==identity['endpoint_sha256'] and
                  pre+s['last_field']['file']==identity['endpoint'] and m['observed']==details['final']==meas and
                  s['origin']==m['origin']==details['origin']==sm['histories'][key]['origin'] and
                  (s['origin']['index'],s['origin']['theta_deg'],s['origin']['direction'])==tuple(identity['historical_control']) and
                  x.shape==(627,) and d.shape==(2,) and raw(x)==identity['x_sha256']==meas['x_sha256'] and
                  raw(d)==identity['d_sha256']==meas['d_sha256'] and np.array_equal(d,meas['finger_travel_mm']) and
                  m['rule']==meas['source_rule']=='g5t512' and meas['proper_pose'] and meas['projected_inf']<=2e-5 and
                  (parent['h_mm'],parent['K'],parent['M'],parent['gap'],parent['end'],parent['contact'])==
                  (.4,12,8,'compliant','free',[96,3072,128.,1.]) and
                  all(parent[k+'_sha256']==raw(F[k]) for k in ('A','W','H0')), 'Different physical input at '+key)
            check(sp['owner']['x_sha256']==raw(x) and sp['owner']['d_sha256']==raw(d) and
                  sp['owner']['contract_id']==s['contract_id'] and
                  s['spectrum_head']['dimension']==sp['spectrum']['dimension']==len(sp['spectrum']['sorted_eigenvalues'])==623 and
                  s['spectrum_head']['classification']==sp['spectrum']['classification']==identity['spectrum_classification'] and
                  s['spectrum_sha256']==run['outputs'][pre+'spectrum.json']['sha256'] and
                  grid['actual_x']==raw(x) and grid['actual_d']==raw(d) and grid['grid']==identity['face_grid'],
                  'Different source spectrum or matched face samples')
            G={k:read(pre,v) for k,v in s['terminal_arrays']['files'].items()}
            check(set(G)=={'shell_gradient','contact_gradient','spring_gradient','contact_travel_gradient','projected_total'} and
                  np.array_equal(G['spring_gradient'],d) and G['shell_gradient'].shape==G['contact_gradient'].shape==(627,) and
                  np.allclose(G['projected_total'],np.r_[F['W'].T@(G['contact_gradient']+G['shell_gradient']),G['contact_travel_gradient']+d],
                              rtol=2.e-7,atol=2.e-8),'The two actual spring coordinates or source forces differ')
            fields[key]=dict(x=x,d=d,G=G,origin=s['origin'],final=meas,contract=parent,old_spectrum=s['spectrum_head'],
                             surface=s['surface'],coordinates=s['peak_coordinates'],face_sampling=s['face_sampling'],
                             hand=s['hand'],matched=grid)
    check(set(fields)=={'force_candidate','surface_candidate'} and fields['force_candidate']['contract']==fields['surface_candidate']['contract'],
          'The registered two states do not share the original model')
    return F,fields


def install(old,geom,values,names):
    """Apply the signed material geometry at the caller's own thickness. Stiffness, controls and springs are supplied separately."""
    from contact_common_phase_carrier_fields_4f20805d import shared_shell
    from contact_F15_append_direct_midphases_4f20805d import physical_delta
    check((old.K,old.M,old.h,old.size)==(12,8,.4,627) and old.enrichment==names[:15] and len(names)==27,
          'Different source Ritz basis')
    for key in ('weights','centered','centroid','rings','registration_template','registration_weights','natural_observables'):
        setattr(old,key,values[key])
    for key in ('B','H'):
        setattr(old.basis,key,[values['basis_'+key+'_'+str(i)] for i in range(3)])
    old.s.weights=old.weights;old.area=float(old.weights.sum());old.natural_C=float(old.natural_observables[0])
    old._geom=geom;old.enrichment_coeff={k:values['triangle_'+k] for k in names[:15]}
    old.basis.extra=[values['extra_'+str(i)] for i in range(15)]
    old.gauge=values['gauge'][:,:627];old.observables=values['observables'][:,:627]
    fine=shared_shell(old);fine.enrichment=list(names);fine.enrichment_coeff={k:values['triangle_'+k] for k in names}
    fine.basis.extra=[values['extra_'+str(i)] for i in range(27)]
    fine.gauge=values['gauge'];fine.observables=values['observables'];fine.size=639;fine.s.size=641
    fine.angles=tuple(sorted(set(old.angles)|set(np.arange(7.5,180.,15.))))
    def sample(this,chart,q,u,side):
        field=old.sample(chart,q,u,side)
        natural=np.asarray(geom.jets(chart,np.asarray(q),np.asarray(u),alpha=0.,side=side,markers=False))*(this.scale*150/geom.height)
        for label in names[15:]:
            v=physical_delta(this,geom,chart,q,u,side,float(label[6:]),natural)
            coeff=this.enrichment_coeff[label]
            for j,existing in enumerate(field.basis.extra):v-=coeff[j]*existing
            field.basis.extra.append(v/coeff[-1])
        field.size=this.size
        return field
    fine.sample=MethodType(sample,fine)
    return fine


def geometry_arrays(q,work,directory):
    run,pack=archive(q,work)
    with pack as z:
        meta=json.loads(member(z,run,'captured_native/capture.json'))
        check(run['outputs']['captured_native/capture.json']['sha256']==q['capture_sha256'] and
              meta['owner']['source_geometry']==run['source_fields_sha256'],'Different original material geometry')
        value={}
        for name,ref in meta['arrays'].items():
            a=raw_arrays(z,run,ref['path'])['values']
            check(raw(a)==ref['raw_sha256'] and a.shape==tuple(ref['shape']) and a.dtype.str==ref['dtype'] and
                  run['outputs'][ref['path']]['sha256']==ref['npz_sha256'],'Changed native material array '+name)
            value[name]=a
    gs={k[5:]:v for k,v in value.items() if k.startswith('grid_')}
    check(set(gs)==set('q u w d dq dqq side polar polq polqq y0 yr samples spec k'.split()) and
          all(raw(gs[k])==v for k,v in meta['owner']['coordinates'].items()) and
          all(raw(value['triangle_'+k])==v for k,v in meta['owner']['phase']['native_coefficients'].items()),
          'Different material source chart')
    directory.mkdir(parents=True,exist_ok=True)
    fn=directory/'ritzgrid6_16_128_0.05000_2.npz'
    if fn.is_file():
        with np.load(fn,allow_pickle=False) as z:check(set(z.files)==set(gs) and all(raw(z[k])==raw(v) for k,v in gs.items()),'Different onsite grid')
    else:
        tmp=fn.with_suffix('.writing')
        with tmp.open('wb') as out:np.savez(out,**gs)
        tmp.replace(fn)
    return meta['enrichment_order'],value
