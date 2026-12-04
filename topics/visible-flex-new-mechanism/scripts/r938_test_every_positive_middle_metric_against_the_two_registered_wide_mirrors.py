"""Read the certified physical mirror collar once and test reachability without choosing a radius basis."""
import argparse
from fractions import Fraction as Q
import hashlib
import io
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import ctx
import r938_read_the_two_coupled_frames_and_the_registered_spin_from_the_saved_wide_mirror_boxes as spin
import r938_propagate_the_two_frozen_wide_mirrors_against_every_positive_meridian_radius as flow


def main():
    cli=argparse.ArgumentParser()
    for name in ('config','input','out'):cli.add_argument('--'+name,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    doc=dict(status='entered',radius_optimizations=0,prior_ball_pairs=0,mirror_position_integrations=0,prior_direction_fits=0,versions=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'writing.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def get(group,name):
        ref=cfg[group][name];b=(args.input/group/ref['name']).read_bytes()
        if len(b)!=ref['bytes'] or hashlib.sha256(b).hexdigest()!=ref['sha256']:
            raise ValueError('Changed authenticated input '+group+' '+name)
        return b
    save()
    try:
        ctx.prec=cfg['precision'];paid=json.loads(get('spin','summary'))
        earlier=json.loads(get('winner','summary'));cp=json.loads(get('current','field'))
        if paid['status']!='complete' or paid['mirror_boxes']!=cfg['current']['field'] or paid['unchanged_radius']!=cfg['hard']['field']:
            raise ValueError('The actual physical axes or their prior radius changed')
        if earlier['field']!=paid['original_controls'] or paid['budgets'][0]['real_angular_lift_offsets']!=[0,0]:
            raise ValueError('The winning physical frame or its pole branch changed')
        if 'coupled_positive_shape_operator' not in paid['budgets'][0]['proved_exclusions']:
            raise ValueError('No registered exclusion of the old radius')
        with np.load(io.BytesIO(get('hard','field')),allow_pickle=False) as f:old=json.loads(str(f['certificate']))
        if not old['passed']:raise ValueError('Unexpected hard radius source')
        L=Q(old['exact_length']);E=list(map(Q,old['radius_jets']));end=(E[0],E[1],E[3],E[4])
        axes=cp['curves'];n=len(axes[0])-1
        if n!=512 or len(axes)!=2 or len(axes[1])!=n+1:raise ValueError('Incomplete paid physical meridians')
        ang=spin.headings(old,earlier['physical_left'],n)
        g=flow.geom_fields(axes,ang,old)
        r=Q(paid['diameter_radius_lower']);B=1/r
        if B*Q(paid['true_cap_length_if_regular_target'])>=Q(314,100):
            raise ValueError('The registered pole cannot identify a short lift')
        if not paid['budgets'][0]['polar_gauge_enabled']:
            raise ValueError('The registered pole signs were not verified')
        doc.update(meridians=cfg['current']['field'],previous_radius_exclusion=cfg['spin']['summary'],cells=n,
                   required_radius=str(r),B=str(B),physical_length=str(L),fixed_endpoint_p_v=list(map(str,end)),
                   conditional_signed_gauge=paid['budgets'][0]['signed_quarter_conditional_hypothesis'])
        save()
        for signed in (False,True):
            row=dict(gauge='ordinary relative rotation' if not signed else 'registered regular pole',passes=[])
            doc['versions'].append(row)
            def checkpoint(it,P,V,A,pv,K,m):
                name='all-radius-cells-'+('registered' if signed else 'ordinary')+'.json'
                output=dict(iteration=it,grid_length=str(L),nodes=n+1,
                            p_nodes=[[str(a),str(b)] for a,b in P],v_nodes=[[str(a),str(b)] for a,b in V],
                            radius_and_slope=[[[str(a),str(b)] for a,b in z] for z in pv],
                            acceleration=[[str(a),str(b)] for a,b in A],positive_K_upper=list(map(str,K)))
                b=(json.dumps(output,separators=(',',':'))+'\n').encode()
                temp=out/(name+'.tmp');temp.write_bytes(b);temp.replace(out/name)
                row['latest_boxes']=dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
                row['passes'].append(dict(index=it,exact_endpoint_moment=m,
                    radius_range=[float(min(z[0][0] for z in pv)),float(max(z[0][1] for z in pv))],
                    slope_range=[float(min(z[1][0] for z in pv)),float(max(z[1][1] for z in pv))],
                    cells_without_positive_K=sum(z==0 for z in K)))
                save()
            obstruction=flow.contract(g,L,end,B,cfg['method'],signed,checkpoint)
            row['all_radii_excluded']=obstruction is not None
            row['witness']=obstruction;save()
            if obstruction is not None:break
        doc['status']='complete'
        doc['scope']='Each surviving box contains every compatible positive C2 radius with the specified two ends, arclength, two registered physical mirrors and necessary curvature budget. An empty nodal, cell or moment interval excludes that entire class. The regular-pole variant additionally uses the two Cartesian mirrors continued to the specified upper pole. Intersecting boxes alone do not construct a radius or a thick immersion.'
        save()
    except Exception as exc:
        doc.update(status='partial',exception=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
