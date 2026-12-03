"""Recover the signed M9 states and their numerical source metric for the M11 membrane-peak comparison."""
import json
from pathlib import Path
import numpy as np

import amplitude_actual_angular_M7_inputs_4f20805d as previous
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps

l4,angular,nested,spectra,radial=previous.l4,previous.angular,previous.nested,previous.spectra,previous.radial
require=previous.require


def restore_parents(a,p,tmp):
    geometry={k:l4.signed(a,*z) for k,z in p['geometry'].items()}
    l2,l3,lp=map(geometry.get,('L2','L3','L4'))
    require(all(radial.sha(a.cache/f)==v for f,v in l2['material'].items()),'Different natural geometry or phase carriers')
    base=radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    base._geom=radial.Q151Geometry.from_cache(a.cache)
    f1=l4.previous.mer.build(base,l2['parent_knots'])
    f2,_=l4.previous.deeper.build(f1,np.asarray(l2['target_extra_positive_q']))
    f3,_=l4.recovered.broad.build(f2,np.asarray(l3['target_source_q']))
    f4,_=l4.bands.build(f3,lp['target_source_bands'],lp['maximum_source_knot_offset'])
    m7,_=angular.build(f4,7)
    old4,_=angular.build(m7,9)
    old3=old4.parent
    big,structure=angular.build(old4,11)
    small=big.parent
    require((old3.size,old4.size,small.size,big.size)==(5943,6399,7191,7743) and
            np.array_equal(big.parent_indices[small.angular_parent_indices],big.angular_parent_indices[old4.parent_indices]),
            'Noncommuting angular and meridian coefficient maps')
    independent=angular.audit_new_jets(big,old_M=9)
    s=p['source']
    run,attempt,case,_,_=s['producer'].split('/')
    f=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    require(radial.sha(f)==s['manifest_sha256'],'Changed official M9 receipt')
    mf=json.loads(f.read_bytes())
    require(mf['script_sha256']==s['script_sha256'] and mf['source_sha']==s['source_sha'] and mf['solver_step']=='success',
            'Different M9 source')
    names=['source.json','summary.json',*[n for n in mf['outputs'] if n.startswith('reference_matrices/'+s['contract']+'/')]]
    for spec in p['cases']:
        names.extend([spec['result'],spec['peaks'],spec['field']['member']])
    root,receipt=spectra.fetch_members(a,s['producer'],names,tmp)
    require(receipt['receipt_sha256']==s['manifest_sha256'] and receipt['members']['source.json']==s['source_doc_sha256'] and
            receipt['members']['summary.json']==s['summary_sha256'],'M9 inputs not verified')
    oldsource=json.loads((root/'source.json').read_bytes())
    oldsummary=json.loads((root/'summary.json').read_bytes())
    require(oldsource['contract']==oldsummary['contract']==s['contract'] and oldsummary['complete'],'M9 parent incomplete')
    matrices,audit=sweeps.take_metric(root,s['contract'],old4.size)
    H=matrices['direct']
    require(audit['source_blocks']==328 and audit['maximum_native_HVP_relative']<=2e-8 and
            radial.digest(H)==audit['physical_matrix_sha256']==oldsource['reference']['maximal']['physical_matrix_sha256']==
            s['natural_metric_sha256'],'Different 6399-coordinate physical natural metric')
    old4._reference=H
    old3._reference=H[np.ix_(old4.parent_indices,old4.parent_indices)]
    require(radial.digest(old3._reference)==oldsource['reference']['L3_M9_principal_SHA256'],'Wrong M9/L3 principal block')
    cases={}
    for r in p['cases']:
        name=r['name']
        state=r['field']
        require(receipt['members'][r['result']]==r['result_sha256']==oldsummary['points'][name]['result_sha256'] and
                receipt['members'][r['peaks']]==r['peaks_sha256'] and
                receipt['members'][state['member']]==state['npz_sha256'] and
                mf['outputs'][state['member']]['npy_raw_payload_sha256']['x.npy']==state['x_sha256'],'Changed M9 member')
        doc=json.loads((root/r['result']).read_bytes())
        pk=json.loads((root/r['peaks']).read_bytes())
        require(oldsummary['points'][name]['field']==doc['field']==state and doc['contract']==r['contract']==s['contract'] and
                doc['complete'] and doc['G3_source_pass'] and doc['G5_source_pass'] and pk['field']==state['x_sha256'] and
                pk['target']['passed'] and doc['peak_file_sha256']==r['peaks_sha256'],'M9 parent or signed peak fields differ')
        tests=doc['physical_peak_spatial_2pct']
        require(not tests['mid']['passes_2pct'] and all(tests[k]['passes_2pct'] for k in ('exterior','interior','surface')) and
                doc['M7_M9_G5']['energy_force_amplitude_2pct'] and doc['angular_peak_2pct'],
                'This signed M9 case does not meet the requested isolated midsurface-peak follow-up')
        x=nested.checked_x(root/state['member'],state['x_sha256'],s['contract'])
        old,new=(old4,big) if r['level']=='L4' else (old3,small)
        y,transfer=angular.embed(old,new,x,r['degree'])
        C,S=transfer['registered_C_S_mm']
        require(abs(S)<=1e-8 and C>=-1e-8 and (r['target_mm'] is None or abs(C-r['target_mm'])<=1e-8),
                'Different original ring controls')
        cases[name]=dict(spec=r,old=old,new=new,y=y,transfer=transfer,doc=doc,peaks=pk['target']['peaks'],
                         parent_peak_points=pk['target']['angular_points'],parent_peak_adjacent=pk['target']['adjacent'])
    require(set(cases)=={'full90','zero90','well30'},'Missing an actual M9 field')
    compact_proof={k:v for k,v in receipt.items() if k!='members'}
    return big,cases,H,dict(producer=compact_proof,source_axes=oldsource['axes'],hierarchy=structure,
        parent_reference_sha256=s['natural_metric_sha256'],new_six_jets=independent),lp['local_peak_read_bands']
