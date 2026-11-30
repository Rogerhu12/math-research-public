"""Recover the four individually accepted physical repairs preceding the failed fifth derivative check."""
import hashlib,io,json
import numpy as np
from r937_recover_the_actual_twenty_steps_and_rejected_witnesses import Twenty,LocalPoint
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Local
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member

OFFICIAL='0e2e0902aa691512babe5b8a3c57330b540123e7b1f1a5ea801b38bad913dd1b'
LINES=[[.0008,.005,.015625],[.0008,.005,.03125],[.0008,.005,.015625],[.0008,.005,.03125]]


class TwentyFour(Twenty):
    def __init__(self,a):
        super().__init__(a)
        with checked(a.twenty_four,OFFICIAL) as z:
            state=json.loads(member(z,'summary.json'));steps=state['steps']
            if (state['complete'] or state['source_steps']!=20 or [r['accepted'] for r in steps]!=LINES or
                    not state['error'].startswith('ArithmeticError: signed pair directional derivative mismatch')):
                raise ValueError('unexpected natural four-step return')
            self.former_failure=state['error']
            for i,row in enumerate(steps):
                raw=member(z,'pair-step-'+str(i)+'.npz')
                with np.load(io.BytesIO(raw),allow_pickle=False) as f:
                    cc=f['centres'].copy();q=f['q'].copy()
                if q.shape!=(6*len(cc),3) or not np.isfinite(q).all() or not np.isfinite(cc).all():
                    raise ValueError('invalid accepted physical data')
                cur=Local(self.registered,list(map(tuple,cc))).with_q(q);cur.w=self.end.w
                self.registered=cur;self.extra.append(cur);self.direct.append(LocalPoint(cc,q))
                self.receipt.append(dict(source_run=46341571792,accepted=row['accepted'],
                    after_dense=row['after_dense'],member_sha256=hashlib.sha256(raw).hexdigest()))
