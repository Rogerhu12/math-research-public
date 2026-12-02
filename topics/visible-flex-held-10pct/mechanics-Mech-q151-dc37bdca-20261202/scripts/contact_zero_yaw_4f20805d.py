"""Write the analytic rigid-A comparison for strictly prescribed yaw and unilateral pads."""
import argparse
import csv
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
import hashlib
import io
import json
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
STEM = 'contact_zero_yaw_4f20805d'
ZERO_FIELDS = (
    'membrane_J', 'bending_J', 'contact_J', 'finger_J', 'total_potential_J',
    'drive_torque_Nm', 'upper_drive_torque_Nm', 'lower_drive_torque_Nm',
    'exterior_max_abs_strain', 'interior_max_abs_strain',
    'plus_pad_resultant_N', 'minus_pad_resultant_N', 'max_pad_pressure_N_per_mm2',
    'max_penetration_mm', 'max_waist_indentation_mm', 'max_pad_contact_area_mm2',
)
QUANTUM = Decimal('0.000001')
GEOMETRY_SOURCES = (
    '../results/R152-q151-material-chord-and-whole-phase-geometry.md',
    '../results/R154-q151-whole-material-and-image-distance.md',
    'scripts/q151_geometry.py',
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_geometry_sources(params):
    expected = params['geometry_sources']
    if set(expected) != set(GEOMETRY_SOURCES):
        raise ValueError('The geometric comparison requires the R152, R154 and q151 geometry sources')
    checked = {}
    for relative in GEOMETRY_SOURCES:
        data = (BASE / relative).read_bytes()
        header = f'blob {len(data)}\0'.encode('ascii')
        actual = hashlib.sha1(header + data).hexdigest()
        if actual != expected[relative]:
            raise ValueError(f'{relative}: expected Git blob {expected[relative]}, got {actual}; '
                             f'use the sources at {params["geometry_source_commit"]}')
        checked[relative] = actual
    return checked


def dec(value):
    return Decimal(str(value))


def lower(value):
    return float(value.quantize(QUANTUM, rounding=ROUND_FLOOR))


def upper(value):
    return float(value.quantize(QUANTUM, rounding=ROUND_CEILING))


def result(params, path):
    checked_sources = verify_geometry_sources(params)
    with localcontext() as ctx:
        ctx.prec = 50
        scale = dec(params['height_mm']) / dec(params['original_height'])
        reach = scale * dec(params['reach_lower_model_numerator']) / dec(params['reach_lower_model_denominator'])
        mid_radius = scale * dec(params['twice_max_midpoint_radius_upper_model']) / 2
        R, T = dec(params['pad_radius_mm']), dec(params['far_x_translation_mm'])
        hs = params['thicknesses_mm']
        amax = max(map(dec, hs)) / 2
        marker_height = dec(params['height_mm']) / 2
        if not (R > 0 and min(map(dec,hs)) > 0 and R+amax < min(reach,marker_height)
                and T > mid_radius+amax+R and params['initial_preload_N']==0):
            raise ValueError('Parameters do not satisfy the source-based tube, reflection and far-clearance bounds')
        if params['waist_cases'] != ['fixed','compliant'] or params['lower_end_cases'] != ['free','sync']:
            raise ValueError('This comparison is for fixed or elastic pad spacing and free or synchronous lower yaw')
        rows = []
        for h in hs:
            a = dec(h)/2
            for gap in params['waist_cases']:
                for end in params['lower_end_cases']:
                    r = dict(thickness_mm=h,waist=gap,lower_end=end,strict_continuous_roundtrip_exists=True,
                             tube_margin_lower_mm=lower(reach-a-R),far_clearance_lower_mm=lower(T-mid_radius-a-R))
                    r.update(dict.fromkeys(ZERO_FIELDS,0))
                    r.update(body_material_C_over_C0=1,body_fitted_alpha_deg=0,
                             lobe_collapse=False,jump=False,
                             waist_release='natural_A_at_current_pose_can_remain',
                             polar_release='natural_A_at_current_pose_can_remain',release_pose_unique=False)
                    rows.append(r)
        geometry = dict(reach_lower_mm=lower(reach),max_h_half_mm=float(amax),
                        all_thickness_outer_radius_upper_mm=upper(mid_radius+amax),
                        far_x_translation_mm=params['far_x_translation_mm'],
                        all_thickness_far_clearance_lower_mm=lower(T-mid_radius-amax-R),
                        initial_and_final_contact='isolated zero-pressure tangency at both short-axis points',
                        nonzero_horizontal_shift='strictly positive skin clearance at both pads')
    return dict(kind='analytic admissible comparison',session=params['session'],
        scope='One stress-free rigid natural-A path under strictly projected yaw. Other branch choices remain possible.',
        angular_history_deg=[0,360,0],geometry=geometry,
        basis='R152 marked-shell reach, mirrored closest point near the equator, strict equatorial support, and R154 radius enclosure',
        numerical_continuation=False,numerical_discretization_convergence_assessed=False,
        other_held_pose_results='Separate physical controls; their convergence status is unchanged by this comparison.',
        parameter_source=path.name,parameter_sha256=digest(path),reproducer_sha256=digest(Path(__file__)),
        geometry_source_commit=params['geometry_source_commit'],checked_geometry_git_blobs=checked_sources,
        proof_commit=params['proof_commit'],
        proof_note=params['proof_note'],cases=rows)


def render_csv(rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    for row in rows:
        writer.writerow({k:str(v).lower() if isinstance(v,bool) else v for k,v in row.items()})
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--params',type=Path,default=BASE/'parameters'/(STEM+'.json'))
    parser.add_argument('--out',type=Path,default=BASE/'results')
    parser.add_argument('--check',action='store_true',help='compare bytes with the stored JSON and CSV')
    args = parser.parse_args()
    doc = result(json.loads(args.params.read_bytes()),args.params)
    outputs = {'.json':json.dumps(doc,indent=2,allow_nan=False)+'\n','.csv':render_csv(doc['cases'])}
    if not args.check:
        args.out.mkdir(parents=True,exist_ok=True)
    for ext,content in outputs.items():
        path = args.out/(STEM+ext)
        data = content.encode('utf-8')
        if args.check:
            if path.read_bytes()!=data:
                raise ValueError('Stored analytic output differs: '+str(path))
        else:
            path.write_bytes(data)
    print(f'{len(doc["cases"])} analytical cases, far clearance >= {doc["geometry"]["all_thickness_far_clearance_lower_mm"]} mm')


if __name__=='__main__':
    main()
