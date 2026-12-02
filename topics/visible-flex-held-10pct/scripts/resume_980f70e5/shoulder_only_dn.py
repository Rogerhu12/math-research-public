"""Solve the complete prescribed-height shoulder derivative, then optionally bind its immutable columns to a true native outer return."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import _bvp

OLD=Path(__file__).resolve().parents[1]/'resume_a1252693'
sys.path.insert(0,str(OLD/'geometry'))
sys.path.insert(0,str(OLD/'twofold'))
from affine_macro_model import metric_key, specification
from boundary_qr import blocks, solve_columns
from physical_port import audit, install_recorded
from shoulder_dirichlet import attach, W
from shoulder_dn_jac import local_jets
from run_angular_refinement import digest, read, write


def signed_height_sha(H):
    return hashlib.sha256(np.asarray(H,dtype='<f8').tobytes()).hexdigest()


def source_identity(field,geometry,shoulder):
    f=digest(field); g=read(geometry); key=metric_key(g)
    row=next(v for v in read(field.parent/'history.json') if v.get('accepted') and v['field_sha256']==f)
    sh=read(shoulder/'summary.json')
    assert row['geometry_file_sha256']==digest(geometry) and row['metric']==key
    assert sh['fixed'] and sh['solver_success'] and sh['terminal_kind']=='prescribed-physical-Dirichlet-height'
    assert sh['angular_source_field']==f==sh['specification_sha256'] and sh['annular_metric']==key
    assert sh['angular_geometry_file']==digest(geometry)
    assert digest(shoulder/'state.npz')==sh['raw_sha256'] and digest(shoulder/'physical.npz')==sh['quintic_sha256']
    with np.load(field) as z:
        H=z['Hphysical'];c=z['coefficients']
        assert np.array_equal(H,sh['imposed_height']) and row['target_height_hex']==[float(h).hex() for h in H]
        assert z['geometry'].item()==key and g==specification(g['log_bernstein'],c)
    return H,sh,dict(field=f,geometry=digest(geometry),annular_metric=key,state=sh['raw_sha256'],
                     physical=sh['quintic_sha256'],shoulder_summary=digest(shoulder/'summary.json'),
                     physical_H_sha256=signed_height_sha(H),shoulder_boundary=sh['specification_sha256'],
                     peak=sh['peak'],turn_caps=sh['turn_caps'],meridian_length=sh['meridian_length'])


def solve_single(opts):
    H,sh,identity=source_identity(opts.field,opts.geometry,opts.shoulder)
    m=len(H); assert m==32
    install_recorded(opts.shoulder.parent/'regular-port-48.json',sh['port_file_sha256'])
    _,obj,flow,_=audit.read_field(opts.source.resolve(),opts.shoulder)
    attach(obj,H)
    with np.load(opts.shoulder/'state.npz') as z:
        x,y,controls=z['x'],z['y'],z['p']
    assert flow is obj.flow(controls[0]) and flow is obj.flow(controls[0]+1e-6)
    h=np.diff(x)
    def fun(at,state,p):
        return np.column_stack([obj.fun(at[j:j+16],state[:,j:j+16],p) for j in range(0,len(at),16)])
    res,mid,fnode,fmid=_bvp.collocation_fun(fun,y,controls,x,h)
    bc=obj.bc(y[:,0],y[:,-1],controls)
    spline=_bvp.create_spline(y,fnode,x,h)
    rms=float(np.max(_bvp.estimate_rms_residuals(fun,spline,x,h,controls,1.5*res/h,fmid)))
    assert rms<=sh['tolerance'] and np.max(abs(bc))<=sh['tolerance']
    boundary=obj.bc_jac(y[:,0],y[:,-1],controls)
    rhs=np.zeros((obj.n+m,m));rhs[-m:]=np.diag(1/obj.bcweights)
    distributed=np.empty((len(h),obj.n,0))
    opts.workspace.mkdir(parents=True,exist_ok=True)
    endpoint,params,defects,backward,signature=solve_columns(
        lambda:blocks(obj,x,y,controls,mid,boundary),boundary,rhs,distributed,opts.workspace)
    identity_error=float(np.max(abs(-obj.q*endpoint[obj.iz:]-np.eye(m))))
    assert max(backward)<2e-12 and identity_error<2e-6
    yb=y[:,-1]; val=local_jets(obj,flow,yb,controls)
    J=np.empty((3*m+2,m))
    for j,direction in enumerate(endpoint.T):
        dz=1e-22/max(1.,float(np.max(abs(direction))))
        J[:,j]=local_jets(obj,flow,yb.astype(complex)+1j*dz*direction,controls).imag/dz
    df,_=flow.fun_jac(np.array([flow.end]),yb[:,None],controls)
    direct=math.hypot(1.,W)*obj.q*df[obj.iz:,:,0]@endpoint
    local=float(np.max(abs(direct-J[:m])))
    kin=float(np.max(abs(J[-m:]-np.eye(m))))
    expected=np.r_[sh['physical_slope'][1:],sh['physical_second'][1:],
                   sh['physical_slope'][0],sh['physical_second'][0],sh['H']]
    readback=float(np.max(abs(expected-val)))
    assert np.isfinite(J).all() and kin<2e-6 and local<1e-7*max(1.,np.max(abs(direct))) and readback<2e-8
    scale=np.zeros(m);scale[0]=2*sh['actual_primary'];scale[2::2]=2*obj.pscale[1::2]
    dest=opts.out/'shoulder-only.npz'
    np.savez_compressed(dest,H=H,value=val,J=J,shoulder=sh['raw_sha256'],physical=sh['quintic_sha256'],
                        shoulder_boundary=sh['specification_sha256'],annular_metric=sh['annular_metric'],
                        field=identity['field'],endpoint=endpoint,parameters=params,support_gap_height_jacobian=scale@params)
    report=dict(**identity,packet=digest(dest),rows=int(obj.n*len(x)+m),columns=m,
                nonlinear_collocation=float(np.max(abs(res))),bc=float(np.max(abs(bc))),
                nonlinear_rms=rms,physical_solver_tolerance=sh['tolerance'],tangent_absolute_max=float(max(defects)),
                tangent_backward=float(max(backward)),endpoint_height_identity=identity_error,
                physical_H_jacobian_identity=kin,endpoint_jacobian_vs_complex=local,physical_jet_readback=readback,
                original_interval_rows_sha256=signature,shoulder_D22=float(J[0,0]),scope='Complete one-sided physical shoulder at the exact stored H. Native outer return has not been consumed.')
    write(dest.with_suffix('.json'),report)
    print(json.dumps(report),flush=True)


def bind_single(opts):
    H,sh,identity=source_identity(opts.field,opts.geometry,opts.shoulder)
    src=read(opts.one_sided.with_suffix('.json'))
    assert src['packet']==digest(opts.one_sided) and src['tangent_backward']<2e-12
    for k,v in identity.items():
        assert src[k]==v,k
    status=read(opts.native/'result.json')
    assert status['field']==identity['field'] and status['geometry']==identity['geometry'] and status['metric']==identity['annular_metric']
    assert status['reentry']['accepted'] and max(status['original_blocks'].values())<1e-9
    outer=opts.native/'outer/outer-dn.npz';cut=opts.native/'independent-cut/boundary.npz'
    assert digest(cut)==status['cut'] and digest(outer)==status['outer']
    info=read(outer.with_suffix('.json'));cr=read(cut.with_name('return.json'))
    assert info['verified_nonlinear_deep'] and info['source_field']==identity['field'] and info['metric']==identity['annular_metric']
    assert cr['verified_nonlinear_deep'] and cr['field']==identity['field'] and cr['metric']==identity['annular_metric']
    assert info['endpoint_source']==cr['boundary_sha256']==status['cut'] and info['packet']==status['outer']
    assert cr['saved_root']==status['root']==digest(opts.native/'root/verified-state.npz')
    with np.load(outer) as tail,np.load(opts.one_sided) as z:
        assert np.array_equal(H,tail['physical_H']) and np.array_equal(H,z['H'])
        assert tail['inner_boundary'].item()==status['cut'] and tail['field'].item()==identity['field']
        J=z['J']; dif=z['value']-tail['value']; m=len(H)
        schur=J[:m]-tail['J'][:m];sing=np.linalg.svd(schur,compute_uv=False)
        delta=np.linalg.solve(schur,-dif[:m])
        dest=opts.out/'shoulder-dn.npz'
        arrays={key:z[key] for key in z.files}
        np.savez_compressed(dest,**arrays,tail_sha=status['outer'],schur=schur,proposed_delta=delta,
                            source_one_sided=src['packet'])
        record=dict(src,packet=digest(dest),source_one_sided=src['packet'],source_native_receipt=digest(opts.native/'result.json'),
                    native_root=status['root'],cut=status['cut'],tail=status['outer'],verified_nonlinear_deep=True,
                    tail_D22=float(tail['J'][0,0]),outer_slope_gap=float(np.max(abs(dif[:m]))),
                    schur_singular_range=[float(sing[-1]),float(sing[0])],predicted_delta_first=float(delta[0]),
                    predicted_delta_max=float(np.max(abs(delta))),
                    scope='One-sided original shoulder columns and verified native outer return at the identical bitwise physical H and material metric.')
    write(dest.with_suffix('.json'),record)
    print(json.dumps(record),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='operation',required=True)
    for mode,extra in [('solve',('source','workspace')),('bind',('native','one-sided'))]:
        one=sub.add_parser(mode)
        for key in ('field','geometry','shoulder','out',*extra):
            one.add_argument('--'+key,required=True,type=Path)
    opts=parser.parse_args()
    opts.out.mkdir(parents=True,exist_ok=False)
    if opts.operation=='solve':
        solve_single(opts)
    else:
        bind_single(opts)


if __name__=='__main__':
    main()
