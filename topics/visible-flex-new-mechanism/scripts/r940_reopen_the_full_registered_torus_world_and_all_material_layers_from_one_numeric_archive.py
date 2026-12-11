"""Reopen the actual registered geometry of a saved torus using one numeric archive."""
from types import SimpleNamespace

import numpy as np
import registered_world_fourier_correction_on_the_closed_second_torus as saved
from positive_registered_final_world import FixedMarks


def pack(g,layers,q,times,gt,spots,target,reference_sha):
    c=g['c'];ch=g['chart'];f=g['f'];locks=g['locks']
    data=dict(area_target=g['astar'],material_control_denominator=g['chart_den'],
        chart_layer_count=len(ch['layers']),chart_layer_clock=ch['nodes'],chart_layer_denominator=ch['denominator'],
        selected_older_chart=c['chart'][g['ix']],selected_older_clock=c['time'],selected_older_denominator=c['chart_denominator'],
        shift_time=f['shift_time'],registered_shift=f['registered_shift'],original_extra_count=len(g['extra']),
        smooth_layer_count=len(layers),marked_material=locks.q,marked_material_labels=locks.labels,
        anchor_radius=locks.radius,price_material=q,price_times=times,geometry_times=gt,geometry_material=g['BG'].x,
        actual_hotspots=spots,held_reference_tensor=target,held_reference_sha=reference_sha)
    for i,coef in enumerate(ch['layers']):data[f'older_tensor_shear_{i}']=coef
    for i,(clock,coef) in enumerate(g['extra']):
        data[f'linear_material_clock_{i}']=clock;data[f'linear_material_layer_{i}']=coef
    for i,coef in enumerate(layers):data[f'smooth_material_layer_{i}']=coef
    return data


def load(path):
    with np.load(path,allow_pickle=False) as z:
        K=z['integer_world'].copy();ts=z['clock'].copy();sha=str(z['world_sha'])
        if saved.fit.digest(K)!=sha:raise ArithmeticError('registered integer world digest')
        locks=FixedMarks.__new__(FixedMarks);locks.q=z['marked_material'].copy()
        locks.radius=float(z['anchor_radius']);locks.labels=z['marked_material_labels'].astype(int).tolist()
        chart=dict(layers=[z[f'older_tensor_shear_{k}'].copy() for k in range(int(z['chart_layer_count']))],
            nodes=z['chart_layer_clock'].copy(),denominator=int(z['chart_layer_denominator']))
        c=dict(time=z['selected_older_clock'].copy(),chart=[z['selected_older_chart'].copy()],
            chart_denominator=int(z['selected_older_denominator']))
        g=dict(locks=locks,chart=chart,c=c,ix=0,chart_den=int(z['material_control_denominator']),astar=float(z['area_target']),
            f=dict(shift_time=z['shift_time'].copy(),registered_shift=z['registered_shift'].copy()),
            extra=[(z[f'linear_material_clock_{k}'].copy(),z[f'linear_material_layer_{k}'].copy())
                for k in range(int(z['original_extra_count']))],
            maps=dict(knots=z['pole_knots'].copy(),centers=z['pole_centers'].copy(),denominator=int(z['pole_denominator'])),
            BG=SimpleNamespace(x=z['geometry_material'].copy()))
        layers=[z[f'smooth_material_layer_{k}'].copy() for k in range(int(z['smooth_layer_count']))]
        view={k:z[k].copy() for k in ('price_material','price_times','geometry_times','actual_hotspots','held_reference_tensor')}
        view['reference_sha']=str(z['held_reference_sha'])
    return saved.Movie(K,ts,g,layers),view


def compare(original,loaded):
    q=np.array([[.013,.213],[.713,.415],[.407,.826],[.901,.891],[.226,.614],[.502,.178]])
    err=0.
    for t in (0.,.004371,.371091,.751923,.96121,1.):
        a=original.jets(t,q,original.state(t),2);b=loaded.jets(t,q,loaded.state(t),2)
        err=max(err,float(np.max(abs(a-b))))
    if err!=0.:raise ArithmeticError(('different numeric material two-jets in the portable movie',err))
    return err
