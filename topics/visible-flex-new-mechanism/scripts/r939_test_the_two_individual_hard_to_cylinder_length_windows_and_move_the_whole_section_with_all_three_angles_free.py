"""Recover the six actual revised bands; measure their two leg windows and build new full physical cylinders."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r939_bound_each_curved_cylindrical_leg_under_arbitrary_material_circle_labels_by_cyclic_frechet_paths_and_reach_shortcuts as leg
import r939_relocate_the_axis_and_reshape_the_full_oval_to_balance_both_individual_metric_legs_of_one_cylindrical_carrier as shape
import r938_enclose_the_entire_displaced_polar_cap_and_its_reflection_against_both_signed_normal_offsets_of_a_nonround_cylinder as signed
import r938_measure_the_complete_displaced_polar_worlds_after_restoring_the_true_boundary_speed_and_preserving_the_diameter_ball as spatial
import r938_fit_a_smooth_ambient_barrier_inside_the_complete_diameter_slabs_of_two_reflected_nonround_polar_caps as prox


def main():
    ap=argparse.ArgumentParser()
    for item in ('config','input','out'):ap.add_argument('--'+item,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());args.out.mkdir(exist_ok=True)
    plan=cfg['individual_legs'];samp=plan['whole_cells'];ncoarse=plan['work_angles']
    if samp%ncoarse:raise ValueError('The source labels of the two physical grids differ')
    ctx.prec=144
    def read(slot,k):
        pin=cfg[slot][k];raw=(args.input/slot/pin['name']).read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Changed paid source')
        if pin['name'].endswith('.json'):return json.loads(raw)
        with np.load(args.input/slot/pin['name'],allow_pickle=False) as z:return dict(z)
    start=time.perf_counter_ns();res=dict(bodies=[],status='measuring the two curved leg windows')
    def write():
        res['process_elapsed_ns']=time.perf_counter_ns()-start
        (args.out/'summary.json').write_text(json.dumps(res,allow_nan=False)+'\n')
    try:
        n=read('native','samples');off=read('displaced_return','summary');prev=read('carry_return','summary')
        paid=read('relocated_return','summary');ring=cfg['shifted']['ring']
        oldhard=n['jets'][:ring+1,:,::11]
        hard=np.moveaxis(oldhard,1,0).reshape(6,-1,3)
        hn=spatial.parent.diam.fit.W.geometry(hard)[0]
        a=leg.a;rr=leg.routes
        rows,d2,_=spatial.donor.ends.lower_rims(n,ring,samp);h=arb.pi()/samp
        low=[e[0] for e in rows]
        low_box=leg.gate.covered(low,[h*e[2]+h*h*d2/2 for e in rows])
        lo0=np.asarray([[float(q.mid()) for q in row] for row in low])[::samp//ncoarse]
        fine=len(n['u']);lo_n=spatial.parent.diam.fit.W.geometry(n['jets'][ring])[0]
        # The lower solver's native material sampling may be offset. Pick the actual matching mark.
        angles=2*np.pi*np.arange(ncoarse)/ncoarse
        nn0=lo_n[np.argmin(np.abs(np.angle(np.exp(1j*(n['u'][None]-angles[:,None])))),axis=1)]
        for i,parents in enumerate(paid['bodies']):
            p=parents['parents'][0];vindex=p['parent'];state=read('pose_return',str(i)+'_state')
            cap=state['cap'].tolist();g=read('carry_return',f'{i}_{vindex}_full0')
            old=prev['bodies'][i]['variants'][vindex]
            if p['pose']!=old['pose'] or list(g['displaced_cap'])!=p['pose']:raise ValueError('Wrong true receiving disk')
            section=spatial.beam.Beam(g['beam'],g['speed'],cfg['section_beam'])
            cp=spatial.donor.Cap(cap,state['shift'],g['old_pose'],section,*old['pose'])
            q=off['bodies'][i]['cap_trials'][old['pose_id']]
            r=float(p['forced_radius']);spec=cfg['diameter_hull'];poly=prox.Polytope(p['certificate'],q,g['center'],spec['free_radius'],spec['padding'],cfg['spatial_cones']['barrier'])
            cut=a(float(cp.cut));exact=spatial.donor.Exact(cp)
            up=[exact.point(cut,2*arb.pi()*j/samp) for j in range(samp)]
            upper_box=leg.gate.covered(up,[a(float(cp.S))*cut.sin()*h]*samp)
            dd=np.asarray([[float(z.mid()) for z in row] for row in up])[::samp//ncoarse]
            rim=cp.samples(np.full(ncoarse,float(cp.cut)),angles)
            if np.max(np.linalg.norm(rim[0][0]-dd,axis=1))>1e-6:raise ValueError('The cap mark and its actual tangent plane disagree')
            t,u=np.meshgrid(np.linspace(0.,float(cp.cut),22),np.arange(76)*2*np.pi/76,indexing='ij')
            X,N=cp.samples(t,u)
            hardpos=np.concatenate((hard[0][::8],X[0].reshape(-1,3)[::3]))
            hardnor=np.concatenate((hn[::8],N.reshape(-1,3)[::3]))
            hp=np.concatenate((hardpos,hardpos*[1,1,-1]));hv=np.concatenate((hardnor,hardnor*[1,1,-1]))
            rec=dict(pose=p['pose'],cap=cap,old=[],new=[]);res['bodies'].append(rec)
            def measure(c,total):return leg.check_case(c,(low_box,upper_box),(low,up),r,total,samp,plan['axial_layers'])
            for j,origin in enumerate(p['tests'][1:],1):
                c=rr.restore(origin['central']);gates=measure(c,origin['upper'])
                rec['old'].append(dict(ordinal=j,certificate=gates));write()
            configs=cfg['individual_legs']['searches'][i];atlas=signed.cap_cells(cp,*plan['cap_atlas'])
            for par in configs:
                j=par['parent'];original=rr.restore(p['tests'][j]['central'])
                opt=shape.WindowSearch(original,[lo0,dd],[nn0,rim[1]],(hp,hv),poly,r)
                c,props=opt.choose(plan['budget'],par['initial'],par['axial_length'])
                result=dict(parent=j,proposal=props,central=c.certificate(poly,r))
                rec['new'].append(result);write()
                result['whole_cap_balls']=signed.balls(c,atlas,plan['cylinder_cells'],r)
                result['opposite_centers']=signed.balls(c,atlas,plan['cylinder_cells'],r,complementary=True)
                outer=rr.gate.full_passage(c,low_box,upper_box,plan['cylinder_cells'],0)
                result['outer_lower']=outer
                result['outer_upper']=rr.evaluate(c,low,up,r,plan['cylinder_cells'],outer,0)
                result['two_legs']=measure(c,result['outer_upper']);write()
        res['status']='complete';res['scope']='The two cylinder boundaries are prescribed material latitudes. Cyclic order and Hausdorff bounds allow all degree-one/angular-reversing boundary diffeomorphisms. Constant material phase rows require the specified arclength labels. Only the four newly changed poses were optimized; two curved joining maps are independent.';write()
    except BaseException as exc:
        res.update(status='partial',issue=repr(exc));write();raise


if __name__=='__main__':main()
