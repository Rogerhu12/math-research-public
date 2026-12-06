"""Continue only outstanding native/helix cells using simultaneous exact-trigonometric and mean-value enclosures."""
import gzip
import json
import struct
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import r940_certify_the_two_signed_contacts_between_the_entire_remaining_original_translation_disk_and_the_actual_curved_rectifying_bridge as core

Q=core.Q
def intersect(a,b):
    l=max(a.lower(),b.lower());r=min(a.upper(),b.upper())
    if l>r:raise ArithmeticError(('disjoint enclosures',str(a),str(b)))
    return core.band.box(l,r)
old_angle=core.angle_diff
def improved(a,b,m,M):
    return intersect(old_angle(a,b,m,M),(m*a).asin()-(m*b).asin())
core.angle_diff=improved
original_x=core.native_x
def anti(x,lam):
    h=(Q(.99)*x).sinh();b=(1-lam**2).sqrt()
    return (b*(b*h).asinh()+lam*(lam*h/(1+(b*h)**2).sqrt()).atan())/Q(.99)
@lru_cache(maxsize=50000)
def refined_x(lo,hi,l,r):
    C,B,A,da,sa,ca,p=original_x(lo,hi,l,r)
    if r>F(16,5):return C,B,A,da,sa,ca,p
    g=core.band.data(lo,hi);lam=g['lam'];S=g['si'];co=g['co'];fy=g['fy'];P=g['P']
    hor=g['ax']-co*P*fy-core.span(anti(Q(l),Q(hi)),anti(Q(r),Q(lo)))
    vert=lam*(g['CA']-(Q(.99)*core.band.interval(l,r)).cosh().log()/Q(.99))-S*P*fy
    return intersect(C,co*hor+S*vert),intersect(B,co*vert-S*hor),intersect(A,ca*vert-sa*hor),da,sa,ca,p
core.native_x=refined_x

def main(cfg,folder,out):
    core.ctx.prec=112;out.mkdir(exist_ok=True)
    old=json.loads((folder/'whole-native-helical-cross-partition.json').read_text())
    roots=old['remaining']+old['queued'];record=[]
    for row in roots:record.append([*map(F,row[:-1]),int(row[-1])])
    jobs=[(j,row[:-1],row[-1],1) for j,row in enumerate(record)];left=[]
    passed=[0]*4;tic=time.perf_counter();calls=0
    with gzip.open(out/'additional-directed-native-cells.bin.gz','wb') as cert:
        while jobs and calls<cfg['budget']:
            j,cell,dep,tag=jobs.pop();calls+=1
            result=core.decide(cell)
            if result:
                passed[result]+=1;cert.write(struct.pack('>IBQ',j,result,tag));continue
            if dep>=cfg['max_depth']:
                left.append([*map(str,cell),dep]);continue
            spans=[float(cell[2*j+1]-cell[2*j])*weight for j,weight in enumerate([5.0,3.0,.6,.75,.65])]
            k=spans.index(max(spans));m=(cell[2*k]+cell[2*k+1])/2
            c=cell.copy();c[2*k+1]=m;jobs.append((j,c,dep+1,2*tag))
            c=cell.copy();c[2*k]=m;jobs.append((j,c,dep+1,2*tag+1))
    r=dict(additional_calls=calls,additional_proved=passed,remaining=len(left),queued=len(jobs),previous_passed=len(old['accepted']),seconds=time.perf_counter()-tic)
    for key,rows in [('incoming',roots),('remaining',left),('queued',[[*map(str,c),dep] for _,c,dep,_ in jobs])]:
        (out/(key+'-native-cells.json')).write_text(json.dumps(rows)+'\n')
    (out/'summary.json').write_text(json.dumps(r)+'\n');print('CONTINUED_WHOLE_NATIVE_CROSS',json.dumps(r),flush=True)
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
