"""Read the three layer-controlling and three opposite-signed strain locations on the actual 80 degree source field."""
import argparse
from hashlib import sha256
import json
from math import dist,isclose
from pathlib import Path


def measure(declaration,summary_path,reference_path):
    def read(path,expected):
        binary=path.read_bytes()
        if sha256(binary).hexdigest()!=expected:raise ValueError('Different signed input '+path.name)
        return json.loads(binary)
    q=read(declaration,'6713026f2b70c2aa8aa89ed603b1064c5a5476801ce8f86b6a9391007d0aeca0')
    if (q['run'],q['artifact_id'],q['case'],q['members']['pressure_radii_summary.json'],q['members']['nested_reference.json'])!=(
        '47360470464',15880821934,'contact-H060-fixed-out80-two-radii-resume-4185-G5-gradient',
        '9d22502bda739fe296c068a6a39715e1ca6f131136fa1f40ed03e207c34360c8',
        '1115a7d44991f25d3e3c94accb6e7f9f0b5e9109a3265a58a5ee7950e395d9f1'):
        raise ValueError('Different original pressure field registration')
    s=read(summary_path,q['members']['pressure_radii_summary.json'])
    r=read(reference_path,q['members']['nested_reference.json'])
    p=s['peak_locations']
    if s['endpoint']!=q['endpoint'] or s['last_field']['state_sha256']!=q['endpoint_sha256']:
        raise ValueError('Different measured endpoint')
    if (p['x_sha256'],s['final']['x_sha256'],s['source'],s['face_grid'],s['new_dimensions'],len(r['patches']))!=(
        q['x_sha256'],q['x_sha256'],'g5t4096',[96,512],[4191,4185],4):
        raise ValueError('Different physical field or surface grid')
    fingers=p['fingers'];signs=p['signed_principal_extrema']
    if [f['label'] for f in fingers]!=['plus','minus']:raise ValueError('Different finger labels')
    rows=[]
    for face in ('middle','exterior','interior'):
        expected=s['face_adjacent'][face+'_max_abs_strain']
        for extreme in ('min','max'):
            name=face+'_'+extreme;record=signs[name];coord=s['peak_coordinates'][name]
            if not all(record.get(k)==v for k,v in coord.items()):raise ValueError('Different material peak '+name)
            measured={f['label']:dist(record['current_midsurface_body_mm'],f['current_midsurface_body_mm']) for f in fingers}
            if any(not isclose(measured[k],record['current_midsurface_chord_to_pressure_peak_mm'][k],abs_tol=2e-12,rel_tol=1e-13) for k in measured):
                raise ValueError('Different midsurface chord '+name)
            controls=name in p['controlling'][face+'_max_abs']
            if controls!=isclose(abs(record['strain']),expected['fine'],abs_tol=1e-15,rel_tol=1e-12):
                raise ValueError('Different layer envelope '+name)
            rows.append(dict(layer=face,signed_extreme=extreme,strain=record['strain'],strain_percent=100*record['strain'],
                       controls_absolute_layer_peak=controls,material_chart=record['chart'],side=record['side'],q=record['q'],
                       u_rad=record['u_rad'],localized_sample=record['sample'],current_midsurface_body_mm=record['current_midsurface_body_mm'],
                       midsurface_chord_to_each_pressure_peak_mm=measured,nearer_finger=min(measured,key=measured.get),minimum_chord_mm=min(measured.values())))
    return dict(run=int(q['run']),case=q['case'],source_sha=q['source_sha'],artifact_id=q['artifact_id'],zip_sha256=q['zip_sha256'],
                source_member_hashes={k:q['members'][k] for k in ('pressure_radii_summary.json','nested_reference.json')},
                state_npz=q['endpoint'],state_npz_sha256=q['endpoint_sha256'],x_sha256=q['x_sha256'],h_mm=.6,theta_deg=80.,
                fixture='fixed finger gap, free lower pole',displacement_space=dict(K=p['K'],M=p['M'],pressure_patch_directions=72,
                    physical=4191,allowed=4185),source_rule=s['source'],surface_peak_grid=s['face_grid'],
                pressure_centers=[dict(label=f['label'],contact_area_mm2=f['area_mm2'],material=f['pressure_peak_material'],
                    current_midsurface_body_mm=f['current_midsurface_body_mm']) for f in fingers],
                patch_radii_mm={label:[a['radius_mm'] for a in r['patches'] if a['label']==label] for label in ('plus','minus')},
                layer_absolute_adjacent_relative_to_fine_percent={layer:100*s['face_adjacent'][layer+'_max_abs_strain']['relative_to_fine']
                    for layer in ('middle','exterior','interior')},peaks=rows,
                scope='Chords join current midsurface points carrying the signed extremum and a maximum sampled finger penetration. Distances refer to this one field. All surface extrema retain their original all-domain search, including the opposite signs far from the active fingers.',
                new_shell_integrals=0,new_equilibria=0)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('declaration','summary','reference','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.write_text(json.dumps(measure(a.declaration,a.summary,a.reference),indent=2,allow_nan=False)+'\n')
