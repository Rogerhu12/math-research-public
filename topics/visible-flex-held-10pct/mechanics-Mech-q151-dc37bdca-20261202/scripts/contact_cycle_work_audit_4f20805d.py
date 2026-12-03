"""Audit saved q151 contact-cycle work without solving or reintegrating a shell."""
import argparse
import ast
import csv
import hashlib
import json
import math
from pathlib import Path


EXPECTED = {
    'curve_csv': '3552223357a6ad2f054e783ecf65ed9a79472cbc6a576e9c172fe73261070a69',
    'curve_json': '60d10ff2816069a428385754826740f21626e2e07a8a69b24c415dd80eecd617',
    'producer': '066ad2493370edae801cdb2233e1483107f9e6d6802229425628f94c2f1c9a7e',
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def step_records(rows):
    output = []
    for before, after in zip(rows, rows[1:]):
        dt = math.radians(after['theta_deg'] - before['theta_deg'])
        work = .5 * dt * (before['drive_torque_Nm'] + after['drive_torque_Nm'])
        delta = after['potential_J'] - before['potential_J']
        output.append(dict(before_index=before['index'], after_index=after['index'],
                           theta_before_deg=before['theta_deg'], theta_after_deg=after['theta_deg'],
                           trapezoid_work_J=work, delta_potential_J=delta, defect_J=work-delta,
                           both_independent_2pct=before['independent_combined_2pct'] and
                           after['independent_combined_2pct']))
    return output


def main():
    base = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--curve-csv', type=Path, default=base/'results/contact_fixed_free_resume_curve_4f20805d.csv')
    parser.add_argument('--curve-json', type=Path, default=base/'results/contact_fixed_free_resume_curve_4f20805d.json')
    parser.add_argument('--producer', type=Path, default=Path(__file__).with_name('contact_cycle_4f20805d.py'))
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    inputs = {name: digest(getattr(args, name)) for name in EXPECTED}
    if inputs != EXPECTED:
        raise ValueError('Input bytes differ from the signed complete 145-state fixed/free curve')
    source = json.loads(args.curve_json.read_text())
    with args.curve_csv.open(newline='') as stream:
        raw = list(csv.DictReader(stream))
    numeric = ('index', 'theta_deg', 'membrane_J', 'bending_J', 'contact_J', 'finger_J',
               'potential_J', 'drive_torque_Nm', 'body_amplitude_ratio', 'family_rms_mm')
    rows = []
    for original in raw:
        if original['group'] != 'loaded':
            continue
        row = {k: float(original[k]) for k in numeric}
        row['index'] = int(row['index'])
        row['independent_combined_2pct'] = original['independent_combined_2pct'] == 'true'
        row['direction'] = original['control']
        rows.append(row)
    expected_angles = list(range(0, 361, 5)) + list(range(355, -1, -5))
    if len(rows) != 145 or any(r['index'] != i or abs(r['theta_deg']-a) > 1.e-9
                               for i, (r, a) in enumerate(zip(rows, expected_angles))):
        raise ValueError('The original ordered 5-degree cycle was not retained')
    component_defect = max(abs(r['potential_J'] - sum(r[k] for k in
                            ('membrane_J', 'bending_J', 'contact_J', 'finger_J'))) for r in rows)
    if component_defect > 1.e-13:
        raise ValueError('Saved total potential disagrees with its component sum')
    steps = step_records(rows)
    work = sum(r['trapezoid_work_J'] for r in steps)
    delta = rows[-1]['potential_J'] - rows[0]['potential_J']
    # Execute only the actual producer's work_balance function after AST
    # selection. No module imports, shell object or equilibrium is executed.
    tree = ast.parse(args.producer.read_text())
    definitions = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'work_balance']
    if len(definitions) != 1:
        raise ValueError('Could not identify the frozen producer work_balance')
    import numpy as np
    namespace = {'np': np}
    exec(compile(ast.Module(body=definitions, type_ignores=[]), str(args.producer), 'exec'), namespace)
    producer_work = namespace['work_balance']([dict(r, total_potential_J=r['potential_J']) for r in rows])
    if abs(producer_work['work_J']-work) > 1.e-13 or abs(source['drive_work']['work_J']-work) > 1.e-13:
        raise ValueError('Independent work summation disagrees with the actual producer or receipt')
    forward, backward = rows[:73], rows[72:][::-1]
    pairs = []
    for i, (a, b) in enumerate(zip(forward, backward)):
        if abs(a['theta_deg']-b['theta_deg']) > 1.e-9:
            raise ValueError('Forward/return material controls do not match')
        dm = a['drive_torque_Nm']-b['drive_torque_Nm']
        weight = math.radians(5.) * (.5 if i in (0, 72) else 1.)
        pairs.append(dict(theta_deg=a['theta_deg'], forward_index=a['index'], return_index=b['index'],
                          delta_torque_Nm=dm, delta_potential_J=a['potential_J']-b['potential_J'],
                          delta_amplitude_ratio=a['body_amplitude_ratio']-b['body_amplitude_ratio'],
                          delta_family_rms_mm=a['family_rms_mm']-b['family_rms_mm'],
                          loop_work_contribution_J=weight*dm,
                          forward_independent_2pct=a['independent_combined_2pct'],
                          return_independent_2pct=b['independent_combined_2pct']))
    large = [r for r in pairs if abs(r['delta_torque_Nm']) > 1.e-5]
    rest = [r for r in pairs if r not in large]
    coarse = []
    for stride in (1, 2, 3, 6):
        subset = rows[::stride]
        coarse.append(dict(retained_angle_step_deg=5*stride, retained_states=len(subset),
                           loop_trapezoid_work_J=sum(s['trapezoid_work_J'] for s in step_records(subset))))
    doc = dict(schema='q151-contact-saved-work-audit-v1', numerical_solve=False,
               shell_reintegration=False, inputs_sha256=inputs, code_sha256=digest(Path(__file__)),
               source_run=source['child_run'], source_commit=source['child_source'],
               artifact_id=source['child_artifact_id'], artifact_sha256=source['child_zip_sha256'],
               loaded_states=len(rows), component_sum_max_abs_defect_J=component_defect,
               torque_unit='Nm', angle_increment_unit='radian', potential_unit='J',
               work_J=work, delta_potential_J=delta, work_minus_delta_J=work-delta,
               producer_work=producer_work, four_distinct_branch_samples=large,
               large_branch_samples_count=len(large),
               large_branch_samples_total_work_J=sum(r['loop_work_contribution_J'] for r in large),
               remaining_samples_max_abs_torque_difference_Nm=max(abs(r['delta_torque_Nm']) for r in rest),
               remaining_samples_total_work_J=sum(r['loop_work_contribution_J'] for r in rest),
               largest_step_defects=sorted(steps, key=lambda x: abs(x['defect_J']), reverse=True)[:24],
               subsampling_diagnostic=coarse,
               physical_hysteresis_converged=False,
               interpretation=('The closed-loop trapezoidal work is concentrated at four saved controls '
                 'whose independently read fields fail the 2% gate. Coarser subsampling changes its '
                 'weight approximately in proportion to retained spacing. This is an aliasing diagnostic, '
                 'not a load-step refinement or a measured dissipated energy. Units and return-angle '
                 'sign agree with the frozen producer. Both quadrature error along a continuous '
                 'branch and unresolved branch changes remain possible.'),
               next_check=('After a valid richer representation is available, preserve the existing '
                 '25, 30, 35 degree fields and continue forward/backward through 25--35 degrees '
                 'at 2.5 then 1.25 degrees; apply the symmetry-related intervals only as checked '
                 'comparisons, not assumed equality. At fixed theta continue each competing '
                 'minimum separately, check stationarity and the least second variation, and '
                 'separate any resolved energy drop from smooth torque work. Recheck the selected '
                 'states with independent contact and shell quadrature.'))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(doc, indent=2, allow_nan=False)+'\n')
    print(json.dumps({k: doc[k] for k in ('work_J', 'large_branch_samples_count',
                     'large_branch_samples_total_work_J', 'remaining_samples_total_work_J')}))


if __name__ == '__main__':
    main()
