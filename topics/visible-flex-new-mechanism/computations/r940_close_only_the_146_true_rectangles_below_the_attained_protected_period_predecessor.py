"""Resume only the unresolved material-time rectangles of the strict predecessor comparison."""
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
from completed_stricter_protected_stress_cover import STRONG_RUN,STRONG_ARCHIVE,STRONG_RECEIPT
OUT='restricted_certificate_of_the_146_strict_material_time_rectangles_against_the_protected_period_predecessor.json'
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
    prev=json.loads((p/STRONG_RECEIPT).read_text())
    original=json.loads((p/RECEIPT).read_text())
    ledger=np.loadtxt(p/'stronger_protected_material_tile_ledger.txt',dtype=np.int64,ndmin=2)
    lines=(p/'stronger_protected_initial_unresolved_addresses.txt').read_text().splitlines()
    if not prev['finished'] or not prev['complete_at_781_over_1024'] or prev['source']!=RUN or prev['source_zip']!=HASH or prev['original_proof']!=PROOF_RUN or prev['proof_archive']!=PROOF_HASH or prev['selected']!=j or prev['strict_positive']!=61522007 or prev['strict_remaining']!=146 or len(lines)!=146 or len(set(lines))!=146:
        raise ValueError('different stronger cover or incomplete original address set')
    if ledger.shape!=(97*101,5) or set(map(tuple,ledger[:,:2]))!={(i,k) for i in range(97) for k in range(101)} or tuple(ledger[:,2:].sum(axis=0))!=(prev['strict_visits'],prev['strict_positive'],prev['strict_remaining']):
        raise ValueError('missing original material cell')
    counts=Counter(tuple(map(int,line.split()[:2])) for line in lines)
    if any(counts[int(i),int(k)]!=n for i,k,_,_,n in ledger):raise ValueError('incorrect previous unresolved addresses')
    eps=F(*prev['proposed_strict']);old=F(*map(int,original['directed_old_error_lower']))
    if eps!=F(24799,32768) or not eps<old or original['directed_old_error_lower']!=prev['old_witness']:raise ValueError('incorrect immediate predecessor witness')
    with Path('joined-cover.f64').open('wb') as f:
        for net in Y:(net.astype('<f8')/den).tofile(f)
    meta_file=Path('joined-cover.meta');z=meta_file.read_text().splitlines();k=z[0].split();k[3]=str(float(eps));z[0]=' '.join(k);meta_file.write_text('\n'.join(z)+'\n')
    Path('remaining-addresses.meta').write_text('\n'.join(lines)+'\n');compile_remaining_rectangles(len(lines))
    end=int(os.environ['BOUR_SCIENCE_START'])+300*60;subprocess.run(['./resume_true_tensor',str(end)],check=True)
    rows=np.loadtxt(o/'resumed-tensor-rectangles.txt',dtype=np.int64,ndmin=2)
    if rows.shape!=(len(lines),4) or not np.array_equal(rows[:,0],np.arange(len(lines))) or np.any(rows[:,1:]<0):raise ValueError('lost real protected rectangle')
    n,passed,left=map(int,rows[:,1:].sum(axis=0));res=dict(finished=True,source=STRONG_RUN,archive=STRONG_ARCHIVE,original=RUN,chosen=j,prior_remaining=len(lines),prior_positive=prev['strict_positive'],new_visits=n,new_positive=passed,remaining=left,total_positive=passed+prev['strict_positive'],tolerance=[eps.numerator,eps.denominator],old_bound=original['directed_old_error_lower'],strict_improvement=left==0)
    (o/OUT).write_text(json.dumps(res));print('all 146 actual stricter protected world addresses',n,passed,left,res['total_positive'],res['strict_improvement'],flush=True)
if __name__=='__main__':baseline(residual_job=run)
