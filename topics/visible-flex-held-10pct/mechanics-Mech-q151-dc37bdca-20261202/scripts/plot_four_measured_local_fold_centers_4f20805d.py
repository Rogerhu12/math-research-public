"""Plot the measured fold centers at each nonzero material angle from signed finite-space reports."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


def original(path, record):
    data = path.read_bytes()
    if len(data) != record['bytes'] or hashlib.sha256(data).hexdigest() != record['sha256']:
        raise ValueError('Different source ' + str(path))
    return json.loads(data)


def get(record, location):
    for key in location:
        record = record[key]
    return record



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
        if angle != 5 * (c['accepted_controls']-1):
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
            if x < 0 or not 0 <= v['first_angle_deg'] <= cases[i]['through_outgoing_deg']:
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
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    base = Path(__file__).resolve().parents[1]
    raw = (base / args.plan).read_bytes()
    if hashlib.sha256(raw).hexdigest() != args.sha256:
        raise ValueError('Different measured fold registration')
    plan = json.loads(raw)
    documents = {key:original(base / rec['path'], rec) for key,rec in plan['sources'].items()}
    rows = []
    for point in plan['measurements']:
        source = documents[point['source']]
        h = get(source, point['h_mm'])
        C = get(source, point['C_mm'])
        if not (0 < h < .02 and 0 < C < 10):
            raise ValueError('Invalid measured fold coordinates')
        row = dict(degree=point['degree'], space=point['space'], scope=point['scope'],
                   h_mm=h, C_mm=C, source=plan['sources'][point['source']]['path'])
        rows.append(row)
    grouped = {angle:{r['space']:r for r in rows if r['degree']==angle} for angle in (30,45,60,90)}
    if len(rows) != sum(map(len,grouped.values())) or any('M9' not in group for group in grouped.values()):
        raise ValueError('Missing or repeated measured angles')
    comparisons = {}
    for degree, choices in grouped.items():
        if 'M11' in choices:
            comparisons[degree] = {}
            for quantity in ('h_mm','C_mm'):
                fine, coarse = choices['M11'][quantity], choices['M9'][quantity]
                delta = abs(fine-coarse) / abs(fine)
                comparisons[degree][quantity] = dict(relative_to_M11=delta,passes_2pct=delta<=.02)

    colors = {'M9':'#216480', 'M11':'#b95122'}
    symbols = {'M9':'o','M11':'s'}
    fig, (hplot,cplot) = plt.subplots(2,1,figsize=(8.2,7.7),sharex=True)
    for ax,key,scale,label in ((hplot,'h_mm',1000.,'Local fold thickness $h_c$ (µm)'),
                               (cplot,'C_mm',1.,'Fold amplitude (mm)')):
        for deg, group in grouped.items():
            for name, row in group.items():
                offset = (-1.8 if name=='M9' else 1.8) if len(group)>1 else 0
                y = scale*row[key]
                ax.scatter(deg+offset,y,s=57,marker=symbols[name],color=colors[name],zorder=4)
                if len(group)==1:
                    ax.annotate(f'{y:.4f}',(deg,y),xytext=(0,7),textcoords='offset points',
                                ha='center',color=colors[name],fontsize=8.5)
                else:
                    other = group['M11' if name=='M9' else 'M9'][key]
                    dy = 8 if row[key]>other else -13
                    ax.annotate(f'{y:.4f}',(deg+offset,y),xytext=(0,dy),textcoords='offset points',
                                ha='center',color=colors[name],fontsize=8.5)
        ax.set_ylabel(label)
        ax.grid(axis='y',color='#d5d9db',linewidth=.65)
        for side in ('right','top'):
            ax.spines[side].set_visible(False)
        ax.margins(y=.24)
    cplot.set_xticks([30,45,60,90],['30°','45°','60° (fixed chord)','90°'])
    cplot.set_xlim(20,100)
    cplot.set_xlabel('Material angle')
    handles = [Line2D([],[],color=colors[k],marker=symbols[k],ls='',label=k) for k in colors]
    hplot.legend(handles=handles,ncol=2,loc='upper right',frameon=False)
    hplot.set_title('Measured high-amplitude folds in the finite displacement spaces',loc='left',fontsize=12)
    caption=['At 0° the natural A state has zero energy at every positive thickness.']
    for deg, vals in comparisons.items():
        dh, dc = (vals[k]['relative_to_M11']*100 for k in ('h_mm','C_mm'))
        caption.append(f'{deg}°  M9 to M11: thickness {dh:.3f}%, amplitude {dc:.3f}% (2% criterion).')
    single=[str(deg)+'°' for deg, choices in grouped.items() if len(choices)==1]
    if single:
        caption.append('A single finite space was measured at ' + ', '.join(single) + '.')
    fig.text(.13,.027,'\n'.join(caption),ha='left',va='bottom',fontsize=8.5)
    fig.subplots_adjust(left=.13,right=.96,top=.92,bottom=.22,hspace=.22)
    args.out.mkdir(parents=True,exist_ok=True)
    outfile=args.out/'actual_fold_centers_at_four_nonzero_angles.png'
    fig.savefig(outfile,dpi=155)
    plt.close(fig)
    with (args.out/'actual_fold_centers_at_four_nonzero_angles.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    body=outfile.read_bytes()
    grip_figure=plot_observed_grip_bounds(args.out,documents['grip'],plan['measured_grip_controls'])
    result=dict(measured=rows,adjacent_spaces=comparisons,grip_figure=grip_figure,covering_angle_deg=[0,30,45,60,90],
                finite_zero_degree_fold=None,source_files=plan['sources'],new_physical_evaluations=0,
                png=dict(name=outfile.name,bytes=len(body),sha256=hashlib.sha256(body).hexdigest()))
    (args.out/'measured_fold_centers_figure_source.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__ == '__main__':
    main()
