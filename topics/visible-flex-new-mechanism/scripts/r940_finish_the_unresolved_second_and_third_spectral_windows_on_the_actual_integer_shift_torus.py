"""Complete the two remaining useful thresholds on the actual smaller-diameter integer-shift torus."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import json
import hashlib
import shutil
import numpy as np
from flint import ctx
from returned_integer_shift_window import new_array, UNIT, SHIFTS, initial_cap, RUN,HASH,REPORT,PARAMETERS,PARTIAL,PARENT,ARCHIVE,AUDIT,AUDIT_RUN,AUDIT_ZIP,NEW_RUN,NEW_ZIP,NEW_REPORT,NEW_PARAMS,OUT as PRIOR
from verified_cardinal_second_differences import verified_second_differences
from original_eighth_rectangle_repair import refine

OUT='complete_two_wider_tolerances_of_the_variance_reducing_integer_shift_torus.json'
def main():
    ctx.prec=210;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    original=json.loads((p/REPORT).read_text());old=json.loads((p/PARTIAL).read_text());cert=json.loads((p/AUDIT).read_text());new=json.loads((p/NEW_REPORT).read_text())
    idx=new['selected']
    if idx is None or not new['finished'] or (new['source'],new['archive'],new['held_audit'],new['held_audit_zip'])!=(RUN,HASH,AUDIT_RUN,AUDIT_ZIP):raise ValueError('missing accepted integral physical shift')
    if not original['finished'] or original['selected']!=new['choice'] or (old['source'],old['zip'])!=(RUN,HASH) or old['curvature_remaining'] or (cert['source'],cert['archive'],cert['choice'])!=(PARENT,ARCHIVE,old['selected']) or cert['total_positive']!=271127410 or cert['remaining'] or cert['tolerance']!=[345,1024]:raise ValueError('unmatched original true fixed metric or leaf proof')
    row=new['trials'][idx];tube=row['tube']
    if not row['endpoint']['valid'] or set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0]:raise ValueError('different whole physical cover')
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/NEW_PARAMS,allow_pickle=False) as z:
        K=a['controls'];Y=z['controls'];ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);d=int(z['spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);prod=z['initial_product'];nodes=z['nodes'];field=z['coefficients']
        sha=hashlib.sha256(Y.tobytes(order='C')).hexdigest()
        if sha!=str(z['world_sha256'].item()) or int(z['choice'])!=idx or int(z['unit'])!=UNIT or d!=int(a['spatial_denominator'])*UNIT or not np.array_equal(field,row['coefficients']) or not np.array_equal(nodes,new['active_nodes']) or not np.array_equal(z['shifts'],SHIFTS):raise ValueError('actual physical integer control law changed')
        if any(not np.array_equal(a[k],z[k]) for k in ('clock','reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product')) or not np.array_equal(new_array(K,nodes,field),Y):raise ValueError('different frozen target or three-dimensional movie')
    equal=np.array([np.array_equal(K[k].astype(np.int64)*UNIT,Y[k]) for k in range(436)])
    unmodified=equal[:-1]&equal[1:]
    if set(np.flatnonzero(unmodified))!=set(map(int,tube['inherited'])) or sorted(np.flatnonzero(~equal))!=row['changed_nodes']:raise ValueError('wrong transferred physical time intervals')
    old_cap=F(*original['trials'][original['selected']]['ep']['D_rational'])
    hi,var=initial_cap(old_cap,field[0],list(map(F,new['chord_square_lower'])))
    if hi!=F(*row['endpoint']['D_rational']) or var!=F(row['initial_variance_lower']) or hi>old_cap:raise ValueError('wrong variance-based diameter')
    parent=max(F(float(a[0])) for a in old['changed_directed_points'])
    eps=[F((parent.numerator*8192-1)//parent.denominator,8192),F(171,512),F(345,1024)]
    if not 0<eps[0]<parent<eps[1]<eps[2]:raise ValueError('stored strict donor comparison has changed')
    w=F(int(prod[0]),8);c=F(int(prod[1]),int(prod[2]));
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(str(int(x)) for x in f.ravel())+'\n')

    prior=json.loads((p/PRIOR).read_text())
    expected=[148023539,177924796,27,10]
    if (prior['source'],prior['archive'],prior['source_sha'])!=(NEW_RUN,NEW_ZIP,sha) or not prior['finished'] or prior['positive_grade_counts']!=expected or prior['visits']!=651671368 or prior['changed_nodes']!=row['changed_nodes'] or prior['unchanged_slabs']!=int(unmodified.sum()):
        raise ValueError('different original full-domain covering')
    diagnostic=prior['adverse_points']
    if len(diagnostic)!=1 or diagnostic[0].split()[0]!='0':
        raise ValueError('expected the strictly excluded first tolerance')
    grades=np.loadtxt(p/'shift-original-grades.txt',dtype=np.int64,ndmin=2)
    old_tiles=np.loadtxt(p/'shift-original-tile-counts.txt',dtype=np.int64,ndmin=2)
    lines=[s.split() for s in (p/'shift-original-boxes.txt').read_text().splitlines() if s.strip()]
    if grades.shape!=(9797,4) or old_tiles.shape!=(9797,5) or set(map(tuple,old_tiles[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or grades.sum(0).tolist()!=expected:
        raise ValueError('incomplete material domain')
    if len(lines)!=30307 or any(len(e)!=12 or int(e[0]) not in (1,2,3) for e in lines) or len(set(map(tuple,lines)))!=len(lines):
        raise ValueError('missing actual residual leaf records')
    ct=Counter(tuple(map(int,e[:3])) for e in lines)
    for i,j,v,good,left in old_tiles:
        row_counts=grades[int(i)*101+int(j)]
        if sum(row_counts)!=good+left or sum(ct[g,i,j] for g in (1,2,3))!=left or any(ct[g,i,j]!=row_counts[g] for g in (2,3)):
            raise ValueError('a wider-tolerance leaf lacks its original address')
    result=dict(finished=False,run=49000889889,archive='dad1711d60dfd6b975077a9e66068b6365ee2e81d3652df7c5b4179204cf19d9',sha=sha,old_grades=expected,negative=diagnostic,tests=[])
    save=lambda:(o/OUT).write_text(json.dumps(result))
    save()
    for k in (1,2):
        selected=[e[1:] for e in lines if int(e[0])>k]
        if len(selected)!=sum(expected[k+1:]):
            raise ValueError('wrong wider-window complement')
        Path('revisit-scale-cells.txt').write_text(''.join(' '.join(e)+'\n' for e in selected))
        (o/'confirmed-central-violations.txt').unlink(missing_ok=True)
        v,n,left,neg=refine(o,Y,ref,w,c,eps[k],d,rd)
        item=dict(threshold=str(eps[k]),previous_positive=sum(expected[:k+1]),revisited=len(selected),visits=v,new_positive=n,remaining=left,points=neg)
        for f0 in ('continuous-joined-material-boxes-remaining.txt','continuous-joined-material-tile-counts.txt'):
            if (o/f0).exists():shutil.copyfile(o/f0,o/(str(k)+'-'+f0))
        result['tests'].append(item);save()
        print('resolved actual integer-shift material-time boxes at the two useful thresholds',item,flush=True)
        if left==0:break
    result['finished']=True;save()

if __name__=='__main__':
    with verified_second_differences():
        main()
