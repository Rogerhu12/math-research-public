"""Plot six complete accepted orientation histories without new mechanics."""
import argparse
import csv
from hashlib import sha1, sha256
from io import StringIO
import json
import math
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
SCHEMA = 'q151-six-complete-Q3-C-alpha-comparison-v1'
ORDER = ('H010', 'H020', 'H040', 'H060', 'H080', 'D150')
COLUMNS = ('index', 'degree', 'leg', 'C_mm', 'C_over_C0')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def git_blob(data):
    return sha1(('blob %d\0' % len(data)).encode('ascii') + data).hexdigest()


def safe(name):
    p = Path(name)
    require(not p.is_absolute() and '..' not in p.parts and p.as_posix() == name,
            'Different source path')
    return p


def source_bytes(spec):
    data = (BASE / safe(spec['path'])).read_bytes()
    require(0 < len(data) == spec['bytes'] < 100000 and
            digest(data) == spec['sha256'] and git_blob(data) == spec['git_blob'],
            'Different complete registered source ' + spec['path'])
    data.decode('utf-8')
    return data


def document(spec):
    return json.loads(source_bytes(spec))


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.partial')
    temporary.write_bytes(data)
    temporary.replace(path)
    return dict(path=path.name, bytes=len(data), sha256=digest(data))


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False,
                       separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')


def read_case(case, five, h060):
    key = case['key']
    if key == 'H060':
        require(h060['size'] == 'H150' and h060['h_mm'] == case['h_mm'] == .6 and
                h060['actual_controls'] == h060['requested_controls'] == 145 and
                h060['full_control_history_complete'] is True and
                h060['source_stationarity_both_for_plotted_rows'] is True and
                h060['csv_sha256'] == case['csv']['sha256'],
                'Different original H060 complete history')
    else:
        matched = [v for v in five['cases'] if v['key'] == key]
        require(len(matched) == 1, 'Ambiguous original five-history registration')
        row = matched[0]
        require(row['body'] == case['body'] and row['h_mm'] == case['h_mm'] and
                row['increment_degree'] == 2.5 and row['actual_controls'] == 145 and
                row['accepted_csv'] == case['csv']['path'] and
                row['accepted_csv_sha256'] == case['csv']['sha256'],
                'Different original specimen or complete history')
    data = source_bytes(case['csv'])
    table = list(csv.DictReader(StringIO(data.decode('utf-8'), newline='')))
    require(len(table) == 145, 'Different complete 145-point source')
    for i, row in enumerate(table):
        degree = 2.5 * i if i <= 72 else 180. - 2.5 * (i - 72)
        require(int(row['index']) == i and float(row['degree']) == degree and
                row['leg'] == ('out' if i <= 72 else 'return') and
                row['source_stationarity_both'] == 'True' and
                all(math.isfinite(float(row[k])) for k in ('C_mm', 'C_over_C0')),
                'Different accepted source row %s/%d' % (key, i))
    require(float(table[0]['C_mm']) > 0 and float(table[0]['C_over_C0']) == 1,
            'Different original natural-amplitude reference')
    # Copy the original decimal strings; do not recompute normalized amplitudes.
    compact = StringIO(newline='')
    writer = csv.DictWriter(compact, fieldnames=COLUMNS, lineterminator='\n')
    writer.writeheader()
    writer.writerows({k: row[k] for k in COLUMNS} for row in table)
    result = compact.getvalue().encode('utf-8')
    require(0 < len(result) < 100000, 'Small scalar table exceeds its whole-file limit')
    return table, result


