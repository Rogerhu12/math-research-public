"""Resolve the intermediate radial space of the measured H010 positive-amplitude 30-degree well."""
from copy import copy
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

import amplitude_H010_actual_low30_combined_shoulder_and_phase_response_4f20805d as physical
import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as middle

source, owner, radial, require = physical.src, physical.owner, physical.radial, physical.require
TAGS = ('G3', 'G5_even', 'G5_odd')
PRIMARY = ('total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')


def material(a, spec, tmp):
    old, old_solver, rules, parent, x, forces, _ = source.original_field(a,spec,tmp)
    wide,H,geometry = source.natural3975(a,spec,tmp,old.legacy,rules)
    retained = np.r_[wide.parent_indices,np.arange(3975,3999)]
    radial_indices = np.arange(wide.basis.size).reshape(wide.basis.shape)[:,112:120].ravel()
    require(np.array_equal(np.sort(np.r_[retained,radial_indices]),np.arange(3999)) and
            owner.metric.relative(H[np.ix_(wide.parent_indices,wide.parent_indices)],old._reference[:3711,:3711])<=2e-8,
            'Different radial coordinate ordering or retained natural membrane and bending matrices')
    model = copy(old)
    model.legacy,model.size = wide,3999
    model.basis = copy(wide.basis)
    model.basis.extra = [*wide.basis.extra,*old.canonical.basis.extra[15:39]]
    model.s = copy(wide.s)
    model.s.basis,model.s.size = model.basis,4001
    model.s.xrest,model.s._last = np.zeros(4001),None
    model.sample_cache = None
    model.gauge = model.pose_rows(model.registration_weights,model.grid.yr[0])
    model.observables = owner.geometry.angular.material_rows(model)
    require(max(np.max(abs(getattr(model,k)[:,retained]-getattr(old,k))) for k in ('gauge','observables'))<1e-8,
            'Different physical pose or equatorial response on the retained displacement field')
    model._reference = np.zeros((3999,3999))
    model._reference[:3975,:3975] = H
    model._reference[np.ix_(retained,retained)] = old._reference
    z = np.zeros(3999)
    z[retained] = x
    witness = owner.joint.corrector.sampled_jets
    require(max(owner.joint.corrector.max_relative(l,r) for l,r in
                zip(witness(model,z),witness(old,x),strict=True))<1e-9, 'Different six physical jets in the 3999-coordinate embedding')
    return model,old_solver,rules,parent,z,forces,retained,radial_indices,geometry


def measured_work(a, tmp, spec, model, parent, z, original_g, retained, rids, fine):
    zipfile = tmp/'measured_radial_work.zip'
    registration = source.get_plan(a,spec['joint_work_registration'])
    source.shared.received.source.archive_download(registration,zipfile)
    gradients, provenance = {}, {}
    with ZipFile(zipfile) as arc:
        members = registration['members']
        report_name = 'H010_low30_combined_shoulder_and_material_response.json'
        ident = source.array_readback(arc,'combined_identity.json',members['combined_identity.json'][1])
        original = source.array_readback(arc,report_name,members[report_name][1])
        require(ident['request']==registration['producer_request'][1] and ident['entry']==registration['producer_entry'][1] and
                ident['parent']==parent['field'] and ident['control']==parent['control'] and ident['retained_indices']==radial.digest(retained) and
                original['contract']==owner.geometry.signature(ident)==fine['contract'] and
                original['dimensions']==[3735,4035] and original['fixed_S_allowed']==[3728,4028],
                'Different physical well, radial assembly or fine-field reference')
        for tag,blocks in [('G3',328),('G5_even',556)]:
            row = original['embedded_sources'][tag]
            full = np.zeros(4035)
            full[retained] = original_g[tag]
            path = 'joined_source/'+tag+'.npz'
            arrays,member = middle.archive.arrays(arc,path,row['sha256'])
            with arrays:
                require(int(arrays['done'])==row['blocks']==blocks and str(arrays['contract'])==row['contract'] and
                        row['old_force_sha256']==radial.digest(original_g[tag]) and
                        np.array_equal(arrays['added_radial'],row['added_radial_work_Nmm']) and
                        np.array_equal(arrays['added_material'],row['added_material_work_Nmm']),
                        'Different original 3735 field or added virtual work')
                full[rids],full[3999:] = arrays['added_radial'],arrays['added_material']
                require(radial.digest(full)==row['full_force_sha256'] and
                        np.allclose(arrays['energy'],[parent['measured'][tag][k] for k in ('membrane_J','bending_J')],
                                    rtol=2e-8,atol=2e-12), 'Different same-field source gradient or energy')
                gradients[tag] = full[:3999].copy()
                provenance[tag] = dict(member=member,coverage=row['blocks'],original_contract=row['contract'],
                    original_x=parent['field'],projected_gradient_sha256=radial.digest(gradients[tag]))
                if tag=='G3':
                    fwd,rev = arrays['radial24'],arrays['reverse_radial24']
                    block = .5*(fwd+rev)
                    proof = row['new_natural_blocks']['radial24']
                    require(block.shape==(264,24) and radial.digest(block)==proof['sha256'] and
                            owner.metric.relative(fwd,rev)<=1e-7 and max(row['full_natural_HVP_relative'])<=2e-8,
                            'Different measured radial-to-local natural coupling')
                    local = np.arange(3975,3999)
                    model._reference[np.ix_(rids,local)] = block
                    model._reference[np.ix_(local,rids)] = block.T
                    provenance['natural_radial_to_retained_24'] = proof
    zipfile.unlink()
    return gradients,provenance


