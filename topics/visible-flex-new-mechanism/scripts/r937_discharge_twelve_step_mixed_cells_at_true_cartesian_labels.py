"""Reopen only the twelve-step cells whose transported Euclidean clearance was inconclusive."""
import argparse,hashlib,json
from fractions import Fraction as Q
from pathlib import Path
from r937_transport_all_twelve_accepted_steps_on_the_actual_spatial_cells import (
    SIX,SEVEN,Controls,read_levels,checked,member,sqrt_bounds)
from r937_directed_two_open_collars_and_frozen_target import source,T
from r894_certified_mass_energy_on_registered_tangent_boxes import hull

CERT='fb2014bcbc6637398f4f4d2a223f43785b83f471f74341a1915a8505a83d49d2'
PORT=('1/80','1/400','1/640')


def cartesian_bounds(f,a,b,p,v):
    xyz=[[] for _ in range(3)]
    for rr in f.radial_controls(a,b):
        for weights in f.angle_weights(p,v):
            for k in range(3):
                xyz[k].append(sum((w*rr[j][k] for j,w in weights),Q(0)))
    return [hull(min(row),max(row)) if row else hull(0,0) for row in xyz]


def measure(box,worlds,original_debit,seventh_debit):
    a,b,p,v=box
    old=source('bridge' if b<=T else 'return',box,[],[],PORT)[0]
    for f in worlds:
        delta=cartesian_bounds(f,a,b,p,v);old=[c+d for c,d in zip(old,delta,strict=True)]
    c,d,z=old;xy=(c.sq()+d.sq()).sqrt().lo;az=max(-z.lo,z.hi)
    # Every stationary point of either cap has cylindrical radius <= .305 and |z| >= 47/40.
    # A half-rotation preserves the moving radius and absolute height, at every phase.
    dx=max(Q(0),xy-Q(305,1000));dz=max(Q(0),Q(47,40)-az)
    return sqrt_bounds(dx*dx+dz*dz)[0]-original_debit-seventh_debit


def children(box):
    a,b,p,q=box;m=(a+b)/2;n=(p+q)/2
    return [(x,y,v,w) for x,y in ((a,m),(m,b)) for v,w in ((p,n),(n,q))]


def main():
    ap=argparse.ArgumentParser()
    for k in ('six','seven','twelve','certificate','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    with checked(a.six,SIX) as f:
        b=member(f,'spatial-cells.json');native=json.loads(member(f,'summary.json'))
        if hashlib.sha256(b).hexdigest()!=native['spatial-cells_sha256']:raise ValueError('wrong six-step enclosure')
        old={tuple(r['cell']):Q(r['displacement_upper']) for r in json.loads(b)}
    with checked(a.seven,SEVEN) as f:seven=json.loads(member(f,'summary.json'))
    with checked(a.certificate,CERT) as f:
        root=json.loads(member(f,'summary.json'));b=member(f,'spatial-cells.json')
        if hashlib.sha256(b).hexdigest()!=root['cells_sha256'] or root['source_steps']!=12:raise ValueError('different physical surface')
        initial=json.loads(b)
    fields=[Controls(data) for data,_ in read_levels(a.twelve)]
    if set(old)!={tuple(r[0]) for r in initial} or len(initial)!=2592:raise ValueError('incomplete original cover')
    r=Q(root['radius_upper']);e7=Q(seven['seventh_uniform_displacement_upper'])
    done=[];failed=[];refined=0;count0=0;minsep=None
    for raw,_,v in initial:
        previous=Q(v)
        if previous>2*r:
            minsep=previous if minsep is None else min(minsep,previous);count0+=1;continue
        start=tuple(map(Q,raw));stack=[(start,0)];debit=old[tuple(raw)]
        while stack:
            cell,depth=stack.pop();refined+=1
            try:
                lower=max(previous,measure(cell,fields,debit,e7));reason=None
            except ArithmeticError as exc:
                lower=previous;reason=str(exc)
            if lower>2*r:
                done.append([list(map(str,cell)),str(lower)])
                minsep=lower if minsep is None else min(minsep,lower)
            elif depth<5:stack.extend((c,depth+1) for c in children(cell))
            else:failed.append([list(map(str,cell)),str(lower),reason])
    out=dict(source_shape='46335265441',baseline_certificate='46337105189',actual_steps=12,initial_cover=len(initial),
             discharged_without_change=count0,newly_tested=refined,newly_discharged=len(done),unresolved=len(failed),
             remaining_rows=failed,minimum_discharged_clearance=str(minsep) if minsep is not None else None,
             minimum_discharged_slack=str(minsep-2*r) if minsep is not None else None,
             required_radius_upper=str(r),all_mixed_orders_and_signs_all_times=not failed and Q(86,10)*r<1 and 2*r<Q(9,10),
             held_macro=root['complete_held_macro'],grip=root['grip_diameter_gate'],whole_metric_verified=False,
             moving_self_rolling_verified=False)
    (a.out/'new-cells.json').write_text(json.dumps(done,separators=(',',':'))+'\n')
    (a.out/'summary.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='remaining_rows'},separators=(',',':')),flush=True)


if __name__=='__main__':main()
