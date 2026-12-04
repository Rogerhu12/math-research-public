"""Read a captured 16 by 128 material chart and the actual H060 spring/free 270 degree equilibrium."""
import json
from pathlib import Path
from types import MethodType

import numpy as np
from contact_F15_30deg_fine_4f20805d import check, digest, raw
from contact_source_path_inputs_4f20805d import archive, member, raw_arrays


def parent(reg, folder):
    run, packed = archive(reg, folder)
    with packed as z:
        def document(key):
            return json.loads(member(z, run, key))

        def array(reference, prefix=''):
            key = prefix + reference['path']
            values = raw_arrays(z, run, key)['values']
            check(run['outputs'][key]['sha256'] == reference['npz_sha256'] and
                  raw(values) == reference['raw_sha256'] and list(values.shape) == reference['shape'] and
                  ('dtype' not in reference or values.dtype.str == reference['dtype']), 'Different captured array '+key)
            return values

        for key, value in reg['members'].items():
            check(run['outputs'][key]['sha256'] == value, 'Different signed member '+key)
        root = document('single_force_progress.json')
        frame = document('frame.json')
        native = document('captured_native/capture.json')
        audit = document('frame_identity_audit.json')
        pointer = root['active_pointer']
        pre = pointer.rsplit('/', 1)[0]+'/'
        progress = document(pointer)
        term = document(pre+'terminal.json')
        sp = document(pre+'spectrum.json')
        data = raw_arrays(z, run, pre+progress['file'])
        x,d = data['x'],data['d']
        head = json.loads(data['metadata'].item())
        op = progress['model_contract']
        final = term['final']
        check(root['target']=='h060-compliant-free-54' and root['stage']==term['stage']=='complete' and
              root['terminal_sha256']==run['outputs'][pre+'terminal.json']['sha256'] and
              (op['fixture'],op['index'],op['theta_deg'],op['contact'],op['end'],op['gap'])==
              ('h060-compliant-free',54,270.,[48,1536,128.,1.],'free','compliant') and
              progress['origin']==head['origin']==term['origin'] and head['model_contract']==op and
              head['rule']==progress['rule']=='g5t512' and head['observed']==progress['observed']==root['final']==final and
              term['endpoint']==progress['file'] and run['outputs'][pre+progress['file']]['sha256']==term['endpoint_sha256']==progress['state_sha256'] and
              x.shape==(639,) and d.shape==(2,) and raw(x)==reg['x_sha256']==final['x_sha256'] and
              raw(d)==reg['d_sha256']==final['d_sha256'] and np.array_equal(d,final['finger_travel_mm']),
              'Different physical source, actual endpoint or its two springs')
        check(term['spectrum_sha256']==run['outputs'][pre+'spectrum.json']['sha256'] and
              sp['owner']==[raw(x),raw(d),final['operator_identity']] and
              sp['spectrum']['dimension']==len(sp['spectrum']['sorted_eigenvalues'])==635 and
              sp['spectrum']['classification']==term['spectrum_head']['classification']=='resolved_positive' and
              np.all(np.diff(sp['spectrum']['sorted_eigenvalues'])>=0) and
              sp['spectrum']['sorted_eigenvalues'][0]==term['spectrum_head']['active_side_lowest'] and
              term['face']['grid']==[48,512] and final['projected_inf']<=2e-5,
              'Different original curvature or physical reading')
        check(audit['capture_sha256']==reg['members']['captured_native/capture.json'] and
              native['owner']==audit['current_owner'] and native['owner']['source_geometry']==run['source_fields_sha256'] and
              native['owner']['coordinates']==op['current_native_chart']['old_grid'] and
              native['owner']['phase']['native_coefficients']==op['current_native_chart']['new_chart'] and
              frame['normalized_phase_source']['passed'] and frame['arrays']['W_free']['raw_sha256']==op['W'] and
              frame['arrays']['A_free']['raw_sha256']==op['A'], 'Different actual chart or admitted controls')
        native_values = {k:array(ref) for k,ref in native['arrays'].items()}
        F = {k:array(frame['arrays'][k]) for k in ('A_free','W_free','H0')}
        g = {k:array(ref,pre) for k,ref in term['gradient_arrays'].items()}
        A,W,H=F['A_free'],F['W_free'],F['H0']
        check(H.shape==(639,639) and A.shape==(6,639) and W.shape==(639,633) and
              set(g)=={'shell_gradient','contact_gradient','contact_travel_gradient','projected_total','spring_gradient'} and
              g['shell_gradient'].shape==g['contact_gradient'].shape==(639,) and np.array_equal(g['spring_gradient'],d) and
              np.allclose(np.r_[W.T@(g['shell_gradient']+g['contact_gradient']),g['contact_travel_gradient']+d],
                          g['projected_total'],atol=2.e-9,rtol=2.e-8), 'Different source derivatives or spring frame')
    return dict(native=native,arrays=native_values,frame=F,gradients=g,term=term,contract=op,x=x,d=d,
                actual_pointer=pointer,geometry=run['source_fields_sha256'])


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
    old=FreeShell(cache,16,128,12,8,.6,grid_dir=folder)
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

def sample_check(p,shell,reg):
    """Replay signed upper constraints and normalized six-jet columns at paired native locations."""
    from q151_ritz import D
    g=shell.grid;F=p['frame']
    a=shell.frame(((g.d<=.1*D)&(g.side==1))[:,None])
    relative=np.linalg.norm(a-F['A_free'],axis=1)/np.linalg.norm(a,axis=1)
    aw=float(np.max(abs((a/np.linalg.norm(a,axis=1)[:,None])@F['W_free'])))
    check(max(relative)<2e-10 and aw<1e-7,'Different physical control rows')
    out=dict(parent=reg['zip_sha256'],native_capture=reg['members']['captured_native/capture.json'],
             native_array_count=len(p['arrays']),shell_size=shell.size,allowed=F['W_free'].shape[1]+2,
             native_coordinate_hashes={k:raw(getattr(g,k)) for k in ('q','u','side','w','y0')},
             x=raw(p['x']),d=raw(p['d']),upper_rows_relative=relative.tolist(),upper_times_W_inf=aw,
             independent_native_jet_samples=[])
    for chart,mask in [('shoulder',g.dq<0),('cap',g.dq>=0)]:
        for side in (1,-1):
            rows=np.flatnonzero(mask&(g.side==side))[[1,-2]]
            angles=np.array([3,39,64,94,123])
            sample=shell.sample(chart,g.q[rows],g.u[angles],side)
            errors=[]
            for j,v in enumerate(sample.basis.extra):
                original=shell.basis.extra[j][:,rows][:,:,angles]
                errors.append(float(np.linalg.norm(v-original)/max(1e-30,np.linalg.norm(original))))
            out['independent_native_jet_samples'].append(dict(chart=chart,side=side,q=g.q[rows].tolist(),
                indices_u=angles.tolist(),normalized_27_relative_L2=errors))
    return out
