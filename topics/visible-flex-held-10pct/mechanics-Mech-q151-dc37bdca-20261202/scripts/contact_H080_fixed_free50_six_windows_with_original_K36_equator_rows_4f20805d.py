"""Keep the accepted K36 equator rows while measuring six new physical columns."""
import argparse
import inspect
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import numpy as np

import contact_footprint_shell_embedding_4f20805d as embedding
import contact_H080_fixed_free50_from_measured_K36_membrane_peak_and_opposite_pad_4f20805d as previous
from contact_H080_fixed_free50_phase_K36_chart_4f20805d import coordinate_map

HERE=Path(__file__).resolve()
check,raw,save=previous.check,previous.raw,previous.save


def ring_columns(grid,rings,foot):
    values=np.zeros((len(rings),len(grid.u),3,foot.size))
    for i,r in enumerate(rings):
        side=int(grid.side[r])
        q=np.asarray([grid.q[r]])
        if grid.dq[r]<0 and foot.support_rows('shoulder',q,side):
            values[i]=foot.cartesian_columns('shoulder',q[:,None],grid.u[None,:],side)[0,0]
    return values


def restore_rows(a,old,foot,shell,columns,rebuilt,x,terminal):
    signed=old.observables
    grid=old.grid
    rings=np.asarray(old.rings)
    kept,added=coordinate_map()
    check(old.K==36 and old.M==8 and old.h==.8 and signed.shape==(2,1863) and
          rebuilt.shape==(2,1869) and foot.size==6 and x.shape==(1863,) and
          len(rings)==2 and set(grid.side[rings])=={-1,1},'Different measured K36 shell or material rings')
    independent=ring_columns(grid,rings,foot)
    sampled=columns[0,rings]
    check(independent.shape==sampled.shape==(2,len(grid.u),3,6),
          'Different local Cartesian ring positions')
    radial=np.stack((np.cos(grid.u),np.sin(grid.u),np.zeros_like(grid.u)),axis=-1)
    new_rows=[]
    for trig in (np.cos,np.sin):
        weights=radial*(2*trig(2*grid.u)/(len(grid.u)*len(rings)))[:,None]
        new_rows.append(np.einsum('uc,rucj->j',weights,independent,optimize=False))
    new_rows=np.asarray(new_rows)
    joined=np.column_stack((signed,new_rows))
    difference=rebuilt[:,:1863]-signed
    def group(indices):
        d=difference[:,indices]
        return dict(columns=len(indices),exact=np.array_equal(d,np.zeros_like(d)),
                    unequal_values=int(np.count_nonzero(d)),
                    max_abs_by_CS=np.max(abs(d),axis=1).tolist())
    endpoint=terminal['final']
    observed=np.array([endpoint['projected_C_mm'],endpoint['projected_S_mm']])
    original_read=old.natural_observables+signed@x
    extended_read=shell.natural_observables+joined@np.r_[x,np.zeros(6)]
    gate=dict(original_K36_row_replay=bool(np.allclose(rebuilt[:,:1863],signed,rtol=2e-10,atol=2e-11)),
              direct_ring_positions=bool(np.allclose(independent,sampled,rtol=2e-12,atol=2e-13)),
              direct_new_rows=bool(np.allclose(new_rows,rebuilt[:,1863:],rtol=2e-12,atol=2e-13)),
              unchanged_old_rows=np.array_equal(joined[:,:1863],signed),
              actual_old_CS=bool(np.allclose(original_read,observed,rtol=2e-7,atol=2e-8)),
              embedded_actual_CS=bool(np.allclose(extended_read,observed,rtol=2e-7,atol=2e-8)))
    save(a.out/'K36_two_ring_cartesian_observations.json',dict(
        original_endpoint=terminal['endpoint_sha256'],operator=terminal['operator'],x=raw(x),
        original_rows=raw(signed),rebuilt_original_rows=raw(rebuilt[:,:1863]),
        retained_K32=group(kept),added_at_K36=group(added),
        rings=rings.tolist(),sides=grid.side[rings].tolist(),native_q=grid.q[rings].tolist(),
        native_u_sha256=raw(grid.u),independent_ring_positions_sha256=raw(independent),
        native_ring_positions_sha256=raw(sampled),independent_new_rows=new_rows.tolist(),
        rebuilt_new_rows=rebuilt[:,1863:].tolist(),
        native_minus_direct_max=float(np.max(abs(sampled-independent))),
        original_CS=observed.tolist(),signed_K36_CS=original_read.tolist(),
        rebuilt_original_CS=(old.natural_observables+rebuilt[:,:1863]@x).tolist(),
        embedded_CS=extended_read.tolist(),joined_rows_sha256=raw(joined),checks=gate))
    check(all(gate.values()),'Different original K36 coordinate rows or material-ring response')
    return joined


def run(a):
    check(previous.digest(a.equator)==a.equator_sha256,'Different K36 equator registration')
    reg=json.loads(a.equator.read_bytes())
    for name,digest in reg['implementations'].items():
        check(previous.digest(previous.BASE/name)==digest,'Changed '+name)
    check(previous.digest(a.plan)==a.plan_sha256==reg['physical_plan'][1] and
          previous.digest(previous.BASE/reg['physical_plan'][0])==a.plan_sha256,
          'Different original K36 six-window physical plan')
    actual=previous.BASE/reg['stop'][0]
    check(previous.digest(actual)==reg['stop'][1] and
          json.loads(actual.read_bytes())['error']=='Embedding changed the old material equator observables',
          'Different original startup stop')
    original_measure=previous.measure
    original_embedding=embedding.augmented_shell
    before="""    shell.observables = np.asarray(obs)
    if not np.array_equal(original.observables,shell.observables[:,:original.size]):
        raise ValueError('Embedding changed the old material equator observables')"""
    source=inspect.getsource(original_embedding)
    check(source.count(before)==1,'Changed original footprint embedding')
    def measured(a,p,arc,ctrl,contract,sp,guard):
        terminal,_,x,_,_=arc
        def finish(old,foot,shell,columns,rebuilt):
            return restore_rows(a,old,foot,shell,columns,rebuilt,x,terminal)
        scope=dict(original_embedding.__globals__,finish=finish)
        body=source.replace(before,'    shell.observables=finish(original,foot,shell,columns,np.asarray(obs))')
        exec(compile(body,embedding.__file__+'::K36_retained_ring_rows','exec'),scope)
        with patch.object(embedding,'augmented_shell',scope['augmented_shell']):
            return original_measure(a,p,arc,ctrl,contract,sp,guard)
    with patch.object(previous,'measure',measured),patch.object(previous,'HERE',HERE):
        return previous.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','equator','out','grid-dir','cache'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('plan-sha256','equator-sha256'):
        parser.add_argument('--'+key,required=True)
    parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--kernel-cache-mib',type=float,default=12000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=268.)
    args=parser.parse_args()
    try:raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/'failure_K36_equator_windows.json',dict(type=type(exc).__name__,error=str(exc),
             trace=traceback.format_exc()[-6000:]))
        raise
