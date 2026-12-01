"""Solve the full shoulder at the actual free height of a mixed annular root, without a tail height Jacobian."""
import argparse
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import _bvp

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'geometry'))
from affine_macro_model import install_background,metric_key,specification
from annulus_lobatto import Annulus,Q,R,W,assemble,fl
from boundary_qr import blocks,solve_columns
from physical_port import audit
import shoulder_dirichlet as shoulder
from shoulder_dn_jac import local_jets
from shoulder_rim import read_rim,measure

digest=shoulder.digest
write=shoulder.write


def read(p):
    return json.loads(p.read_text())


def maximum(value):
    return float(np.max(np.abs(value)))


def one_sided(source,packet,trace,joint,out,work):
    """Condense only the complete actual Dirichlet shoulder span/boundary rows."""
    work.mkdir(parents=True,exist_ok=True);out.mkdir(exist_ok=False)
    meta,obj,flow,physical=audit.read_field(source,packet)
    H=trace['physical_H'];m=len(H);shoulder.attach(obj,H)
    with np.load(packet/'state.npz') as data:
        x,y,p=data['x'],data['y'],data['p']
    h=np.diff(x)
    def fun(s,state,params):
        return np.column_stack([obj.fun(s[i:i+16],state[:,i:i+16],params) for i in range(0,len(s),16)])
    F,mid,_,_=_bvp.collocation_fun(fun,y,p,x,h)
    bc=obj.bc(y[:,0],y[:,-1],p);bd=obj.bc_jac(y[:,0],y[:,-1],p)
    rhs=np.zeros((obj.n+m,m));rhs[-m:]=np.diag(1/obj.bcweights)
    derivatives,pars,defects,bw,sha=solve_columns(lambda:blocks(obj,x,y,p,mid,bd),bd,rhs,np.empty((len(x)-1,obj.n,0)),work)
    yb=y[:,-1];v=local_jets(obj,flow,yb,p)
    J=np.empty((3*m+2,m))
    for j,d in enumerate(derivatives.T):
        eps=1e-22/max(1.,maximum(d))
        J[:,j]=np.imag(local_jets(obj,flow,yb.astype(complex)+1j*eps*d,p))/eps
    dfield,dcontrol=flow.fun_jac(np.array([flow.end]),yb[:,None],p)
    explicit=math.hypot(1.,W)*obj.q*dfield[obj.iz:,:,0]@derivatives
    wanted=np.r_[meta['physical_slope'][1:],meta['physical_second'][1:],
                 meta['physical_slope'][0],meta['physical_second'][0],meta['H']]
    kin=maximum(J[-m:]-np.eye(m));check=maximum(J[:m]-explicit);functional=maximum(v-wanted)
    if not (flow is obj.flow(p[0]+1e-6) and maximum(dcontrol)==0 and max(bw)<2e-12
            and kin<2e-6 and check<1e-7*max(1.,maximum(explicit)) and functional<2e-8):
        raise ArithmeticError('The full physical shoulder derivative did not pass its original-row checks')
    coeff=np.zeros(m);coeff[0]=2*meta['actual_primary'];coeff[2::2]=2*obj.pscale[1::2]
    head=out/'shoulder-dn.npz'
    np.savez_compressed(head,H=H,value=v,J=J,endpoint=derivatives,parameters=pars,support_gap_height_jacobian=coeff@pars,
                        shoulder=meta['raw_sha256'],physical=meta['quintic_sha256'],annular_metric=meta['annular_metric'],
                        shoulder_boundary=trace['field'].item(),mixed_joint=digest(joint))
    rec=dict(packet=digest(head),state=meta['raw_sha256'],physical=meta['quintic_sha256'],
             annular_metric=meta['annular_metric'],shoulder_boundary=trace['field'].item(),rows=obj.n*len(x)+m,columns=m,
             original_interval_rows_sha256=sha,nonlinear_collocation=maximum(F),bc=maximum(bc),tangent_absolute_max=max(defects),
             tangent_backward=max(bw),physical_H_jacobian_identity=kin,endpoint_jacobian_vs_complex=check,
             physical_jet_readback=functional,verified_nonlinear_deep=False,one_sided_shoulder=True,
             scope='All original actual shoulder rows differentiated at the current common H. No ring Dirichlet-to-Neumann inverse was formed.')
    write(head.with_suffix('.json'),rec);print('MIXED_ACTUAL_SHOULDER_COLUMNS',json.dumps(rec),flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','seed','seed-jet','base-field','mixed-field','geometry','native-anchor-field','boundary','out'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--tol',type=float,default=2e-8);p.add_argument('--warm-stride',type=int,default=3)
    p.add_argument('--max-nodes',type=int,default=4000);p.add_argument('--paged-storage',type=Path)
    p.add_argument('--factor-work',type=Path,help='Differentiate each H if the new true 32/40-mode slope residual decreases')
    a=p.parse_args();a.source=a.source.resolve()
    history=a.mixed_field.parent/'history.json';fs=digest(a.mixed_field)
    matched=[q for q in read(history) if q['accepted'] and q['field_sha256']==fs]
    if len(matched)!=1:raise ValueError('Require a unique actual mixed field')
    row=matched[0];metric=row['metric'];geom=read(a.geometry);sm=read(a.seed/'summary.json')
    ref=read(a.seed_jet.with_suffix('.json'));deep=read(a.boundary.with_name('return.json'))
    if not (row['fixed_full_geometry']==metric==sm['annular_metric']==deep['metric']
            and digest(a.geometry)==row['geometry_file_sha256'] and digest(a.seed_jet)==row['source_shoulder_jacobian']==ref['packet']
            and digest(a.seed/'state.npz')==sm['raw_sha256']==ref['state']==row['active_shoulder_raw']
            and digest(a.seed/'physical.npz')==sm['quintic_sha256']==ref['physical']==row['active_shoulder_physical']
            and digest(a.base_field)==row['source_annulus'] and digest(a.native_anchor_field)==row['native_anchor_field_sha']==deep['field']
            and deep['saved_root']==row['active_deep_state'] and deep['verified'] and max(deep['root_blocks'].values())<1e-9
            and min(deep['min_A'],deep['min_D'])>0 and digest(a.boundary)==row['source_inner_cut']==deep['boundary_sha256']):
        raise ValueError('Source shoulder, variational data, complete metric or native cut differs')
    with np.load(a.mixed_field) as new,np.load(a.base_field) as old,np.load(a.native_anchor_field) as af,np.load(a.boundary) as cut,np.load(a.seed_jet) as sh:
        H=new['Hphysical'];m=len(H);H0=sh['H'];S0=sh['value'][:m];J=sh['J'][:m]
        if not (m==sm['modes']==row['modes']==ref['columns'] and sh['J'].shape==(3*m+2,m)
                and sh['shoulder'].item()==sm['raw_sha256'] and sh['physical'].item()==sm['quintic_sha256']
                and sh['annular_metric'].item()==metric and (old['geometry'].item()==new['geometry'].item()==af['geometry'].item()==cut['geometry'].item()==metric)
                and np.array_equal(cut['U'],af['y'][:m,0]) and cut['U'].shape==(m,) and cut['P'].shape==(m+1,)
                and cut['J'].shape==(m+1,m) and np.array_equal(H0,old['Hphysical']) and np.array_equal(H0,sm['imposed_height'])
                and np.array_equal(H,(R*W)*new['y'][:m,-1]) and list(map(float.hex,H))==row['target_height_hex']
                and metric_key(geom)==metric and geom==specification(geom['log_bernstein'],new['coefficients'])):
            raise ValueError('Different actual free or reference height, raw first and second cut, or geometry')
        fl.RO=Q(1,100000)
        grid=fl.numerical([(Q(l),Q(r),list(map(Q,c))) for l,r,c in geom['log_bernstein']])
        md=Annulus(grid,H.copy(),np.zeros(m),row['angles']);install_background(md,new['coefficients'])
        md.U0,md.P0,md.J0=cut['U'],cut['P'],cut['J']
        t=new['x'];y=new['y'].T;v=new['dy'].T
        F,domain=assemble(md,t,np.c_[y,v],1.)
        slope=W*y[-1,m:];second=(W/R)*(v[-1,m:]+md.background(t[-1:])[2][0]*y[-1,m:])
        origin=W*old['y'][m+1:,-1]-S0-J@((R*W)*old['y'][:m,-1]-H0)
        modelS=S0+J@(H-H0);mixed=slope[1:]-modelS-(1-row['fraction'])*origin
        if not (domain>0 and maximum(F)<3e-9 and maximum(mixed)<3e-9 and np.array_equal(slope,new['slope'])
                and np.array_equal(second,new['second'])):raise ArithmeticError('Original annular rows or actual mixed terminal residual failed')
        anchor_U_difference=maximum(y[0,:m]-cut['U'])
        old_actual=np.asarray(sm['physical_slope'])[1:]-old['slope'][1:]
        tr=dict(physical_H=H.copy(),slope=slope.copy(),second=second.copy(),angles=2*np.arange(1,m+1),
                field=np.array(fs),metric=np.array(metric))
    def from_mixed(field,geometry,trail):
        if (field,geometry,trail)!=(a.mixed_field,a.geometry,history):raise ValueError('Different signed mixed inputs')
        return tr
    shoulder.read_design=from_mixed
    sys.argv=['shoulder_dirichlet.py','--source',str(a.source),'--packet',str(a.seed),'--design-field',str(a.mixed_field),
              '--design-geometry',str(a.geometry),'--design-history',str(history),'--out',str(a.out),'--steps','1',
              '--tol',str(a.tol),'--max-nodes',str(a.max_nodes),'--warm-stride',str(a.warm_stride)]
    if a.paged_storage:sys.argv+=['--paged-storage',str(a.paged_storage)]
    shoulder.main()
    packet=a.out/'dirichlet-001';meta,rim=read_rim(a.source,packet,tr,4096)
    if not(meta['solver_success'] and meta['rms']<=a.tol and meta['parent']==sm['raw_sha256'] and meta['fixed']
           and meta['peak']==sm['peak'] and meta['turn_caps']==sm['turn_caps'] and meta['meridian_length']==sm['meridian_length']
           and meta['specification_sha256']==fs and digest(packet/'state.npz')==meta['raw_sha256']
           and digest(packet/'physical.npz')==meta['quintic_sha256'] and np.array_equal(meta['imposed_height'],H)):
        raise ValueError('New physical shoulder has changed fixed data or missed its actual free height')
    S=np.array(meta['physical_slope']);s2=np.array(meta['physical_second'])
    actual=S[1:]-tr['slope'][1:];remainder=S[1:]-modelS;previous=maximum(old_actual)
    joint=measure(tr,rim)
    joint.update(field=fs,raw=meta['raw_sha256'],physical=meta['quintic_sha256'],metric=metric,
                 source_shoulder=sm['raw_sha256'],source_jacobian=digest(a.seed_jet),fraction=row['fraction'],
                 G=meta['axis_support_gap'],q=meta['actual_primary'],rms=meta['rms'],bc=meta['normalized_bc'],
                 native_anchor=digest(a.native_anchor_field),native_boundary=digest(a.boundary),
                 actual_U_minus_anchor=anchor_U_difference,new_deep_endpoint_evaluated=False,
                 original_annular_max=maximum(F),original_annular_domain=float(domain),original_mixed_rows=maximum(mixed),
                 old_nonconstant_slope_max=previous,nonconstant_slope_max=maximum(actual),strict_mode_descent=bool(maximum(actual)<previous),
                 physical_shoulder_slope_model_remainder=maximum(remainder),slope_gap_fourier=(S-tr['slope']).tolist(),
                 second_gap_fourier=(s2-tr['second']).tolist(),scope='Both actual nonlinear fields at a freely determined height; the native reference remains the signed inner affine anchor.')
    jp=a.out/'mixed-physical-joint.json';write(jp,joint)
    print('MIXED_ACTUAL_PHYSICAL_JOINT',json.dumps(joint),flush=True)
    if a.factor_work and joint['strict_mode_descent']:
        one_sided(a.source,packet,tr,jp,a.out/'tangent',a.factor_work)


if __name__=='__main__':
    main()
