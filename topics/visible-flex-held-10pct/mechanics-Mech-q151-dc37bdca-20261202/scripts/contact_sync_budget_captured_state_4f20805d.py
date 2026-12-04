"""Load a measured H040 or H060 synchronous budget endpoint, its actual frame and signed shell force."""
import json
from hashlib import sha256
from types import MethodType

import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_inputs_4f20805d import member,raw_arrays
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def read(q, folder, *, materialize_native=True):
    r,pack=branch_archive(q['anchor'],folder)
    origin=q['anchor']
    with pack as z:
        for k,sha in origin['members'].items():
            check(r['outputs'][k]['sha256']==sha,'Changed signed budget member '+k)
        def doc(name):return json.loads(member(z,r,name))
        pfile=origin['pointer']
        status=doc('single_force_progress.json');p=doc(pfile)
        base=pfile.rsplit('/',1)[0]+'/'
        xstate=raw_arrays(z,r,base+p['file']);x=xstate['x'];d=xstate['d']
        meta=json.loads(xstate['metadata'].item());gfile=base+'saved_g5_'+raw(x)+'.npz'
        source=raw_arrays(z,r,gfile);g=source['gradient'];contract=p['model_contract']
        gm=json.loads(source['metadata'].item())
        obs=p['observed'];own=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
        target=(contract['fixture'],contract['index'],p['origin']['direction'])
        expected={('h040-fixed-sync',123,'decreasing'):(.4,'fixed',105.,'frames.json','files',0),
                  ('h060-compliant-sync',126,'decreasing'):(.6,'compliant',90.,'frame.json','arrays',2)}
        check(target in expected,'Different synchronous hand or time branch')
        h,gap,theta,frame_file,table,nf=expected[target]
        source_frame=doc(frame_file);audit=doc('frame_identity_audit.json')
        cap=doc('captured_native/capture.json')
        check(r['solver_step']=='failure' and r['script_sha256']==origin['producer_sha256']
              and r['job']['args'][r['job']['args'].index('--plan-sha256')+1]==status['continuation_plan']==origin['producer_plan_sha256']
              and doc('failure_small.json')['error']=='TimeoutError' and status['stage']=='G5 accepted descent'
              and status['target']==q['target'] and status['active_pointer']==pfile and status['last']==obs
              and status['original_frame_sha256']==r['outputs'][frame_file]['sha256']
              and status['frame_raw_equal'] and audit['raw_owner_equal'] and cap['owner']==audit['current_owner']
              and cap['owner']['source_geometry']==r['source_fields_sha256'] and len(cap['arrays'])==84,
              'Different source chart, calculation stage or budget')
        check((p['rule'],meta['rule'],contract['gap'],contract['end'],contract['contact'])==
              ('g5t512','g5t512',gap,'sync',[48,1536,128.,1.]) and
              abs(contract['theta_deg']-theta)<1e-12 and meta['origin']==p['origin'] and meta['model_contract']==contract
              and meta['observed']==obs and obs['source_rule']=='g5t512' and
              x.shape==g.shape==(639,) and d.shape==(2,) and raw(x)==p['x_sha256']==obs['x_sha256']==gm['x']
              and raw(d)==p['d_sha256']==obs['d_sha256'] and np.array_equal(d,obs['finger_travel_mm'])
              and (np.all(d>0) if nf else not np.any(d))
              and gm['owner']==own and raw(g)==gm['g']==status['gradient_sha256']==origin['shell_gradient_sha256']
              and abs(gm['Nmm']/1000.-obs['shell_J'])<1e-12 and obs['proper_pose']
              and obs['constraint_residual']<1e-7 and obs['projected_inf']>2e-5
              and origin['members'][base+p['file']]==p['state_sha256'],'Different last measured displacement, spring or physical gradient')
        def arr(ref):
            vv=raw_arrays(z,r,ref['path'])['values']
            check(raw(vv)==ref['raw_sha256'] and list(vv.shape)==ref['shape']
                  and r['outputs'][ref['path']]['sha256']==ref['npz_sha256']
                  and ('dtype' not in ref or vv.dtype.str==ref['dtype']),'Different raw archived array '+ref['path'])
            return vv
        frame={k:arr(source_frame[table][k]) for k in ('H0','A_sync','W_sync')}
        check((frame['H0'].shape,frame['A_sync'].shape,frame['W_sync'].shape)==((639,639),(7,639),(639,632))
              and raw(frame['A_sync'])==contract['A'] and raw(frame['W_sync'])==contract['W'],
              'Different native material reference or seven controlled rows')
        values={}
        for name,ref in cap['arrays'].items():
            v=arr(ref)
            if materialize_native:
                values[name]=v
            del v
        measured=dict(registration=origin,fixture=contract['fixture'],original_stage=status['stage'],initial=status['start'],
                      last=obs,owner=own,field_sha256=p['state_sha256'],material_gradient_sha256=raw(g),raw_geometry_arrays=len(cap['arrays']),
                      frame={k:dict(shape=list(v.shape),raw_sha256=raw(v)) for k,v in frame.items()},
                      actual_theta_deg=contract['theta_deg'],remaining_stationarity=obs['projected_inf'],allowed=632+nf,
                      equilibrium_accepted=False,source_integrations=0)
    return dict(arrays=values,native=cap,frame=frame,x=x,d=d,g=g,header=gm,origin=p['origin'],contract=contract,
                observed=obs,receipt=measured,h=h,gap=gap,owner=own,geometry=r['source_fields_sha256'])


