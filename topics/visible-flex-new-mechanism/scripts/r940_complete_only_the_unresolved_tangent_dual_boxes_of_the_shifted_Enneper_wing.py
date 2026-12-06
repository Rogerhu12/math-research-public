"""Continue the upper tangent dual from its ten exact undecided boxes; skip all preceding leaves."""
import sys,json,math
from pathlib import Path
from fractions import Fraction as Q
from dual import Pair
def main(previous,out):
    out.mkdir(exist_ok=True,parents=True);filename='added_to_known-exact-cells.json'
    old=json.loads(next(previous.rglob(filename)).read_text());label='added_to_known'
    oldsummary=json.loads(next(previous.rglob('complete-dual-summary.json')).read_text())
    fixed=next(r for r in oldsummary if r['pair']==label);g0=Q(fixed['covered_volume'])
    assert len(old['undecided'])==10 and len(old['accepted'])==sum(fixed['counts'].values())
    axes=((Q('.865766'),Q('1.4')),(Q(0),Q('.865766')),(Q(-1),Q(1)))
    whole=math.prod(b-a for a,b in axes);volume=Q(0);counts={};tested=0;left=[];extra=[]
    queue=[(tuple(map(Q,v[:6])),v[6]) for v in old['undecided']]
    assert sum(math.prod(v[0][i+1]-v[0][i] for i in (0,2,4)) for v in queue)==(1-g0)*whole
    while queue:
        box,n=queue.pop();tested+=1;tag=Pair(box).check()
        if tag:
            counts[tag]=counts.get(tag,0)+1;volume+=math.prod(box[j+1]-box[j] for j in (0,2,4))
            extra.append([*map(str,box),tag]);continue
        if n>=36 or tested>=350000:
            left.append([*map(str,box),n]);continue
        j=2*max(range(3),key=lambda k:(box[2*k+1]-box[2*k])/(axes[k][1]-axes[k][0]))
        mid=(box[j]+box[j+1])/2;l=list(box);h=list(box);l[j+1]=h[j]=mid
        queue.extend([(tuple(l),n+1),(tuple(h),n+1)])
    row=dict(pair=label,prior_covered=str(g0),newly_covered=str(volume/whole),total_covered=str(g0+volume/whole),
             untouched_prior_leaves=len(old['accepted']),input_boxes=10,tested=tested,accepted=counts,undecided=len(left))
    print('REMAINING_TANGENT_DUAL',json.dumps(row),flush=True)
    (out/'remaining-exact-boxes.json').write_text(json.dumps(dict(accepted=extra,undecided=left)))
    (out/'total-coverage.json').write_text(json.dumps(row))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
