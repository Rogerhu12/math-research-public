"""Start R779 at the naturally interrupted R775 physical matrix, retaining every completed original column."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import r732_disk_solver as engine
import r775_two_metric_solver as native
import r779_position_continuation as complete


VISITS=(.008,.002,.02,.08,.2,.4,.65,.85,1.)
CONTROL_SHA='98fe415ab3848f5260a6937117c97e0d9702234b87a5679957c709dfdba2308b'
PARENT='94c4a7bc7462eff89ad04b829c17801ddd0064d65961adee503ab62c311f24a8'
COLUMNS=714


class Continuation(complete.Continuation):
    run=complete.bind(native.Continuation.run,PHASES=VISITS,operator=complete.operator)

    def __init__(self,paid,material,level,iterations):
        super().__init__(paid,material,level,iterations)
        donor=paid.donor
        source=donor.state
        q=np.asarray(source['q'],float);qid=engine.array_id(q)
        k=[.008,5,level,qid,324936,1080,6]
        marker=dict(original_input=PARENT,original_next=k+[714,720],original_accepted=16,
                    original_finished_J=16,original_incomplete_J_columns=COLUMNS,original_q=qid,
                    local_visit_order=list(VISITS),all_target_phases=list(native.PHASES),
                    original_zero_pose_inherited=True)
        if (donor.identity!=PARENT or level!=1 or qid['sha256']!=CONTROL_SHA or qid['shape']!=[1080]
                or donor.term['active_operation']['kind']!='r775_true_column_batch'
                or donor.term['active_operation']['key']!=marker['original_next']
                or source['phase_index']!=2 or source['iteration']!=4 or source['accepted']!=16
                or source['line']!=0 or source['current']['q']!=qid or source['current']['phase']!=.008):
            raise ValueError('wrong original R775 vector, cost or next physical column block')
        required=[]
        for lo in range(0,COLUMNS,6):
            key=k+[lo,lo+6]
            member=donor.member('r775_true_column_batch',key)
            if member is None:raise ValueError('missing paid original R775 column at '+str(lo))
            required.append(member)
        if donor.member('r775_true_column_batch',marker['original_next']) is not None:
            raise ValueError('the original unfinished column batch was already paid')
        # At the embedded original vector the old signed derivative of each unchanged
        # column is identical. Reuse any independently checked parent probe that exists.
        actual_get=paid.get
        extended_id=engine.array_id(newq(q))
        def get_with_original_signed(kind,key,compute):
            if (kind=='r775_independent_signed_column' and len(key)==8
                    and key[:-1]==[.008,5,level,extended_id,324936,1082,6]
                    and not paid.filename(kind,key).is_file()):
                j=key[-1];parent_j=j if j<216 else j-2 if j>=218 else None
                if parent_j is not None and donor.member(kind,k+[parent_j]) is not None:
                    paid.now['inherited_exact_signed_R775_column']+=1
                    return actual_get(kind,key,lambda:donor.get(kind,k+[parent_j]))
            return actual_get(kind,key,compute)
        paid.get=get_with_original_signed
        if 'r779_locked_parent_state' in self.s:
            if self.s['r779_locked_parent_state']!=marker:raise ValueError('different exact R779 start')
            return
        if self.s.get('accepted') or self.s.get('records') or self.s.get('warm'):
            raise ValueError('refuse to mix a different R779 continuation')
        oldzero=source['records'][0]
        if (oldzero['phase']!=0. or oldzero['degree']!=3 or not oldzero['finite_fit']
                or np.any(oldzero['q_values']) or oldzero['physical'] is None):
            raise ValueError('original exact zero source record missing')
        zero=newq(np.asarray(oldzero['q_values'],float))
        zkey=[0.,3,level,engine.array_id(zero)]
        pkey=[0.,3,level,oldzero['q']]
        for ref in (1,2):
            # The new physical field with both extra controls zero is the same source.
            item=donor.get('r775_accepted_physical_hull',pkey+[ref])
            paid.get('r775_accepted_physical_hull',zkey+[ref],lambda:item)
        record={**oldzero,'q':zkey[-1],'q_values':zero.tolist(),'inherited_unchanged_source_R775':pkey}
        self.s.update(phase_index=0,degree=5,iteration=0,line=0,warm=True,q=newq(q).tolist(),
                    records=[record],hulls=[zkey],current=None,r779_locked_parent_state=marker)
        original_fee=dict(parent=donor.spec,original_terminal=donor.term,original_records=source['records'],
                     index_of_current_in_original=source['phase_index'],original_current=source['current'],
                     inherited_column_members=required,paid_original_columns=COLUMNS,
                     missing_original_columns=366,new_real_columns=2)
        engine.write_json(paid.root/'original-finished-and-partial-fees.json',original_fee)
        self.save()

    def done_or_refine(self,phase,degree,q,fit,reason):
        self.finish(phase,degree,q,fit,reason)
        self.grids.nodes.clear();self.grids.samples.clear()
        if self.s['phase_index']==1 and phase==.008:
            # The saved .008 degree-five proposal has received its actual nonlinear steps.
            # Now the only skipped earlier nonzero phase receives both original refinements.
            self.s.update(degree=3,q=np.zeros(218).tolist(),warm=False)
            self.save()


def newq(q):return np.r_[q[:216],0.,0.,q[216:]]


if __name__=='__main__':
    # Keep the original donor's source, physical schedule and provenance checks intact.
    # Bind only this new scientific visit order and the new input source into the child engine.
    oldview=SimpleNamespace(**{**vars(native),'PHASES':VISITS})
    complete.bind(complete.main,old=oldview,Continuation=Continuation,
                  NEW=(*complete.NEW,Path(__file__).name))()
