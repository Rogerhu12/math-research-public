"""Verify the exact previously accepted annular field and genuine shorter-depth root before changing only the core truncation."""
import hashlib
from pathlib import Path

import numpy as np
from q151_angular_native import read, word_bytes
from q151_depth_graph_chain import check_depth_reference
from q151_annulus import R,W,SOURCES,digest


def validate(args,ds,saved,geometry,port,field_sha,chain):
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'geometry'))
    from affine_macro_model import BASE,metric_key,specification
    if not all((args.angular_field_port,args.angular_reference_binding,args.depth_reference_field,args.fixed_u_depth_root)):
        raise ValueError('Bind the original shorter-depth annular port, native binding, actual field and original verified-state NPZ')
    ref=read(args.angular_reference_binding);boundary=args.fixed_u_depth_boundary;bil=read(boundary.with_name('return.json'))
    M=port['modes']; H=ds['Hphysical']; U=ds['y'][:M,0];metric=ds['geometry'].item()
    assert args.physical_depth>8 and args.depth_reference_field.resolve()==args.annulus.resolve()
    assert ref['annulus_sha256']==field_sha==digest(args.annulus)==bil['field']
    assert metric==saved['metric']==ref['annulus_geometry']==bil['metric']
    assert ds['y'].shape==ds['dy'].shape==(2*M+1,len(ds['x'])) and ds['x'][0]==0
    assert np.isfinite(ds['y']).all() and np.isfinite(ds['dy']).all() and H.shape==(M,)
    assert len(ds['x'])==saved['radial_nodes'] and saved['source_sha256']==list(SOURCES)
    assert digest(args.angular_field_port)==saved['port_sha256'] and saved['angles']==args.angular_field_angles
    assert ds['R'].item()==R and ds['W'].item()==W and ref['h']==np.exp(-float(ds['x'][-1]))
    assert ref['physical_ri']==R*ref['h'] and ref['physical_w']==1.1*ref['h']*W
    assert word_bytes(U)==word_bytes(ref['normalized_U'])
    assert bil['verified'] and (bil.get('verified_nonlinear_deep') or 'audit' in bil)
    assert bil['saved_root']==digest(args.fixed_u_depth_root) and bil['boundary_sha256']==digest(boundary)
    assert bil['J_shape']==[3*M+2,M] and max(bil['root_blocks'].values())<1e-9 and min(bil['min_A'],bil['min_D'])>0
    before=read(args.fixed_u_depth_root.with_name('history.json'))[-1]
    assert before['fresh_jacobian'] and before['blocks']==bil['root_blocks']
    with np.load(boundary) as e,np.load(args.fixed_u_depth_root) as z:
        assert e['source_field'].item()==field_sha and e['geometry'].item()==metric and word_bytes(e['U'])==word_bytes(U)
        assert e['J'].shape==(M+1,M) and z['states'].shape==(144*ref.get('physical_depth',8)+1,2*M)
        assert z['graph'].shape==(M,M) and float(z['linear_backward_error'])<1e-11
    region=geometry.get('log_bernstein',geometry.get('geometry'))
    if 'macro_affine' in geometry:
        assert metric_key(region)==BASE and geometry==specification(region,ds['coefficients']) and metric_key(geometry)==metric
        origin=ref.get('affine_validation',ref.get('angular_validation',{}))
        assert origin['geometry_file']==digest(args.geometry) and origin['annular_history']==digest(args.history)
        assert origin['actual_outer_H_sha256']==hashlib.sha256(word_bytes(H)).hexdigest()
        assert origin['actual_inner_U_sha256']==hashlib.sha256(word_bytes(U)).hexdigest()
        assert origin['annulus_physical_residual']<3e-9 and origin['annulus_min_D']>0
    else:
        assert metric_key(region)==metric and region and ref['accepted_geometry']==digest(args.geometry)
    comparison=check_depth_reference(args,ref,ds,port,metric)
    assert comparison['reference_depth']<comparison['target_depth'] and comparison['outer_material_rim_identical']
    info=dict(schema='q151-same-annular-field-fixed-u-core-depth-v1',base_metric=BASE,geometry_file=digest(args.geometry),
              annular_history=digest(args.history),reference_binding=digest(args.angular_reference_binding),
              shorter_depth_full_root=digest(args.fixed_u_depth_root),shorter_depth_true_boundary=digest(boundary),
              actual_order=M,physical_angles=saved['angles'],verified_prefixes=chain,actual_outer_height_hex=[float(v).hex() for v in H],
              actual_outer_H_sha256=hashlib.sha256(word_bytes(H)).hexdigest(),actual_inner_U_sha256=hashlib.sha256(word_bytes(U)).hexdigest(),
              same_order_depth_comparison=comparison,annular_recomputed_at_target_depth=False,
              scope='Identical actual outer annular field and inner U. Only the original deep nonlinear core will be solved at the new cutoff.')
    if 'coefficients' in ds:info['actual_coefficients_hex']=[float(v).hex() for v in ds['coefficients']]
    return saved,info
