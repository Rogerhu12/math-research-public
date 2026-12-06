"""Plot measured local fold thicknesses on a common micrometre scale."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

BASE = Path(__file__).resolve().parents[1]


def check(test, message):
    if not test:
        raise ValueError(message)


def signed_body(spec):
    body = (BASE/spec['path']).read_bytes()
    check(len(body) == spec['bytes'] and hashlib.sha256(body).hexdigest() == spec['sha256'],
          'Different source '+spec['path'])
    return body


def coordinates(sources):
    natural = list(csv.DictReader(io.StringIO(signed_body(sources['0']).decode())))
    endpoints = [r for r in natural if float(r['alpha_deg']) == 0 and r['direction'] == 'from_A'
                 and float(r['fraction']) == 1]
    check(len(endpoints) == 2 and all(float(r['U_J']) < 1e-24 and int(r['negative']) == 0 for r in endpoints),
          'Different zero-angle natural endpoints')
    records = {}
    for angle in (30, 45, 60, 90):
        body = json.loads(signed_body(sources[str(angle)]))
        if angle == 30:
            row = body['measured_centers']['G5']
            check(body['stage'] == 'two_source_local_fold_candidates' and
                  row['physical_rank']['fold_rank_resolved'] and body['source_G3_G5_at_same_h_C'] and
                  row['h_mm'] == body['local_fold_h_mm'], 'Different K81/M13 center')
            K, M, h, C = 81, 13, row['h_mm'], row['C_mm']
            change = body['h_M11_to_M13']['relative_to_second']
        elif angle == 45:
            row = body['fold']
            K, M, h, C = body['K'], body['M'], row['h_mm'], row['C_mm']
            check(body['degree'] == angle and h == body['neighboring_space_h']['M11'], 'Different 45-degree center')
            change = body['neighboring_space_h']['relative_to_M11']
        elif angle == 60:
            row = body['a60']
            K, M, h, C = row['K'], row['M'], row['h_mm'], row['C_mm']
            check(row['affine_chord'] == .16821778205495375 and row['centers']['G5']['h_mm'] == h,
                  'Different fixed-chord center')
            change = row['adjacent_M9_M11']['G5']['h_mm']['relative_to_M11']
        else:
            row = body['original_center']
            K, M, h, C = body['K'], body['M'], body['local_fold_h_mm'], row['C_mm']
            check(body['angle_deg'] == 90 and h == row['h_mm'], 'Different 90-degree center')
            change = body['relative_to_finer_at_each_local_fold']['G5']['h_mm']['relative_to_M11']
        check(0 <= change <= .02, 'Different recorded adjacent thickness comparison')
        records[str(angle)] = dict(K=K, M=M, h_c_mm=h, C_mm=C, adjacent_fraction=change, wall_0_6_ratio=.6/h)
    return records


def plot(rows, destination):
    plt.rcParams.update({'font.family':'DejaVu Sans', 'font.size':10, 'axes.unicode_minus':False})
    fig, ax = plt.subplots(figsize=(7.0, 3.85), dpi=125)
    fig.subplots_adjust(left=.205, right=.805, bottom=.25, top=.79)
    fig.suptitle('Critical wall thickness at the near-full-amplitude fold', x=.055, y=.97,
                 ha='left', fontsize=14, fontweight='bold', color='#202f3e')
    fig.text(.055, .845, 'Angle / model', color='#405568', fontsize=9)
    fig.text(.94, .845, 'Adjacent change', color='#405568', fontsize=9, ha='right')
    labels = []
    for i, degree in enumerate((30,45,60,90)):
        r = rows[str(degree)]
        h = 1000*r['h_c_mm']
        color = '#aa551c' if degree == 60 else '#176a76'
        ax.hlines(i, 0, h, color='#c6dadd', lw=2, zorder=2)
        ax.scatter(h, i, s=46, color=color, marker='D' if degree == 60 else 'o', zorder=3)
        ax.annotate(f'{h:.4f}', (h,i), (7,0), textcoords='offset points', va='center', color=color, fontsize=10)
        ax.text(1.215,i,f"{100*r['adjacent_fraction']:.3f}%",ha='right',va='center',color='#2f414f',
                transform=ax.get_yaxis_transform(),clip_on=False)
        labels.append(f"{degree}°   M{r['M']}")
    ax.set(xlim=(0,5.25), ylim=(3.45,-.5), xlabel='Critical wall thickness (µm)')
    ax.set_xticks(range(6))
    ax.set_yticks(range(4),labels=labels)
    ax.tick_params(axis='both',length=0,pad=5,colors='#263845')
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#e1e8ec',linewidth=.7)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.text(.055,.060,'0°: natural A persists for every positive wall thickness (∞).',fontsize=9,color='#354755')
    fig.text(.055,.013,'60°: original chord coordinate held fixed.',fontsize=9,color='#8d481c')
    result = io.BytesIO()
    fig.savefig(result,format='png',facecolor='white')
    plt.close(fig)
    result.seek(0)
    with Image.open(result) as image:
        image.convert('RGB').quantize(colors=128).save(destination,format='PNG',optimize=True)


def main(a):
    body = a.plan.read_bytes()
    check(hashlib.sha256(body).hexdigest() == a.plan_sha256, 'Different plot request')
    sources = json.loads(body)['sources']
    rows = coordinates(sources)
    a.out.mkdir(parents=True, exist_ok=True)
    plot(rows,a.out/'local_fold_thickness_at_four_nonzero_angles.png')
    summary = dict(sources=sources, fold=rows, zero_angle=dict(h_c='positive infinity', condition='natural A'),
                   fixed_chord_at_60=.16821778205495375, new_equilibria=0, new_source_integrations=0)
    (a.out/'local_fold_thickness_figure_sources.json').write_text(json.dumps(summary,separators=(',',':'))+'\n')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