def install(cache, folder, p, geometry):
    """Keep native factors and the producer's direct off-grid six-jet formula in the same coordinates."""
    from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
    from contact_F15_append_direct_midphases_4f20805d import physical_delta
    from free_shell_4f20805d import FreeShell

    values = p['arrays']
    info = p['native']
    grid = {k[5:]:v for k,v in values.items() if k.startswith('grid_')}
    check(set(grid)==set('q u w d dq dqq side polar polq polqq y0 yr samples spec k'.split()) and
          all(raw(grid[k])==h for k,h in info['owner']['coordinates'].items()) and
          grid['y0'].shape==(6,168,128,3) and grid['samples'].shape==(6,168,256,3), 'Incomplete actual geometry')
    folder.mkdir(parents=True, exist_ok=True)
    file=folder/'ritzgrid6_16_128_0.05000_2.npz'
    if file.exists():
        with np.load(file,allow_pickle=False) as prior:
            check(set(prior.files)==set(grid) and all(raw(prior[k])==raw(grid[k]) for k in grid),
                  'A different native material grid occupies the destination')
    else:
        tmp=file.with_suffix('.writing')
        with tmp.open('wb') as stream:
            np.savez(stream,**grid)
        tmp.replace(file)
    old=FreeShell(cache,16,128,12,8,p['h'],grid_dir=folder)
    check(all(raw(getattr(old.grid,k))==raw(v) for k,v in grid.items()),'Grid changed when constructing FreeShell')
    names=info['enrichment_order']
    added=['phase_'+format(deg,'g') for deg in np.arange(7.5,180.,15.)]
    check(old.enrichment==names[:15] and names[15:]==added and old.basis.size==612 and
          all(raw(values['triangle_'+name])==h for name,h in info['owner']['phase']['native_coefficients'].items()),
          'Different phase basis or regular shell size')
    old._geom=TiledGeometry(geometry)
    for key in ('B','H'):
        setattr(old.basis,key,[values['basis_'+key+'_'+str(i)] for i in range(3)])
    old.basis.extra=[values['extra_'+str(i)] for i in range(15)]
    old.enrichment_coeff={name:values['triangle_'+name] for name in names[:15]}
    for k in ('natural_observables','weights','rings','registration_weights','registration_template','centroid','centered'):
        setattr(old,k,values[k])
    old.s.weights=old.weights
    old.area=float(old.weights.sum())
    old.natural_C=float(old.natural_observables[0])
    old.gauge=values['gauge'][:,:627];old.observables=values['observables'][:,:627]
    fine=shared_shell(old);fine.enrichment=list(names)
    fine.enrichment_coeff={name:values['triangle_'+name] for name in names}
    fine.basis.extra=[values['extra_'+str(i)] for i in range(27)]
    fine.size=639;fine.s.size=641
    fine.gauge=values['gauge'];fine.observables=values['observables'];fine._reference=p['frame']['H0']
    fine.angles=tuple(sorted(set(old.angles)|set(np.arange(7.5,180.,15.))))

    def sample(this,chart,q,u,side):
        field=old.sample(chart,q,u,side)
        geom=this._geom
        natural=np.asarray(geom.jets(chart,np.asarray(q),np.asarray(u),alpha=0.,side=side,markers=False))*(
            this.scale*150/geom.height)
        for label in added:
            value=physical_delta(this,geom,chart,q,u,side,float(label[6:]),natural)
            coefficient=this.enrichment_coeff[label]
            for i,prior in enumerate(field.basis.extra):
                value-=coefficient[i]*prior
            field.basis.extra.append(value/coefficient[-1])
        field.size=this.size
        return field
    fine.sample=MethodType(sample,fine)
    return fine

