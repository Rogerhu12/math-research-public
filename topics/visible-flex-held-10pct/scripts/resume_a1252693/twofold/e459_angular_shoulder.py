"""Solve the entire higher-order physical shoulder and its angular Schur equations at a frozen q151 metric."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

import numpy as np

from physical_port import audit,install,regular_joint
from shoulder_dirichlet import R,W,attach,digest,physical_jets,read_tail,solve,write
from shoulder_rim import read_rim,measure


def read(path):
    return json.loads(path.read_text())


def bits(a):
    return np.asarray(a,dtype='<f8').tobytes()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('source','seed','annulus','tail','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--allow-affine-end',action='store_true')
    p.add_argument('--radial-value-replay',type=Path,help='Original refined annulus all-row replay for a physical value-only shoulder solve')
    p.add_argument('--tol',type=float,default=2e-8);p.add_argument('--max-nodes',type=int,default=4000)
    p.add_argument('--warm-stride',type=int,default=3)
    p.add_argument('--factor-work',type=Path,help='Compute the complete physical height Jacobian and closed angular Newton direction')
    p.add_argument('--paged-storage',type=Path)
    p.add_argument('--pending',type=Path,help='An interrupted original-equation iterate produced for exactly this seed, order, field and physical height')
    p.add_argument('--full-spatial-audit',action='store_true')
    p.add_argument('--fractions',default='.25,.5,1')
    a=p.parse_args()
    rr=read(a.annulus/'final.json');field=a.annulus/rr['field'];geom=a.annulus/rr['geometry'];seed=read(a.seed/'summary.json')
    if a.radial_value_replay:
        rv=read(a.radial_value_replay)
        assert a.factor_work is None and a.tail.resolve()==field.resolve() and a.allow_affine_end
        assert rv['root_file']==digest(a.annulus/'final.json') and rv['field']==digest(field)==rr['field_sha256']
        assert rv['metric']==rr['metric'] and rv['original_physical_residual']<2e-9 and rv['original_D']>0
        assert rv['level']==rr['levels_radial'] and rv['order']==rr['theta_modes'] and rv['original_rows']==rr['unforced_original_physical_rows']
        with np.load(field) as z:
            H=z['Hphysical'];m=len(H)
            assert rr['peak_hex']==float(seed['peak']).hex() and rr['turn_caps_hex']==[float(v).hex() for v in seed['turn_caps']]
            assert digest(a.seed/'state.npz')==rr['source_shoulder']
            tail=dict(physical_H=H,slope=z['slope'],second=z['second'],angles=2*np.arange(1,m+1),field=np.array(digest(field)),
                      metric=z['geometry'],verified_deep=False)
        assert m==rv['order'] and all(hashlib.sha256(bits(tail[key])).hexdigest()==rv[tag] for key,tag in
                [('physical_H','actual_outer_H'),('slope','actual_outer_slope'),('second','actual_outer_second')])
    else:
        tail=read_tail(a.tail,allow_linear=a.allow_affine_end);H=tail['physical_H'];m=len(H)
    old=seed['modes']
    fractions=[float(v) for v in a.fractions.split(',')]
    if not (32<=old<=m<=48 and 1<=a.warm_stride and all(0<f<=1 for f in fractions)):
        raise ValueError('Unsupported order, warm mesh, or angular step fractions')
    if not (rr in read(a.annulus/'history.json') and rr['accepted'] and (rr['theta_modes'] if a.radial_value_replay else rr['modes'])==m
            and digest(field)==rr['field_sha256']==tail['field'].item() and tail['metric'].item()==rr['metric']==rr['fixed_full_geometry']
            and seed['fixed'] and seed['solver_success'] and seed['annular_metric']==rr['metric']
            and seed['raw_sha256']==digest(a.seed/'state.npz') and seed['quintic_sha256']==digest(a.seed/'physical.npz')
            and rr['original_node_mid_boundary_residual']<3e-9 and seed['terminal_kind']=='prescribed-physical-Dirichlet-height'):
        raise ValueError('The angular lift needs a verified common metric, actual angular ring and complete physical seed')
    g=read(geom)
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'geometry'))
    from affine_macro_model import metric_key,specification
    with np.load(field) as z:
        check_metric=metric_key(g) if 'macro_affine' in g else metric_key(g['geometry'])
        if check_metric!=rr['metric'] or ('macro_affine' in g and g!=specification(g['log_bernstein'],z['coefficients'])):
            raise ValueError('The original angular field is not on the stated complete physical metric')
        if not (bits(H)==bits(z['Hphysical']) and bits(z['slope'])==bits(tail['slope'])
                and bits(z['second'])==bits(tail['second']) and z['R']==R and z['W']==W
                and [float(v).hex() for v in H]==rr['target_height_hex']):
            raise ValueError('Angular field and its differentiated physical boundary differ')
    pr=rr.get('rim',{});have_peak=pr.get('fixed_peak_hex');have_caps=pr.get('fixed_turn_caps_hex')
    if have_peak is not None and have_peak!=float(seed['peak']).hex():raise ValueError('Changing frozen peak')
    if have_caps is not None and have_caps!=[float(v).hex() for v in seed['turn_caps']]:raise ValueError('Changing frozen turning bounds')
    a.out.mkdir(parents=True,exist_ok=False);install(a.out/'regular-port-48.json')
    native_warm=solve.warm
    checkpoint_source=hashlib.sha256((seed['raw_sha256']+digest(field)+digest(a.tail)+str(m)).encode()+bits(H)).hexdigest()
    def warm(cls,port,obj,parent):
        if a.pending:
            with np.load(a.pending) as z:
                if z['source'].item()!=checkpoint_source or z['tolerance'].item()!=a.tol:raise ValueError('Different angular solve checkpoint')
                x,y,pars=z['x'],z['y'],z['p']
            if y.shape!=(3*m+1,len(x)) or pars.shape!=(m,) or x[0]!=0 or x[-1]!=1 or not np.all(np.diff(x)>0):
                raise ValueError('Incomplete original angular state')
            return x,y,pars
        x,y,pars=native_warm(cls,port,obj,parent)
        flow=obj.flow(pars[0]);s=obj.chart(x,pars[0])[0]
        breaks=np.r_[flow.breaks,flow.spline.x*flow.end,.75*flow.end,.04]
        pins=[int(np.argmin(abs(s-v))) for v in breaks]
        keep=np.unique(np.r_[np.arange(0,len(x),a.warm_stride),len(x)-1,pins])
        x=x[keep];y=y[:,keep]
        z=np.clip((x-.8)/.2,0.,1.);blend=z**3*(10+z*(-15+6*z))
        y[obj.iz:]+=(-H/obj.q-y[obj.iz:,-1])[:,None]*blend
        return x,y,pars
    solve.warm=warm
    native_setup=solve.setup
    if not a.full_spatial_audit:
        def finite(obj,physical,angular):
            fl=obj.flow(physical.p[0]);obj.initial(physical.p);N=max(512,16*obj.M);basis=fl.basis(N);err=0.
            for sj in np.linspace(0,fl.end,17):
                s=np.array([sj]);_,ys,yt,_,_,_=audit.jets(obj,fl,physical,s,np.zeros(1),N,basis)
                r=fl.profile(s)[0][0]
                err=max(err,float(np.max(abs(np.array([(ys*ys).sum(axis=2)-1,(ys*yt).sum(axis=2)/r,(yt*yt).sum(axis=2)/r**2-1])))))
            return dict(angular=N,radial=17,max_metric_component_sampled=err,scope='Independent finite Cartesian readback; the complete original BVP and boundary conditions are judged separately.')
        def setup(source):
            original,cls=native_setup(source);original.audit=finite;return original,cls
        solve.setup=setup
    if a.paged_storage:
        import paged_collocation
        native_solve=solve.solve_bvp
        def paged(fun,bc,x,y,p,**opts):
            undo=paged_collocation.install(a.paged_storage,a.out/'pending.npz',checkpoint_source,a.tol,one_factor_at_a_time=True)
            def block(s,u,control):
                return np.column_stack([fun(s[k:k+12],u[:,k:k+12],control) for k in range(0,len(s),12)])
            try:return native_solve(block,bc,x,y,p,**opts)
            finally:undo()
        solve.solve_bvp=paged
    packet=a.out/'dirichlet-001'
    opts=SimpleNamespace(source=a.source,out=packet,fixed=True,freeze=a.seed,restart=a.seed,q=seed['requested_q'],
                         modes=m,turn_caps=seed['turn_caps'],linear_peak=seed['peak'],tol=a.tol,max_nodes=a.max_nodes)
    obj,phy,meta=solve.run(opts,regular_joint.provider,lambda o:attach(o,H))
    sl,ss=physical_jets(obj,phy)
    error=float(np.max(abs(np.asarray(meta['H'])-H)))
    if not (meta['parent']==seed['raw_sha256'] and meta['modes']==m and meta['peak']==seed['peak'] and meta['turn_caps']==seed['turn_caps']
            and meta['meridian_length']==seed['meridian_length'] and error<=max(1e-14,.01*a.tol*max(obj.bcweights))):
        raise ValueError('The complete angular lift changed a frozen datum or missed its actual height')
    meta.update(terminal_kind='prescribed-physical-Dirichlet-height',shoulder_only=True,imposed_height=H.tolist(),
                physical_height_error=error,physical_slope=sl.tolist(),physical_second=ss.tolist(),annular_metric=rr['metric'],
                specification_sha256=digest(a.tail),verified_deep_reference=tail['verified_deep'],angular_source_field=digest(field),
                angular_geometry_file=digest(geom),scope='Full physical angular-order Dirichlet shoulder on the frozen meridian.')
    write(packet/'summary.json',meta)
    _,rim=read_rim(a.source.resolve(),packet,tail,4096);ret=measure(tail,rim)
    ret.update(field=digest(field),raw=meta['raw_sha256'],physical=meta['quintic_sha256'],metric=rr['metric'],order=m,
               G=meta['axis_support_gap'],old_seed_order=old,physical_outer_dn=digest(a.tail),deep_at_current_U=tail['verified_deep'],
               actual_slope_coefficients=(sl-tail['slope']).tolist(),actual_second_coefficients=(ss-tail['second']).tolist())
    if a.radial_value_replay:
        ret['annular_value_field']=ret.pop('physical_outer_dn')
        ret['annular_unit_replay']=digest(a.radial_value_replay)
        ret['annular_native_at_new_U_pending']=True
    write(a.out/'angular-joint.json',ret)
    if not a.factor_work:return
    tangent=a.out/'tangent'
    cmd=[sys.executable,'-u',str(Path(__file__).with_name('shoulder_dn_jac.py')),'--source',str(a.source),
         '--packet',str(packet),'--tail',str(a.tail),'--out',str(tangent),'--workspace',str(a.factor_work),'--stream-boundary']
    if not tail['verified_deep']:cmd.append('--allow-linear-end')
    subprocess.run(cmd,check=True)
    tj=tangent/'shoulder-dn.npz';rec=read(tj.with_suffix('.json'))
    if digest(tj)!=rec['packet'] or rec['tangent_backward']>=2e-12:raise ArithmeticError('Complete physical angular Jacobian failed')
    with np.load(tj) as z:
        if not (z['J'].shape==(3*m+2,m) and bits(z['H'])==bits(H) and z['shoulder']==meta['raw_sha256']
                and z['physical']==meta['quintic_sha256'] and z['annular_metric']==rr['metric']):raise ValueError('Different angular shoulder derivative')
        jac=z['J']-tail['J'];gap=z['value']-tail['value'];dx=np.linalg.solve(jac[:m],-gap[:m]);gradG=z['support_gap_height_jacobian']
    err=float(np.max(abs(jac[:m]@dx+gap[:m])))
    if not (np.isfinite(dx).all() and err<5e-10):raise ArithmeticError('The full-order Schur solve missed its finite equations')
    targets=[]
    for i,f in enumerate(fractions):
        q=H+f*dx
        target=dict(metric=rr['metric'],target_height_hex=[float(v).hex() for v in q],fixed_peak_hex=float(meta['peak']).hex(),
                    fixed_turn_caps_hex=[float(v).hex() for v in meta['turn_caps']],fraction=f,
                    source_shoulder=meta['raw_sha256'],source_shoulder_tangent=digest(tj),source_tail=digest(a.tail),
                    current_deep_verified=tail['verified_deep'],scope='Finite angular predictor; all lower and added heights remain unknowns in the next full physical solve.')
        write(a.out/f'target-{i:03d}.json',target);targets.append(dict(fraction=f,maximum_height_step=float(max(abs(q-H))),
             predicted_mean_slope=float(gap[2*m]+f*jac[2*m]@dx),predicted_mean_second=float(gap[2*m+1]+f*jac[2*m+1]@dx),
             predicted_G=float(meta['axis_support_gap']+f*gradG@dx)))
    write(a.out/'angular-schur.json',dict(order=m,residual=err,singular_values=np.linalg.svd(jac[:m],compute_uv=False).tolist(),targets=targets,
          original_rows=int(rec['rows']),actual_shoulder=meta['raw_sha256'],
          actual_outer=digest(a.tail),deep_at_current_U=tail['verified_deep'],scope='A numerical Newton direction; the next two actual roots and fresh microscopic return remain to be evaluated.'))


if __name__=='__main__':
    main()
