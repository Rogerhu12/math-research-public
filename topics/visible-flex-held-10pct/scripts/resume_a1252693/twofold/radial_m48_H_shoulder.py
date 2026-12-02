"""Solve the complete frozen shoulder independently at the signed new M48 H; compare only after both returns."""
import argparse, shutil, sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.integrate import _bvp
from physical_port import audit,install_recorded,regular_joint
from shoulder_dirichlet import attach,physical_jets,solve
from shoulder_rim import read_rim,measure
import paged_collocation
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'geometry'))
from radial_m48_H_return import target,sha,read,put,peak,word

def shoulder(a):
    t,d,H=target(a.design);seed=a.seed/'dirichlet-001';meta=read(seed/'summary.json');old=read(a.seed/'angular-joint.json')
    assert sha(a.seed/'angular-joint.json')=='207d70fa30ef4d34a7b4848225716d09e1ce115f83fe80749887781fd8bb3bc6'
    assert sha(seed/'summary.json')=='5bd254a14f171588b1d71f07ab21f204ed15413b37a6a66af8679778a29782c0'
    assert meta['raw_sha256']==sha(seed/'state.npz')==t['parent_shoulder']==old['raw']
    assert meta['quintic_sha256']==sha(seed/'physical.npz')==old['physical']==d['physical_shoulder']
    assert meta['solver_success'] and meta['fixed'] and meta['modes']==48 and meta['annular_metric']==t['metric'] and meta['angular_source_field']==t['parent_field']
    assert meta['peak'].hex()==t['fixed_peak_hex'] and [q.hex() for q in meta['turn_caps']]==t['fixed_turn_caps_hex']
    assert meta['axis_support_gap']==t['parent_support'] and word(H)==word(np.array(meta['imposed_height'])+.125*np.array(d['proposal']))
    a.out.mkdir(parents=True,exist_ok=False);port=a.out/'regular-port-48.json';shutil.copyfile(a.seed/port.name,port);install_recorded(port,meta['port_file_sha256'])
    def warm(cls,port,obj,prev):
        assert prev.resolve()==seed.resolve() and obj.fixed and obj.M==48
        with np.load(seed/'state.npz') as z:x,y,p=z['x'],z['y'],z['p'];scale=z['pscale']
        assert word(scale)==word(obj.pscale) and np.all(np.diff(x)>0) and x[0]==0 and x[-1]==1
        u=np.clip((x-.8)/.2,0.,1.);w=u**3*(10+u*(-15+6*u));y[obj.iz:]+=(-H/obj.q-y[obj.iz:,-1])[:,None]*w
        return x,y,p
    solve.warm=warm
    native=solve.solve_bvp
    def paged(fun,bc,x,y,p,**opts):
        def blocked(s,y,p):return np.column_stack([fun(s[i:i+12],y[:,i:i+12],p) for i in range(0,len(s),12)])
        if a.preflight:
            res,_,_,_=_bvp.collocation_fun(blocked,y,p,x,np.diff(x));b=bc(y[:,0],y[:,-1],p)
            assert res.size+b.size==y.size+p.size and np.isfinite(res).all() and np.isfinite(b).all()
            put(a.out/'start.json',dict(target=sha(a.design/'target.json'),true_seed=sha(seed/'state.npz'),H=word(H),
                 rows=res.size+b.size,collocation=peak(res),boundary=peak(b),all_collocation_words=word(res),all_boundary_words=word(b)))
            raise SystemExit(0)
        undo=paged_collocation.install(a.work,a.out/'pending.npz',sha(a.design/'target.json'),2e-8,one_factor_at_a_time=True)
        try:return native(blocked,bc,x,y,p,**opts)
        finally:undo()
    solve.solve_bvp=paged
    setup0=solve.setup
    def setup(source):
        lib,cls=setup0(source)
        def finite(obj,physical,angular):
            f=obj.flow(physical.p[0]);obj.initial(physical.p);n=768;basis=f.basis(n);err=0.
            for si in np.linspace(0,f.end,33):
                s=np.array([si]);_,ys,yt,_,_,_=audit.jets(obj,f,physical,s,np.zeros(1),n,basis)
                r=f.profile(s)[0][0];err=max(err,peak(np.array([(ys*ys).sum(axis=2)-1,(ys*yt).sum(axis=2)/r,(yt*yt).sum(axis=2)/r**2-1])))
            return dict(angles=n,radii=33,metric_components_sampled=err)
        lib.audit=finite;return lib,cls
    solve.setup=setup
    packet=a.out/'dirichlet-001';opts=SimpleNamespace(source=a.source,out=packet,fixed=True,freeze=seed,restart=seed,
        q=meta['requested_q'],modes=48,turn_caps=meta['turn_caps'],linear_peak=meta['peak'],tol=2e-8,max_nodes=4000)
    obj,physical,fresh=solve.run(opts,regular_joint.provider,lambda o:attach(o,H));sl,ss=physical_jets(obj,physical)
    assert fresh['solver_success'] and fresh['fixed'] and fresh['peak']==meta['peak'] and fresh['turn_caps']==meta['turn_caps'] and fresh['meridian_length']==meta['meridian_length']
    assert fresh['parent']==t['parent_shoulder'] and fresh['rms']<=2e-8 and fresh['normalized_bc']<=2e-10
    assert fresh['raw_sha256']==sha(packet/'state.npz') and fresh['quintic_sha256']==sha(packet/'physical.npz')
    with np.load(packet/'state.npz') as z:x,y,p=z['x'],z['y'],z['p']
    def fun(s,u,p):return np.column_stack([obj.fun(s[i:i+12],u[:,i:i+12],p) for i in range(0,len(s),12)])
    res,ym,_,_=_bvp.collocation_fun(fun,y,p,x,np.diff(x));bc=obj.bc(y[:,0],y[:,-1],p)
    rr=peak(res);bb=peak(bc)
    assert res.size+bc.size==y.size+p.size and rr<2e-8 and bb<=2e-10 and peak(np.asarray(fresh['H'])-H)<=max(1e-14,2e-10*max(obj.bcweights))
    fresh.update(terminal_kind='prescribed-physical-Dirichlet-height',shoulder_only=True,imposed_height=H.tolist(),physical_slope=sl.tolist(),
        physical_second=ss.tolist(),annular_metric=t['metric'],height_target=sha(a.design/'target.json'),physical_height_error=peak(np.asarray(fresh['H'])-H),
        original_equations=res.size+bc.size,original_collocation=rr,original_boundary=bb,original_collocation_words=word(res),original_boundary_words=word(bc))
    put(packet/'summary.json',fresh);put(a.out/'returned.json',dict(target=sha(a.design/'target.json'),summary=sha(packet/'summary.json'),raw=fresh['raw_sha256'],
        physical=fresh['quintic_sha256'],G=fresh['axis_support_gap'],G_floor=t['support_floor'],meets_support=fresh['axis_support_gap']>=t['support_floor'],height=word(H)))

