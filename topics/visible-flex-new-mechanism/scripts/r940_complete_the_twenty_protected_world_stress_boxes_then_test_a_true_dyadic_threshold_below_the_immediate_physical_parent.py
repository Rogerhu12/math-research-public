"""Finish the true remaining addresses of the protected stress world and use its saved old witness for a stronger global comparison."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,os,subprocess
import numpy as np
import sharper_supported_initial_cover as proof
from directed_remaining_rectangles import compile_remaining_rectangles
from attained_stress_window import main as baseline
from returned_protected_stress_identity import RUN,HASH,PRICE,NET
from completed_actual_protected_stress_tensor import PROOF_RUN,PROOF_HASH,RECEIPT
OUT='full_coverage_of_the_twenty_remaining_protected_stress_world_boxes_and_its_tighter_old_witness_test.json'
OLD_REPORT='two_independent_harmonic_period_responses_on_slack_parts_of_the_complete_attained_world.json'
OLD_PAR='new_mark_preserving_quintic_world_after_correcting_its_real_harmonic_periods_in_slack_regions.npz'
OLDER=48956695372
OLDER_HASH='2562994477d88b2a2d0c70012b9b83d2db6b21262d9b9f87d516ef3915a75794'

def run(meta,o):
    p=Path('previous');source=json.loads((p/PRICE).read_text());history=json.loads((p/OLD_REPORT).read_text())
    j=source['selected'];oldj=history['selected']
    if j is None or not source['finished'] or source['parent']!=OLDER or source['parent_zip']!=OLDER_HASH or not source['trial'][j]['tube']['complete'] or not source['trial'][j]['endpoint']['valid']:raise ValueError('no accepted changed body')
    if oldj!=3 or not history['finished'] or not history['trial'][3]['tube']['complete'] or history['source']!=meta['source'] or history['source_zip']!=meta['zip']:raise ValueError('different protected period field')
    with np.load(p/OLD_PAR,allow_pickle=False) as before,np.load(p/NET,allow_pickle=False) as after:
        K=before['net'];Y=after['net'];den=int(before['denominator'])
        if int(after['choice'])!=j or int(after['parent'])!=OLDER or str(after['zip'])!=OLDER_HASH or int(before['source'])!=meta['source'] or int(before['choice'])!=3 or int(after['denominator'])!=den or not np.array_equal(before['clock'],after['knots']) or not np.array_equal(before['fixed_cap_coefficients'],after['initial_cap_coefficients']) or np.max(abs(Y))>=2**53 or not np.array_equal(Y[:2],K[:2]):raise ValueError('the complete new field failed its physical identity checks')
    if den<=0 or den&(den-1):raise ArithmeticError('non-dyadic input nets')
    prev=json.loads((p/RECEIPT).read_text());ledger=np.loadtxt(p/'prior_protected_material_tile_ledger.txt',dtype=np.int64,ndmin=2);lines=(p/'prior_twenty_protected_tensor_boxes.txt').read_text().splitlines()
    if not prev['finished'] or prev['remaining']!=20 or prev['positive_leaves']!=56688924 or prev['selected']!=j or prev['source']!=RUN or prev['zip']!=HASH or prev['tolerance']!=[781,1024] or len(lines)!=20 or len(set(lines))!=20:raise ValueError('different returned whole-world certificate')
    if ledger.shape!=(97*101,5) or set(map(tuple,ledger[:,:2]))!={(i,k) for i in range(97) for k in range(101)} or tuple(ledger[:,2:].sum(axis=0))!=(prev['visits'],prev['positive_leaves'],prev['remaining']):raise ValueError('missing original material cell')
    counts=Counter(tuple(map(int,row.split()[:2])) for row in lines)
    if any(counts[int(i),int(k)]!=n for i,k,_,_,n in ledger):raise ValueError('incorrect previously unresolved addresses')
    eps=F(*prev['tolerance']);old=F(*map(int,prev['directed_old_error_lower']));fresh=F(*map(int,prev['directed_new_error_lower']));goal=F((old.numerator*65536-1)//old.denominator,65536)
    if not 0<fresh<goal<old<eps:raise ValueError('invalid strict material witness window')
    with Path('joined-cover.f64').open('wb') as f:
        for net in Y:(net.astype('<f8')/den).tofile(f)
    def set_e(x):
        z=Path('joined-cover.meta').read_text().splitlines();k=z[0].split();k[3]=str(float(x));z[0]=' '.join(k);Path('joined-cover.meta').write_text('\n'.join(z)+'\n')
    set_e(eps);Path('remaining-addresses.meta').write_text('\n'.join(lines)+'\n');compile_remaining_rectangles(len(lines))
    end=int(os.environ['BOUR_SCIENCE_START'])+300*60
    subprocess.run(['./resume_true_tensor',str(end)],check=True)
    v=np.loadtxt(o/'resumed-tensor-rectangles.txt',dtype=np.int64,ndmin=2)
    if v.shape!=(20,4) or not np.array_equal(v[:,0],np.arange(20)):raise ValueError('lost a returned box')
    n,g,left=map(int,v[:,1:].sum(axis=0));d=dict(finished=False,source=RUN,source_zip=HASH,original_proof=PROOF_RUN,proof_archive=PROOF_HASH,selected=j,prior_positive_leaves=prev['positive_leaves'],prior_remaining=20,new_visits=n,new_positive=g,remaining=left,total_positive=prev['positive_leaves']+g,complete_at_781_over_1024=left==0,proposed_strict=[goal.numerator,goal.denominator],old_witness=prev['directed_old_error_lower'],actual_endpoint=prev['source_endpoints'])
    def save():(o/OUT).write_text(json.dumps(d))
    save();print('true completion of the first twenty real protected stress boxes',n,g,left,d['total_positive'],flush=True)
    if left:
        d['finished']=True;save();return
    set_e(goal);proof.compile_source();cp=Path('exact_joined_metric.cpp');ss=proof.replace(cp.read_text(),'load_normal_terms();terminal_points();','load_normal_terms();')
    cp.write_text(ss);subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math',str(cp),'-o','exact_joined_metric'],check=True)
    subprocess.run(['./exact_joined_metric',str(end)],check=True)
    rows=np.loadtxt(o/'continuous-joined-material-tile-counts.txt',dtype=np.int64,ndmin=2)
    if rows.shape!=(97*101,5) or set(map(tuple,rows[:,:2]))!={(i,k) for i in range(97) for k in range(101)} or np.any(rows[:,2:]<0):raise ValueError('incomplete stronger material ledger')
    m,w,u=map(int,rows[:,2:].sum(axis=0));d.update(finished=True,strict_visits=m,strict_positive=w,strict_remaining=u,strict_improvement=u==0 and goal<old);save()
    print('directed parent supremum and tighter full physical stress movie',float(old),float(fresh),goal,m,w,u,d['strict_improvement'],flush=True)
if __name__=='__main__':baseline(residual_job=run)
