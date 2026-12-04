"""Read five measured L3 fields and their own material-size reference for the next meridian space."""
from types import SimpleNamespace
import numpy as np
import amplitude_measured_outer_L3_to_wide_4f20805d as wide
import amplitude_measured_meridian_pair_inputs_4f20805d as registered

radial,paths,nested,original=wide.radial,wide.paths,wide.nested,wide.original
signed,require=wide.signed,wide.require


def inputs(a,p,tmp):
    loc=signed(a.base,*p['distribution'])
    claim=signed(a.base,*p['original_location_request'])
    ang=signed(a.base,*claim['angular_request'])
    evaluated=signed(a.base,*claim['angular_result'])
    folder,outputs=registered.prior.authenticate(a,ang['producer'],ang['manifest_sha256'])
    def doc(n):return signed(folder,n,outputs[n]['sha256'])
    source,metric,summary=[doc(n) for n in ('source.json','physical_metric.json','anchor_results.json')]
    require(source['contract']==summary['contract'] and source['material_size']==p['size']==claim['size']==evaluated['source_size']
            and metric['reference']==summary['reference'] and set(p['labels'])==set(loc['cases'])==set(claim['labels']) and
            loc['coverage_per_half']==556 and loc['read_only'] and not loc['new_equilibria'] and not loc['new_tangents'],
            'Incompatible signed meridian survey or L3 physical archive')
    old,rules,exact=wide.orbits.geometry(a,ang,source,metric)
    base_plan=signed(a.base,*p['wide_definition'])
    model,structure=wide.inputs.bands.build(old,base_plan['target_positive_band_knots'],base_plan['maximum_knot_offset'])
    require((old.size,model.size)==(3447,3711) and np.allclose(model.gauge[:,model.parent_indices],old.gauge,rtol=2e-12,atol=2e-13),
            'Different nested meridian directions')
    documents=next(s for s in claim['point_document_sources'] if s['producer']==ang['producer'])
    require(documents['manifest_sha256']==ang['manifest_sha256'],'Changed actual L3 source')
    names=set(documents['members'])
    require(names=={n for k in p['labels'] for n in ('results/'+k+'.json','points/'+k+'/progress.json')} and
            all(outputs[n]['sha256']==documents['members'][n] for n in names),'Wrong original L3 point or progress roster')
    archive,proof=original.spectra.fetch_members(a,ang['producer'],sorted(names),tmp)
    require(proof['receipt_sha256']==ang['manifest_sha256'],'Changed L3 archive')
    records={}
    needed=set()
    for k in p['labels']:
        ds='results/'+k+'.json';ps='points/'+k+'/progress.json'
        point=signed(archive,ds,outputs[ds]['sha256']); state=signed(archive,ps,outputs[ps]['sha256'])
        parent=point['field']; witness=state['sample_witness']; v=loc['cases'][k];sig=outputs[ds]['sha256']
        hist=evaluated['states'][k]
        require(point['label']==k and point['h_mm']==v['h_mm'] and point['row']==v['control'] and
                point['contract']==state['contract'] and point['source_stationary_both'] and
                summary['source_assessments'][k]['source_both'] and summary['source_assessments'][k]['sha256']==sig and
                hist['combined_256_stationary'] and hist['old_128_stationary'] and hist['state_receipt_sha256']==v['point_sha256'][1]==sig and
                parent==state['field']==summary['G3_states'][k]['field'] and v['x_sha256'][1]==hist['x_sha256']==parent['x_sha256']==witness['x_sha256'] and
                parent['x_sha256']==outputs[parent['member']]['npy_raw_payload_sha256']['x.npy'] and
                outputs[parent['member']]['sha256']==parent['npz_sha256'] and outputs[witness['file']]['sha256']==witness['sha256'] and
                point['material_ring_q']==source['material_ring_q'],'Changed measured L3 field: '+k)
        needed.update((parent['member'],witness['file']))
        records[k]=dict(document=point,state=state,h=point['h_mm'],row=point['row'],location=v,prior=hist)
    ref='reference_matrices/'+metric['reference']+'/'
    needed.update(n for n in outputs if n.startswith(ref))
    data,_=original.spectra.fetch_members(a,ang['producer'],sorted(needed),tmp)
    matrices,audit=paths.sweeps.take_metric(data,metric['reference'],old.size)
    require(audit==metric['extended'] and set(matrices)==({'direct'} if p['size']=='D150' else {'membrane','bending'}),
            'Wrong signed L3 natural components')
    for k,v in records.items():
        st=v['state'];f=st['field']
        x=nested.checked_x(data/f['member'],f['x_sha256'],st['contract'])
        paths.corrector.verify_witness(SimpleNamespace(out=data),st,old,v['row'],x)
        v['x'],v['transfer']=original.local.mer.embed(model,x,v['row']['degree'])
    return model,rules,structure,records,matrices,source,exact


def metrics(a,p,bank,model,structure,matrices,hs,ident,tmp):
    saved=paths.sweeps.take_metric(a.out,ident,model.size)
    if saved is not None:
        return saved
    if p['size']=='D150':
        require(hs==[.6] and model.h==.6 and set(matrices)=={'direct'},'Different D150 wall or L3 source')
        return wide.border.enlarged(a,bank,model,matrices['direct'],None,ident)
    prev=p['signed_H150_wide_operator']
    folder,names=registered.manifest(a,prev)
    def doc(n):return signed(folder,n,names[n]['sha256'])
    src,metric=doc('source.json'),doc('physical_metric.json')
    audit=metric['extended']; register=metric['reference']
    require(src['size']=='H150' and src['material_rings']==model.grid.q[model.rings].tolist() and
            audit['source_rule']==bank.rule.meta and src['radial_rules'][0]==bank.rule.meta and
            src['space']['physical_parent_index_sha256']==structure['physical_parent_index_sha256'] and
            [b['actual_q'] for b in src['space']['bands']]==[b['actual_q'] for b in structure['bands']] and
            audit['exact_old_matrix_sha256']=={k:radial.digest(v) for k,v in matrices.items()},
            'Prior source/basis/actual L3 reference is incompatible with the H150 wide operator')
    prefix='reference_matrices/'+register+'/'
    data,proof=original.spectra.fetch_members(a,prev['producer'],sorted(n for n in names if n.startswith(prefix)),tmp)
    bigger,published=paths.sweeps.take_metric(data,register,model.size)
    require(published==audit and set(bigger)==set(matrices) and
            all(np.array_equal(H[np.ix_(model.parent_indices,model.parent_indices)],matrices[k]) for k,H in bigger.items()),
            'Not the actual retained natural subspace')
    current=nested.signature(dict(contract=src['contract'],source_rule=bank.rule.meta,geometry=paths.sweeps.bank.layout(model),
                                  old=audit['exact_old_matrix_sha256']))
    validation=None if current==register else wide.orbits.portable_metric(a,model,bank.rule,bigger,hs,ident)
    restored=dict(audit,reused_H150_wide_reference=register,archive=prev['producer'],identical_layout=current==register,
                  three_actions_each_unit_on_current_layout=validation)
    paths.sweeps.retain_metric(a.out,ident,bigger,restored)
    return bigger,restored
