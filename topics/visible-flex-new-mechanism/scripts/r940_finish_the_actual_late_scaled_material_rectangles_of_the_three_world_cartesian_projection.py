"""Close only the surviving registered boxes of the already rolling three-world projection."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import numpy as np
from flint import ctx
import saved_projection_window as source
from original_eighth_rectangle_repair import refine
from verified_cardinal_second_differences import verified_second_differences

OUT='completion_of_the_exact_time_scaled_spectral_boxes_on_the_three_world_matrix_projection.json'
RHO=F(1025,1024)


def gain(t):
    return 1+(RHO-1)*max(F(0),min(F(1),t-429,433-t))


def gains(row,coarse):
    k0,k1=map(int,row[6:8])
    a,b=(F(float(v)) for v in row[9:11])
    if k1==k0+1:
        lo,hi=sorted([gain(k0+a),gain(k0+b)])
    else:
        values=[gain(F(k)) for k in range(k0,k1+1)]
        lo,hi=min(values),max(values)
    if not 1<=lo<=hi<=RHO:raise ArithmeticError('invalid physical gain range')
    if lo==hi:return lo,hi
    if coarse:return F(1),RHO
    den=1<<18
    return F((lo*den).__floor__(),den),F((hi*den).__ceil__(),den)


def subdivide_time(row):
    i,j,x0,x1,y0,y1,k0,k1,level,a,b=row
    k0,k1=int(k0),int(k1)
    if k1>k0+1:
        return [[i,j,x0,x1,y0,y1,str(k),str(k+1),'0','0','1'] for k in range(k0,k1)]
    lo,hi=(F(float(v)) for v in [a,b]);mid=(lo+hi)/2
    convert=lambda q:format(float(q),'.17g')
    if F(float(mid))!=mid or not lo<mid<hi:return [row]
    return [[i,j,x0,x1,y0,y1,str(k0),str(k1),'0',convert(l),convert(h)] for l,h in [(lo,mid),(mid,hi)]]


def main():
    ctx.prec=215
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    old=json.loads((p/source.OUT).read_text())
    hist=json.loads((p/source.parent.OUT).read_text())
    row=hist['candidates'][3]
    if not (old['finished'] and old['choice']==hist['selected']==3 and old['source']==source.RUN
            and old['archive']==source.ZIP and old['late_gain']=='1025/1024'
            and set(row['all_435_rolling_intervals'])==set(range(435)) and row['endpoint']['valid']):
        raise ValueError('different complete three-world control net')
    full=old['full'];expected=[142201536,212448761,8,62];eps=list(map(F,old['thresholds']))
    if full['visits']!=709114516 or full['positive_grade_counts']!=expected or eps!=[F(329,1024),F(2687,8192),F(1371,4096)]:
        raise ValueError('changed original classifier')
    witness=full['adverse_points']
    if len(witness)!=1 or [int(witness[0].split()[i]) for i in (0,1,2,5)]!=[0,34,65,4]:
        raise ValueError('different strict directed point')
    with np.load(p/source.parent.PAR,allow_pickle=False) as z:
        Y=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator'])
        f=z['log_metric'];fd=int(z['log_metric_denominator']);pr=z['initial_product']
        if hashlib.sha256(Y.tobytes()).hexdigest()!=old['control_sha'] or str(z['world_sha256'].item())!=old['control_sha'] or int(z['choice'])!=3:
            raise ValueError('different physical array')
        if F(int(z['gain_numerator']),int(z['gain_denominator']))!=RHO or not np.array_equal(z['scale_ramp'],[429,430,432,433]):
            raise ValueError('the nonconstant physical scale changed')
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(str(int(x)) for x in f.ravel())+'\n')
    led=np.loadtxt(p/'projection-grade-ledger.txt',dtype=np.int64,ndmin=2)
    tiles=np.loadtxt(p/'projection-tile-ledger.txt',dtype=np.int64,ndmin=2)
    lines=[r.split() for r in (p/'projection-classifier-addresses.txt').read_text().splitlines() if r.strip()]
    if led.shape!=(9797,4) or led.sum(0).tolist()!=expected or tiles.shape!=(9797,5) or len(lines)!=49296 or len(set(map(tuple,lines)))!=len(lines):
        raise ValueError('incomplete original material grades')
    if set(map(tuple,tiles[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or any(len(a)!=12 or int(a[0]) not in (1,2,3) for a in lines):
        raise ValueError('incomplete material tile coordinates')
    sums=Counter(tuple(map(int,a[:3])) for a in lines)
    for i,j,v,good,left in tiles:
        counts=led[i*101+j]
        if sum(counts)!=good+left or sum(sums[g,i,j] for g in (1,2,3))!=left or any(sums[g,i,j]!=counts[g] for g in (2,3)):
            raise ValueError('missing an original material-time address')
    record=dict(finished=False,world=old['control_sha'],original_visit_count=full['visits'],source_adverse=witness,tests=[])
    def save():(o/OUT).write_text(json.dumps(record))
    for grade in [1,2]:
        pending=[a[1:] for a in lines if int(a[0])>grade]
        if len(pending)!=sum(expected[grade+1:]):raise ValueError('wrong wider-window complement')
        e=eps[grade];attempt=dict(threshold=str(e),original_positive=sum(expected[:grade+1]),original_open=len(pending),groups=[])
        record['tests'].append(attempt)
        for sweep in range(2):
            if not pending:break
            groups=defaultdict(list)
            for addr in pending:
                for part in ([addr] if sweep==0 else subdivide_time(addr)):
                    groups[gains(part,sweep==0)].append(part)
            pending=[]
            for (lo,hi),addrs in groups.items():
                # The checked tolerance/metric must be exactly representable in the original checker.
                u=1<<40
                c0=F(round(c/(lo*hi)*u),u)
                bound=min(1-(1-e)*c/(lo**2*c0),(1+e)*c/(hi**2*c0)-1)
                raw_tol=F((bound*u).__floor__(),u)
                if not (0<raw_tol<1 and (1-raw_tol)*c0*lo**2>=(1-e)*c and (1+raw_tol)*c0*hi**2<=(1+e)*c):
                    raise ArithmeticError('interval scale transform widened the physical target')
                Path('revisit-scale-cells.txt').write_text(''.join(' '.join(row)+'\n' for row in addrs))
                (o/'confirmed-central-violations.txt').unlink(missing_ok=True)
                visits,leaves,left,raw_negative=refine(o,Y,ref,w,c0,raw_tol,d,rd)
                unresolved=[r.split() for r in (o/'continuous-joined-material-boxes-remaining.txt').read_text().splitlines() if r.strip()]
                if len(unresolved)!=left or any(len(a)!=11 for a in unresolved):raise ValueError('incomplete scaled remainder')
                pending.extend(unresolved)
                attempt['groups'].append(dict(sweep=sweep,scale=[str(lo),str(hi)],metric=str(c0),raw_tolerance=str(raw_tol),
                    roots=len(addrs),visits=visits,positive=leaves,unresolved=left,adverse_in_tighter_raw_window=len(raw_negative)))
                save()
        attempt['unresolved']=len(pending)
        (o/('remaining-'+str(e.numerator)+'-'+str(e.denominator)+'.txt')).write_text(''.join(' '.join(a)+'\n' for a in pending))
        print('true scaled three-world projection, old positive and corrected remaining',str(e),attempt['original_positive'],
              attempt['original_open'],sum(x['positive'] for x in attempt['groups']),len(pending),flush=True)
        if not pending:break
    record['finished']=True;save()

if __name__=='__main__':
    with verified_second_differences():
        main()
