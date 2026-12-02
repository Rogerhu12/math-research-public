"""Resume the actual partial signed run without repeating its seven steps or fixed grids."""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import lsq_linear

from r938_signed_first_preserving_fifth_on_three_returned_inverse_materials import (
    ARCHIVE, RECEIPT, SUPPORTS, Material, all_upper, evaluate, merit, ports, scalars,
)

PARTIAL='597072a1d5f953919baa17d117a766be5fba0a2250d7670e6efa64884449bf7f'
PARTIAL_SOURCE='3c7f384c64650e8a3c9e8afcad7354dba2b8510aae87fdd42f9ed29884f3bd74'
FIRST_NPZ='b0fc4a65d502d63d30d60b83896986d2d2bb916a0099aceddbdbcd8f4c473428'


def numpy_json(value):
    if isinstance(value,np.generic):return value.item()
    if isinstance(value,np.ndarray):return value.tolist()
    raise TypeError('unrecognized scientific output type '+type(value).__name__)


def completed_prefix(summary,states,dest,first):
    raw=Path(summary).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=PARTIAL:raise ValueError('unrecognized partial signed receipt')
    doc=json.loads(raw)
    if (doc['input_summary'],doc['source_rows'],doc['source_sha256'])!=(RECEIPT,ARCHIVE,PARTIAL_SOURCE):
        raise ValueError('signed prefix came from a different material or source')
    if (doc['requested_cases'],doc['identified_cases'],doc['started_cases'],doc['baseline_cases'],
            doc['fixed_material_cases'],len(doc['branches']))!=(3,3,1,1,0,1):
        raise ValueError('unexpected partial scientific scope')
    row=doc['branches'][0];name,pars,_=first
    if (name!=row['name'] or name!='[1010, 1864]' or not np.array_equal(pars,row['parameters'])
            or row['status']!='running' or 'final_independent' in row or 'actual_fixed_upper' in row
            or 'new_source_upper' not in row or len(row['steps'])!=7
            or [r['n'] for r in row['refinements']]!=[48,96,192]):
        raise ValueError('the saved first branch does not match its completed scope')
    cp=row['checkpoint']
    if cp!={'name':'signed_1.npz','sha256':FIRST_NPZ}:raise ValueError('different first checkpoint')
    state=Path(states)/cp['name'];data=state.read_bytes()
    if hashlib.sha256(data).hexdigest()!=FIRST_NPZ:raise ValueError('corrupt first checkpoint')
    with np.load(state,allow_pickle=False) as saved:
        if (not np.array_equal(saved['parameters'],pars) or not np.array_equal(saved['supports'],SUPPORTS)
                or not np.array_equal(saved['controls'],row['fixed_controls'])
                or not np.array_equal(saved['sensitivity'],row['steps'][-1]['sensitivity'])
                or int(saved['step'])!=6):
            raise ValueError('stored physical controls or their last computed derivative differ')
    (dest/cp['name']).write_bytes(data)
    return row


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--inverse-summary',required=True)
    ap.add_argument('--input-states',required=True);ap.add_argument('--output',default='r938_signed_first_preserving_fifth.json')
    ap.add_argument('--state-dir',default='r938_signed_first_preserving_fifth_states');ap.add_argument('--steps',type=int,default=7)
    ap.add_argument('--resume-summary',required=True);ap.add_argument('--resume-states',required=True)
    args=ap.parse_args()
    if args.steps!=7:ap.error('the archived input uses exactly seven steps')
    start=time.perf_counter_ns();raw=Path(args.inverse_summary).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=RECEIPT:raise ValueError('actual inverse summary differs')
    prev=json.loads(raw);fn=Path(args.input_states)/prev['state']['name']
    if prev['state']['sha256']!=ARCHIVE or hashlib.sha256(fn.read_bytes()).hexdigest()!=ARCHIVE:raise ValueError('actual inverse coefficient file differs')
    tab=np.load(fn,allow_pickle=False);P=tab['parameters'];ids=tab['ids']
    data=[]
    for tr in prev['crossing_trials']:
        if 'same_physical' not in tr:continue
        a,b=[P[np.flatnonzero(ids==i)[0]] for i in tr['endpoints']]
        row=(1-tr['t'])*a+tr['t']*b
        if np.max(abs(row-tr['parameters']))>2e-13:raise ValueError('cubic root interpolation no longer matches its two measured rows')
        data.append((str(tr['endpoints']),row,tr['same_physical']))
    r=next(x for x in prev['fixed_refinements'] if x['index']==2336)
    pp=P[np.flatnonzero(ids==2336)[0]]
    if not np.array_equal(pp,r['parameters']):raise ValueError('actual 2336 material differs')
    data.append(('2336',pp,r['independent_DOP853']))
    dest=Path(args.state_dir);dest.mkdir(parents=True,exist_ok=True);out=dict(
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),input_summary=RECEIPT,source_rows=ARCHIVE,
        historical_material_grid_repeated=0,new_first_root_searches=0,branches=[],
        fifth_scope='The pinned third-order resonant waist coefficient is zero. Outside the first and cubic zero locus the returned order-five residual is an extension for continuation. Compatibility of a closed fifth jet requires the lower equations as well.')
    def save():
        out['requested_cases']=3
        out['identified_cases']=len(data)
        out['started_cases']=len(out['branches'])
        out['baseline_cases']=sum('new_source_upper' in b for b in out['branches'])
        out['fixed_material_cases']=sum(b.get('status')=='complete' for b in out['branches'])
        out['elapsed_ns']=time.perf_counter_ns()-start
        path=Path(args.output);tmp=path.with_suffix(path.suffix+'.tmp')
        tmp.write_text(json.dumps(out,indent=2,allow_nan=False,default=numpy_json)+'\n')
        tmp.replace(path)
    if len(data)!=3 or len({v[0] for v in data})!=3:raise ValueError('the three measured distinct starting profiles were not recovered')
    prefix=completed_prefix(args.resume_summary,args.resume_states,dest,data[0])
    out['resumed_from']=dict(summary=PARTIAL,npz=FIRST_NPZ,restored_first_branch_optimization_steps=7,
            restored_first_branch_fixed_radial_levels=[48,96,192],new_first_branch_optimization_steps=0,
            new_first_branch_fixed_radial_levels=[],prior_outer_ns=7892909575,prior_last_saved_internal_ns=6194781033,
            independent_final_reconstruction='Not persisted by prior failed save. Recompute only these two first-branch reads.')
    save()
    for index,(name,row,rawbase) in enumerate(data):
        m=Material(row)
        if index==0:
            note=prefix;c=np.array(note['fixed_controls'])
        else:
            c=np.zeros(len(SUPPORTS));note=dict(name=name,parameters=row.tolist(),status='running',steps=[],refinements=[])
        out['branches'].append(note);save()
        exact_amplitude=float(np.exp(-np.dot(m.widths,m.lo+m.hi)))
        def first_audit(low):
            return dict(closed_endpoint_A=exact_amplitude,numerical_A=low['A2'],
                        error_A=abs(low['A2']-exact_amplitude),Robin2=low['H2'])
        try:
            if index!=0:
                initial=evaluate(m,c,72);base=scalars(initial,0)
                physical=ports.direct(m.scalar(c),[0.],3e-11)
                note['baseline_first_endpoint']=first_audit(physical)
                if abs(physical['I3']-rawbase['cube_unit'])>2e-7*(1+abs(rawbase['annulus_I'])+abs(rawbase['disk_I'])):
                    raise ValueError('the true unmodified source cubic differs from the actual receipt')
                upper=all_upper(m.scalar(c),physical,1e-10)
                note.update(zero_controls=base,actual_source_independent=physical,previous_cubic=rawbase['cube_unit'],new_source_upper=upper)
                save()
                if abs(base['I5']-upper['I5'])>3e-3*(1+abs(upper['I5'])+abs(upper['true_fifth']['Wronskian_annulus'])):
                    raise ValueError('independent baseline fifth does not match the Fourier tensor propagation')
                scale=np.array([max(.0001,abs(base['I3']),.015*abs(base['ann3'])),
                                max(.001,abs(base['I5']),.015*abs(base['ann5']))])
                trust=.15;stepwidth=.00022
                for it in range(args.steps):
                    n=32 if it<3 else (48 if it<5 else 72)
                    E=stepwidth*np.eye(len(c));atlas=np.vstack((c,c+E,c-E))
                    z=evaluate(m,atlas,n);F=merit(z,scale);f=F[0];G=(F[1:1+len(c)]-F[1+len(c):]).T/(2*stepwidth)
                    if not np.isfinite(G).all():raise ValueError('signed controls left real shape chart')
                    sv=np.linalg.svd(G,compute_uv=False);damp=.002*max(.25,sv[0])
                    dc=lsq_linear(np.vstack([G,damp*np.eye(len(c))]),np.r_[-f,np.zeros(len(c))],
                        bounds=(np.maximum(-trust,-1.8-c),np.minimum(trust,1.8-c)),tol=2e-10).x
                    rates=2.**-np.arange(7);test=c+rates[:,None]*dc;trial=evaluate(m,test,n)
                    score=np.linalg.norm(merit(trial,scale),axis=1);good=np.array(trial['geometry_ok'],bool)
                    for k in ('R4','R6','R8','R10'):good&=trial[k]*base[k]>0
                    score[~good]=np.inf;win=np.argmin(score)
                    rec=dict(n=n,controls=c.tolist(),current=scalars(z,0),sensitivity=G.tolist(),singular_values=sv.tolist(),
                             full_step=dc.tolist(),trial_scores=[float(z) if np.isfinite(z) else None for z in score])
                    # det[[Y,U],[V,U']]=1. These three entries fix the complete
                    # unit-frequency transfer wherever Y>0. The diagnostic uses
                    # the already evaluated atlas and is independent of the step.
                    rows=np.stack([(z[key][1:1+len(c)]-z[key][1+len(c):])/(2*stepwidth)
                                   for key in ('end_Y','end_V','end_U')])
                    transfer=rows/np.maximum(np.linalg.norm(rows,axis=1,keepdims=True),1e-20)
                    _,ts,right=np.linalg.svd(transfer,full_matrices=True)
                    rank=int(np.sum(ts>1e-10*max(1.,ts[0])))
                    free=right[rank:].T
                    tangent=G[:2]@free
                    rec['fixed_exterior_response']=dict(
                        rows_Y_V_U=rows.tolist(),unit_row_singular_values=ts.tolist(),estimated_rank=rank,
                        normalized_traces_singular_values_in_kernel=np.linalg.svd(tangent,compute_uv=False).tolist(),
                        full_normalized_trace_rows_in_kernel_coordinates=tangent.tolist(),
                        full_kernel_basis=free.tolist())
                    note['steps'].append(rec)
                    if score[win]<np.linalg.norm(f)*(1-1e-7):
                        c=test[win];rec.update(accepted_scale=float(rates[win]),actual=scalars(trial,win));trust=min(.4,trust*1.25)
                    else:trust*=.35;rec['accepted_scale']=0.
                    file=dest/('signed_'+str(len(out['branches']))+'.npz')
                    np.savez_compressed(file,parameters=row,controls=c,supports=SUPPORTS,sensitivity=G,step=it,merit_scale=scale)
                    note['checkpoint']=dict(name=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest());save()
                    if trust<.004:break
                note['fixed_controls']=c.tolist()
                for n in (48,96,192):
                    note['refinements'].append(dict(n=n,fields=scalars(evaluate(m,c,n,40),0)));save()
            physical=ports.direct(m.scalar(c),[0.],6e-12)
            note.update(final_independent=physical,fixed_first_endpoint=first_audit(physical))
            save()
            top=all_upper(m.scalar(c),physical,2e-11,nu=56)
            screen=abs(physical['H2'])<1e-7 and abs(physical['I3'])<1e-6*(1+abs(physical['I3_annulus'])+abs(physical['I3_disk']))
            note.update(actual_fixed_upper=top,sampled_lower_residual_screen=bool(screen))
            save()
            ordered=note['refinements'][-1]['fields']
            note['fixed_independent_minus_finest']={
                key:float(value-ordered[key]) for key,value in (
                    ('I3',physical['I3']),('I5',top['I5']),('c56',top['fifth_nonresonant_waist']['6']),
                    ('c510',top['fifth_nonresonant_waist']['10']),('diam',physical['Dsample']),
                    ('curv',physical['curvsample']))}
            note['status']='complete'
            save()
        except (ValueError,OverflowError,FloatingPointError,ZeroDivisionError,np.linalg.LinAlgError) as ex:
            note.update(status='partial',stop=str(ex));save()
    completed=out['fixed_material_cases']
    out['status']='complete' if completed==len(data)==3 else 'partial'
    save()
    print(json.dumps({k:out[k] for k in ('status','requested_cases','started_cases','baseline_cases','fixed_material_cases','elapsed_ns')}),flush=True)


if __name__=='__main__':main()
