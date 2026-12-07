"""Plot the four measured fold centers, including the M11 finite chord release at 60 degrees."""
import argparse
import hashlib
import io
import json
from pathlib import Path

import plot_measured_local_fold_thickness_at_four_nonzero_angles_after_K81_M13_4f20805d as earlier


def centers(plan):
    known = plan['four_fixed_source_records']
    entry = plan['original_plot_operator']
    earlier.check(earlier.signed_body(entry) == Path(earlier.__file__).read_bytes(),
                  'Different original fold reader')
    rows = earlier.coordinates(known)
    fixed = rows['60']
    record = json.loads(earlier.signed_body(plan['finite_fold_60']))
    earlier.check(record['role'] == 'fold' and record['accepted_two_source'] is not None,
                  'The released local fold lacks two accepted sources')
    pair = record['accepted_two_source']
    for tag, count in [('G3', 328), ('G5', 556)]:
        history = record['by_rule'][tag]
        result = history['accepted']
        prior = pair['by_rule'][tag]
        earlier.check(history['original_h_mm'] == fixed['h_c_mm'] and history['original_C_mm'] == fixed['C_mm']
                      and history['stage'] == 'finite free-chord local fold'
                      and history['hc_change_including_local_residual_within_2pct']
                      and result['fixed_section_stationary'] and result['radial_tangent_resolved']
                      and result['local_fold_transverse'] and result['source']['completed_blocks'] == count
                      and all(result[k] == prior[k] for k in ('state', 'h_mm', 'C_mm', 'physical_rows')),
                      'Different accepted finite fold at '+tag)
    g3, g5 = pair['by_rule']['G3'], pair['by_rule']['G5']
    h = g5['h_mm']
    shift = abs(h-fixed['h_c_mm'])/abs(h)
    quadrature = abs(g3['h_mm']-h)/abs(h)
    earlier.check(shift == record['by_rule']['G5']['relative_h_change']
                  and quadrature == pair['relative_source_h_difference'], 'Different measured thickness comparison')
    for angle, item in rows.items():
        item['spatial_change_fraction'] = item.pop('adjacent_fraction')
        if angle == '60':
            item['fixed_chord_M11'] = dict(h_c_mm=item['h_c_mm'], C_mm=item['C_mm'])
            item['spatial_change_scope'] = 'M9 to M11 with the original chord fixed'
            item['h_c_mm'], item['C_mm'], item['wall_0_6_ratio'] = h, g5['C_mm'], .6/h
            item['release_change_fraction'] = shift
            item['quadrature_change_fraction'] = quadrature
            item['local_h_resolution_mm'] = record['by_rule']['G5']['local_h_resolution_mm']
            item['finite_states'] = {tag: {k: v[k] for k in ('state','h_mm','C_mm')} for tag,v in pair['by_rule'].items()}
    return rows


def draw(rows, destination):
    plt = earlier.plt
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.unicode_minus':False})
    fig, ax = plt.subplots(figsize=(8.6,4.8), dpi=130)
    fig.subplots_adjust(left=.24, right=.80, bottom=.33, top=.78)
    fig.suptitle('Critical thickness at the near-full-amplitude fold',
                 x=.045, y=.96, ha='left', fontsize=16, color='#213343', fontweight='bold')
    fig.text(.045, .81, 'Angle / model', color='#405565')
    fig.text(.958, .81, 'Spatial change*', ha='right', color='#405565')
    labels = []
    for i, angle in enumerate(('30','45','60','90')):
        item = rows[angle]
        h = 1000*item['h_c_mm']
        color = '#a44f20' if angle == '60' else '#176a76'
        ax.hlines(i,0,h,color='#c2d6dc',linewidth=2,zorder=1)
        ax.scatter(h,i,s=45,marker='D' if angle == '60' else 'o',color=color,zorder=3)
        ax.annotate(f'{h:.4f}', (h,i), (7,0), textcoords='offset points', va='center',color=color)
        ax.text(1.28,i,f"{100*item['spatial_change_fraction']:.5f}%",ha='right',va='center',
                transform=ax.get_yaxis_transform(),color=color)
        labels.append(f"{angle}°    M{item['M']}"+('   released' if angle == '60' else ''))
    ax.set(xlim=(0,5.2),ylim=(3.45,-.45),xlabel='Critical wall thickness (µm)')
    ax.set_xticks(range(6)); ax.set_yticks(range(4),labels=labels)
    ax.grid(axis='x',color='#e0e7ea',linewidth=.7)
    ax.tick_params(axis='both',length=0,pad=6,colors='#2c4352')
    for spine in ax.spines.values():
        spine.set_visible(False)
    r = rows['60']
    fig.text(.045,.181,'* At 60°, spatial change compares M9 and M11 with the original chord fixed.',fontsize=9)
    fig.text(.045,.118,
             f"60° M11 release {100*r['release_change_fraction']:.5f}%     "
             f"G3–G5 difference {100*r['quadrature_change_fraction']:.6f}%     "
             f"Local thickness resolution ±{r['local_h_resolution_mm']:.6g} mm",
             fontsize=9,color='#88401c')
    fig.text(.045,.045,'At 0°, natural A persists at every positive wall thickness (∞).',fontsize=9)
    data = io.BytesIO()
    fig.savefig(data,format='png',facecolor='white')
    plt.close(fig)
    data.seek(0)
    with earlier.Image.open(data) as image:
        image.convert('RGB').quantize(colors=128).save(destination,format='PNG',optimize=True)


def main(a):
    body = a.plan.read_bytes()
    earlier.check(hashlib.sha256(body).hexdigest() == a.plan_sha256, 'Different figure request')
    plan = json.loads(body)
    rows = centers(plan)
    a.out.mkdir(exist_ok=True,parents=True)
    draw(rows,a.out/'measured_fold_thickness_with_released_chord_at_60_degrees.png')
    summary = dict(fold=rows, zero_angle=dict(h_c='positive infinity', condition='natural A'),
                   sources=plan, new_equilibria=0, new_source_integrations=0)
    with (a.out/'measured_fold_thickness_with_released_chord_sources.json').open('w') as f:
        json.dump(summary,f,separators=(',',':'),allow_nan=False)
        f.write('\n')


if __name__ == '__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--plan',type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--out',type=Path,required=True)
    main(cli.parse_args())
