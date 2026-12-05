"""Bound every free terminal mark for one crossing with a spatially penalized start."""
import argparse
import hashlib
import json
import time
from pathlib import Path
from fractions import Fraction
import numpy as np
from flint import arb, ctx
import r938_test_both_true_conormals_at_every_registered_early_wide_rim_mark_with_a_penalized_annular_distance as ec

a, norm, dot, unit = ec.a, ec.norm, ec.dot, ec.unit

def sub(x, y):
    return [v-w for v,w in zip(x,y)]

def local_mark(raw, j0, displacement):
    rows, second, radial_first = raw
    n=len(rows); half=arb.pi()/n
    x0=rows[j0][0]
    candidates=[]
    for j,(x,t,s,tv,p) in enumerate(rows):
        cell_radius=(s*half+second*half**2/2).upper()
        if not norm(sub(x,x0)).lower()>displacement+cell_radius:
            distance=min((j-j0)%n,(j0-j)%n)
            candidates.append((2*distance+1)*half)
    coarse=max(candidates).upper()
    speed_floor=(rows[j0][2]-second*coarse/2).lower()
    if not speed_floor>0:
        raise ValueError('The surviving lower arcs do not isolate the starting point')
    fine=min(coarse,(displacement/speed_floor).upper())
    x,t,r,angle=ec.lower_box(rows[j0],fine,second,radial_first)
    return x,t,min(r,displacement),angle,fine

def value(w, d, t, u, xr, yr, te, ue, leg, curvature):
    chord=(dot(w,d)-xr-yr).lower()
    charge=(ec.loss(ec.angle(w,t)-te,leg,curvature)+
            ec.loss(ec.angle(w,u)-ue,leg,curvature)).lower()
    return (chord+charge).lower()

def cover(left, cap, shift, pose, curvature, base_leg, ceiling, eta, cfg, cache):
    x,t,xr,te,window=left;te+=eta.asin()
    base=cfg['initial_cells'];limit=cfg['subdivision_depth'];stack=[(j,0) for j in range(base)]
    smallest=None;winning=None;count=0;unresolved=[];leaf_count=0
    while stack:
        j,depth=stack.pop()
        if (j,depth) not in cache:
            n=base*(2**depth);half=arb.pi()/n;angle=(2*j+1)*half
            cache[j,depth]=ec.cap_enclosure(angle,half,cap,shift,pose)
        y,u,yr,ue=cache[j,depth]
        d=sub(y,x);distance=norm(d)
        leg=max(base_leg,((distance-xr-yr)/2).lower())
        direction=unit(d);count+=1
        best=value(direction,d,t,u,xr,yr,te,ue,leg,curvature)
        if not best>ceiling:
            for ray in ec.candidates(d,t,u,curvature,leg):
                w=unit([a(float(v)) for v in ray])
                best=max(best,value(w,d,t,u,xr,yr,te,ue,leg,curvature));count+=1
        margin=(best-ceiling).lower()
        if margin>0:
            leaf_count+=1
            if smallest is None or margin<smallest:
                smallest=margin;winning=[j,depth]
        elif depth==limit:
            unresolved.append(dict(cell=[j,depth],margin_lower=str(margin)))
            break
        else:
            stack.extend(((2*j+1,depth+1),(2*j,depth+1)))
    return dict(strict=not unresolved,tested_directions=count,certified_leaves=leaf_count,
                minimum_success_margin=None if smallest is None else str(smallest),limiting_success_cell=winning,
                angle_window=str(window),unresolved=unresolved,unvisited_cells=len(stack))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):
        ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();out=args.out;out.mkdir(exist_ok=True);cfg=json.loads(args.config.read_bytes())
    use=cfg['ambient_free_endpoint'];ctx.prec=152
    def read(slot,key):
        pin=cfg[slot][key];path=args.input/slot/pin['name'];raw=path.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:
            raise ValueError('Returned input failed its identity check')
        if path.suffix=='.json':return json.loads(raw)
        with np.load(path,allow_pickle=False) as data:return {key:data[key] for key in data.files}
    start=time.perf_counter_ns();doc=dict(status='testing the complete physical terminal rim',marks=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    save()
    try:
        old=read('unmarked_return','summary')['bodies'][0]
        point=read('pose_return','0_state');pose=old['pose'];cap=point['cap'].tolist()
        if cap!=old['cap'] or cap[3]!=.82 or point['shift'][2]!=0:
            raise ValueError('The archived almost separated body must be the .82 polar donor')
        delta=a(Fraction(1,10**6));ratio=((1+delta)/(1-delta)).sqrt()
        chain=arb(old['chain']['chain_upper']).upper()
        far=arb(old['chain']['bounds'][0]['distance_lower']).lower()
        curvature=1/arb(old['chain']['reach_lower']).lower()
        ceiling=(ratio*chain).upper();base_leg=(far/(2*ratio)).lower()
        raw=ec.lower_rims(read('native','samples'),cfg['shifted']['ring'],use['marks'])
        caches={}
        for j0 in use['lower_indices']:
            for s in use['penalty_values']:
                eta=a(Fraction(s));dx=((ratio-1)*chain/eta).upper()
                left=local_mark(raw,j0,dx)
                tested=cover(left,cap,point['shift'],pose,curvature,base_leg,ceiling,eta,use,caches)
                doc['marks'].append(dict(lower=[j0,use['marks']],eta=s,start_displacement_upper=str(dx),**tested))
                save()
                if tested['strict']:break
            if doc['marks'][-1]['strict']:break
        doc.update(status='complete',exclusion=any(row['strict'] for row in doc['marks']),
                   curve_cell_enclosures=len(caches),crossing_upper=str(ceiling),minimum_half_length=str(base_leg),
                   maximum_curvature=str(curvature.upper()),old_solutions_replayed=0,
                   scope='For the .82 un-tilted separation-optimized geometry, some single lower starting mark must exclude the entire free terminal rim. Any uncovered cell leaves this test inconclusive.');save()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));save();raise
if __name__=='__main__':main()
