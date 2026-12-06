"""Read the archived high-precision directional jets and their comparison on the original material nodes."""
import argparse
import hashlib
import json
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import a60_original_chord_at_polar_and_positive_weight_precision_probes_4f20805d as producer

archive,require=producer.archived,producer.require
GROUPS=('separate_legacy_F60_minus_exact_F60','position_Fourier_derivatives_minus_separate_jets',
        'position_Fourier_field_minus_exact_F60')
NAMES=('north_marker_1','north_marker_2','north_marker_3','south_central_marker',
       'G3_shoulder','G3_cap','G5_shoulder','G5_cap')
SUMMARY='a60_precision_source_chord_cap_and_shoulder_probes.json'


def maximum_components(rows):
    require(len(rows)==6 and all(len(row)==3 for row in rows),'Different Cartesian displacement jet dimensions')
    return [max(abs(float(x)) for x in row) for row in rows]


def compare(first,second):
    return [float(max(abs(Decimal(str(a))-Decimal(str(b))) for a,b in zip(x,y,strict=True)))
            for x,y in zip(first,second,strict=True)]


def read(a,p):
    for name,sha in p['operators'].items():archive.original(producer.BASE/name,sha)
    physical=producer.signed(p['plan'])
    job=producer.signed(p['job'])
    require(job['name']==p['case'] and job['script']==Path(producer.__file__).name and
            job['args'][job['args'].index('--plan-sha')+1]==p['plan']['sha256'],'Different original geometry execution')
    field=producer.signed(physical['direction'])
    reference=producer.signed(physical['original_geometry'])
    rules=producer.signed(physical['original_rules'])
    original_hashes={}
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'original-probes.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Duplicate original material member')
            def document(name):
                raw=z.read(name)
                original_hashes[name]=dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
                return json.loads(raw)
            original=document(SUMMARY)
            inputs=original['angular_source_inputs']
            identity=original['coordinate_identity']
            require(original['source']==physical and original['material_force_or_H_evaluations']==original['new_equilibria']==0
                    and original['physical_field']==field['original_field']==reference['physical_x_sha256'] and
                    original['reference_chord_norm']==field['direction']['chord_norm']==reference['raw_chord_norm'] and
                    original['scale']==reference['physical_length_scale'] and original['jet_order']==list(producer.observed.JET_NAMES)
                    and identity['saved_correction_l2']==field['direction']['correction_coefficient_l2'] and
                    len(original['probes'])==len(NAMES) and {x['label'] for x in original['probes']}==set(NAMES),'Different physical coefficient or probe coverage')
            result={}
            for entry in original['probes']:
                name=entry['label']
                raw=document(entry['detail'])
                require(original_hashes[entry['detail']]=={'bytes':entry['detail_bytes'],'sha256':entry['detail_sha256']} and
                        raw['label']==name and raw['decimal_precisions']==[50,90] and
                        all(raw[k]==entry[k] for k in ('chart','side','q_model','u_radians','source_angle_effect_by_jet','precision_change_by_jet')),
                        'Different original directional measurement '+name)
                region='positive_weight_material' if name.startswith('G') else 'polar_marker_probe'
                if region=='positive_weight_material':
                    tag=name[:2]
                    rule=raw['source_rule']
                    require(rule['q_weight']>0 and rule['u_weight']>0 and rule['axes']==rules['levels'][tag]['source']['rule']
                            and raw['q_model']>producer.geometry.INNER,'Different positive-weight location')
                    if name.endswith('_cap'):
                        require(raw['q_model']>=producer.geometry.OUTER and raw['q_model']==
                                reference['rules'][tag]['q_and_reference_area']['cap_north']['minimum_q_model'],
                                'Different original cap source node')
                else:
                    require(raw['source_rule'] is None and raw['chart']=='cap' and raw['q_model']<=producer.geometry.INNER,
                            'Different subcutoff marker point')
                high=raw['high_precision']
                require(set(high)=={'analytic_grid','binary64_angles'} and all(set(high[k])==set(GROUPS) for k in high),
                        'Different original phase comparison')
                maxima={mode:{key:maximum_components(item[key]) for key in GROUPS} for mode,item in high.items()}
                differences={key:compare(high['analytic_grid'][key],high['binary64_angles'][key]) for key in GROUPS}
                require(maxima['binary64_angles']==entry['per_jet_component_maximum_at_binary64_angles'] and
                        differences==entry['source_angle_effect_by_jet'],'Changed original material jet summary')
                result[name]=dict(region=region,chart=entry['chart'],side=entry['side'],q_model=entry['q_model'],
                    u_radians=entry['u_radians'],source_radial_index=(raw['source_rule'] or {}).get('radial_index'),
                    source_angular_index=(raw['source_rule'] or {}).get('angular_index'),
                    maxima=maxima,source_angle_effect_by_jet=differences,
                    precision_change_by_jet=entry['precision_change_by_jet'],
                    binary64_raw=maximum_components(raw['archived_geometry_raw_jet']),
                    binary64_feasible=maximum_components(raw['archived_geometry_feasible_jet']),
                    old_space_correction=maximum_components(raw['eight_row_old_space_correction_jet']),
                    high_precision_plus_old_space_correction=maximum_components(raw['high_precision_raw_plus_same_feasible_correction']),
                    archived_detail=original_hashes[entry['detail']])
    archive.save(a.out/'actual_a60_high_precision_material_and_marker_jets.json',dict(
        angle_deg=60,physical_field=original['physical_field'],originals=original_hashes,jet_order=original['jet_order'],
        coordinate_identity=identity,angular_source_inputs=inputs,physical_length_scale=original['scale'],
        cap_spectral_degree=original['cap_maximum_exact_angular_frequency'],reference_chord_norm=original['reference_chord_norm'],
        probes=result,scope=original['physical_scope'],new_equilibria=0,material_force_or_H_evaluations=0))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    registration=json.loads(archive.original(producer.BASE/args.registration,args.sha256))
    read(args,registration)
