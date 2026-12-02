"""Summarize hash-verified q151 contact traces without running a shell solver."""
import argparse
import csv
import gzip
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator
import numpy as np

from contact_compare_4f20805d import comparison, full_cycle
from contact_cycle_4f20805d import work_balance


HERE = Path(__file__).resolve().parents[1]
PATTERN = re.compile(r'^contact-h\d+-(fixed|compliant)-(free|sync)-(L\d+)$')
METRICS = ('membrane_J','bending_J','total_J','total_potential_J','drive_torque_Nm',
           'upper_drive_torque_Nm','lower_drive_torque_Nm','surface_abs','mid_abs',
           'exterior_min','exterior_max','interior_min','interior_max','projected_C_mm',
           'projected_amplitude_ratio','radius_R2_ratio','fitted_family_rms_mm',
           'minus_theta_family_rms_mm','fitted_alpha_plus_theta_wrapped_deg',
           'plus_force_N','minus_force_N','plus_travel_mm','minus_travel_mm',
           'plus_overlap_mm','minus_overlap_mm','plus_normal_force_N','minus_normal_force_N',
           'plus_area_mm2','minus_area_mm2','plus_indent_mm','minus_indent_mm')
COLORS = {'fixed':('#23658c','#15394f'),'compliant':('#c57937','#82431b')}


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def checked(path,outputs,key):
    expected = outputs.get(key,{}).get('sha256')
    if not path.is_file():
        return False
    if not expected or digest(path)!=expected:
        raise ValueError(f'Output does not match numerical receipt: {path}')
    return True


def scalar(s):
    if not s or s=='None':
        return None
    if s in ('True','False'):
        return s=='True'
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            return s


def from_csv(path,job):
    args = job['args']
    args = args[args.index('--')+1:] if '--' in args else args
    par = {k[2:].replace('-','_'):scalar(v) for k,v in zip(args,args[1:]) if k.startswith('--') and not v.startswith('--')}
    seq = dict(states=[],releases=[],parameters=par)
    with path.open(newline='') as f:
        for raw in csv.DictReader(f):
            row = {k:scalar(v) for k,v in raw.items() if v and
                   (not k.startswith(('plus_','minus_')) or k=='minus_theta_family_rms_mm')}
            row['fingers'] = []
            for prefix in ('plus_','minus_'):
                values = {k[len(prefix):]:scalar(v) for k,v in raw.items()
                          if k.startswith(prefix) and k!='minus_theta_family_rms_mm' and v}
                if values:
                    row['fingers'].append(values)
            status = row.get('stability_status','unchecked')
            row['stability_check'] = (None if status=='unchecked' else
                dict(converged=status!='inconclusive',negative_resolved=status=='resolved_negative'))
            seq[row.pop('group')].append(row)
    if seq['states']:
        seq['external_work'] = work_balance(seq['states'])
    return seq


