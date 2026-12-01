"""Recompute the 32-dimensional finite Newton direction on one frozen composite radial metric and outer meridian."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path
import subprocess
import sys

import numpy as np

from shoulder_dirichlet import digest,write,read_tail,R,W
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'geometry'),str(HERE.parent/'tail')]
from affine_macro_model import metric_key,specification,install_background,BASE,PORT
from q151_annulus import Annulus,fl,Q,SOURCES
from annulus_lobatto import assemble
from q151_annular_qr import solve_physical


def same_bits(a,b):
    a=np.asarray(a);b=np.asarray(b)
    return a.shape==b.shape and a.astype("<f8",copy=False).tobytes()==b.astype("<f8",copy=False).tobytes()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','joint','annulus','base-field','port','boundary','out'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--verified-outer',type=Path,help='A newly verified composite outer-dn.npz at the exact current pole input')
    p.add_argument('--native-binding',type=Path,help='Current composite native binding.json signed by the verified outer operator')
    p.add_argument('--allow-affine-anchor',action='store_true',help='Permit a predictor at the signed earlier native anchor and mark it as such')
    p.add_argument('--factor-work',type=Path,help='Independent regenerable workspace for the complete shoulder QR')
    p.add_argument('--fractions',default='.25,.5,1')
    a=p.parse_args()
    if bool(a.verified_outer)!=bool(a.native_binding):
        raise ValueError('Supply the current composite operator and its signed native binding together')
    fs=[float(v) for v in a.fractions.split(',')]
    if not fs or not all(0<f<=1 for f in fs):raise ValueError('Invalid fixed-metric correction fractions')
    packet=a.joint/'dirichlet-001';meta=json.loads((packet/'summary.json').read_text())
    joined=json.loads((a.joint/'joint-readback.json').read_text())
    base_sha=digest(a.base_field);port=json.loads(a.port.read_text())
    if not(meta['solver_success'] and meta['fixed'] and meta['raw_sha256']==joined['new_shoulder']==digest(packet/'state.npz')
           and meta['quintic_sha256']==joined['new_physical']==digest(packet/'physical.npz') and digest(a.port)==PORT
           and port['graph_sha256']==digest(a.port.with_name('graph.json.gz')) and len(port['D'])==32):
        raise ValueError('The joint readback and the physical shoulder source differ')
    history=json.loads((a.annulus/'history.json').read_text())
    row=next(r for r in history if r['accepted'] and r['field_sha256']==joined['annular_field'])
    path=a.annulus/row['field'];geo_path=a.annulus/row['geometry'];geo=json.loads(geo_path.read_text())
    key=metric_key(geo);fieldsha=digest(path)
    with np.load(path) as z:
        x=z['x'];y=z['y'].T;v=z['dy'].T;H=z['Hphysical'];c=z['coefficients'];m=len(H)
        if not (key==z['geometry']==joined['complete_metric']==meta['annular_metric'] and m==32
                and same_bits(H,meta['imposed_height']) and z['base_field']==base_sha):
            raise ValueError('The common physical height or complete radial metric differs')
    if not (fieldsha==row['field_sha256']==meta['specification_sha256'] and digest(geo_path)==row['geometry_file_sha256']
            and row['base_field_sha256']==base_sha and tuple(row['source_sha256'])==SOURCES
            and geo==specification(geo['log_bernstein'],c)):
        raise ValueError('The actual whole geometry is not the declared frozen profile')
    with np.load(a.base_field) as bz:
        if bz['geometry'].item()!=BASE:raise ValueError('Unrecognized parent radial geometry')
    rep=json.loads(a.boundary.with_name('return.json').read_text());bsha=digest(a.boundary)
    def signed_sha(key):
        value=rep.get(key)
        return isinstance(value,str) and len(value)==64 and all(x in '0123456789abcdef' for x in value)
    independent=(rep.get('verified_nonlinear_deep') is True
                 and all(signed_sha(k) for k in ('saved_root','bound_native_J','source_input','verified_source')))
    audit=rep.get('audit');audit_keys={'fullD','normalizedFullDefect','minLeading','minD','formalCurvature','maxPhysicalPV','actualMetric','holonomy'}
    audited=(isinstance(audit,dict) and set(audit)==audit_keys and all(np.isfinite(z) for z in audit.values())
             and min(audit['minLeading'],audit['minD'])>0 and signed_sha('saved_root')
             and rep.get('verified_nonlinear_deep',True) is True)
    if not(rep.get('verified') is True and (independent or audited) and rep['boundary_sha256']==bsha and rep['J_shape']==[3*m+2,m]
           and max(rep['root_blocks'].values())<1e-9 and min(rep['min_A'],rep['min_D'])>0):
        raise ValueError('A signed original nonlinear physical deep anchor is required')
    fl.RO=Q(1,100000);cells=[(Q(l),Q(u),list(map(Q,b))) for l,u,b in geo['log_bernstein']]
    md=Annulus(fl.numerical(cells),H.copy(),np.asarray(port['D']),int(row['angles']))
    install_background(md,c)
    with np.load(a.boundary) as b:
        if b['source_field'].item()!=rep['field'] or b['geometry'].item()!=rep['metric']:raise ValueError('Different deep source or metric')
        md.U0,md.P0,md.J0=b['U'],b['P'],b['J'];cut_second=b['physical_second']
        if (md.U0.shape,md.P0.shape,md.J0.shape,cut_second.shape)!=((m,),(m+1,),(m+1,m),(m+1,)):
            raise ValueError('The complete signed physical cut response has an invalid shape')
    fresh=rep['field']==fieldsha and rep['metric']==key and same_bits(md.U0,y[0,:m])
    if not fresh and not (a.allow_affine_anchor and not a.verified_outer and bsha==row['native_boundary_sha256'] and rep['field']==row['anchor_field_sha256']):
        raise ValueError('The derivative is neither the current deep response nor the recorded prior affine anchor')
    residual,D=assemble(md,x,np.c_[y,v],1.);err=float(np.max(abs(residual)))
    if not (float(D)>0 and err<3e-9):
        raise ArithmeticError('Re-solve the original annulus with the current deep graph at unchanged H, macro coefficients and physical metric; re-evaluate the native kernel at the returned U')
    A=md.background(x[-1:])[2][0];Ai=md.background(x[:1])[2][0]
    if abs(A)>1e-12:raise ArithmeticError('Different physical rim germ')
    slope=W*y[-1,m:];second=(W/R)*(v[-1,m:]+A*y[-1,m:])
    inner_slope=float(np.max(abs(md.wi*(y[0,m:]-md.P0))))
    inner_second=float(np.max(abs(md.wi/md.ri*(v[0,m:]+Ai*y[0,m:])-cut_second)))
    if fresh and not (inner_slope<3e-9 and inner_second<3e-9):
        raise ArithmeticError('The two physical radial jets at the exact current deep cut exceed the finite readback tolerance')
    a.out.mkdir(parents=True,exist_ok=False);ann=a.out/'outer';ann.mkdir();outer=ann/'outer-dn.npz'
    if a.verified_outer:
        verify=json.loads(a.verified_outer.with_suffix('.json').read_text())
        op=read_tail(a.verified_outer);bind=json.loads(a.native_binding.read_text());valid=bind['affine_validation']
        if not (fresh and op['verified_deep'] and verify['verified_nonlinear_deep'] is True
                and verify['affine_native_binding']==digest(a.native_binding) and verify['affine_geometry_file']==digest(geo_path)
                and verify['fixed_full_geometry']==bind['annulus_geometry']==key and op['inner_boundary'].item()==bsha
                and bind['annulus_sha256']==op['field'].item()==fieldsha and op['metric'].item()==key
                and same_bits(bind['normalized_U'],md.U0) and same_bits(op['physical_H'],H)
                and valid['geometry_file']==digest(geo_path) and valid['annular_history']==digest(a.annulus/'history.json')
                and valid['actual_coefficients_hex']==row['coefficients_hex'] and valid['actual_outer_height_hex']==row['target_height_hex']
                and same_bits(op['slope'],slope) and same_bits(op['second'],second)
                and same_bits(op['value'],np.r_[slope[1:],second[1:],slope[0],second[0],H])
                and np.isfinite(op['J']).all() and verify['collocation_nodes']==len(x) and verify['angles']==row['angles']
                and verify['root_original_determinant_max']<3e-9 and verify['relative_backward_error']<1e-11
                and verify['minD']>0 and verify['physical_inner_slope_difference']<3e-9 and verify['physical_inner_second_difference']<3e-9):
            raise ValueError('The exterior operator is not the actual full response of this current composite field and deep cut')
        ds_nonaxis=op['J'][:m]
        shutil.copyfile(a.verified_outer,outer);shutil.copyfile(a.verified_outer.with_suffix('.json'),outer.with_suffix('.json'))
    else:
        X,V,last_error,linear_error,back=solve_physical(md,x,y,v,R*W)
        if not np.isfinite(back) or back>=1e-11:raise ArithmeticError('The original annular height tangent fails its residual gate')
        ds=W*X[-1,m:];dd=(W/R)*(V[m:]@X[-1]+A*X[-1,m:]);ds_nonaxis=ds[1:]
        J=np.r_[ds[1:],dd[1:],ds[:1],dd[:1],np.eye(m)];values=np.r_[slope[1:],second[1:],slope[:1],second[:1],H]
        np.savez_compressed(outer,physical_H=H,slope=slope,second=second,J=J,value=values,angles=2*np.arange(1,m+1),
                            inner_height_transfer=md.ri*md.wi*X[0,:m],radius=R,background_slope=W,background_second=W*A/R,
                            field=fieldsha,metric=key,inner_boundary=bsha,nonlinear_deep=fresh)
        write(outer.with_suffix('.json'),dict(packet=digest(outer),modes=m,source_field=fieldsha,metric=key,endpoint_source=bsha,
              verified_nonlinear_deep=fresh,affine_anchor_field=rep['field'],current_U_difference=float(np.max(abs(y[0,:m]-md.U0))),
              root_original_determinant_max=err,minD=float(D),relative_backward_error=float(back),max_nodal_elimination_error=float(last_error),
              max_tangent_equation_defect=float(linear_error),physical_inner_slope_difference=inner_slope,
              physical_inner_second_difference=inner_second,collocation_nodes=len(x),angles=row['angles']))
    read_tail(outer,allow_linear=not fresh)
    tj=a.out/'shoulder-tangent'
    cmd=[sys.executable,'-u',str(HERE/'shoulder_dn_jac.py'),'--source',str(a.source),'--packet',str(packet),
         '--tail',str(outer),'--out',str(tj),'--workspace',str(a.factor_work or a.out/'factor-scratch'),'--stream-boundary']
    if not fresh:cmd.append('--allow-linear-end')
    subprocess.run(cmd,check=True)
    tf=tj/'shoulder-dn.npz';tr=json.loads(tf.with_suffix('.json').read_text())
    if digest(tf)!=tr['packet'] or tr['tangent_backward']>=2e-12:raise ArithmeticError('The complete physical shoulder tangent failed')
    with np.load(tf) as t:
        if t['annular_metric']!=key or not np.array_equal(t['H'],H) or t['shoulder']!=meta['raw_sha256']:
            raise ValueError('Changed physical derivative inputs')
        S=t['J'][:m]-ds_nonaxis;gap=t['value'][:m]-slope[1:];step=np.linalg.solve(S,-gap);dG=t['support_gap_height_jacobian']@step
    defect=float(np.max(abs(S@step+gap)));sv=np.linalg.svd(S,compute_uv=False)
    if not (np.isfinite(step).all() and defect<5e-10):raise ArithmeticError('The full angular seam Newton equation is not solved')
    windows=[[kind,float(Q(l)),float(Q(u))] for kind,l,u,_ in geo['macro_affine']['windows']]
    summary=dict(shoulder_tangent=digest(tf),true_current_deep=fresh,actual_slope_gap=float(max(abs(gap))),
                 physical_inner_slope_difference=inner_slope,physical_inner_second_difference=inner_second,
                 complete_C2_seam_verified=False,current_G=meta['axis_support_gap'],fixed_peak=meta['peak'],fixed_complete_metric=key,
                 original_linear_residual=defect,schur_singular_values=sv.tolist(),targets=[])
    for i,f in enumerate(fs):
        h=H+f*step;out=a.out/f'target-{i:03d}.npz'
        np.savez_compressed(out,Hphysical=h,angles=2*np.arange(1,m+1),radius=R,background_slope=W,peak=meta['peak'],
                            macro_coefficients=c,macro_windows=json.dumps(windows),source_shoulder=meta['raw_sha256'],
                            source_tangent=digest(tf),source_tail=digest(outer),fraction=f,base_H=H,metric=BASE)
        z=dict(packet=digest(out),base_field_sha256=base_sha,base_metric=BASE,fixed_complete_metric=key,
               target_height_hex=[float(w).hex() for w in h],coefficients_hex=[float(w).hex() for w in c],peak_hex=float(meta['peak']).hex(),
               H_sha256=hashlib.sha256(h.astype('<f8').tobytes()).hexdigest(),Hphysical=h.tolist(),macro_windows=windows,macro_coefficients=c.tolist(),
               source_shoulder=meta['raw_sha256'],source_tangent=digest(tf),source_tail=digest(outer),fraction=f,
               predicted_G=float(meta['axis_support_gap']+f*dG),true_current_deep=fresh)
        write(out.with_suffix('.json'),z);summary['targets'].append(z)
    write(a.out/'fixed-metric-direction.json',summary)
    print(json.dumps({k:summary[k] for k in ('actual_slope_gap','current_G','fixed_complete_metric','original_linear_residual','true_current_deep')}))


if __name__=='__main__':
    main()
