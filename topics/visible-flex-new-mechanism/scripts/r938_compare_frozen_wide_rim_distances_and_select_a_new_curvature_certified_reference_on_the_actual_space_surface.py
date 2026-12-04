"""Compare the original target and new two-ended radial profiles on one archived, physically unchanged wide surface."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_bound_registered_wide_rim_distances_by_material_paths_and_both_true_endpoint_tangent_planes as gate
from r938_choose_the_inverse_radial_lapse_and_material_radius_under_two_separate_full_bernstein_gauss_cones import form

def height_budget(profile,state,field,depth):
    # The archived values are treated as dyadic point constraints. No derivative
    # of an interpolant through the archived heights enters this necessary bound.
    cells=gate.radial_boxes(profile,state,depth)
    knots=list(map(lambda x:Q(float(x)),profile.x));grid=[]
    for t,t1 in zip(knots,knots[1:]):
        grid.extend(t+(t1-t)*i/(2**depth) for i in range(2**depth))
    grid.append(knots[-1])
    ts=[Q(float(x)) for x in field['t']]
    if max(abs(float(x-y)) for x,y in zip((ts[0],ts[-1]),(grid[0],grid[-1])))>1e-15:
        raise ValueError('The end material stations differ')
    # Actual endpoints are specified at the two profile knots. The archive's
    # last station may differ by one rounded bit from lo+(hi-lo).
    ts[0],ts[-1]=grid[0],grid[-1]
    if not all(t<s for t,s in zip(ts,ts[1:])):raise ValueError('Repeated material stations')
    k=0;parts=[];eps=(arb(1)+gate.a(Q(1,1000000))).sqrt()
    for t,s in zip(ts,ts[1:]):
        while grid[k+1]<=t:k+=1
        j=k;whole=arb(0)
        while grid[j]<s:
            d=min(s,grid[j+1])-max(t,grid[j])
            if d>0:whole+=gate.a(d)*cells[j][2]
            j+=1
        parts.append((whole*eps).upper())
    z=field['material'][0];best=None
    for j in range(z.shape[1]):
        X,Y=z[0,j],z[-1,j]
        h=gate.norm([gate.a(Q(float(v))-Q(float(u))) for u,v in zip(X[:2],Y[:2])]).lower()
        dz=[gate.a(abs(Q(float(v))-Q(float(u)))) for u,v in zip(z[:-1,j,2],z[1:,j,2])]
        def test(delta):
            planar=arb(0);vertical_bad=[]
            for n,(ds,zz) in enumerate(zip(parts,dz)):
                jump=max(arb(0),(zz-2*delta).lower())
                if jump>ds:vertical_bad.append(n);continue
                sq=max(arb(0),(ds**2-jump**2).upper())
                planar+=sq.sqrt()
            gap=h-2*delta-planar
            return bool(vertical_bad or gap>0),vertical_bad,gap
        ok,bad,gap=test(arb(0))
        lo=Q(0);hi=Q(1,4)
        if ok:
            for _ in range(25):
                mid=(lo+hi)/2
                if test(gate.a(mid))[0]:lo=mid
                else:hi=mid
        q=dict(column=j,material_angle=float(field['u'][j]),height_sample_count=len(ts),
               componentwise_perturbation_lower=str(lo),strict_at_archived_values=ok,
               vertical_infeasible_intervals=bad,horizontal_shortfall_lower=None if bad else str(gap.lower()))
        rank=(lo, int(ok),float(gap.lower()) if not bad else 0.)
        if best is None or rank>best[0]:best=rank,q
    return best[1]

def metric_error(profile,state,t,I):
    alpha,p=profile.read(t,state);a=alpha[:,None]*I[0];b=np.sqrt(alpha)[:,None]*I[1]/p[:,None];c=I[2]/p[:,None]**2
    d=np.hypot((a-c)/2,b);m=(a+c)/2
    return float(np.max(np.maximum(abs(m+d-1),abs(m-d-1))))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());start=time.perf_counter_ns();out=args.out;out.mkdir(exist_ok=True)
    def get(slot,key):
        pin=cfg[slot][key];p=args.input/slot/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('An archived file changed')
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def save():
        rec['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(rec,allow_nan=False)+'\n')
    rec=dict(status='identifying both full material fields',original_shape_solves=0,previous_metric_solves_repeated=0)
    save()
    try:
        ctx.prec=144
        n=get('native','samples');d=get('native','definition');fields=[get('principal',k) for k in ('field0','field1')]
        ctrl=get('principal','controls');paid=get('turn','controls')
        if not all(np.array_equal(q['metric'],paid['metric']) and np.array_equal(q['cap'],paid['cap']) and np.array_equal(q['c'],ctrl['c']) for q in fields):
            raise ValueError('The two complete physical witnesses differ in their controls or target')
        knots=paid['knots'];state=paid['metric'];cap=list(map(float,paid['cap']));ring=int(paid['cut']);o=cfg['reach']
        if ring!=50 or abs(cap[3]-.945)>1e-12 or not np.array_equal(n['t'],d['t']):raise ValueError('Different hard data')
        edges=gate.base.build.Edges(d['controls'],Q(float(n['t'][ring]))-Q(float(cap[-1]))*Q(float(knots[0])),cap[-1],cap[0],cap[2])
        profile=gate.base.build.Profiles(edges,knots,o['K']);cur=state.copy()
        I=[form(f['material']) for f in fields]
        def score(v):return [metric_error(profile,v,z['t'],x) for z,x in zip(fields,I)]
        rec.update(original_metric_hash=hashlib.sha256(state.tobytes()).hexdigest(),original_error=score(state),old_boundary=gate.read(n,d,knots,state,cap,ring,o),
                   old_height=[height_budget(profile,state,f,o['depth']) for f in fields],
                   status='choosing new profiles on the two frozen returned material fields',stages=[])
        save()
        if not np.allclose(rec['original_error'],cfg['principal']['error'],rtol=0,atol=8e-10):raise ValueError('Original relative spectrum changed')
        for k in o['profile_sequence']:
            before=score(cur);proposal,info=profile.update(k,cur,fields[0]['t'],I[0],o['bisections'])
            cert=profile.certify(proposal);after=score(proposal)
            accept=bool(info['fitted'] and cert['passed'] and after[0]<before[0]-1e-6 and max(after)<max(before)-1e-6)
            rec['stages'].append(dict(coefficient=k,search=info,continuous_curvature=cert['passed'],minimum_K_margin=cert['minimum_bernstein_gauss_margin'],
                                      before=before,after=after,accepted=accept))
            if accept:cur=proposal
            save()
        changed=not np.array_equal(cur,state);rec['selected_changed']=changed
        if changed:
            rec['new_boundary']=gate.read(n,d,knots,cur,cap,ring,o)
            rec['new_height']=[height_budget(profile,cur,f,o['depth']) for f in fields]
        rec['final_error']=score(cur);rec['curvature_certificate']=profile.certify(cur)
        dst=out/'two-ended-wide-reference-on-the-measured-principal-bend-surface.npz'
        np.savez_compressed(dst,old_metric=state,metric=cur,knots=knots,cap=cap,ring=ring,physical_controls=ctrl['c'])
        b=dst.read_bytes();rec['file']=dict(name=dst.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
        rec.update(status='complete',scope='Changing the reference does not move either physical or material position. The prior arclength height calibration is frozen. Hard-pair failure excludes every realization of that reference and these hard endpoints within the indicated metric and reach requirements. The height-only test is conditional on the archived positional samples. A nonpositive test is inconclusive.')
        save()
    except BaseException as ex:rec.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
