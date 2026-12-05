"""Compare the D150 geometry and reference components against their actual archived owners."""
import hashlib
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

import numpy as np

import amplitude_D150_actual_half_fields_at_zero_and_ninety_native_phase_midpoints_4f20805d as prior

radial, require = prior.radial, prior.require
archive = prior.shared.received.source


def check_material(a, p, shell, rules, geometry, src, result, direct):
    base=src['geometry']
    current=geometry['legacy_reference']
    old=base['legacy_reference']
    expected=p['old_identity']
    signed=p['audit_registration']
    current_axes=current['current_numerical_axes']
    original_axes=old['original_numerical_axes']
    checks={}
    def compare(name, now, previous):
        checks[name]=dict(current=now,previous=previous,equal=(now==previous))

    compare('screen_contract',src['contract'],expected['screen_contract'])
    compare('screen_result_contract',result['contract'],src['contract'])
    compare('specimen',result['size'],'D150')
    compare('material_scale',shell.scale,src['material_scale'])
    compare('material_column_construction',geometry['chart'],base['chart'])
    compare('canonical_unit_components',geometry['canonical_unit_tensor_sha256'],base['canonical_unit_tensor_sha256'])
    for key in ('producer','manifest_sha256','document_sha256','identity','square_matrix_sha256','original_numerical_axes'):
        compare('legacy_'+key,current[key],old[key])
    compare('direct_2985_from_original_archive',radial.digest(direct),old['square_matrix_sha256']['direct'])
    for key in ('native_extra_sha256','gauge_sha256','natural_jets_sha256'):
        compare('D150_'+key,geometry['canonical_D_mapping'][key],base['canonical_D_mapping'][key])
    compare('actual_material_rules',[r.meta for r in rules],expected['rules'])
    compare('present_raw_discretization_axes',current_axes,old['current_numerical_axes'])
    compare('actual_rules_match_original_source',all(geometry[k]['original_nodes_and_weights'] is True
        and base[k]['original_nodes_and_weights'] is True for k in ('G3_grid','G5_grid')),True)
    compare('original_direct_matrix_coverage',current['recovered_source_blocks'],328)
    compare('original_natural_matrices_reassembled',current['new_complete_natural_matrices_assembled'],0)
    with np.load(a.archived_material[0],allow_pickle=False) as raw:
        require(len(raw.files)==53,'Different archived native geometry')
        chart=shell.canonical
        columns=[radial.digest(raw['extra_%02d'%j]) for j in range(39)]
        compare('39_archived_native_columns',columns,base['canonical_D_mapping']['native_extra_sha256'])
        gauge=raw['gauge'].copy()
        gauge[3:]*=shell.scale
        compare('native_gauge_after_D150_homothety',radial.digest(gauge),base['canonical_D_mapping']['gauge_sha256'])
        compare('natural_six_jets_after_D150_homothety',radial.digest(shell.scale*raw['grid_y0']),
                base['canonical_D_mapping']['natural_jets_sha256'])
    require(isinstance(current_axes,list) and len(current_axes)==len(original_axes)==2,'Different source axis count')
    per_source=current['portable_complete_natural_HVP_relative']
    exact_G3=current_axes[0]==original_axes[0] and current['exact_original_G3_layout']
    probes=per_source.get(str(shell.h),[])
    portable_G3=(not current['exact_original_G3_layout'] and len(probes)==3 and
                 np.isfinite(probes).all() and max(probes)<=2.e-8)
    matched=[name for name,v in checks.items() if not v['equal']]
    evidence=dict(source_registration=signed['failed_archive']['archive_id'],components=checks,
        source_rule_reconstruction={key:geometry[key] for key in ('G3_grid','G5_grid')},
        source_reference=old['identity'],complete_G3_reference_action_residuals=per_source,
        original_G3_numerical_layout=bool(exact_G3),original_complete_G3_natural_action_gate=bool(portable_G3),
        differences=matched,received_G3_G5_arrays=True)
    radial.save(a.out/'D150_actual_material_reference_component_comparison.json',evidence)
    require(set(matched)<={'present_raw_discretization_axes'} and (exact_G3 or portable_G3),
            'Unresolved D150 physical component difference: '+str(matched))
    return True


def restore_reference(a, registration, tmp):
    dest=tmp/'previous_D150_reference_stage.zip'
    archive.archive_download(registration['failed_archive'],dest)
    restored={}
    try:
        with ZipFile(dest) as z:
            names=z.namelist()
            require(len(names)==len(set(names)) and all(not PurePosixPath(n).is_absolute() and
                    '..' not in PurePosixPath(n).parts for n in names),'Invalid prior reference archive')
            stop=z.read('incomplete.json')
            old=json.loads(stop)
            require(hashlib.sha256(stop).hexdigest()==registration['actual_stop_sha256'] and
                    old['plan_sha256']==registration['physical'][1] and old['kind']=='ValueError' and
                    old['reason']=='Changed physical columns, six rigid rows or D150 quadrature' and
                    not any(n.startswith(('sources/','fields/','D150_material_midpoints/')) for n in names),
                    'Different actual D150 stopping point')
            for name in names:
                if name=='incomplete.json' or z.getinfo(name).is_dir():
                    continue
                out=a.out/name
                out.parent.mkdir(parents=True,exist_ok=True)
                digest=hashlib.sha256()
                with z.open(name) as inp,out.open('wb') as dst:
                    while chunk:=inp.read(1024*1024):
                        dst.write(chunk)
                        digest.update(chunk)
                restored[name]=digest.hexdigest()
            require(all(restored.get(k)==v for k,v in registration['reference_captures'].items()),
                    'Different original D150 material-stage outputs')
        radial.save(a.out/'D150_original_reference_recovery.json',dict(archive=registration['failed_archive'],
                    original_stop=old,reference_members=restored))
    finally:
        dest.unlink()


def run(a, registration, tmp):
    p=prior.shared.document(a,registration['physical'])
    require(p['physical_family']=='D150' and p['degrees']==[0,90] and
            all(radial.sha(a.base/k)==v for k,v in registration['operators'].items()),
            'Different D150 original material implementation')
    restore_reference(a,registration,tmp)
    p['audit_registration']=registration
    first="require(source['contract']==result['contract']==p['old_identity']['screen_contract']"
    last="'Changed physical columns, six rigid rows or D150 quadrature')"
    import inspect
    text=inspect.getsource(prior.old_model)
    require(text.count(first)==text.count(last)==1,'Different original material check')
    begin=text.index(first)
    end=text.index(last,begin)+len(last)
    model=prior.translated(prior.old_model,[(text[begin:end],
        'check_material(a,p,shell,rules,geometry,source,result,direct)')],check_material=check_material)
    return prior.native.bind(prior.run,old_model=model,__file__=__file__)(a,p,tmp)


if __name__=='__main__':
    prior.native.bind(prior.shared.held.joint.main,run=run)()
