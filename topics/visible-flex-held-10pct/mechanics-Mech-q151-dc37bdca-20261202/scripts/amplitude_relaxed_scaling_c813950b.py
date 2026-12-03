"""Cross-check thickness dependence using two actual fixed-amplitude fields.

This is scalar postprocessing. It neither minimizes a field nor re-integrates
an accepted field. The two-field comparisons are necessary tests of global
minimality; passing them is not a global or spatial-convergence certificate.
"""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compare_fields(h1, m1, b1, h2, m2, b2):
    if not (0 < h1 < h2 and min(m1, b1, m2, b2) > 0):
        raise ValueError('Positive thicknesses and component energies required')
    M1, D1, M2, D2 = m1 / h1, b1 / h1**3, m2 / h2, b2 / h2**3
    lower = h1**2 * (D1 - D2)
    change = M2 - M1
    upper = h2**2 * (D1 - D2)
    u1, u2 = m1 + b1, m2 + b2
    cross1 = h1 * M2 + h1**3 * D2
    cross2 = h2 * M1 + h2**3 * D1
    gain1, gain2 = cross1 - u1, cross2 - u2
    scale = max(abs(u1), abs(u2), abs(cross1), abs(cross2))
    tol = 64 * math.ulp(scale)
    logh = math.log(h2 / h1)
    return dict(thin_M_J_per_mm=M1, thick_M_J_per_mm=M2,
                thin_D_J_per_mm3=D1, thick_D_J_per_mm3=D2,
                thin_state_U_at_thick_J=cross2,
                thick_state_U_at_thin_J=cross1,
                thin_own_field_advantage_J=gain1,
                thick_own_field_advantage_J=gain2,
                M_change_J_per_mm=change,
                lower_M_change_J_per_mm=lower,
                upper_M_change_J_per_mm=upper,
                thin_lower_slack_J_per_mm=change-lower,
                thick_upper_slack_J_per_mm=upper-change,
                both_saved_field_comparisons_pass=(gain1 >= -tol and gain2 >= -tol),
                arithmetic_tolerance_J=tol,
                membrane_effective_exponent=math.log(m2 / m1) / logh,
                bending_effective_exponent=math.log(b2 / b1) / logh,
                total_effective_exponent=math.log(u2 / u1) / logh,
                first_identity_defect_J=gain1-h1*(change-lower),
                second_identity_defect_J=gain2-h2*(upper-change))