def run(a):
    plan_data = a.plan.read_bytes()
    require(0 < len(plan_data) < 100000 and digest(plan_data) == a.plan_sha256,
            'Different comparison plan')
    p = json.loads(plan_data)
    require(p['schema'] == SCHEMA and p['entry'] ==
            [HERE.relative_to(BASE).as_posix(), digest(HERE.read_bytes())] and
            tuple(v['key'] for v in p['cases']) == ORDER,
            'Different plotting entry or six-specimen order')
    five = document(p['five_original_plot_registration'])
    h060 = document(p['H060_original_plot_registration'])
    require(five['original_png_count'] == 15 and five['physics_recomputed'] == 0 and
            five['figures_redrawn'] == 0,
            'Different preserved original-plot registration')
    accepted = []
    records = []
    a.out.mkdir(parents=True, exist_ok=True)
    for case in p['cases']:
        rows, compact = read_case(case, five, h060)
        filename = 'C_alpha_' + case['key'] + '.csv'
        expected = case['compact_csv']
        require(expected['path'] == filename and expected['bytes'] == len(compact) and
                expected['sha256'] == digest(compact),
                'Different verbatim selected scalar columns')
        rec = write(a.out / filename, compact)
        records.append(dict(key=case['key'], body=case['body'], h_mm=case['h_mm'],
                            original_csv=case['csv'], selected_columns=rec,
                            actual_controls=145, outgoing_rows=73, returning_rows=72,
                            natural_C0_mm_original_token=rows[0]['C_mm'],
                            return_curve_shared_turning_node_index=72))
        accepted.append(rows)

    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    plt.rcParams.update({'font.family':'DejaVu Sans', 'font.size':10,
                         'axes.spines.top':False, 'axes.spines.right':False})
    figure, axes = plt.subplots(2, 3, figsize=(12.0, 7.7), sharex=True, sharey=True)
    values = [float(r['C_over_C0']) for rows in accepted for r in rows]
    low = min(-.025, min(values) - .025)
    high = max(1.04, max(values) + .025)
    for axis, case, rows in zip(axes.flat, p['cases'], accepted, strict=True):
        # Index 72 is the common 180-degree turning state, not a new return datum.
        for part, color, style in ((rows[:73], '#1565c0', '-'),
                                   (rows[72:], '#d65a00', '--')):
            axis.plot([float(r['degree']) for r in part],
                      [float(r['C_over_C0']) for r in part],
                      color=color, linestyle=style, linewidth=1.5,
                      marker='.', markersize=3.0)
        axis.set_title('%s, h = %g mm\nC0 = %.9f mm' %
                       (case['body'], case['h_mm'], float(rows[0]['C_mm'])))
        axis.set_xlim(0, 180)
        axis.set_ylim(low, high)
        axis.set_xticks([0, 30, 60, 90, 120, 150, 180])
        axis.set_yticks([0, .25, .5, .75, 1])
        axis.grid(alpha=.22)
        axis.axhline(1, color='.70', linewidth=.6, linestyle=':')
    for axis in axes[-1]:
        axis.set_xlabel('Lobe orientation alpha (degrees)')
    for axis in axes[:, 0]:
        axis.set_ylabel('Normalized lobe amplitude C / C0')
    handles = [Line2D([0],[0],color='#1565c0',linestyle='-',marker='.',label='Loading: 0 to 180 degrees'),
               Line2D([0],[0],color='#d65a00',linestyle='--',marker='.',label='Return: 180 to 0 degrees')]
    figure.suptitle('Six complete measured lobe-amplitude histories', fontsize=15, y=.988)
    figure.legend(handles=handles, loc='upper center', bbox_to_anchor=(.5,.946),
                  ncol=2, frameon=False, fontsize=10)
    figure.text(.5,.018,
        '145 accepted source-equilibrium controls per specimen; 2.5-degree steps. '
        'Lines join measured controls.\n'
        'Phase-step, displacement-space and stability qualifications remain as reported in Section 11.5.',
        ha='center', fontsize=8)
    figure.tight_layout(rect=(0,.066,1,.89))
    target = a.out / 'six_complete_C_alpha.png'
    figure.savefig(target, dpi=180, facecolor='white')
    plt.close(figure)
    png = target.read_bytes()
    require(png.startswith(b'\x89PNG\r\n\x1a\n') and 0 < len(png) < 5000000,
            'Different complete PNG format or size')
    observation = dict(schema=SCHEMA, entry=p['entry'], plan_sha256=a.plan_sha256,
        original_scalar_sources=p['source_commit'], original_source_controls=870,
        source_controls_per_specimen=145, plotted_quantity='original C_over_C0 column',
        shown_reference='original first-row C_mm in millimetres',
        all_original_source_stationarity_flags_true=True,
        new_equilibria=0, new_material_integrals=0, original_single_case_figures_changed=0,
        existing_acceptance_qualifications_unchanged=True, cases=records,
        figure=dict(path=target.name, bytes=len(png), sha256=digest(png)),
        plotting_environment=dict(matplotlib=matplotlib.__version__))
    encoded = json_bytes(observation)
    require(len(encoded) < 100000, 'Plot source receipt exceeds its whole-file limit')
    write(a.out / 'six_complete_C_alpha_sources.json', encoded)
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--out', type=Path, required=True)
    raise SystemExit(run(parser.parse_args()))
