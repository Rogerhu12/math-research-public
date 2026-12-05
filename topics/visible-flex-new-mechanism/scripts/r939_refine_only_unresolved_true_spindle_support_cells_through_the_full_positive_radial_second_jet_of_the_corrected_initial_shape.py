"""Revisit only unresolved true initial support cells, including the full second derivative of the positive radial deformation."""
import json
import time
import sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import ctx
import r939_enclose_the_actual_upper_free_spindle_bridge_at_all_normal_angles_using_its_shared_radial_curves_and_homogeneous_support_hessians as parent
import r939_propagate_the_two_tangent_columns_and_actual_second_fundamental_form_through_the_spindle_radial_gauges_with_directed_intervals as physical
from r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter import I


def test(z,V,trig,theta,op):
    h,p,k,d,b,rho=V
    if np.any(h.l<=0) or np.any(rho.l<=0):raise ValueError('The refined positive support or radius became unresolved')
    R=(h.sq()+d.sq()+z.sq()).sqrt()
    inactive=R.h<=op['radial_identity']
    a=(I(1)+p.sq()).sqrt();r=I(356055)/I(1000000)
    k1=I(1)/(a*rho);mixed=-b*k1/a;k2=(b.sq()/rho-k)/(a*a.sq())
    lower=I(1)-r*k1;upper=I(1)+r*k1
    detlo=lower*(I(1)-r*k2)-(r*mixed).sq();dethi=upper*(I(1)+r*k2)-(r*mixed).sq()
    # The full parent already enclosed both the positive inner flow and the identity of the old horizontal gauge on this entire slab.
    ok=inactive&(lower.l>0)&(upper.l>0)&(detlo.l>0)&(dethi.l>0)
    active=np.flatnonzero(~inactive)
    bads=np.zeros((len(inactive),5),bool)
    if len(active):
        state=physical.start_state(z,[v[active] for v in V],trig[1][0][active],trig[1][1][active])
        state=physical.radial(state,I(op['radial_identity']),I(op['radial_width']),I(op['outer_slope']))
        margins=physical.margins(state,r,theta)
        passed=np.stack([v.l>0 for v in margins],axis=1)
        ok[active]=passed.all(axis=1)
        bads[active]=~passed
    return ok,inactive,bads


def main(cfg,src,out):
    op=cfg['support_belt'];ctx.prec=125;clock=time.perf_counter()
    old=json.loads((src/'all-physical-belt-intervals.json').read_text())
    if min(x['minima']['old_gauge'] for x in old)<=0 or min(x['minima']['inner_flow'] for x in old)<=0:
        raise ValueError('The prerequisite global parent interval claims are absent')
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    meta=json.loads((src/op['metadata']).read_text());lo,hi=parent.q(meta['domain_lo']),parent.q(meta['domain_hi'])
    with np.load(src/op['metadata'].replace('.json','.npz')) as z:
        terms=parent.profiles(z,meta);wt=parent.controls(z,lo,hi)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as f:theta=f['theta']
    mer=[parent.Table.hermite(m) for m in doc['meridians']]
    fr=[parent.Frozen(doc[f'angular_{j}'][0]) for j in (0,1)]
    nz,na=op['refine_z'],op['refine_angle']
    trig=parent.trigonometry(op['sectors']*na)
    records=[];new=total=active=identity=0;summary_active=np.zeros(5,dtype=int)
    for line in old:
        a,b=map(Q,line['z']);ids=np.asarray(line['failed_cells'],dtype=int)
        if not len(ids):
            records.append(dict(z=line['z'],inherited=True,failed=[]));continue
        indices=(ids[:,None]*na+np.arange(na)).ravel()
        tr={m:(v[0][indices],v[1][indices]) for m,v in trig.items()};ex=parent.angular_corrections(tr)
        for j in range(nz):
            l,r=a+(b-a)*j/nz,a+(b-a)*(j+1)/nz;zz=parent.bound(l,r)
            V=parent.full([m.span(l,r) for m in mer],fr,terms,tr,[w.span(l,r) for w in wt],ex)
            ok,inside,per=test(zz,V,tr,theta,op)
            failed=indices[~ok];new+=int(ok.sum());total+=len(ok)
            active+=int(np.sum(ok&~inside));identity+=int(np.sum(ok&inside));summary_active+=per.sum(axis=0)
            records.append(dict(z=[str(l),str(r)],inherited=False,failed=failed.tolist(),tested=len(indices),passed=int(ok.sum())))
    strips=[]
    for row in records:
        if row['failed']:continue
        if strips and strips[-1][1]==row['z'][0]:strips[-1][1]=row['z'][1]
        else:strips.append(list(row['z']))
    inherited=sum(x['passed'] for x in old)*nz*na
    report=dict(seconds=time.perf_counter()-clock,parent_verified_children_without_repetition=inherited,
                new_boxes=total,newly_verified_children=new,verified_active_or_possibly_active_radial=active,
                verified_inactive_radial=identity,remaining=total-new,total_covered_children=inherited+new,
                full_circle_height_strips=strips,failed_active_per_condition=summary_active.tolist())
    (out/'new-remaining-upper-support-boxes.json').write_text(json.dumps(records,allow_nan=False))
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_REFINED_BELT',json.dumps(report),flush=True)

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
