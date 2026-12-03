"""Restore the signed H060 M5 fields at their own meridian levels and build the M7 hierarchy."""
import json
import numpy as np
import amplitude_actual_L3_to_L4_peak_bands_4f20805d as l4
import amplitude_local_angular_order_4f20805d as angular
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra
import amplitude_radial_equilibrium_4f20805d as radial

require=l4.require


def restore_parents(a,p,tmp):
    geometry={k:l4.signed(a,*spec) for k,spec in p['geometry'].items()}
    l2,l3,lp=map(geometry.get,('L2','L3','L4'))
    require(all(radial.sha(a.cache/path)==checksum for path,checksum in l2['material'].items()),
            'Different source geometry or reference field')
    origin=radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    origin._geom=radial.Q151Geometry.from_cache(a.cache)
    a1=l4.previous.mer.build(origin,l2['parent_knots'])
    a2,_=l4.previous.deeper.build(a1,np.asarray(l2['target_extra_positive_q']))
    old3,_=l4.recovered.broad.build(a2,np.asarray(l3['target_source_q']))
    old4,_=l4.bands.build(old3,lp['target_source_bands'],lp['maximum_source_knot_offset'])
    require((old3.size,old4.size)==(3447,3711),'Unexpected parent trial space')
    big,structure=angular.build(old4)
    small=big.parent
    require((small.size,big.size)==(4695,5055) and
            np.array_equal(big.parent_indices[small.angular_parent_indices],
                           big.angular_parent_indices[old4.parent_indices]),'Noncommuting angular/meridian embeddings')
    independent=angular.audit_new_jets(big)
    cases={}
    proofs={}
    H3=None
    for level,source in p['sources'].items():
        group=[r for r in p['cases'] if r['level']==level]
        members=[r[k] for r in group for k in ('result','peaks')]+[r['field']['member'] for r in group]
        if level=='L3':
            members.append(p['old_metric']['member'])
        folder,proof=spectra.fetch_members(a,source['producer'],members,tmp)
        proofs[level]=proof
        run,att,case,_,_=source['producer'].split('/')
        mf=json.loads((a.base/'results'/'runs'/run/('extension-'+att+'-'+case)/'run.json').read_bytes())
        require(proof['receipt_sha256']==source['run_sha256'] and mf['source_sha']==source['source_sha'] and
                mf['script_sha256']==source['script_sha256'] and mf['solver_step']=='success','Different signed producer')
        if level=='L3':
            m=p['old_metric']
            require(proof['members'][m['member']]==m['npz_sha256'],'Different archived source M5 reference')
            with np.load(folder/m['member'],allow_pickle=False) as f:
                H3=f['H']
                require(str(f['contract'])==m['contract'] and json.loads(str(f['audit']))['source_blocks']==328 and
                        radial.digest(H3)==m['matrix_sha256'] and H3.shape==(3447,3447),'Different M5 natural metric')
        for r in group:
            record=r['field']
            require(proof['members'][r['result']]==r['result_sha256'] and
                    proof['members'][r['peaks']]==r['peaks_sha256'] and
                    proof['members'][record['member']]==record['npz_sha256'],'Incorrect field or previous peak read')
            doc=json.loads((folder/r['result']).read_bytes())
            pk=json.loads((folder/r['peaks']).read_bytes())
            require(doc['field']==record and doc['source_contract']==r['contract'] and
                    doc['G3_G5']['all_required_adjacent_2pct'],'The source state or rule gate changed')
            x=nested.checked_x(folder/record['member'],record['x_sha256'],r['contract'])
            if level=='L4':
                old,new=old4,big
                require(doc['complete'] and doc['adjacent_displacement_pass'] and doc['source_and_retained_gradient_pass']
                        and pk['target_angular_pass'] and pk['target_x_sha256']==record['x_sha256'],'L4 parent unresolved')
                peaks=pk['peaks']['L4']
                points,adjacent=pk['target_angular_points'],pk['target_angular_adjacent']
            else:
                old,new=old3,small
                require(doc['state_complete'] and doc['all_listed_source_and_space_physics_pass'] and
                        pk['target']['angular_pass'] and pk['target']['x_sha256']==record['x_sha256'],'L3 parent unresolved')
                peaks=pk['target']['peaks']
                points,adjacent=pk['target']['angular_points'],pk['target']['angular_adjacent']
            y,transfer=angular.embed(old,new,x,r['degree'])
            C,S=transfer['registered_C_S_mm']
            require(abs(S)<1e-8 and C>=-1e-8 and
                    (r['target_mm'] is None or abs(C-r['target_mm'])<1e-8),'Parent controls changed')
            cases[r['name']]=dict(spec=r,old=old,new=new,y=y,transfer=transfer,doc=doc,peaks=peaks,
                                 parent_peak_points=points,parent_peak_adjacent=adjacent)
    require(H3 is not None and len(cases)==3,'Missing an actual M5 parent or reference')
    return big,cases,H3,dict(producers=proofs,hierarchy=structure,new_six_jets=independent),lp['local_peak_read_bands']
