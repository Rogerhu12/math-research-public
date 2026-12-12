"""Resolve the last true stress boxes with their actual physical time-dependent scale and directed point tests."""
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
from actual_last_protected_tensor_boxes import LAST_RUN,LAST_ARCHIVE,LAST_REPORT
import attained_joint_world_stresses as stress
OUT='exact_temporal_scale_and_true_directed_witnesses_on_the_last_protected_tensor_cells.json'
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
    last=json.loads((p/LAST_REPORT).read_text());first=json.loads((p/STRONG_RECEIPT).read_text())
    old=F(*map(int,last['old_bound']));eps=F(*last['tolerance']);lines=(p/'last_real_27_strict_addresses.txt').read_text().splitlines()
    counts=np.loadtxt(p/'actual_146_group_ledger.txt',dtype=np.int64,ndmin=2)
    if not last['finished'] or last['source']!=STRONG_RUN or last['archive']!=STRONG_ARCHIVE or last['original']!=RUN or last['chosen']!=j or last['remaining']!=27 or last['total_positive']!=64215614 or len(lines)!=27 or len(set(lines))!=27 or eps!=F(24799,32768) or not eps<old:raise ValueError('different last 27 boxes')
    if not first['finished'] or first['selected']!=j or first['source']!=RUN or first['source_zip']!=HASH or first['strict_remaining']!=146 or first['strict_positive']!=last['prior_positive'] or counts.shape!=(146,4) or not np.array_equal(counts[:,0],np.arange(146)) or tuple(counts[:,1:].sum(axis=0))!=(last['new_visits'],last['new_positive'],27):raise ValueError('incorrect previous leaf account')
    original=(p/'stronger_protected_initial_unresolved_addresses.txt').read_text().splitlines()
    def address(line):
        a=line.split();return [int(a[0]),int(a[1]),*[F(x) for x in a[2:6]],int(a[6]),int(a[7]),int(a[8]),F(a[9]),F(a[10])]
    def inside(s,t):
        return s[:2]==t[:2] and t[2]<=s[2]<s[3]<=t[3] and t[4]<=s[4]<s[5]<=t[5] and t[6]<=s[6]<s[7]<=t[7] and (t[7]-t[6]!=1 or t[9]<=s[9]<s[10]<=t[10])
    # Addresses were serialized to 17 significant digits, so compare their binary64 values, including dyadic rounding.
    def addrf(line):
        row=address(line);return [F(float(v)) if isinstance(v,F) else v for v in row]
    children=list(map(addrf,lines));roots=list(map(addrf,original))
    if len(roots)!=146 or any(sum(inside(ch,rt) for rt in roots)!=1 for ch in children) or any(sum(inside(ch,rt) for ch in children)!=int(counts[i,3]) for i,rt in enumerate(roots)):raise ValueError('lost parent rectangle or nested duplicates')
    datum,*unused=stress.recover(p);kt=datum[1];sn=datum[8];scale=datum[9];unit=stress.old.UNIT
    if not np.array_equal(kt,np.load(p/NET,allow_pickle=False)['knots']) or not (kt[0]==sn[0]==0 and kt[-1]==sn[-1]==1) or min(np.diff(kt))<=0 or min(np.diff(sn))<=0:raise ValueError('the real affine temporal clock changed')
    Path('genuine-scales.meta').write_text(str(len(kt))+' '+' '.join(str(float(x)) for x in kt)+'\n'+str(len(sn))+'\n'+'\n'.join(str(float(x))+' '+str(int(y)/unit) for x,y in zip(sn,scale))+'\n')
    if any(F(float(int(v)/unit))!=F(int(v),unit) for v in scale):raise ArithmeticError('scale samples must be exact dyadics')
    with Path('joined-cover.f64').open('wb') as f:
        for net in Y:(net.astype('<f8')/den).tofile(f)
    path=Path('joined-cover.meta');z=path.read_text().splitlines();head=z[0].split();head[3]=str(float(eps));z[0]=' '.join(head);path.write_text('\n'.join(z)+'\n')
    Path('remaining-addresses.meta').write_text('\n'.join(lines)+'\n');compile_remaining_rectangles(len(lines))
    cp=Path('resume_true_tensor.cpp');code=cp.read_text();key='bool pass(int i,int j,const Tile& t){'
    code=proof.replace(code,key,Path('exact_temporal_scale_on_protected_boxes.hpp').read_text()+'\n'+key)
    after='    I lo=(I(1)-tolerance)*sq(I(1)+rho0),hi=(I(1)+tolerance)*sq(I(1)-rho0);'
    code=proof.replace(code,after,'    if(t.k1==t.k0+1){I sc=actual_scale(t);sl=max(sl,sc.l);sh=min(sh,sc.h);if(sl>sh)throw 92;}\n'+after)
    code=proof.replace(code,'    rest.open(', '    load_actual_scale_knots();\n    rest.open(')
    key='    visit(tiles[k].first,tiles[k].second,pending[k],rows[k]);'
    code=proof.replace(code,key,'    point_diagnosis(tiles[k].first,tiles[k].second,pending[k]);\n'+key)
    cp.write_text(code);subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math',str(cp),'-o','last_scale_cover'],check=True)
    subprocess.run(['./last_scale_cover',str(int(os.environ['BOUR_SCIENCE_START'])+300*60)],check=True)
    rows=np.loadtxt(o/'resumed-tensor-rectangles.txt',dtype=np.int64,ndmin=2)
    if rows.shape!=(27,4) or not np.array_equal(rows[:,0],np.arange(27)) or np.any(rows[:,1:]<0):raise ValueError('unmatched 27-source ledger')
    visits,done,left=map(int,rows[:,1:].sum(axis=0));points=(o/'directed-point-stress-indicators.txt').read_text().splitlines()
    vals=[float(line.split()[-1]) for line in points];bad=max(vals,default=0.)
    if left==0 and bad>float(eps):raise ArithmeticError('incompatible directed results')
    rr=dict(finished=True,source=LAST_RUN,archive=LAST_ARCHIVE,choice=j,visits=visits,positive=done,prior=last['total_positive'],total_positive=last['total_positive']+done,remaining=left,actual_points=points,actual_new_lower=bad,old_lower=last['old_bound'],tolerance=last['tolerance'],strict_improvement=left==0)
    (o/OUT).write_text(json.dumps(rr));print('true scale on the last 27 protected boxes',visits,done,left,rr['total_positive'],bad,eps,flush=True)
if __name__=='__main__':baseline(residual_job=run)
