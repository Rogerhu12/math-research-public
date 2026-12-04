"""Assign distinct original source knots to both overlapping bands under their existing distance limit."""
import numpy as np
from scipy.optimize import linear_sum_assignment

import amplitude_H010_distal_shoulder_archived_progress_4f20805d as archived
from unittest.mock import patch

physical = archived.solver
original_build = physical.inputs.refinement.build


def assign(source, retained, bands, maximum_offset):
    source=np.unique(np.asarray(source,dtype=float))
    retained=np.unique(np.abs(np.asarray(retained,dtype=float)))
    targets=np.asarray(bands,dtype=float)
    archived.require(targets.shape==(2,6) and np.isfinite(targets).all() and
                     np.all(np.diff(targets,axis=1)>0) and maximum_offset>0,'Invalid two-band physical targets')
    candidates=source[(source>0)&(source<source[-1])&~np.isin(source,retained)]
    delta=np.abs(targets.reshape(-1,1)-candidates)
    costs=np.where(delta<=maximum_offset,delta**2,np.inf)
    rows,columns=linear_sum_assignment(costs)
    knots=candidates[columns].reshape(targets.shape)
    archived.require(np.array_equal(rows,np.arange(targets.size)) and np.all(np.diff(knots,axis=1)>0)
                     and np.max(abs(knots-targets))<=maximum_offset and len(np.unique(knots))==targets.size,
                     'No ordered, distinct pair of supports satisfies the registered distances')
    return knots


def run(a,envelope,tmp):
    def build(parent,bands,maximum_offset):
        knots=assign(parent._geom.data['knots'],parent.local_edges,bands,maximum_offset)
        source=envelope['joint_supports']
        archived.require(parent.size==3975 and bands==source['original_targets'] and
                         maximum_offset==source['maximum_offset'] and knots.tolist()==source['assigned_source_knots'],
                         'The actual source mesh does not match the registered two-band assignment')
        new,record=original_build(parent,knots.tolist(),maximum_offset)
        for band,requested,actual in zip(record['bands'],bands,knots,strict=True):
            archived.require(band['actual_q']==actual.tolist(),'Inserted basis uses a different source knot')
            band['target_q']=requested
            band['absolute_target_offsets']=abs(actual-requested).tolist()
        record['source_knot_assignment']='joint minimum sum of squared offsets, using the original distance limit'
        physical.write(a.out/'physical_knot_assignment.json',dict(physical_plan=envelope['physical_plan'],
            retained_parent_indices=record['physical_parent_index_sha256'],old_dimension=parent.size,
            new_dimension=new.size,bands=record['bands'],source_knot_count=len(np.unique(parent._geom.data['knots']))))
        return new,record
    with patch.object(physical.inputs.refinement,'build',build):
        return archived.run(a,envelope,tmp)


if __name__=='__main__':
    with patch.object(physical,'run',run),patch.object(physical,'__file__',__file__):
        physical.main()