def compare(lower,upper):
    result = {}
    for key in PRIMARY:
        a,b = lower[key],upper[key]
        result[key] = dict(first=a,second=b,absolute_difference=abs(a-b),
                           relative_to_second=abs(a-b)/abs(b) if b else None,
                           passes_2pct=abs(a-b)<=.02*abs(b))
    return result


def work(a,p,tmp):
    require(radial.sha(a.plan)==a.plan_sha and all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Different archived source or equilibrium implementation')
    a.tmp = tmp
    table = middle.curve.inputs.document(a,p['fine_observations'])
    fine = table['fields']['H010_free30_low']['measurements']
    require(fine['source_stationarity'] and fine['dimensions']==[3735,4035] and fine['latest_field_x']==p['fine_x'] and
            all(fine['same_field_sources'][k]['complete'] for k in TAGS), 'Different measured 4035-coordinate comparison field')
    base = source.get_plan(a,p['original_model'])
    model,old_solver,rules,parent,z,g_old,retained,rids,geometry = material(a,base,tmp)
    gs,proof = measured_work(a,tmp,p,model,parent,z,g_old,retained,rids,fine)
    allowed = physical.phase.translated(physical.allowed,[('(4035,4029)','(3999,3993)'), ('(4035,4028)','(3999,3992)')])
    _,off,A,D,W,chart = allowed(model,old_solver,retained,rids,np.empty(0,dtype=int))
    rules = dict(zip(TAGS,(*rules,owner.geometry.wide.angles.half.half_rule(rules[1])),strict=True))
    ident = dict(plan=a.plan_sha,physical=3999,allowed=3992,degree=30,positive_C=True,fixed_S=0.,
        parent_x=radial.digest(z),original_field=parent['field'],fine_x=fine['latest_field_x'],physical_H0=radial.digest(model._reference),
        physical_parent_indices=geometry['physical_parent_index_sha256'],rules={k:v.meta for k,v in rules.items()})
    contract = owner.geometry.signature(ident)
    restore = physical.retained.low.native.bind(physical.restore,__file__=__file__)
    restore(a,ident,tmp)
    radial.save(a.out/'combined_identity.json',ident)
    report = dict(identity=ident,contract=contract,original_source=proof,field_family=[3735,3999,4035],
                  h_mm=.1,control=parent['control'],natural=chart,stationary=False,stages=[])
    dest = a.out/'actual_H010_free30_intermediate_3999_and_fine_4035.json'
    radial.save(dest,report)
    cache = None
    try:
        try:
            cache = physical.correct.transport.MappedSampleCache(model,dict(plan=a.plan_sha,physical=3999),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original = model.uncached_sample
            model.sample_cache = cache
        except OSError as exc:
            radial.save(a.out/'mapped_samples_unavailable.json',dict(reason=str(exc)))
        qs = {}
        for tag,q in rules.items():
            child = copy(a)
            child.out = a.out/'actual_sources'/tag
            child.out.mkdir(parents=True,exist_ok=True)
            qs[tag] = owner.column.Source(model,q,child,owner.geometry.signature([contract,tag]))
        def evaluate(tag,x):
            if np.array_equal(x,z) and tag in gs:
                obs = {key:parent['measured'][tag][key] for key in (*physical.ENERGIES,*physical.PEAKS,'min_area_ratio')}
                return obs,gs[tag]
            obs,g,_ = qs[tag].evaluate(x)
            return obs,g
        short = physical.phase.translated(physical.correct.krylov.krylov,[
            ('for j in range(3):','for j in range(24):'),
            ('if j==2 or relative<=.25:','if j==23 or relative<=.25:')])
        correction = SimpleNamespace(**vars(physical.correct))
        correction.krylov = SimpleNamespace(krylov=short)
        relax = physical.phase.translated(physical.relax,[("('(3045,)','(4035,)')","('(3045,)','(3999,)')")],correct=correction)
        x = z
        for tag in TAGS[:2]:
            obs,g = evaluate(tag,x)
            if not physical.assessed(model,off,A,D,W,x,g,obs)['qualified']:
                x,progress = relax(a,model,qs[tag],qs,z,gs[tag],parent['measured'][tag],off,A,D,W,x,tag,
                                   owner.geometry.signature([contract,tag]))
                report['stages'].append(dict(source=tag,field=progress['field'],stop=progress.get('stop')))
                obs,g = evaluate(tag,x)
                if not physical.assessed(model,off,A,D,W,x,g,obs)['qualified']:
                    report.update(stop='current single source unresolved',x_sha256=radial.digest(x))
                    return
        values = {tag:evaluate(tag,x) for tag in TAGS}
        even,odd = values['G5_even'][0],values['G5_odd'][0]
        joined = {k:.5*(even[k]+odd[k]) for k in physical.ENERGIES}
        joined.update({k:max(even[k],odd[k]) for k in physical.PEAKS})
        joined['min_area_ratio'] = min(even['min_area_ratio'],odd['min_area_ratio'])
        values['G5_256'] = joined,.5*(values['G5_even'][1]+values['G5_odd'][1])
        observed = {tag:physical.assessed(model,off,A,D,W,x,g,obs) for tag,(obs,g) in values.items()}
        trace = owner.geometry.wide.original.local.trace_peaks(model,x,256)
        surface = owner.geometry.wide.add_traces(observed['G5_256'],trace)
        fine_with_traces = {k:v['current'] for k,v in fine['comparisons']['old_to_new_G5_256_with_equator_and_ring_traces'].items()}
        endpoint = a.out/'actual_3999_field.npz'
        source.shared.mid.checkpoint(endpoint,contract=contract,x=x,g3=values['G3'][1],
                                     g5_even=values['G5_even'][1],g5_odd=values['G5_odd'][1])
        report.update(stationary=all(observed[k]['qualified'] for k in ('G3','G5_even','G5_256')),
            actual_field=dict(member=endpoint.name,sha256=radial.sha(endpoint),x_sha256=radial.digest(x)),
            measured=observed,physical_trace=trace,G3_to_G5_even=compare(observed['G3'],observed['G5_even']),
            G5_even_to_G5_256=compare(observed['G5_even'],observed['G5_256']))
        if report['stationary']:
            report['actual_3999_to_actual_4035_same_rule'] = compare(observed['G5_even'],fine['source_observations']['G5_even'])
            report['actual_3999_to_actual_4035_with_equator_and_ring_traces'] = compare(surface,fine_with_traces)
    except TimeoutError as exc:
        report['stop'] = str(exc)
    finally:
        model.sample_cache = None
        if cache is not None:
            cache.close()
        for tag in TAGS[:2]:
            ptr = a.out/'correction'/tag/'correction/progress.json'
            if ptr.exists():
                state = json.loads(ptr.read_bytes())
                require(state['contract']==owner.geometry.signature([contract,tag]), 'Different saved fixed-S state')
                report.setdefault('current_sources',{})[tag] = state['field']
        radial.save(dest,report)


if __name__=='__main__':
    physical.retained.low.native.bind(physical.retained.event.main,work=work,__file__=__file__)()