def analytic_checks():
    # An identical field has exactly M and D independent of thickness.
    h1, h2, M, D = .1, .6, .07, .12
    fixed = compare_fields(h1, h1*M, h1**3*D, h2, h2*M, h2**3*D)
    assert abs(fixed['membrane_effective_exponent']-1) < 1e-14
    assert abs(fixed['bending_effective_exponent']-3) < 1e-14
    assert max(abs(fixed[k]) for k in
               ('thin_own_field_advantage_J', 'thick_own_field_advantage_J')) < 1e-16
    # Independent exact minimizer of h*x^2+h^3*(x-1)^2.
    x1, x2 = h1**2/(1+h1**2), h2**2/(1+h2**2)
    relaxed = compare_fields(h1, h1*x1**2, h1**3*(x1-1)**2,
                             h2, h2*x2**2, h2**3*(x2-1)**2)
    expected1 = h1*(1+h1**2)*(x2-x1)**2
    expected2 = h2*(1+h2**2)*(x2-x1)**2
    defects = [abs(relaxed['thin_own_field_advantage_J']-expected1),
               abs(relaxed['thick_own_field_advantage_J']-expected2)]
    assert max(defects) < 1e-16 and relaxed['both_saved_field_comparisons_pass']
    return dict(fixed_field_exponents=[fixed['membrane_effective_exponent'],
                                      fixed['bending_effective_exponent']],
                exact_relaxed_example_absolute_defects_J=defects)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--parameters', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    cfg = json.loads(args.parameters.read_text())
    if cfg['schema'] != 'q151.saved-field-thickness-comparison.v1':
        raise ValueError('Unsupported source manifest')
    files = {}
    for entry in [cfg['pair_table'], *cfg['receipts']]:
        rel = Path(entry['path'])
        path = args.task / rel
        if rel.is_absolute() or '..' in rel.parts or digest(path) != entry['sha256']:
            raise ValueError('Frozen source identity mismatch: '+str(rel))
        files[entry['path']] = path
    with files[cfg['pair_table']['path']].open() as stream:
        pairs = list(csv.DictReader(stream))
    sources = {}
    for item in cfg['receipts']:
        doc = json.loads(files[item['path']].read_text())
        sources[item['case'], item['direction']] = (
            item, doc, {row['state']['sha256']: row for row in doc['records']})
    rows = []
    for pair in pairs:
        row = {k:pair[k] for k in ('model', 'level', 'alpha_deg', 'direction', 'fraction',
                                   'run_id', 'source_commit', 'g4_sha256', 'spatial_status')}
        fields = {}
        for label, case in (('thin', 'H150-h010'), ('thick', 'H150-h060')):
            item, doc, states = sources[case, pair['direction']]
            state_sha = pair[label+'_state_sha256']
            raw = states[state_sha]
            rb, polish = raw['native_readback'], raw['native_polish']
            if (item['sha256'] != pair[label+'_receipt_sha256'] or
                    state_sha != rb['state_sha256'] or state_sha != polish['state_sha256'] or
                    rb['native_quadrature_identity'] != pair['g4_sha256'] or
                    float(doc['h_mm']) != float(pair['h_'+label+'_mm']) or
                    not math.isclose(raw['fraction'], float(pair['fraction']), abs_tol=1e-12)):
                raise ValueError('Incompatible source state or control identity')
            for energy in ('U_J', 'Um_J', 'Ub_J'):
                if rb[energy] != float(pair[label+'_'+energy]):
                    raise ValueError('Native energy changed: '+energy)
                row[label+'_'+energy] = rb[energy]
            row[label+'_h_mm'] = float(doc['h_mm'])
            row[label+'_C_mm'] = float(pair[label+'_C_mm'])
            row[label+'_receipt_sha256'] = item['sha256']
            row[label+'_state_sha256'] = state_sha
            fields[label] = (float(doc['h_mm']), rb['Um_J'], rb['Ub_J'])
        if pair['both_native_stationary_and_fixed_tangent_positive'].lower() != 'true':
            raise ValueError('Unqualified fixed-amplitude state')
        row['amplitude_difference_mm'] = abs(row['thin_C_mm']-row['thick_C_mm'])
        if row['amplitude_difference_mm'] > 1e-10:
            raise ValueError('The two fields do not have the same fixed amplitude')
        row.update(compare_fields(*fields['thin'], *fields['thick']))
        rows.append(row)
    if len(rows) != cfg['expected_pairs'] or len({(r['direction'], r['fraction']) for r in rows}) != len(rows):
        raise ValueError('Missing or repeated paired states')
    summary = dict(schema='q151.saved-field-thickness-comparison-result.v1',
        script_sha256=digest(Path(__file__).resolve()), parameter_sha256=digest(args.parameters),
        input_files=[cfg['pair_table'], *cfg['receipts']], physical_solves=0, arrays_opened=0,
        analytic_checks=analytic_checks(), pairs=len(rows),
        mutually_competing_fields_pass=sum(r['both_saved_field_comparisons_pass'] for r in rows),
        gates=dict(spatial='unresolved', global_minimum='not established',
                   convergence_acceptance='none; algebraic identities and saved-field comparisons only'),
        interpretation='M=Um/h, D=Ub/h^3. Each actual field is reweighted to the other thickness. Nonnegative competitor-minus-own energy is a necessary two-field test, not a global minimization proof. Effective exponents describe two independently relaxed saved fields; they are not fixed-field constitutive powers.',
        ranges={key:[min(r[key] for r in rows), max(r[key] for r in rows)] for key in
                ('membrane_effective_exponent', 'bending_effective_exponent',
                 'total_effective_exponent', 'thin_own_field_advantage_J',
                 'thick_own_field_advantage_J', 'amplitude_difference_mm')},
        maximum_identity_defect_J=max(abs(r[k]) for r in rows for k in
                  ('first_identity_defect_J', 'second_identity_defect_J')))
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out/'paired_fields.csv').open('w', newline='') as stream:
        writer = csv.DictWriter(stream, rows[0], lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    summary['output_csv_sha256'] = digest(args.out/'paired_fields.csv')
    (args.out/'comparison.json').write_text(json.dumps(summary, indent=2, allow_nan=False)+'\n')
    print(json.dumps({k:summary[k] for k in ('pairs', 'mutually_competing_fields_pass',
                                           'ranges', 'maximum_identity_defect_J')}))


if __name__ == '__main__':
    main()
