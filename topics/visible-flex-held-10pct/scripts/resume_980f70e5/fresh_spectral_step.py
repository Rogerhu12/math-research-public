"""Select physical seam and spectral directions from a newly recomputed 977-point center and its own native cut."""
import argparse
from contextlib import ExitStack
import hashlib
import json
from pathlib import Path

import numpy as np

from spectral_trace_step import ANGLE_COUNT, Annulus, BASE, Q, REF, digest, fl, guard_step, install_background, metric_key, read, specification, write
from rim_darboux_split import rational, split


def verify_center(opts, receipt):
    f, g = digest(opts.field), digest(opts.geometry)
    geometry = read(opts.geometry)
    key = metric_key(geometry)
    assert receipt['field']==f and receipt['geometry']==g and receipt['metric']==key
    assert receipt['immutable_basis_background']==BASE and receipt['cases']==45 and receipt['shape']==[98,45]
    assert receipt['original_annulus_residual']<3e-9 and receipt['original_domain']>0
    assert max(receipt['original_variational_rows']['original_blockwise_backward'].values())<1e-9
    assert max(receipt['H_columnwise_scaled_error'])<2e-7
    history=read(opts.field.parent/'history.json')
    matches=[row for row in history if row.get('accepted') and row['field_sha256']==f]
    assert len(matches)==1 and matches[0]['geometry_file_sha256']==g and matches[0]['metric']==key
    row=matches[0]
    assert row['angles']==ANGLE_COUNT and row['modes']==32 and row['radial_nodes']==977
    native=read(opts.native/'result.json')
    assert digest(opts.native/'result.json')==receipt['source_native_receipt']
    assert native['field']==f and native['metric']==key and native['geometry']==g
    assert native['reentry']['accepted'] and max(native['original_blocks'].values())<1e-9
    assert native['cut']==receipt['true_cut'] and native['root']==receipt['native_root']
    assert native['outer']==receipt['actual_outer']
    cut=opts.native/'independent-cut/boundary.npz'
    outer=opts.native/'outer/outer-dn.npz'
    for path, token in ((cut,'cut'),(outer,'outer'),(opts.native/'root/verified-state.npz','root'),
                        (opts.native/'root/node-tangents.npz','tangents'),
                        (opts.native/'final-wire/004.input','input'),(opts.native/'final-wire/004.output','output')):
        assert digest(path)==native[token]
    boundary_info=read(cut.with_name('return.json'))
    outer_info=read(outer.with_suffix('.json'))
    assert boundary_info['verified_nonlinear_deep'] and boundary_info['field']==f and boundary_info['metric']==key
    assert boundary_info['boundary_sha256']==native['cut'] and boundary_info['saved_root']==native['root']
    assert outer_info['verified_nonlinear_deep'] and outer_info['source_field']==f and outer_info['endpoint_source']==native['cut']
    assert outer_info['metric']==key and outer_info['packet']==native['outer'] and outer_info['relative_backward_error']<1e-11
    sh=read(opts.shoulder/'summary.json'); sj=read(opts.shoulder_dn.with_suffix('.json'))
    assert sh['fixed'] and sh['solver_success'] and sh['specification_sha256']==f and sh['angular_source_field']==f
    assert sh['annular_metric']==key and sj['annular_metric']==key and sj['tail']==native['outer']
    assert sj['verified_nonlinear_deep'] and sj['tangent_backward']<2e-12
    for path,token,observed in ((opts.shoulder/'state.npz','actual_shoulder',sj['state']),
                                (opts.shoulder/'physical.npz','actual_shoulder_physical',sj['physical']),
                                (opts.shoulder_dn,'shoulder_jacobian',sj['packet'])):
        assert digest(path)==receipt[token]==observed
    assert sh['raw_sha256']==sj['state'] and sh['quintic_sha256']==sj['physical']
    assert receipt['actual_G']==sh['axis_support_gap']
    assert receipt['radial_circles']==1953 and receipt['angles_on_fundamental_quadrant']==67
    assert receipt['sampled_minD']>0
    return geometry,row,sh,cut,outer


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','columns','native','shoulder','shoulder-dn','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--metric-windows',action='store_true')
    parser.add_argument('--darboux-rim',action='store_true')
    parser.add_argument('--spectral-cap',type=float)
    parser.add_argument('--spectral-linear-margin',type=float,default=0.,help='Reserve this ratio strictly inside both linear spectrum limits before validating the affine field against the specified cap.')
    parser.add_argument('--trust',type=float,default=.25)
    parser.add_argument('--s-floor',type=float)
    parser.add_argument('--g-floor',type=float,help='Lower support-gap guard in design units; omit to require no loss at the center.')
    parser.add_argument('--advance',type=float,default=.5)
    parser.add_argument('--goal-floor',type=float,default=.9)
    parser.add_argument('--rim-acceptance',choices=('affine','corrected'),default='corrected')
    opts=parser.parse_args()
    if not 0<opts.trust<=1 or not 0<opts.advance<=1 or not 0<=opts.goal_floor<1:
        parser.error('Invalid normalized trust or predicted reduction')
    if opts.spectral_cap is not None and not 0<opts.spectral_cap<=1:
        parser.error('The spectral cap must be in (0,1]')
    if opts.spectral_linear_margin and (opts.spectral_cap is None or not 0<opts.spectral_linear_margin<opts.spectral_cap):
        parser.error('A positive interior margin requires a larger specified spectral cap')
    if opts.s_floor is not None and not np.isfinite(opts.s_floor):
        parser.error('The S guard must be finite')
    if (opts.out/'target.json').exists() or (opts.out/'design.json').exists():
        raise FileExistsError('Preserve an earlier target or its measured disposition by choosing a new output directory')
    receipt=read(opts.columns/'receipt.json')
    geometry,row,sh,cut_path,outer_path=verify_center(opts,receipt)
    field,key=receipt['field'],receipt['metric']
    opts.out.mkdir(parents=True,exist_ok=True)
    with ExitStack() as file:
        z=file.enter_context(np.load(opts.field))
        cut=file.enter_context(np.load(cut_path))
        outer=file.enter_context(np.load(outer_path))
        shoulder_dn=file.enter_context(np.load(opts.shoulder_dn))
        data=[]
        for filename,token in [('all-node-tangents.npz','nodal_tangent_file'),
                               ('all-sampled-shape.npz','archived_sampled_shape'),
                               ('macro-columns.npz','guard_and_column_packet')]:
            path=opts.columns/filename
            assert digest(path)==receipt[token]
            part=file.enter_context(np.load(path))
            assert part['field'].item()==field and part['metric'].item()==key
            data.append(part)
        tang,shape,packet=data
        x,y,v=z['x'],z['y'].T,z['dy'].T
        c,H=z['coefficients'],z['Hphysical']
        assert z['base_field'].item()==REF and metric_key(geometry['log_bernstein'])==BASE
        assert geometry==specification(geometry['log_bernstein'],c) and z['geometry'].item()==key
        assert np.array_equal(cut['U'],y[0,:32]) and cut['geometry'].item()==key and cut['source_field'].item()==field
        assert outer['field'].item()==field and outer['metric'].item()==key
        assert np.array_equal(H,outer['physical_H']) and np.array_equal(H,shoulder_dn['H']) and np.array_equal(H,sh['imposed_height'])
        assert hashlib.sha256(np.asarray(H,dtype='<f8').tobytes()).hexdigest()==receipt['physical_H_sha256']
        assert np.array_equal(x,tang['x']) and np.array_equal(c,tang['coefficient_origin']) and np.array_equal(H,tang['physical_H'])
        assert np.array_equal(c,packet['coefficient_origin']) and np.array_equal(H,packet['physical_H'])
        assert row['target_height_hex']==[float(h).hex() for h in H]
        assert row['coefficients_hex']==receipt['current_coefficients_hex']==[float(a).hex() for a in c]
        assert tang['cut'].item()==packet['inner_boundary'].item()==receipt['true_cut']
        assert packet['native_root'].item()==receipt['native_root'] and packet['actual_outer'].item()==receipt['actual_outer']
        assert packet['nonlinear_deep'].item() and packet['shoulder_jacobian_sha256'].item()==receipt['shoulder_jacobian']
        assert np.array_equal(packet['actual_shoulder_jacobian'],shoulder_dn['J'])
        assert np.array_equal(packet['actual_shoulder_values'],shoulder_dn['value'])
        assert np.max(abs(outer['value']-packet['value']))<1e-12
        assert tang['y_tangent'].shape==tang['dy_tangent'].shape==(977,65,45)
        assert np.array_equal(tang['column_order'],np.r_[np.arange(13),2*np.arange(1,33)])
        assert np.array_equal(x,shape['radial_t'][::2])
        assert np.array_equal(shape['radial_t'][1::2],(x[:-1]+x[1:])/2)
        # Use the actual new center to set the independent Darboux budget for the new direction.
        independent_rim_budget=None
        if opts.darboux_rim:
            groups=[[[rational(val) for val in side] for side in pair] for pair in
                    ((z['slope'],sh['physical_slope']),(z['second'],sh['physical_second']))]
            budget=split(list(map(rational,H)),rational(z['W'].item()),rational(z['R'].item()),*groups)
            independent_rim_budget=budget['independent_second']['upper']
        fl.RO=Q(1,100000)
        mesh=fl.numerical([(Q(lo),Q(hi),list(map(Q,b))) for lo,hi,b in geometry['log_bernstein']])
        model=Annulus(mesh,H.copy(),np.zeros(len(H)),ANGLE_COUNT)
        background=install_background(model,c)
        design,step=guard_step(model,background,x,y,v,H,shape,tang,packet,receipt,opts,
                               independent_rim_budget=independent_rim_budget)
        assert design['field']==field and design['metric']==key and design['origin_true_cut']==receipt['true_cut']
        assert design['columns']==receipt['guard_and_column_packet'] and design['tangents']==receipt['nodal_tangent_file']
        assert design['shape']==receipt['archived_sampled_shape']
        design.update(native_root=receipt['native_root'],true_outer=receipt['actual_outer'],
                      true_shoulder_jacobian=receipt['shoulder_jacobian'],center_columns_receipt=digest(opts.columns/'receipt.json'),
                      input_native_receipt=receipt['source_native_receipt'])
        if opts.darboux_rim:
            canonical=json.dumps(budget,sort_keys=True,separators=(',',':')).encode()
            design['independent_rim_budget_source']=dict(upper=independent_rim_budget,annulus_field=field,
                shoulder_raw=sh['raw_sha256'],shoulder_physical=sh['quintic_sha256'],
                shoulder_summary=digest(opts.shoulder/'summary.json'),
                rational_bound_canonical_json_sha256=hashlib.sha256(canonical).hexdigest())
        if design['accepted_predictor_fraction'] is not None:
            dh=step[-len(H):]
            dc=step[:13] if opts.metric_windows else np.zeros_like(c)
            C,Hnew=c+dc,H+dh
            target=dict(base_field_sha256=REF,base_metric=BASE, coefficients_hex=[float(a).hex() for a in C],
                        target_height_hex=[float(h).hex() for h in Hnew],fixed_peak_hex=float(sh['peak']).hex(),
                        fixed_turn_caps_hex=[float(a).hex() for a in sh['turn_caps']],current_field=field,current_metric=key,
                        source_shoulder=receipt['actual_shoulder'],source_tangent=receipt['shoulder_jacobian'],
                        source_tail=receipt['actual_outer'],source_macro_columns=receipt['guard_and_column_packet'])
            write(opts.out/'target.json',target)
            design.update(target_sha256=digest(opts.out/'target.json'),max_physical_height_change=float(max(abs(Hnew-H))),
                          max_metric_window_change=float(max(abs(C-c))))
    write(opts.out/'design.json',design)
    print(json.dumps({k:design.get(k) for k in ('field','metric','origin_true_cut','true_outer','columns','target_sha256',
                     'selected_predicted_ratio','accepted_predictor_fraction','max_physical_height_change','max_metric_window_change')}))


if __name__=='__main__':
    main()
