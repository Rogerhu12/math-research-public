"""Use the observed canonical native material coordinates and verify the current analytic sampler."""
from pathlib import Path
from types import FunctionType, SimpleNamespace
import hashlib
import json
import os
import zipfile
import numpy as np

import amplitude_canonical_F5_recovered_history_4f20805d as history
import amplitude_local_angular_order_4f20805d as angular
import amplitude_nested_spectrum_4f20805d as archive

first,radial,require=history.first,history.radial,history.require


def bind(function,**dependencies):
    scope=dict(function.__globals__)
    scope.update(dependencies)
    return FunctionType(function.__code__,scope,function.__name__,function.__defaults__,function.__closure__)


def proxy(module,**changed):
    attrs=dict(vars(module))
    attrs.update(changed)
    return SimpleNamespace(**attrs)


def install(a,spec_pair,tmp,accepted_point):
    """Install the observed 48-ring grid in this task's own lane and verify all stored coordinate members."""
    spec=history.geom.load_signed(a.base,*spec_pair)
    run,attempt,case,_,_=spec['producer'].split('/')
    mf=history.geom.load_signed(a.base,Path('results/runs')/run/f'extension-{attempt}-{case}'/'run.json',spec['manifest_sha256'])
    require(str(mf['run_id'])==run and mf['case']==case and mf['source_sha']==spec['source_commit']
            and mf['script_sha256']==spec['entry_sha256'] and mf['solver_step']=='success'
            and accepted_point==spec['accepted_point'],'Different observed native-coordinate producer')
    names=[spec['document'],spec['member'],spec['grid_member']]
    root,proof=archive.fetch_members(a,spec['producer'],names,tmp)
    require(proof['receipt_sha256']==spec['manifest_sha256'] and proof['members']==dict(zip(names,(
        spec['document_sha256'],spec['archive_member_sha256'],spec['grid_sha256']),strict=True)),
        'Different native frame or raw grid archive')
    doc=json.loads((root/names[0]).read_bytes())
    native=root/names[1]
    source_grid=root/names[2]
    identities=doc['arrays']
    keys={'gauge',*[f'extra_{i:02d}' for i in range(39)],*['grid_'+k for k in
          ('q','w','u','d','dq','dqq','side','polar','polq','polqq','y0','yr','samples')]}
    actual_grid=mf['outputs'][spec['grid_member']]
    require(doc['identity']['accepted_point']==accepted_point and doc['identity']['entry_sha256']==spec['entry_sha256']
            and doc['schema']=='q151-accepted-native-coordinate-capture-v1' and doc['npz_sha256']==spec['archive_member_sha256']
            and doc['member']==spec['member'] and set(identities)==keys and len(keys)==53
            and native.stat().st_size==doc['npz_bytes']==spec['archive_member_bytes']
            and actual_grid['bytes']==source_grid.stat().st_size==spec['grid_bytes']
            and actual_grid['npy_raw_payload_sha256']==spec['grid_npy_raw_payload_sha256'],'Incomplete original native arrays')
    raw=mf['outputs'][spec['member']]['npy_raw_payload_sha256']
    require(set(raw)=={k+'.npy' for k in keys},'Missing raw coordinate payload signatures')
    # File-member byte order and numerical C-order identity are both retained.
    with zipfile.ZipFile(native) as parts,np.load(native,allow_pickle=False) as values:
        require(set(values.files)==keys and set(parts.namelist())==set(raw),'Unexpected captured native members')
        for key in sorted(keys):
            with parts.open(key+'.npy') as stream:
                version=np.lib.format.read_magic(stream)
                require(version in ((1,0),(2,0)),'Unknown numerical payload layout')
                read_header=(np.lib.format.read_array_header_1_0 if version==(1,0) else np.lib.format.read_array_header_2_0)
                read_header(stream)
                digest=hashlib.sha256()
                while True:
                    chunk=stream.read(1048576)
                    if not chunk:break
                    digest.update(chunk)
                require(digest.hexdigest()==raw[key+'.npy'],'Different binary member: '+key)
            value=values[key]
            desc=identities[key]
            require(list(value.shape)==desc['shape'] and value.dtype.str==desc['dtype']
                    and np.isfinite(value).all() and radial.digest(value)==desc['sha256'],'Different coordinate array: '+key)
    lane=a.grid_dir/('archived_frame_'+spec['archive_member_sha256'][:16])
    lane.mkdir(parents=True,exist_ok=True)
    grid=lane/source_grid.name
    if not grid.exists():os.link(source_grid,grid)
    require(radial.sha(grid)==spec['grid_sha256'],'A different cache already occupies the private native lane')
    a.grid_dir=lane
    state=dict(runtime_selection_method='use_existing_signed_coordinate_archive',runtime_dispatch_selected=False,
               independently_regenerated_all_53_native_arrays_exactly=False,producer=spec['producer'],manifest_sha256=spec['manifest_sha256'],capture_sha256=spec['document_sha256'],
               npz_sha256=spec['archive_member_sha256'],grid_sha256=spec['grid_sha256'],
               captured_grid_path=str(grid),recovery_method='signed native coordinates with independent analytic replay',
               archive_raw_members_checked=len(raw),native_values_source='archived arrays',
               current_dispatch_byte_identity_assumed=False,equilibrium_solves=0,natural_tensor_integrations=0)
    radial.save(a.out/'survey_native_grid.json',state)
    # Earlier history source records read this filename. It describes delivery here, not a CPU selection.
    radial.save(a.out/'native_runtime_selection.json',state)
    a.archived_material=(native,doc,state)


