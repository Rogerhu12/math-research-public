"""Continue the actual rank-four accepted skin in r with recomputed admissible weights."""
import argparse
import json
import time
import numpy as np
from scipy.spatial.distance import cdist
from torsion_helix_skin_actual_state import State
from torsion_helix_whitney_global_skin import MATERIAL
from torsion_helix_whitney_weighted_lifts import Powers
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input-checkpoint',required=True)
    ap.add_argument('--equal-repair',required=True)
    ap.add_argument('--weighted-repair',required=True)
    ap.add_argument('--radii',type=float,nargs='+',default=[.275,.276,.277,.278,.27855,.27872])
    ap.add_argument('--last-weight-scales',type=float,nargs='+',default=[.88,1.,1.055])
    ap.add_argument('--checkpoint-file',default='routed_radius_continuation.jsonl')
    o=ap.parse_args();start=time.perf_counter_ns();cp=ScientificCheckpoint(o.checkpoint_file)
    try:
        state=State(o.input_checkpoint,o.equal_repair,o.weighted_repair)
        if state.rank!=4 or not state.wt['accepted']:
            raise ValueError('Expected the actual nonempty weighted rank-four repair')
        c,q2,meta=state.build(state.r)
        baselevel=Powers(c,q2,state.t).level()
        if abs(baselevel['reach']-state.previous_reach)>2.e-7:
            raise ArithmeticError('Original weighted reach did not reproduce')
        cp.save('recovered_actual_weighted_ribbon_skin',dict(state=meta,whole=baselevel,
                    old_sizes=q2[len(state.p):],probability_heights=state.fractions))
        out=[];best=None
        for r in o.radii:
            base=state.p-r*state.n
            d=cdist(base,base,'sqeuclidean')
            support=2*r*(state.n@base.T-np.einsum('ij,ij->i',state.n,base)[:,None])
            mask=~np.eye(len(base),dtype=bool)
            jet=np.min((state.t*d-support)[mask])
            diam=np.sqrt(np.max(d))+2*r
            if jet<-2.e-9 or MATERIAL[4][0]<.3*diam:
                cp.save('corrected_radius_guard',dict(r=r,D=diam,minimum_base_jet=jet,
                         archived_material=MATERIAL[4][0],status='unavailable base or material certificate'))
                continue
            seen=set()
            for scale in o.last_weight_scales:
                scales=np.ones(len(state.rec));scales[-1]=scale
                c,q2,meta=state.build(r,fraction_scale=scales)
                key=tuple(q2[len(base):])
                if key in seen:continue
                seen.add(key)
                if min(q2)<=0 or not all(v['positive_interval'] for v in meta['weight_orbits']):
                    cp.save('invalid_weight_interval',dict(r=r,scale=scale,state=meta));continue
                lev=Powers(c,q2,state.t).level()
                R=lev['reach']/diam;mat=MATERIAL[4][0]/diam
                rec=dict(r=r,last_weight_scale=scale,all_weight_scales=scales,base_jet_slack=jet,
                    construction=meta,extra_sites=c[len(base):],extra_q2=q2[len(base):],level=lev,
                    D=diam,whole_skin_reach=lev['reach'],reach_over_D=R,archived_band_material_over_D=mat,
                    finite_geometry_pass=bool(R>=.1 and mat>=.3 and list(lev['betti'][:3])==[1,1,0]))
                cp.save('actual_repaired_radius_step',rec)
                small={k:rec[k] for k in ('r','last_weight_scale','D','whole_skin_reach','reach_over_D',
                                           'archived_band_material_over_D','finite_geometry_pass')}
                small['betti']=lev['betti'];out.append(small)
                merit=(list(lev['betti'][:3])==[1,1,0],min(R/.1,mat/.3),R)
                if best is None or merit>best[0]:best=(merit,rec)
        result=dict(options=vars(o),recovered_radius=state.r,recovered_reach=state.previous_reach,
                    source_rank=state.rank,source_s=state.ns,source_u=state.nu,source_shrink=state.t,
                    trials=out,best=None if best is None else best[1],
                    science_ns=time.perf_counter_ns()-start,
                    limits='These are full finite weighted skins with recomputed original jets and Betti. Hodge and genuine fixed-metric deformation are separate.')
        print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('CORRECTED_WEIGHTED_RADIUS_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
