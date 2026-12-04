"""Read a captured 16 by 128 material chart and the actual H080 fixed/free 50 degree equilibrium."""
import json
from pathlib import Path
from types import MethodType

import numpy as np
from contact_F15_30deg_fine_4f20805d import check, digest, raw
from contact_source_path_inputs_4f20805d import archive, member, raw_arrays


def parent(reg, capture, folder):
    """The native material samples and the .8 mm physical frame have separate signed owners."""
    run, packed = archive(reg,folder/'measured')
    caprun, cappack = archive(capture,folder/'material')
    def values(z,run,reference,prefix=''):
        key=prefix+reference['path']
        ar=raw_arrays(z,run,key)['values']
        check(run['outputs'][key]['sha256']==reference['npz_sha256'] and
              raw(ar)==reference['raw_sha256'] and list(ar.shape)==reference['shape'],
              'Different signed array '+key)
        return ar
    with packed as z, cappack as capz:
        data=lambda key:json.loads(member(z,run,key))
        prefix='fields/h080-fixed-free-10/'
        for key,h in reg['members'].items():
            check(run['outputs'][key]['sha256']==h,'Different completed force member '+key)
        root=data('single_force_progress.json');frame=data('frames.json')
        term=data(prefix+'terminal.json');ptr=data(prefix+'progress.json');spec=data(prefix+'spectrum.json')
        coords=raw_arrays(z,run,prefix+ptr['file']);x=coords['x'];d=coords['d']
        meta=json.loads(coords['metadata'].item());op=ptr['model_contract'];final=term['final']
        check(run['script_sha256']==reg['producer_sha256'] and
              root['target']=='h080-fixed-free-10' and root['stage']==term['stage']=='complete' and
              root['terminal_sha256']==run['outputs'][prefix+'terminal.json']['sha256'] and
              (op['h_mm'],op['fixture'],op['index'],op['theta_deg'],op['direction'],op['source'],op['contact'])==
              (.8,'h080-fixed-free',10,50.,'increasing','g5t512',[48,1536,128.,1.]) and
              op==meta['model_contract'] and ptr['origin']==term['origin']==meta['origin'] and
              ptr['observed']==meta['observed']==final==root['final'] and ptr['rule']==meta['rule']=='g5t512' and
              ptr['file']==term['endpoint'] and ptr['state_sha256']==term['endpoint_sha256']==run['outputs'][prefix+ptr['file']]['sha256'] and
              x.shape==(639,) and d.shape==(2,) and not np.any(d) and raw(x)==final['x_sha256']==reg['x_sha256'] and
              raw(d)==final['d_sha256']==reg['d_sha256'],'Different held-up endpoint or fixed fingers')
        check(term['spectrum_sha256']==run['outputs'][prefix+'spectrum.json']['sha256'] and
              spec['owner']==[raw(x),raw(d),term['operator']] and term['operator']==final['operator_identity'] and
              len(spec['spectrum']['sorted_eigenvalues'])==spec['spectrum']['dimension']==633 and
              spec['spectrum']['classification']==term['spectrum_head']['classification']=='resolved_positive' and
              spec['spectrum']['sorted_eigenvalues'][0]==term['spectrum_head']['active_side_lowest'] and
              np.all(np.diff(spec['spectrum']['sorted_eigenvalues'])>=0) and final['projected_inf']<=2e-5 and
              term['face']['grid']==[48,512],'Different terminal source, surface rule or complete curvature')
        fr={k:values(z,run,v) for k,v in frame['files'].items()}
        g={k:values(z,run,v,prefix) for k,v in term['gradient_arrays'].items()}
        A,W,H=fr['A_free'],fr['W_free'],fr['H0']
        check(A.shape==(6,639) and W.shape==(639,633) and H.shape==(639,639) and
              raw(A)==op['A'] and raw(W)==op['W'] and raw(H)==frame['native']['extended_H0_sha256'] and
              np.array_equal(W[:627,:621],fr['old_W_free']) and not np.any(W[627:,:621]) and
              set(g)=={'shell_gradient','contact_gradient','contact_travel_gradient','fixed_gap_travel','projected_total'} and
              g['shell_gradient'].shape==g['contact_gradient'].shape==(639,) and g['contact_travel_gradient'].shape==(2,) and
              np.array_equal(g['fixed_gap_travel'],d) and np.allclose(W.T@(g['shell_gradient']+g['contact_gradient']),
                  g['projected_total'],atol=2.e-9,rtol=2.e-8),'Different six-row upper-pole frame or held shell gradient')
        k='captured_native/capture.json'
        check(caprun['outputs'][k]['sha256']==capture['members'][k],'Different measured native chart archive')
        native=json.loads(member(capz,caprun,k));actual=frame['owner'];donor=native['owner']
        check(donor['coordinates']==actual['coordinates'] and donor['phase']['native_coefficients']==
              actual['phase']['native_coefficients']==op['phase_source']['native_coefficients'] and
              native['enrichment_order']==actual['phase']['retained']+actual['phase']['added'] and
              donor['source_geometry']==actual['source_geometry']==run['source_fields_sha256']==caprun['source_fields_sha256'] and
              frame['source_check']['passed'],'Different normalized material or natural surface')
        mat={k:values(capz,caprun,ref) for k,ref in native['arrays'].items()}
    return dict(frame=fr,gradients=g,term=term,contract=op,x=x,d=d,arrays=mat,native=native,capture_sha256=capture['members']['captured_native/capture.json'],geometry=run['source_fields_sha256'])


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
    old=FreeShell(cache,16,128,12,8,.8,grid_dir=folder)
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
    out=dict(parent=reg['zip_sha256'],native_capture=p['capture_sha256'],
             native_array_count=len(p['arrays']),shell_size=shell.size,allowed=F['W_free'].shape[1],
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