def prepare(a,plan,docs,tmp,target_h):
    """Same return tuple as history.prepared_model. install() must run first on these task arguments."""
    native,doc,transport=a.archived_material
    expected=doc['arrays']
    natural=docs['canonical_natural_components.json']
    source=docs['source.json']
    require(doc['identity']['physical_natural_component_contract']==natural['contract'] and
            doc['identity']['physical_rules']==source['physical_rules'] and
            doc['identity']['fixed_material_chart']==source['fixed_dictionary_chart'] and
            [expected[f'extra_{i:02d}']['sha256'] for i in range(39)]==natural['identity']['canonical_extras_sha256']
            and expected['gauge']['sha256']==natural['identity']['gauge_sha256'],'Coordinate archive belongs to a different physical reference')
    frozen=history.geom.load_signed(a.base,plan['explicit_native_frame']['path'],plan['explicit_native_frame']['sha256'])
    require({k:expected['grid_'+k]['sha256'] for k in frozen['native_grid_payload_sha256']}==
            frozen['native_grid_payload_sha256'],'Different native grid and explicit material frame')
    evidence=dict(transport=transport,current_restorer_sha256=radial.sha(Path(__file__)),stages={},
                  accepted_history_coordinate_fields_are_historical_identifiers=True)

    def attach(shell,archive_values,begin,end,stage):
        differences=[]
        equal=[]
        original=[radial.digest(v) for v in shell.basis.extra]
        ref_grid={k:radial.digest(getattr(shell.grid,k)) for k in frozen['native_grid_payload_sha256']}
        require(ref_grid==frozen['native_grid_payload_sha256'],'The deployed native material grid differs')
        for j in range(begin,end):
            key=f'extra_{j:02d}'
            exact=archive_values[key]
            fresh=shell.basis.extra[j]
            require(exact.shape==fresh.shape and exact.dtype==fresh.dtype,'Different Cartesian jet layout')
            values=np.max(abs(fresh-exact),axis=(1,2,3))/np.maximum(1.,np.max(abs(exact),axis=(1,2,3)))
            require(np.isfinite(values).all() and max(values)<=history.canonical.SAMPLER_GATE,
                    f'The present analytic material column {j} does not replay the captured native jets')
            equal.append(original[j]==expected[key]['sha256'])
            differences.append(values.tolist())
            shell.basis.extra[j]=exact
        # Pose and harmonic control rows are computed on the installed native material arrays.
        current=shell.pose_rows(shell.registration_weights,shell.grid.yr[0])
        ref=archive_values['gauge'][:,:shell.size]
        error=float(np.max(abs(current-ref)))
        require(error<1e-8,'The independent physical gauge differs from the captured coordinate frame')
        shell.gauge=ref.copy()
        shell.observables=angular.material_rows(shell)
        require(all(radial.digest(v)==expected[f'extra_{j:02d}']['sha256'] for j,v in enumerate(shell.basis.extra))
                and np.array_equal(shell.s.basis.extra[-1],shell.basis.extra[-1]),'Source and native views do not share the restored basis')
        evidence['stages'][stage]=dict(recomputed_native_sha256=original,
            recomputed_matches_archive_by_column=equal,relative_difference_by_column_and_jet=differences,
            measured_gauge_max_abs_difference=error,recomputed_gauge_sha256=radial.digest(current),
            installed_gauge_sha256=radial.digest(shell.gauge),physical_harmonics_sha256=radial.digest(shell.observables))
        radial.save(a.out/'archived_frame_replay.json',evidence)
        return shell

    with np.load(native,allow_pickle=False) as values:
        def canonical15(prototype):
            require(all(radial.digest(prototype.enrichment_coeff[k])==v for k,v in
                        zip(history.canonical.LABELS,frozen['triangular_rows_sha256'],strict=True))
                    and prototype.centroid.tolist()==frozen['centroid_mm'],'Different physical triangular frame')
            return attach(history.canonical.build(prototype),values,0,15,'canonical_15')

        def chart39(retained,saved=None):
            model,report,chart=history.full.build(retained,saved=saved)
            require(model is not None and report['full_chart_restored'] and report['representation_rank']==24,
                    'The current fixed chart is incomplete')
            attach(model,values,15,39,'canonical_39')
            # The retained columns are the same objects in both native views.
            require(all(x is y for x,y in zip(retained.basis.extra,model.basis.extra[:15],strict=True)),
                    'The common canonical coordinates were not preserved')
            fresh=model.observables[:,:retained.size]
            require(np.max(abs(fresh-retained.observables))<1e-8,'The two shared physical harmonic rows differ')
            model.observables[:,:retained.size]=retained.observables
            _,_,audit=history.full.audit(model,np.zeros(retained.size))
            require(audit['passed'],'The source, polar-marker, normalized-coordinate or control replay failed')
            evidence['independent_native_and_source_audit']={k:audit[k] for k in (
                'passed','geometry_gate','normalized_new_native_replay_relative','independent_normalized_new_column_by_jet_relative',
                'retained_canonical_six_jet_relative','raw_material_by_degree_and_jet','raw_controls')}
            # All 15 old normalized columns plus all 24 additions use the same analytic contraction.
            checks={}
            for chart_name,side,q,u,tag in history.full.single.probe_sets(retained):
                block=model.sample(chart_name,q,u,side)
                probe=first.explicit_frame.compare_source_block(model,block)
                checks[f'{chart_name}/{side}/{tag}']=probe['largest_relative']
            evidence['independent_39_column_probe_maxima']=checks
            radial.save(a.out/'archived_frame_replay.json',evidence)
            return model,report,chart

        original=first.explicit_frame
        restore=bind(original.restore_hierarchy,canonical=proxy(history.canonical,build=canonical15))
        def input_frame(*args,**kwargs):
            base,basis,old,retained,record=restore(*args,**kwargs)
            record.update(native_values_acquired_from=transport,frame_adapter_sha256=evidence['current_restorer_sha256'],
                          independently_rebuilt_current_native_byte_identity=all(
                          evidence['stages']['canonical_15']['recomputed_matches_archive_by_column']))
            radial.save(a.out/'explicit_native_coordinate_frame.json',record)
            return base,basis,old,retained,record
        first_proxy=proxy(first,explicit_frame=proxy(original,restore_hierarchy=input_frame))
        measured=bind(history.prepared_model,first=first_proxy,full=proxy(history.full,build=chart39))
        answer=measured(a,plan,docs,tmp,target_h)
    evidence['all_original_natural_component_and_whitening_gates_returned']=True
    evidence['target_h_mm']=target_h
    radial.save(a.out/'archived_frame_replay.json',evidence)
    return answer