def load_run(base,receipt):
    rec = json.loads(receipt.read_text())
    match = PATTERN.fullmatch(rec.get('case',''))
    if not match:
        return None
    out = receipt.parent/'output'
    outputs = rec['outputs']
    if checked(out/'cycle.json',outputs,'cycle.json'):
        doc = json.loads((out/'cycle.json').read_text())
        source_file = 'cycle.json'
    elif checked(out/'trace.csv',outputs,'trace.csv'):
        doc = from_csv(out/'trace.csv',rec['job'])
        source_file = 'trace.csv'
    else:
        return None
    if not doc['states']:
        return None
    cychash = outputs.get('cycle.json',{}).get('sha256')
    statehash = outputs.get('states.npz',{}).get('sha256')
    par = doc['parameters']
    for r in doc['states']:
        for name, finger in zip(('plus','minus'),r['fingers']):
            for src,dest in (('outward_center_force_N','force_N'),('center_travel_mm','travel_mm'),
                             ('peak_overlap_mm','overlap_mm'),('pressure_normal_force_N','normal_force_N'),
                             ('active_area_mm2','area_mm2')):
                r[name+'_'+dest] = finger[src]
            r[name+'_indent_mm'] = finger['inward_from_fitted_family_mm'] if finger['active_nodes'] else 0.
    readback = None
    if checked(out/'readback.json.gz',outputs,'readback.json.gz'):
        with gzip.open(out/'readback.json.gz','rt') as f:
            rb = json.load(f)
        if rb['cycle_sha256']!=cychash or rb['state_archive_sha256']!=statehash:
            raise ValueError('Readback and native run identify different source arrays')
        wanted = {(g,i) for g,rows in (('loaded',doc['states']),('release',doc['releases'])) for i in range(len(rows))}
        got = {(r['group'],r['index']) for r in rb['records']}
        readback = dict(sha256=digest(out/'readback.json.gz'),requested=len(wanted),evaluated=len(got),
                       all_fields_present=wanted==got and len(got)==len(rb['records']),
                       fields_passing=sum(bool(r['passes_discrete_2pct']) for r in rb['records']))
        readback['passed'] = readback['all_fields_present'] and readback['fields_passing']==len(wanted)
    signature = {k:v for k,v in par.items() if k not in ('out','cache','grid_dir')}
    signature_sha = hashlib.sha256(json.dumps(signature,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
    return dict(case=rec['case'],h_mm=par['h'],gap=match[1],end=match[2],level=match[3],
                run_id=str(rec['run_id']),attempt=str(rec.get('attempt','1')),source_commit=rec['source_sha'],
                request_sha256=rec['request_sha256'],parameter_signature_sha256=signature_sha,
                parameter_signature_scope='cycle parameters' if source_file=='cycle.json' else 'explicit driver argv',
                cycle_sha256=cychash,states_archive_sha256=statehash,read_source=source_file,
                read_source_sha256=outputs[source_file]['sha256'],receipt_sha256=digest(receipt),
                receipt=str(receipt.relative_to(base)),parameters=signature,doc=doc,readback=readback)


def extremes(rows,key):
    values = np.asarray([r[key] for r in rows],float)
    if not np.isfinite(values).all():
        raise ValueError('Nonfinite stored '+key)
    return [[float(values[i]),float(rows[i]['theta_deg']),rows[i]['direction'],int(i)]
            for i in (int(np.argmin(values)),int(np.argmax(values)))]


def hysteresis(rows):
    curves = {direction:{round(r['theta_deg'],7):r for r in rows if r['direction']==direction}
              for direction in ('increasing','decreasing')}
    a,b = curves.values()
    common = sorted(a.keys() & b.keys())
    result = {}
    for metric in METRICS:
        if not common:
            continue
        diffs = np.array([b[t][metric]-a[t][metric] for t in common])
        if metric=='fitted_alpha_plus_theta_wrapped_deg':
            diffs = (diffs+90)%180-90
        idx = int(np.argmax(abs(diffs)))
        result[metric] = [float(abs(diffs[idx])),common[idx],float(diffs[idx])]
    return dict(common_angles=len(common),metrics=result)


def endpoint(r):
    keys = ('theta_deg','release','from_index','membrane_J','bending_J','total_J','contact_J','finger_J',
            'total_potential_J','surface_abs','projected_C_mm','projected_amplitude_ratio','radius_R2_ratio',
            'fitted_family_rms_mm','fitted_alpha_mod180_deg','fitted_alpha_plus_theta_wrapped_deg',
            'minus_theta_family_rms_mm','grad_inf_scaled','stationary','stability_status',
            'pose_translation_mm','pose_increment_rotvec_rad')
    return {k:r[k] for k in keys if k in r}


def describe(run,prior):
    doc = run['doc']
    rows = doc['states']
    meta = {k:v for k,v in run.items() if k!='doc'}
    chain = None
    if prior is not None:
        try:
            check = comparison(prior['doc'],doc)
            chain = dict(previous_run=prior['run_id'],previous_case=prior['case'],previous_cycle_sha256=prior['cycle_sha256'],
                         current_cycle_sha256=run['cycle_sha256'],changed=check['changed'],
                         accepted_full_loaded_cycle=check['accepted_full_loaded_cycle'],
                         worst_normalized_difference=check['max_required_fraction'],failed_observables=check['failed_observables'])
        except (KeyError,ValueError) as exc:
            chain = dict(previous_run=prior['run_id'],previous_case=prior['case'],
                         previous_cycle_sha256=prior['cycle_sha256'],current_cycle_sha256=run['cycle_sha256'],
                         accepted_full_loaded_cycle=False,not_comparable=str(exc))
    rb = run['readback']
    passed = bool(chain and chain['accepted_full_loaded_cycle'] and rb and rb['passed'])
    meta.update(status='ADJACENT LOADED TRACE AND FIXED-STATE READBACK PASSED' if passed else 'PROVISIONAL',
        state_count=len(rows),release_count=len(doc['releases']),full_loaded_cycle=full_cycle(rows),
        nonstationary_loaded=sum(not r['stationary'] for r in rows),
        nonstationary_releases=sum(not r['stationary'] for r in doc['releases']),
        loaded_negative=sum(r.get('stability_status')=='resolved_negative' for r in rows),
        release_negative=sum(r.get('stability_status')=='resolved_negative' for r in doc['releases']),
        loaded_stability_unchecked=sum(r.get('stability_status','unchecked')=='unchecked' for r in rows),
        adjacent_comparison=chain,extrema={k:extremes(rows,k) for k in METRICS},outward_return=hysteresis(rows),
        final_loaded=endpoint(rows[-1]),release_endpoints=[endpoint(r) for r in doc['releases']],
        external_work=doc.get('external_work') or work_balance(rows))
    return meta


def csv_summary(path,summaries):
    table = []
    for meta in summaries:
        row = {k:v for k,v in meta.items() if isinstance(v,(str,int,float,bool)) or v is None}
        for k,pair in meta['extrema'].items():
            row[k+'_min'],row[k+'_max'] = pair[0][0],pair[1][0]
        for k,rec in meta['outward_return']['metrics'].items():
            row[k+'_max_sweep_difference'] = rec[0]
        row.update(end_U_J=meta['final_loaded']['total_potential_J'],
            work_J=meta['external_work']['work_J'],work_defect_J=meta['external_work']['work_minus_delta_J'])
        table.append(row)
    with path.open('w',newline='') as f:
        out = csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in table for k in row)))
        out.writeheader()
        out.writerows(table)


