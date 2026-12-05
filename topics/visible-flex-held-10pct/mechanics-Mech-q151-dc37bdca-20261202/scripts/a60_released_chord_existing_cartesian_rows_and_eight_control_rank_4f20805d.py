"""Read two material responses from the original Cartesian KKT matrix, including zero stiffness rows."""
import argparse
import inspect
import sys
import json
from pathlib import Path
import subprocess
from unittest.mock import patch

import numpy as np

import a60_released_chord_two_control_response_at_middle_and_saddle_4f20805d as original
import a60_released_chord_response_with_original_failure_context_4f20805d as diagnostics

REGISTRATION='parameters/a60_released_chord_existing_cartesian_rows_and_eight_control_rank_4f20805d.json'


def build(fn,changes,**extra):
    text=inspect.getsource(fn)
    for old,new in changes:
        original.require(text.count(old)==1,'Different registered numerical statement in '+fn.__name__)
        text=text.replace(old,new)
    scope=dict(fn.__globals__,**extra)
    exec(compile(text,fn.__code__.co_filename,'exec'),scope)
    return scope[fn.__name__]


def read_response(H,g,rows):
    n=len(g)-1
    retained=H[:n,:n]
    largest=np.max(abs(retained),axis=1)
    ids=np.flatnonzero(largest==0)
    row_norm=np.linalg.norm(rows[:,:n],axis=1)
    original.require(np.all(row_norm>0) and np.isfinite(largest).all(),'Invalid physical rows')
    restricted=rows[:,ids]/row_norm[:,None]
    if ids.size:
        _,values,vt=np.linalg.svd(restricted,full_matrices=False)
        threshold=float(np.finfo(float).eps*max(restricted.shape)*values[0])
        rank=int(np.count_nonzero(values>threshold))
        basis=vt[:rank]
    else:
        values=np.empty(0);basis=np.empty((0,0));threshold=0.;rank=0
    def orthogonal_norm(a):
        return float(np.linalg.norm(a-basis.T@(basis@a)))
    audit=dict(zero_entries_in_retained_H_rows=int(ids.size),
        zero_row_indices_sha256=original.source.digest(ids.astype('<i8').tobytes()),
        zero_row_indices=ids[:64].tolist(),all_zero_indices_listed=bool(len(ids)<=64),
        zero_column_eight_row_rank=rank,eight_row_scaled_singular_values=values.tolist(),
        numerical_rank_tolerance=threshold,unresolved_zero_column_combinations=int(ids.size-rank),
        residual_force_on_zero_unconstrained_combinations=orthogonal_norm(g[ids]),
        residual_chord_coupling_on_zero_unconstrained_combinations=orthogonal_norm(H[ids,-1]),
        coordinate_scale_on_zero_H_row=1.)
    def unresolved(reason):
        return dict(status=reason,null_row_audit=audit,raw_last_coordinate_work=float(g[-1]),
            raw_last_coordinate_curvature=float(H[-1,-1]),affine_fixed_section_dimension=n-8,
            chord_released_fixed_CS_dimension=n+1-8,relaxed_force_C_and_chord=None,
            relaxed_H_C_and_chord=None,chord_stiffness_above_dense_roundoff=None,
            chord_work_above_dense_roundoff=None)
    if rank<len(ids):
        return unresolved('Retained Cartesian KKT system unresolved after testing the eight physical control rows')
    try:
        result=read_response.original(H,g,rows)
    except ValueError as exc:
        if str(exc)!='Recorded constrained tangent is singular':
            raise
        return unresolved('Retained Cartesian KKT system singular in the complete scaled solve')
    result.update(status='Measured numerical response in the saved Cartesian arrays',null_row_audit=audit)
    return result


def main():
    root=original.BASE
    parser=argparse.ArgumentParser(add_help=False)
    parser.add_argument('--rank-registration',required=True)
    parser.add_argument('--rank-sha256',required=True)
    new,remaining=parser.parse_known_args()
    original.require(new.rank_registration==REGISTRATION,'Different Cartesian row registration')
    registration=json.loads(original.source.original(root/REGISTRATION,new.rank_sha256))
    sys.argv=[sys.argv[0],*remaining]
    for name,digest in registration['operators'].items():
        original.source.original(root/name,digest)
    src=registration['actual_failure']
    file=root/src['path']
    data=file.read_bytes() if file.is_file() else subprocess.check_output(['git','-C',str(root),'show',src['ref']+':./'+src['path']])
    old=json.loads(data)
    original.require(original.source.digest(data)==src['sha256'] and len(data)==src['bytes'] and
        old['context']['role']=='middle' and old['context']['rule']=='G3' and old['context']['completed']==[] and
        old['context']['state']==src['state'] and old['message']=='Old physical coordinate has no recorded Hessian entries',
        'Different source field or numerical stop')
    norm="""    largest = np.max(abs(old), axis=1)
    require(np.all(largest > 0), 'Old physical coordinate has no recorded Hessian entries')
    scale = 1.0 / np.sqrt(largest)"""
    scale="""    largest = np.max(abs(old), axis=1)
    scale = np.ones(n)
    np.divide(1.,np.sqrt(largest),out=scale,where=largest>0)"""
    read_response.original=build(original.response,[(norm,scale)])
    field=build(original.read_field,[
        ("out['relaxed_H_C_and_chord'][0][0]","None if out['relaxed_H_C_and_chord'] is None else out['relaxed_H_C_and_chord'][0][0]"),
        ("out['relaxed_force_C_and_chord'][0]","None if out['relaxed_force_C_and_chord'] is None else out['relaxed_force_C_and_chord'][0]"),
        ("radial_force_replay_difference=r0-entry['r']","radial_force_replay_difference=None if r0 is None else r0-entry['r']"),
        ("radial_stiffness_replay_difference=k0-entry['k']","radial_stiffness_replay_difference=None if k0 is None else k0-entry['k']"),
        ("original_radial_replay_at_source_precision=bool(","original_radial_replay_at_source_precision=None if r0 is None else bool(")],
        response=read_response)
    with patch.object(original,'read_field',field):
        diagnostics.main()


if __name__=='__main__':
    main()
