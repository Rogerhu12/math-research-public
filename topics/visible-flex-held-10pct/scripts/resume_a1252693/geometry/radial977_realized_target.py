"""Bind the realized absolute metric and trace of a selected 977 pair to its separately archived original request."""
import argparse
import hashlib
from pathlib import Path

import numpy as np

from affine_macro_model import BASE,metric_key,specification
from radial977_joint_design import FIELD,METRIC,REF,CUT,SH,PHYS,PACK
from run_angular_refinement import digest,read,write


def hex_array(values):
    return [float(v).hex() for v in values]


def bytes_sha(values):
    return hashlib.sha256(np.asarray(values,dtype='<f8').tobytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('joint','design','origin-field','origin-shoulder','out'):
        p.add_argument('--'+name,required=True,type=Path)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    hand=read(a.joint/'handoff.json');selected=hand['selected']
    if not selected:
        raise ValueError('There is no selected genuine annulus and shoulder pair in this archive')
    assert hand['source_977']==FIELD==digest(a.origin_field) and hand['source_cut']==CUT
    req=read(a.design);reqsha=digest(a.design)
    assert reqsha==hand['original_design'] and req['base_metric']==BASE and req['base_field_sha256']==REF
    assert req['current_metric']==METRIC and req['current_field']==FIELD and req['source_macro_columns']==PACK
    ring=a.joint/selected['ring'];fp=ring/selected['field_file'];gp=ring/selected['geometry_file']
    fs=digest(fp);gs=digest(gp);spec=read(gp)
    assert fs==selected['field'] and gs==selected['geometry']
    rows=[row for row in read(ring/'history.json') if row.get('accepted') and row['field_sha256']==fs]
    assert len(rows)==1;row=rows[0];f=float(row['fraction'])
    assert 0<f<=1 and f==selected['fraction'] and reqsha==row['target_sha256']
    assert row['geometry_file_sha256']==gs and row['native_boundary_sha256']==CUT and row['anchor_field_sha256']==FIELD
    assert row['base_field_sha256']==REF and row['original_annular_metric']==BASE
    assert row['angles']==264 and row['modes']==32 and row['radial_nodes']==977
    with np.load(a.origin_field) as old,np.load(fp) as now:
        assert old['geometry'].item()==METRIC and now['base_field'].item()==REF and now['fraction'].item()==f
        assert np.array_equal(now['x'],old['x']) and now['x'].shape==(977,)
        assert now['y'].shape==now['dy'].shape==(65,977) and np.isfinite(now['y']).all() and np.isfinite(now['dy']).all()
        c0=old['coefficients'];H0=old['Hphysical'];c=now['coefficients'].copy();H=now['Hphysical'].copy();U=now['y'][:32,0].copy()
        c1=np.array([float.fromhex(v) for v in req['coefficients_hex']]);H1=np.array([float.fromhex(v) for v in req['target_height_hex']])
        # Exactly the binary64 operations of affine_macro_solve.model(), including the unit endpoint branch.
        cf=c1 if f==1 else c0+f*(c1-c0);Hf=H1 if f==1 else H0+f*(H1-H0)
        assert c.shape==c1.shape==(13,) and H.shape==H1.shape==(32,)
        assert hex_array(c)==hex_array(cf)==row['coefficients_hex'] and hex_array(H)==hex_array(Hf)==row['target_height_hex']
        assert spec==specification(spec['log_bernstein'],c) and metric_key(spec['log_bernstein'])==BASE
        metric=metric_key(spec);assert metric==now['geometry'].item()==selected['metric']==row['metric']
    orig=read(a.origin_shoulder/'summary.json');packet=a.joint/selected['packet'];sh=read(packet/'summary.json')
    assert SH==digest(a.origin_shoulder/'state.npz')==orig['raw_sha256']==sh['parent']
    assert PHYS==digest(a.origin_shoulder/'physical.npz')==orig['quintic_sha256']
    assert sh['fixed'] and sh['solver_success'] and orig['fixed'] and orig['solver_success']
    assert sh['peak']==orig['peak'] and sh['turn_caps']==orig['turn_caps'] and sh['meridian_length']==orig['meridian_length']
    assert metric==sh['annular_metric'] and hex_array(sh['imposed_height'])==hex_array(H)
    assert sh['angular_source_field']==sh['specification_sha256']==fs and sh['angular_geometry_file']==gs
    assert sh['raw_sha256']==selected['raw']==digest(packet/'state.npz') and sh['quintic_sha256']==selected['physical']==digest(packet/'physical.npz')
    measured=packet.parents[1]/'measured.json';mr=read(measured)
    assert digest(measured)==selected['measured'] and mr['field']==fs and mr['geometry']==gs and mr['metric']==metric
    assert selected['actual_objective_ratio']<1 and selected['sampled_shape']['minS']>0 and selected['sampled_shape']['maxK']<=3.35
    actual=dict(base_field_sha256=REF,base_metric=BASE,coefficients_hex=hex_array(c),target_height_hex=hex_array(H),
                metric=metric,geometry_file_sha256=gs,source_field_sha256=fs,source_U_little_endian_sha256=bytes_sha(U),
                original_request_sha256=reqsha,original_continuation_fraction_hex=f.hex(),original_continuation_origin=FIELD,
                origin_metric=METRIC,origin_native_cut=CUT,actual_shoulder=sh['raw_sha256'],actual_physical=sh['quintic_sha256'],
                frozen_peak_hex=float(sh['peak']).hex(),frozen_turn_caps_hex=hex_array(sh['turn_caps']),frozen_meridian_length_hex=float(sh['meridian_length']).hex(),
                measured_pair_sha256=digest(measured),role='Actual fixed metric, actual total coefficients and imposed material trace for a fresh nonlinear inner solve')
    write(a.out/'realized-target.json',actual)
    native=dict(annulus=str(fp),geometry=str(gp),history=str(ring/'history.json'),origin_field=str(a.origin_field),
                affine_target=str(a.design),affine_target_sha256=reqsha,realized_target_sha256=digest(a.out/'realized-target.json'),
                actual_inner_U_sha256=bytes_sha(U),source_pair_sha256=digest(a.joint/'handoff.json'),source_cut=CUT,
                changed_U_is_fresh_native=False,role='Input binding only. A new native original F/J is required.')
    write(a.out/'native-input.json',native)
    print('BOUND_REALIZED_977_TARGET',fs,metric,actual['original_continuation_fraction_hex'],native['realized_target_sha256'],flush=True)


if __name__=='__main__':main()