def figures(folder,runs,level,status):
    chosen = {(r['h_mm'],r['gap'],r['end']):r for r in runs if r['level']==level}
    if not chosen:
        return []
    hs = sorted({key[0] for key in chosen})
    tags = sorted({r['run_id'] for r in chosen.values()})
    qualified = all(status[r['case']]!='PROVISIONAL' for r in chosen.values())
    label = 'Adjacent trace and readback checks passed' if qualified else 'PROVISIONAL'
    specs = [('loads','Mechanical response during rotation',[
                 ('drive_torque_Nm','Drive torque (N·m)',1),('plus_force_N','Positive-pad outward force (N)',1),
                 ('projected_amplitude_ratio','Lobe amplitude / initial amplitude',1)]),
             ('shell','Shell energy and surface strain',[
                 ('membrane_J','Membrane energy (mJ)',1000),('bending_J','Bending energy (mJ)',1000),
                 ('surface_abs','Peak |surface strain| (%)',100)])]
    paths = []
    for slug,title,columns in specs:
        fig,axes = plt.subplots(len(hs),3,figsize=(12.2,2*len(hs)+2.15),squeeze=False)
        fig.subplots_adjust(left=.09,right=.985,bottom=.102,top=.827,hspace=.52,wspace=.30)
        fig.text(.09,.952,title,fontsize=19,weight='bold',color='#172b39')
        fig.text(.09,.918,f'{level}  ·  {label}  ·  Natural q151 shell, 150 mm high',fontsize=10.5,color='#465765')
        legend = [Line2D([0],[0],color=COLORS[g][e=='sync'],lw=1.8,
                         ls='--' if e=='sync' else '-',label=f'{g.capitalize()} gap, {e} lower end')
                  for g in ('fixed','compliant') for e in ('free','sync')]
        fig.legend(handles=legend,ncol=4,loc='upper left',bbox_to_anchor=(.083,.899),
                   frameon=False,fontsize=9,handlelength=3,columnspacing=1.8)
        for ir,h in enumerate(hs):
            for ic,(metric,ylabel,mult) in enumerate(columns):
                ax = axes[ir,ic]
                ax.spines[['top','right']].set_visible(False)
                ax.spines[['left','bottom']].set_color('#b4c1c9')
                ax.grid(axis='y',color='#dbe4e9',lw=.65)
                ax.axvline(360,color='#8696a1',lw=.65,ls=':')
                for gap in ('fixed','compliant'):
                    for end in ('free','sync'):
                        r = chosen.get((h,gap,end))
                        if r is None:
                            continue
                        seq = r['doc']['states']
                        xx = [t['theta_deg'] if t['direction']=='increasing' else 720-t['theta_deg'] for t in seq]
                        ax.plot(xx,[mult*t[metric] for t in seq],lw=1.65 if end=='free' else 1.05,
                                ls='--' if end=='sync' else '-',color=COLORS[gap][end=='sync'])
                ax.set_xlim(0,720)
                ax.set_xticks([0,180,360,540,720],['0','180','360','180','0'])
                ax.tick_params(labelsize=8,pad=2,length=3,color='#a6b3bc')
                ax.yaxis.set_major_locator(MaxNLocator(nbins=4))
                if ir==0:
                    ax.set_title(ylabel,fontsize=11,loc='left',pad=5,weight='semibold')
                if ir==len(hs)-1:
                    ax.set_xlabel('Actuator angle (°), outward then return',fontsize=8)
                if ic==0:
                    ax.text(-.22,.5,f'{h:g} mm',transform=ax.transAxes,rotation=90,
                            ha='center',va='center',fontsize=10,weight='bold',color='#274858')
        fig.text(.09,.028,'Runs '+', '.join(tags)+'  ·  Curves connect saved states. Vertical lines mark the turnaround.',
                 fontsize=8.5,color='#536b7a')
        p = folder/f'q151_contact_{slug}_{level}_4f20805d.png'
        fig.savefig(p,dpi=170,facecolor='white')
        plt.close(fig)
        paths.append(p.name)
    return paths


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=HERE)
    p.add_argument('--out',type=Path,default=HERE/'results')
    p.add_argument('--figures',type=Path,default=HERE/'figures')
    p.add_argument('--plot-level',action='append',help='e.g. L1; repeat for several levels')
    a = p.parse_args()
    all_runs = []
    for path in sorted((a.base/'results/runs').glob('*/extension-*-contact-*/run.json')):
        candidate = load_run(a.base,path)
        if candidate:
            all_runs.append(candidate)
    if not all_runs:
        p.error('No contact traces with a matching output hash')
    # A partially saved retry does not supplant a completed trace of the same case.
    by_case = {}
    for r in sorted(all_runs,key=lambda r:(full_cycle(r['doc']['states']),int(r['run_id']),int(r['attempt']))):
        by_case[r['case']] = r
    runs = sorted(by_case.values(),key=lambda r:(r['h_mm'],r['gap'],r['end'],int(r['level'][1:])))
    summaries = []
    prior = {}
    for r in runs:
        key = (r['h_mm'],r['gap'],r['end'])
        summaries.append(describe(r,prior.get(key)))
        prior[key] = r
    a.out.mkdir(parents=True,exist_ok=True)
    a.figures.mkdir(parents=True,exist_ok=True)
    groups = defaultdict(set)
    for r in runs:
        if full_cycle(r['doc']['states']):
            groups[r['level']].add((r['h_mm'],r['gap'],r['end']))
    complete = [lev for lev,keys in groups.items() if len(keys)==16]
    default = max(complete or list({r['level'] for r in runs}),key=lambda lev:int(lev[1:]))
    status = {r['case']:r['status'] for r in summaries}
    imgs = []
    for level in a.plot_level or [default]:
        imgs.extend(figures(a.figures,runs,level,status))
    out = dict(scope='Sampled contact trajectories. PROVISIONAL until an adjacent full loaded trace and an independent fixed-state readback pass. Release stability is reported separately.',
        extrema_format=['value','theta_deg','sweep','state_index'],sweep_difference_format=['max_absolute_difference','theta_deg','return_minus_outward'],
        phase_convention='Fitted material angle plus actuator angle, wrapped modulo 180 degrees. A near-zero lobe amplitude weakens phase identification.',
        pad_convention='force_N is the signed outward actuator force. normal_force_N integrates the scalar pressure over natural area. indent_mm is the signed inward displacement at maximum overlap relative to the fitted family, zero for an empty footprint.',
        work_convention='External trapezoidal work less total-potential change. A numerical sweep difference does not identify material hysteresis.',
        source_runs=sorted({r['run_id'] for r in runs}),figures=imgs,cases=summaries,
        additional_receipts=[{k:r[k] for k in ('case','run_id','attempt','receipt','source_commit','cycle_sha256','receipt_sha256')}
                             for r in all_runs if by_case[r['case']] is not r])
    (a.out/'contact_summary_4f20805d.json').write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n')
    csv_summary(a.out/'contact_summary_4f20805d.csv',summaries)
    print(f'{len(summaries)} case/level records; {len(imgs)} plots. '+', '.join(out['source_runs']))


if __name__=='__main__':
    main()
