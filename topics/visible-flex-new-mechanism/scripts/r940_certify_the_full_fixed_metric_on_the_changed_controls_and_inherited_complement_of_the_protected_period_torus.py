"""Certify a new physical movie by testing every changed cardinal cell and every earlier undecided cell."""
from pathlib import Path
import json
import os
import subprocess
import numpy as np
from attained_stress_window import main
from directed_remaining_rectangles import compile_remaining_rectangles

RUN=48956695372
HASH='2562994477d88b2a2d0c70012b9b83d2db6b21262d9b9f87d516ef3915a75794'
PER='two_independent_harmonic_period_responses_on_slack_parts_of_the_complete_attained_world.json'
PARAM='new_mark_preserving_quintic_world_after_correcting_its_real_harmonic_periods_in_slack_regions.npz'
OUT='complete_registered_tensor_after_the_materially_protected_period_decrease_on_the_attained_torus.json'

def changed_cover(mask):
    # Degree five uses controls i-2,...,i+3 even after differentiating by finite differences.
    local=np.zeros_like(mask)
    for di in range(-2,4):
        for dj in range(-2,4):
            local|=np.roll(mask,(-di,-dj),axis=(1,2))
    active=local[:-1]|local[1:]
    roots=[]
    for i,j in np.argwhere(active.any(axis=0)):
        line=active[:,i,j].astype(np.int8)
        direction=np.diff(line,prepend=np.int8(0),append=np.int8(0))
        for a,b in zip(np.where(direction==1)[0],np.where(direction==-1)[0]):
            for k in range(a,b,12):
                roots.append(f'{i} {j} 0 1 0 1 {k} {min(k+12,b)} 0 0 1')
    return roots,int(active.sum())

def cover(meta,o):
    p=Path('previous')
    prior=json.loads((p/'universal_fixed_initial_metric_after_the_harmonic_and_rolling_radius_world_stress_step.json').read_text())
    for key in ('source','zip','body','tolerance','initial_cap','old_directed_lower'):
        if prior[key]!=meta[key]:raise ValueError(('another fixed initial world',key))
    pending=(p/'ten_pending_physical_rectangles.txt').read_text().splitlines()
    counts=np.loadtxt(p/'tile_counts_before_the_last_ten.txt',ndmin=2,dtype=np.int64)
    if not prior['finished'] or len(pending)!=prior['left'] or len(set(pending))!=10 or counts.shape!=(97*101,5) or set(map(tuple,counts[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or tuple(counts[:,2:].sum(axis=0))!=(prior['visits'],54640659,10):
        raise ValueError('incorrect baseline regional certificate')
    report=json.loads((p/PER).read_text());pick=report['selected']
    if not report['finished'] or report['source']!=meta['source'] or report['source_zip']!=meta['zip'] or report['parent_choice']!=14 or report['joined_choice']!=6 or pick is None or not report['trial'][pick]['tube']['complete']:
        raise ValueError('unattained harmonic-period change')
    import attained_joint_world_stresses as stress
    with np.load(p/stress.PAR,allow_pickle=False) as parent,np.load(p/PARAM,allow_pickle=False) as step:
        den=int(parent['denominator']);new=step['net'];shape=new.shape
        if int(step['source'])!=meta['source'] or int(step['choice'])!=pick or int(step['denominator'])!=den or not np.array_equal(parent['knots'],step['clock']) or not np.array_equal(parent['initial_cap_coefficients'],step['fixed_cap_coefficients']):
            raise ValueError('support, time or denominator changed')
        if shape!=(len(step['clock']),97,101,3) or new.dtype.kind!='i' or den<=0 or den&(den-1) or np.max(np.abs(new))>=2**53:raise ValueError('non-dyadic or incompatible control grid')
    raw=np.memmap('joined-cover.f64',dtype='<f8',mode='r+',shape=shape)
    changes=np.zeros(shape[:-1],dtype=np.bool_)
    for k in range(len(new)):
        controls=new[k].astype('<f8')/den
        changes[k]=np.any(raw[k]!=controls,axis=-1)
        raw[k]=controls
    raw.flush();del raw,new
    if changes[:2].any() or not changes.any():raise ValueError('fixed initially supported world must be exact and later form must change')
    roots,n_changed=changed_cover(changes);n=len(roots)
    roots.extend(pending)
    Path('remaining-addresses.meta').write_text('\n'.join(roots)+'\n')
    witnesses=report['unchanged_terminal_witnesses']
    if any(10*u<=3*v for _,u,v in witnesses['signed']) or len(witnesses['signed'])!=2 or witnesses['image'][0]<=0:raise ArithmeticError('missing both terminal witnesses')
    out=dict(finished=False,parent=RUN,zip=HASH,choice=pick,previous_choice=14,tolerance=prior['tolerance'],baseline_positive_leaves=prior['leaves'],baseline_unresolved=len(pending),changed_control_entries=int(changes.sum()),changed_material_time_cells=n_changed,changed_roots=n,source_certified_geometry=report['trial'][pick]['tube'],actual_marked_period_and_full_spectra={key:report['independent'][key] for key in ('-1',str(pick))},initial_diameter=report['initial_diameter'],radius=report['true_radius'],two_terminal_witnesses=witnesses)
    def save():(o/OUT).write_text(json.dumps(out))
    save();print('changed periodic cells and authenticated period-step choice',pick,n_changed,n,report['grid'],[(label,row['lower'],row['upper'],row['period'],row['wave']) for label,row in out['actual_marked_period_and_full_spectra'].items()],flush=True)
    compile_remaining_rectangles(len(roots))
    subprocess.run(['./resume_true_tensor',str(int(os.environ['BOUR_SCIENCE_START'])+295*60)],check=True)
    a=np.loadtxt(o/'resumed-tensor-rectangles.txt',dtype=np.int64,ndmin=2)
    if a.shape!=(len(roots),4) or not np.array_equal(a[:,0],np.arange(len(roots))) or np.any(a[:,1:]<0):raise ArithmeticError('missing changed regional address')
    visits,passed,left=map(int,a[:,1:].sum(axis=0))
    out.update(finished=True,complete=left==0,visits=visits,positive_leaves=passed,left=left,old_obstructing_upper_stretch_lower=prior['old_directed_lower'],strict_sup_decrease_from_original=left==0 and 1+49/64<prior['old_directed_lower'])
    save();print('changing the registered periods on the true whole world',pick,visits,passed,left,out['strict_sup_decrease_from_original'],flush=True)

if __name__=='__main__':main(residual_job=cover)