def joint(a):
    t,d,H=target(a.design);n=read(a.ring/'returned.json');s=read(a.seed/'returned.json');f=read(a.ring/'unforced/final.json')
    assert s['target']==n['target']==f['target']==sha(a.design/'target.json') and s['summary']==sha(a.seed/'dirichlet-001/summary.json')
    assert sha(a.ring/'unforced/final.json')==n['unforced'] and sha(a.ring/'all-angle-regular.json')==n['regular']
    field=a.ring/'unforced'/f['field'];assert sha(field)==f['field_sha256']==n['field'] and f['all_original_rows']==910442 and f['original_node_mid_boundary_residual']<2e-9
    with np.load(field) as z:
        tail=dict(field=np.array(sha(field)),metric=z['geometry'],physical_H=z['Hphysical'],angles=np.arange(2,97,2),slope=z['slope'],second=z['second'])
    assert word(tail['physical_H'])==word(H)==s['height']
    packet=a.seed/'dirichlet-001';assert s['raw']==sha(packet/'state.npz') and s['physical']==sha(packet/'physical.npz')
    meta,rim=read_rim(a.source.resolve(),packet,tail,4096);actual=measure(tail,rim)
    b1=np.asarray(meta['physical_slope'])-tail['slope'];b2=np.asarray(meta['physical_second'])-tail['second'];assert len(b1)==len(b2)==49
    actual.update(target=n['target'],field=sha(field),true_shoulder=s,metric=t['metric'],fixed_height_hex=t['target_height_hex'],U=n['actual_U'],
         all_slope=b1.tolist(),all_second=b2.tolist(),old_measured_slope=d['initial_slope']['sample'],old_measured_second=d['initial_second']['sample'],
         meets_smaller_measured_seam=actual['slope_gap']<d['initial_slope']['sample'] and actual['second_gap']<d['initial_second']['sample'],
         requires_new_nonlinear_native_at_U=True)
    a.out.mkdir(exist_ok=False,parents=True);put(a.out/'joint.json',actual)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('stage',choices=('shoulder','joint'))
    for n in ('design','seed','source','out'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--preflight',action='store_true');p.add_argument('--ring',type=Path);p.add_argument('--work',type=Path);a=p.parse_args();(shoulder if a.stage=='shoulder' else joint)(a)
