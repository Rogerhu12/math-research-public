"""Complete the directed radial Gauss cover from its actual saved undecided intervals."""
import argparse,hashlib,io,json,time,zipfile
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from pathlib import Path
from r937_gauss_curvature_of_the_actual_eight_circle_material import LEFT,RIGHT,T,R2,gauss,absolute

PREV='e9d9ed0748128100083c307b1db9f7bc8349e9d179a020f7e6fef58ee3f4646c'

def check(cell):
    a,b,d=cell
    try:
        k=gauss('bridge' if b<=T else 'return',a,b);lo,hi=absolute(k)
        row=dict(a=str(a),b=str(b),lo=str(k.lo),hi=str(k.hi))
        if R2*lo>1:return 'witness',row,[]
        if R2*hi<=1:return 'upper',row,[]
    except ArithmeticError as exc:
        row=dict(a=str(a),b=str(b),reason=str(exc))
    if d>=24:return 'stalled',row,[]
    m=(a+b)/2
    return 'pending',None,[(a,m,d+1),(m,b,d+1)]


def verify_chain(kept,pending,stalled):
    seq=[(Q(v['a']),Q(v['b'])) for v in kept+stalled]+[(a,b) for a,b,d in pending]
    seq.sort();end=LEFT
    for a,b in seq:
        if a!=end or b<=a:raise ValueError('radial interval coverage mismatch')
        end=b
    if end!=RIGHT:raise ValueError('missing hard rim')


def main():
    ap=argparse.ArgumentParser();ap.add_argument('parent',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--seconds',type=int,default=1800);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    st=a.parent.read_bytes()
    if hashlib.sha256(st).hexdigest()!=PREV:raise ValueError('wrong previous true Gauss result')
    with zipfile.ZipFile(io.BytesIO(st)) as f:
        n,=[v for v in f.namelist() if v=='summary.json' or v.endswith('/summary.json')];s=json.loads(f.read(n))
    old=s['cell_certificates'];queue=[(Q(l),Q(h),d) for l,h,d in s['pending']];stalled=s['unresolved']
    if s['witness'] or [len(s['point_certificates']),len(old),len(queue),len(stalled)]!=[36,301,442,0]:
        raise ValueError('different true radial frontier')
    verify_chain(old,queue,stalled);new=[];shots=0;witness=None
    def save():
        result=dict(s,cell_certificates=old+new,unresolved=stalled,pending=[[str(l),str(h),d] for l,h,d in queue],
            witness=witness,previous_run='46337105175',new_evaluations=shots,exact_same_metric_plus_reach_excluded=bool(witness),
            whole_core_satisfies_this_hard_radius_necessary_bound=not queue and not stalled and not witness)
        (a.out/'summary.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    save();stop=time.monotonic()+a.seconds
    with ProcessPoolExecutor(max_workers=3) as workers:
        while queue and time.monotonic()<stop and not witness:
            batch=queue[:48];queue=queue[48:]
            for kind,row,parts in workers.map(check,batch,chunksize=3):
                shots+=1
                if kind=='upper':new.append(row)
                elif kind=='witness':witness=row
                elif kind=='stalled':stalled.append(row)
                else:queue.extend(parts)
            save()
    if not witness:verify_chain(old+new,queue,stalled)
    values=[(max(abs(Q(r['lo'])),abs(Q(r['hi'])))*R2,r) for r in old+new]
    pts=s['point_certificates'];rated=[v for v in pts if 'normalized_abs' in v]
    best=max(rated,key=lambda v:Q(v['normalized_abs'][0])) if rated else None
    print(json.dumps(dict(initial_cover=len(old),new_disjoint_cover=len(new),new_evaluations=shots,pending=len(queue),
        stalled=len(stalled),witness=witness,actual_point_with_largest_lower=best,
        covered_interval_upper=str(max(v for v,r in values)),full=not queue and not stalled and not witness,
        exact_excluded=bool(witness),near_excluded=False),separators=(',',':')),flush=True)


if __name__=='__main__':main()
