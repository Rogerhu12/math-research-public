"""Read one fixed physical Dirichlet shoulder and all its original height columns against the refined macro04 annulus."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import numpy as np

from e459_mixed_return import FIXED, locate, read, sha, write
from shoulder_rim import read_rim, measure
from shoulder_dirichlet import read_tail,R,W

FINAL='bce4e536628f2ff41c58597ec440ff1f3730e57ab071a7ae18ff3cb602604f1a'
CARTAN='42527a0d00af92e367f2f135483541d0ec103b300157a36edd92b6d6a6696227'
CURV='da6f3ad61cac495701cefe140d6810b6954cefa88c60c116c1630a3be2598aae'


def bits(x):
    return np.asarray(x,dtype='<f8').tobytes()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for item in ('radial-artifact','feedback','source','out'):
        p.add_argument('--'+item,required=True,type=Path)
    p.add_argument('--fresh-dn',type=Path,help='Optional true refined outer response at the new complete U')
    p.add_argument('--boundary',type=Path,help='Bound true refined native cut; paired with --fresh-dn')
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    assert bool(a.fresh_dn)==bool(a.boundary)
    seed=locate(a.feedback,'state.npz',FIXED['raw'],lambda q:q.with_name('summary.json').is_file()).parent
    jac=locate(a.feedback,'shoulder-dn.npz',FIXED['tangent']);meta=read(seed/'summary.json');rec=read(jac.with_suffix('.json'))
    old=locate(a.feedback,'outer-dn.npz',FIXED['outer']);tail=read_tail(old)
    assert meta['raw_sha256']==sha(seed/'state.npz')==rec['state']==FIXED['raw']
    assert meta['quintic_sha256']==sha(seed/'physical.npz')==rec['physical']==FIXED['physical']
    assert meta['fixed'] and meta['solver_success'] and meta['modes']==32 and meta['terminal_kind']=='prescribed-physical-Dirichlet-height'
    assert rec['packet']==sha(jac) and rec['rows']==70745 and rec['columns']==32 and rec['tangent_backward']<2e-12
    assert rec['annular_metric']==meta['annular_metric']==FIXED['metric'] and rec['tail']==sha(old)
    assert rec['verified_nonlinear_deep'] and tail['verified_deep'] and tail['field'].item()==FIXED['field']
    H=tail['physical_H'];assert bits(H)==bits(meta['imposed_height'])
    with np.load(jac) as j:
        assert j['J'].shape==(98,32) and j['tail_sha'].item()==sha(old) and j['shoulder'].item()==meta['raw_sha256']
        assert j['physical'].item()==meta['quintic_sha256'] and bits(j['H'])==bits(H)
        J=j['J'].copy();value=j['value'].copy();dG=j['support_gap_height_jacobian'].copy()
    ost=json.loads((seed/'summary.json').read_text());Hhex=list(map(float.hex,map(float,H)))
    port=seed.parent/'regular-port-48.json'
    tmp=None
    if not port.is_file() or sha(port)!=meta['port_file_sha256']:
        oldseed=seed;actual_port=locate(a.feedback,'regular-port-48.json',meta['port_file_sha256'])
        tmp=tempfile.TemporaryDirectory();directory=Path(tmp.name)
        (directory/'regular-port-48.json').symlink_to(actual_port.resolve())
        seed=directory/'seed';seed.mkdir()
        for q in oldseed.iterdir():
            if q.is_file():(seed/q.name).symlink_to(q.resolve())
    _,rim=read_rim(a.source.resolve(),seed,tail,4096)
    def inspect(trace):
        g=measure(trace,rim)
        slope=np.asarray(meta['physical_slope'])-trace['slope'];second=np.asarray(meta['physical_second'])-trace['second']
        return dict(**g,nonconstant_slope_max=float(np.max(abs(slope[1:]))),nonconstant_second_max=float(np.max(abs(second[1:]))),
                    finite_mean_slope_gap=float(slope[0]),finite_mean_second_gap=float(second[0]),
                    slope_gap_fourier=slope.tolist(),second_gap_fourier=second.tolist(),G=meta['axis_support_gap'],q=meta['actual_primary'])
    sampled=inspect(tail)
    rawrim=a.out/'actual-shoulder-rim.npz'
    np.savez_compressed(rawrim,theta=2*np.pi*np.arange(4096)/4096,physical_H=H,physical_source=meta['quintic_sha256'],
                        field=meta['raw_sha256'],R=R,W=W,**{k:rim[k] for k in ('X','Xt','Xtt','Xr','Xrr','Xrt')})
    ff=locate(a.radial_artifact,'field-*.npz',FINAL)
    family=ff.parent.parent;hist=read(family/'refinement.json');assert hist[-1]['field']==FINAL
    assert sha(ff.parent/'cartan.json')==hist[-1]['cartan']==CARTAN and sha(ff.parent/'curvature.json')==CURV
    cs=read(ff.parent/'cartan.json');ps=read(ff.parent/'frame-psd.json')
    assert cs['field_sha256']==ps['field']==FINAL and cs['relative_metric_upper']==ps['maximum_relative_metric']==hist[-1]['metric_upper']
    assert ps['cartan_sha256']==CARTAN and ps['curvature_sha256']==CURV and ps['metric']==FIXED['metric']
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'geometry'))
    from affine_macro_model import metric_key,specification,install_background
    from annulus_lobatto import Annulus,Q,fl
    reports=[];base_coeff=None;last_trace=None
    for i,item in enumerate(hist):
        folder=family/('level-%02d'%i);row=read(folder/'final.json');f=folder/row['field'];geo=folder/row['geometry'];g=read(geo)
        assert row in read(folder/'history.json') and row['accepted'] and row['field_sha256']==sha(f)==item['field']
        assert row['geometry_file_sha256']==sha(geo)==FIXED['geom'] and row['original_node_mid_boundary_residual']==item['root']<3e-9
        assert row['metric']==row['fixed_full_geometry']==item['metric']==metric_key(g)==FIXED['metric']
        assert row['modes']==32 and row['angles']==264 and row['target_height_hex']==Hhex
        assert row['native_boundary_sha256']==FIXED['cut'] and row['anchor_field_sha256']==FIXED['field']
        assert row['rim']['fixed_peak_hex']==float(meta['peak']).hex() and row['rim']['fixed_turn_caps_hex']==list(map(float.hex,map(float,meta['turn_caps'])))
        with np.load(f) as z:
            assert bits(z['Hphysical'])==bits(H) and z['geometry'].item()==FIXED['metric'] and float(z['R'])==R and float(z['W'])==W
            c=z['coefficients'];t=z['x'];y=z['y'];v=z['dy']
            assert g==specification(g['log_bernstein'],c) and row['radial_nodes']==len(t)==item['nodes']
            if base_coeff is None:base_coeff=bits(c)
            assert bits(c)==base_coeff and len(c)==13
            fl.RO=Q('.00001');mesh=fl.numerical([(Q(l),Q(r),list(map(Q,aa))) for l,r,aa in g['log_bernstein']])
            md=Annulus(mesh,H.copy(),np.zeros(32),row['angles']);install_background(md,c)
            A=md.background(t[-1:])[2][0]
            slope=W*y[32:,-1];second=(W/R)*(v[32:,-1]+A*y[32:,-1])
            assert abs(A*W/R)<1e-13 and np.max(abs(slope-z['slope']))<1e-15 and np.max(abs(second-z['second']))<1e-14
            trace=dict(physical_H=H,angles=2*np.arange(1,33),slope=z['slope'].copy(),second=z['second'].copy(),field=np.array(sha(f)),metric=np.array(FIXED['metric']))
        result=inspect(trace)
        result.update(field=sha(f),nodes=row['radial_nodes'],radial_metric_upper=item['metric_upper'],
                      original_annular_rows=item['root'],true_U_difference_from_coarse=item['true_inner_U_shift'],
                      new_deep_evaluated=False,measured_face='angularly sampled actual physical shoulder, stored Lobatto P endpoint')
        reports.append(result);last_trace=trace
    assert reports[-1]['field']==FINAL
    # Keep the literal old one-sided derivative and its original signed receipt.
    # The old Schur block contains the old annular derivative and is excluded.
    only=a.out/'shoulder-only-at-refined-H.npz'
    np.savez_compressed(only,J=J,H=H,value=value,support_gap_height_jacobian=dG,shoulder=meta['raw_sha256'],
                        physical=meta['quintic_sha256'],old_one_sided_source=sha(jac),old_annular_source=sha(old),
                        refined_annulus=FINAL,metric=FIXED['metric'],rows=rec['rows'],original_interval_rows=rec['original_interval_rows_sha256'])
    audit=dict(raw=FIXED['raw'],physical=FIXED['physical'],actual_rim=sha(rawrim),source_jac=sha(jac),source_jac_receipt=sha(jac.with_suffix('.json')),
               one_sided_output=sha(only),original_rows=rec['rows'],columns=rec['columns'],backward=rec['tangent_backward'],
               old_reference_field=FIXED['field'],old_reference_outer=sha(old),refined_field=FINAL,refined_outer_at_new_U=False,
               metric=FIXED['metric'],G=ost['axis_support_gap'],fixed_peak=meta['peak'],turn_caps=meta['turn_caps'],L=meta['meridian_length'],
               field_rim_H_sha=hashlib.sha256(bits(H)).hexdigest(),sample_angles=4096,source_slope_gap=sampled['slope_gap'],
               source_second_gap=sampled['second_gap'],cartan=CARTAN,psd=sha(ff.parent/'frame-psd.json'),refined_K_upper=ps['principal_upper'],
               levels=reports)
    if a.fresh_dn:
        fresh=read_tail(a.fresh_dn);deep=read(a.boundary.with_name('return.json'));op=read(a.fresh_dn.with_suffix('.json'))
        assert fresh['verified_deep'] and fresh['field'].item()==deep['field']==FINAL and fresh['metric'].item()==deep['metric']==FIXED['metric']
        assert fresh['inner_boundary'].item()==sha(a.boundary)==deep['boundary_sha256'] and deep['verified']
        assert max(deep['root_blocks'].values())<1e-9 and deep['J_shape']==[98,32] and op['root_original_determinant_max']<3e-9
        assert bits(fresh['physical_H'])==bits(H) and np.max(abs(fresh['slope']-last_trace['slope']))<1e-15
        assert np.max(abs(fresh['second']-last_trace['second']))<1e-14
        A=J[:32]-fresh['J'][:32];b=value[:32]-fresh['value'][:32]
        dx=np.linalg.solve(A,-b);linear=float(np.max(abs(A@dx+b)))
        assert np.isfinite(dx).all() and linear<5e-10
        out=a.out/'true-refined-direction.npz'
        np.savez_compressed(out,physical_H=H,delta_H=dx,schur=A,nonconstant_gap=b,actual_shoulder=FIXED['raw'],actual_outer=sha(a.fresh_dn),
                            current_cut=sha(a.boundary),refined_annulus=FINAL,one_sided=sha(only))
        audit.update(refined_outer_at_new_U=True,current_cut=sha(a.boundary),current_outer=sha(a.fresh_dn),direction=sha(out),
                     linear_residual=linear,singular_values=np.linalg.svd(A,compute_uv=False).tolist(),proposed_delta_H2=float(dx[0]))
    write(a.out/'report.json',audit)
    print('ACTUAL_RADIAL_SHOULDER',json.dumps({k:v for k,v in audit.items() if k!='levels'}),flush=True)
    for r in reports:
        print('ACTUAL_RADIAL_RIM_LEVEL',json.dumps({k:r[k] for k in ('field','nodes','original_annular_rows','nonconstant_slope_max','slope_gap','mixed_height_gap','second_gap','finite_mean_slope_gap','finite_mean_second_gap','sampled_S_min','G','q')}),flush=True)


if __name__=='__main__':main()
