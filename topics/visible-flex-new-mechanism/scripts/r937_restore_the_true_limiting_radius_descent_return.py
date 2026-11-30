"""Restore all accepted radius-descent steps after the complete twenty-four-step checkpoint."""
import hashlib,io,json
import numpy as np
from r937_recover_four_real_steps_after_twenty_and_the_failed_derivative_probe import TwentyFour
from r937_recover_the_actual_twenty_steps_and_rejected_witnesses import LocalPoint
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Local
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member

def restore(a,artifact_sha):
    shape=TwentyFour(a)
    with checked(a.radius_run,artifact_sha) as z:
        h=json.loads(member(z,'summary.json'))
        if (artifact_sha!='dd7622d807c5083e0c17fd87fd1cc05492425773567b2eec525a87037ba08ec6' or h['source_steps']!=24 or not h['complete'] or h.get('error') or
                [z['accepted'] for z in h['steps']]!=[[.0008,.005,.03125],[.0008,.005,.03125],[.0008,.0006,.015625],[.0008,.005,.03125],None]):
            raise ValueError('the public limiting-radius return or accepted steps differ')
        if not all(z['passes'] for z in h['original_fifth_same_directions']['compensated']):
            raise ValueError('missing compensated signed-direction checks')
        shape.radius_parent=dict(complete=h['complete'],error=h.get('error'),final=h.get('final_finite'),
                                 source_probe=h.get('original_fifth_same_directions'))
        shape.radius_already_tested=h.get('final_original_and_active_directed',[])
        selected=0
        for i,row in enumerate(h['steps']):
            if row['accepted'] is None:continue
            content=member(z,f'pair-step-{i}.npz')
            with np.load(io.BytesIO(content),allow_pickle=False) as f:
                cc=f['centres'].copy();q=f['q'].copy()
            if q.shape!=(len(cc)*6,3) or np.any(~np.isfinite(q)) or np.any(~np.isfinite(cc)):raise ValueError('invalid saved shape')
            s=Local(shape.registered,list(map(tuple,cc))).with_q(q);s.w=shape.end.w
            shape.registered=s;shape.extra.append(s);shape.direct.append(LocalPoint(cc,q))
            shape.receipt.append(dict(previous_pair_step=i,line=row['accepted'],actual_npz_sha256=hashlib.sha256(content).hexdigest()))
            selected+=1
        shape.number=24+selected
    return shape
