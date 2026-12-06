"""Plot grip loads from the measured prefixes and index the existing fold figure."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def verified(path, record):
    body = path.read_bytes()
    if len(body) != record['bytes'] or hashlib.sha256(body).hexdigest() != record['sha256']:
        raise ValueError('Different registered file ' + str(path))
    return body


def plot_observed_grip_bounds(out, receipt, expected):
    cases = sorted(receipt['cases'], key=lambda c: (c['thickness_mm'], c['waist'] != 'fixed',
                                                    c['lower_pole'] != 'free_yaw'))
    signatures = {(c['thickness_mm'], c['waist'], c['lower_pole']) for c in cases}
    count = sum(c['accepted_controls'] for c in cases)
    if len(cases) != 16 or len(signatures) != 16 or count != expected or count != receipt['accepted_case_control_pairs']:
        raise ValueError('Different registered grip cases or load count')
    columns = [('plus_open_N', '+ finger\nN'), ('minus_open_N', '− finger\nN'),
               ('upper_torque_Nm', 'Upper torque\nN·m'), ('lower_torque_Nm', 'Lower torque\nN·m'),
               ('total_torque_Nm', 'Combined torque\nN·m')]
    fig, axes = plt.subplots(1, len(columns), figsize=(13, 8.8), sharey=True)
    labels = []
    for c in cases:
        angle = c['through_outgoing_deg']
        if not math.isclose(angle, 5 * (c['accepted_controls']-1), rel_tol=0.0, abs_tol=1e-8):
            raise ValueError('Different outgoing control or missing trajectory segment')
        waist = 'fixed' if c['waist'] == 'fixed' else 'soft'
        pole = 'free' if c['lower_pole'] == 'free_yaw' else 'sync'
        labels.append(f"{c['thickness_mm']:.1f} mm   {waist}/{pole}   {angle:g}°")
    csv_name=f'actual_{count}_grip_case_load_bounds.csv'
    with (out/csv_name).open('w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['thickness_mm','waist','lower_pole','accepted_controls','through_outgoing_deg','quantity',
                         'absolute_max','signed_value_at_first_max','first_max_angle_deg','source_endpoint'])
        for c in cases:
            for key,_ in columns:
                v=c['absolute_load_bounds'][key]
                writer.writerow([c['thickness_mm'],c['waist'],c['lower_pole'],c['accepted_controls'],c['through_outgoing_deg'],
                                 key,v['absolute_load'],v['signed_first_value'],v['first_angle_deg'],v['first_endpoint']])
    for ax,(key, label) in zip(axes,columns):
        values=[c['absolute_load_bounds'][key] for c in cases]
        maximum=max(v['absolute_load'] for v in values) or 1.
        for i,v in enumerate(values):
            x=v['absolute_load']
            if x < 0 or not -1e-8 <= v['first_angle_deg'] <= cases[i]['through_outgoing_deg'] + 1e-8:
                raise ValueError('Peak lies outside its recorded trajectory')
            ax.barh(i,x,color='#6693a5',height=.36,alpha=.66)
            ax.text(.99,i, f"{x:.4g}",transform=ax.get_yaxis_transform(),
                    ha='right',va='center',fontsize=8,color='#172d35')
        ax.set_title(label,fontsize=10)
        ax.set_xlim(0,maximum*1.5)
        ax.set_xticks([])
        ax.grid(axis='y',color='#d9dfe1',linewidth=.4)
        for side in ('left','right','top','bottom'):
            ax.spines[side].set_visible(False)
        ax.tick_params(axis='y',length=0,pad=8)
    axes[0].set_yticks(range(len(cases)), labels, fontsize=9)
    axes[0].set_ylim(len(cases)-.4, -.6)
    fig.suptitle(f'Observed per-case load maxima at {count} accepted outgoing controls', x=.22,ha='left',fontsize=14)
    fig.text(.22,.045,'Rows give thickness, waist/lower pole control and last accepted angle. Values are absolute maxima within each observed prefix.\n'
             'Opening and each torque attain their maxima independently. Combined torque uses the signed sum at one control.',
             ha='left',va='bottom',fontsize=9)
    fig.subplots_adjust(left=.215,right=.974,top=.87,bottom=.13,wspace=.21)
    filename=f'actual_{count}_grip_case_maxima_and_accepted_angles.png'
    fig.savefig(out/filename,dpi=150)
    plt.close(fig)
    body=(out/filename).read_bytes()
    return dict(name=filename,bytes=len(body),sha256=hashlib.sha256(body).hexdigest(),
                accepted_controls=count,complete_returns=receipt['complete_first_return_paths'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--plan', required=True, type=Path)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    base = Path(__file__).resolve().parents[1]
    raw = (base / args.plan).read_bytes()
    if hashlib.sha256(raw).hexdigest() != args.sha256:
        raise ValueError('Different plot registration')
    plan = json.loads(raw)
    for record in plan['fold_sources'].values():
        verified(base / record['path'], record)
    grip = plan['source']
    receipt = json.loads(verified(base / grip['path'], grip))
    args.out.mkdir(parents=True, exist_ok=True)
    image = plot_observed_grip_bounds(args.out, receipt, plan['accepted_controls'])
    table = args.out / f"actual_{plan['accepted_controls']}_grip_case_load_bounds.csv"
    body = table.read_bytes()
    sources = {'grip_plot':image,'grip_data':grip,
               'grip_csv':{'name':table.name,'bytes':len(body),'sha256':hashlib.sha256(body).hexdigest()},
               'existing_fold_figure_and_csv':plan['fold_sources'],'new_physical_evaluations':0}
    (args.out / 'measured_grip_and_fold_figure_sources.json').write_text(json.dumps(sources,indent=2)+'\n')


if __name__ == '__main__':
    main()
