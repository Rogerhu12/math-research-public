"""Exact rational coverage of both hard opposite-ball tests at radius 2/5."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

TAU = Q(2, 5)
RADIUS = Q(377, 500)
TOP = -Q(29, 20)
RIM_LO = Q(13199, 10000)
UNIT = 1 << 80

def root_upper(value):
    if value <= 0:
        return Q(0)
    return Q(isqrt((value.numerator * UNIT**2) // value.denominator) + 1, UNIT)

def bounds(x, y):
    return (min(x,y),max(x,y))

def mul(a,b):
    p=[x*y for x in a for y in b]
    return min(p),max(p)

def sq(a):
    return (0 if a[0]<=0<=a[1] else min(a[0]**2,a[1]**2),
            max(a[0]**2,a[1]**2))

def mixed_lower(box):
    # x=|p|², c=cos(2 phi). Compare the two physical, complementary centers.
    x,c=box
    l,h=x
    z=mul(x,c)
    w=(4*TAU*(1-h/3)/(1+h),4*TAU*(1-l/3)/(1+l))
    # x/(1+x)^2 increases on the entire input.
    ah=h*(1+h/3)**2-Q(4,3)*sq(z)[0]+mul(w,z)[1]+4*TAU**2*h/(1+h)**2
    dh=max(0,RIM_LO-root_upper(ah))
    dz=max(0,z[0]-TOP-2*TAU/(1+l))
    return dh**2+dz**2-4*TAU**2

def disk_lower(box):
    # a=|midpoint|, b=|half chord|. Feasible pairs satisfy a²+b²<=RADIUS².
    (a,A),(b,B)=box
    if a*a+b*b>RADIUS**2:
        return None
    return (1-4*TAU**2 + 4*a*a + Q(4,3)*b*b + 4*a**4
            + Q(8,3)*a*a*b*b-Q(4,3)*B**4-Q(32,15)*A*B*(1+A*A+3*B*B))

def encode(box):
    return [[str(lo),str(hi)] for lo,hi in box]

def cover(name,initial,lower):
    todo=[(initial,0)]
    leaves=[]
    counts={'visited':0,'positive':0,'outside':0,'unresolved':0,'max_depth':0}
    min_gap=None
    while todo:
        box,depth=todo.pop()
        counts['visited']+=1
        counts['max_depth']=max(depth,counts['max_depth'])
        gap=lower(box)
        if gap is None: state='outside'
        elif gap>0: state='positive'
        elif depth>=28: state='unresolved'
        else:
            # Alternate axes for balanced cells in the two normalized variables.
            i=depth%2
            lo,hi=box[i]
            mid=(lo+hi)/2
            for interval in ((mid,hi),(lo,mid)):
                child=list(box);child[i]=interval
                todo.append((child,depth+1))
            continue
        counts[state]+=1
        if state=='positive' and (min_gap is None or gap<min_gap):
            min_gap=gap
        leaves.append([encode(box),state,None if gap is None else str(gap)])
    return {'test':name,'counts':counts,'least_positive_bound':str(min_gap),
            'complete':counts['unresolved']==0,'leaves':leaves}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    t=time.perf_counter_ns()
    mixed=cover('hard-inner versus stationary outer',
                [(Q(0),RADIUS**2),(Q(-1),Q(1))],mixed_lower)
    disk=cover('two distinct hard points, both complementary signs',
               [(Q(0),RADIUS),(Q(0),RADIUS)],disk_lower)
    ns=time.perf_counter_ns()-t
    table=(json.dumps([mixed,disk],sort_keys=True,separators=(',',':'))+'\n').encode()
    (args.output/'cover.json').write_bytes(table)
    report={'tau':str(TAU),'Z_top':str(TOP),'R_b_lower':str(RIM_LO),
            'hard_radius_upper':str(RADIUS),'exclusive_ns':ns,
            'table_sha256':hashlib.sha256(table).hexdigest(),
            'tests':[{k:v for k,v in r.items() if k!='leaves'} for r in (mixed,disk)],
            'hard_complementary_coverage':mixed['complete'] and disk['complete'],
            'complete_closed_surface':False}
    (args.output/'summary.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    print('R938_HARD_COMPLEMENTARY',json.dumps(report,sort_keys=True),flush=True)

if __name__=='__main__':
    main()
