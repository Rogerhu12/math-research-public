"""Public finite-step solve and independent continuous test on the final material chart."""
import argparse,hashlib,json,time
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import labels as original_labels
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_two_true_hard_wings_and_one_calibrated_core_metric import World,source_descriptor
from r935_compact_angular_material_displacements_on_the_r937_core import controls
from r935_true_core_Gram_and_complete_closed_shell_observations import Observations
from r935_fixed_determinant_angular_disk_centers import choose,FrozenTarget
from r935_postregistered_shell_and_clamped_spatial_jets import Shell,snapshot,globals_at,bound
from r935_true_point_polar_correction_and_full_step_gram_bounds import (
    Grid,choose_centers,bundle,conditioned_widths,damped,evaluate)
from r935_outward_registered_cartesian_shape_and_complete_sphere import verify

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def label(x):return tuple(x[:-1])+(tuple(x[-1]),)


def base_world(book,cfg,source):
    if source:
        desc=source['last']['d'];fixed=source['frozen'];sel=fixed.get('material_disk_selection')
        origin={k:v for k,v in fixed.items() if k!='material_disk_selection'}
        F=World(book,origin);F.prepared();frozen=FrozenTarget(F,sel) if sel else F
    else:
        rule=cfg['base_rule'];names=original_labels(0,1)
        desc=source_descriptor(names,np.zeros(len(names)),np.zeros(len(controls(rule))),rule)
        F=World(book,desc);F.prepared()
        t=np.unique(np.r_[F.density_data()['cuts'],np.linspace(0,1,cfg['disk_radial_nodes'])])
        p=2*np.pi*np.arange(cfg['disk_angles'])/cfg['disk_angles']
        frozen=FrozenTarget(F,choose(F,t,p))
    return World(book,desc,frozen)


def geometric(S,obs,P):
    result=[]
    keys=['chi','diameter','continuous_diameter_upper','held_lower','grip','radius','correction_displacement',
          'antipodal_PL_lower','antipodal_actual_PL_distance','both_ordered_balls','curvature_radius_product',
          'sufficient_radius','conservative_ball_witnesses','conservative_curvature_product','welded_six_peak',
          'hard_norm','maximum_physical_violation']
    for o in obs:
        phases=[]
        for beta in P:
            z=snapshot(S,o.y,o.p,beta,o.order)
            phases.append({key:z[key] for key in keys})
        result.append(dict(grid=o.id,phases=phases,max_violation=max(z['maximum_physical_violation'] for z in phases),
                           max_seam=max(z['welded_six_peak'] for z in phases)))
    return result


def better(after,before):
    peak=lambda z:max(v['eta'] for v in z)
    rms=lambda z:max(v['linewidth'] for v in z)
    a,b=peak(after),peak(before)
    return a<b-1e-12 or (a<=b+1e-12 and rms(after)<rms(before)-1e-12)


def physical_ok(after,before):
    return all(x['max_violation']<=max(1e-10,y['max_violation'])+1e-10 and
               x['max_seam']<=max(1e-8,y['max_seam'])+1e-10 for x,y in zip(after,before,strict=True))


def run(cfg,source=None):
    out=Path(cfg['output']);out.mkdir(exist_ok=True,parents=True)
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);begin=time.monotonic()
    st=dict(method='registered spatial finite increment with exact upper and sufficient lower Gram bounds',
            input_kind='independent fixed seed' if source is None else 'actual serialized R935 fixed target and final shape',
            stages=[],operators=[],trials=[],accepted=[],continuous={},last=None,frames=[],
            exact_isometry_established=False,whole_continuous_tolerance=False)
    def save():put(out/'summary.json',st)
    def record(key,x):st[key].append(x);save()
    coeff={};S=None;obs=None;P=None
    try:
        W=base_world(book,cfg,source)
        st.update(frozen=W.frozen.desc,frozen_sha256=sha(raw(W.frozen.desc)),base=W.desc);save()
        for level,lev in enumerate(cfg['levels']):
            obs=[Observations(book,lev,k) for k in (False,True)]
            P=np.linspace(0.,np.pi,lev['phase_count']).tolist()
            global_modes=globals_at(*lev['global_modes'])
            S=Shell(W,list(coeff),list(coeff.values()))
            for iteration in range(lev['iterations']+1):
                if time.monotonic()-begin>cfg['seconds']:raise Budget('new full fixed-target fit')
                grid=[Grid(S,o,P) for o in obs];initial=[g.report() for g in grid]
                geometry=geometric(S,obs,P)
                peak=max(r['eta'] for r in initial)
                st['last']=dict(level=level,iteration=iteration,labels=S.labels,coeff=S.coeff.tolist(),
                                actual=initial,geometry=geometry);save()
                if peak<=lev['goal'] or iteration==lev['iterations']:break
                patches,polar,origins=choose_centers(grid,lev['polar_points'],lev['width_y'],lev['width_phi'])
                active=list(dict.fromkeys([*global_modes,*[l for l,v in coeff.items() if v],*patches]))
                idx={l:i for i,l in enumerate(active)};local=np.zeros(len(active))
                for l,v in zip(patches,polar,strict=True):local[idx[l]]+=v
                B=np.concatenate([g.B for g in grid]);blocks=[g.collect(active) for g in grid]
                U=np.concatenate(blocks);nominal=np.array([lev['cartesian_width'] if l[0]=='global'
                    else lev['local_width'] for l in active])
                w=conditioned_widths(U,nominal,lev['single_tangent_width'])
                least,singular,J,r=damped(B,U,w)
                np.savez_compressed(out/('jacobian-%d-%d.npz'%(level,iteration)),J=J,rows=r,
                                    spectrum=singular,widths=w)
                checks=[]
                for seed in cfg['direction_seeds']:
                    d=np.random.default_rng(seed).normal(size=len(w));d*=w/max(1.,np.linalg.norm(d))
                    eps=cfg['signed_step'];pq=[]
                    for sign in (1,-1):
                        now=dict(coeff)
                        for l,val in zip(active,d,strict=True):now[l]=now.get(l,0.)+sign*eps*val
                        V=Shell(W,list(now),list(now.values()));arr=[]
                        for o in obs:
                            g=Grid(V,o,P);m=g.B@g.B.swapaxes(1,2)
                            arr.append(np.stack((m[:,0,0]-1.,np.sqrt(2.)*m[:,0,1],m[:,1,1]-1.),axis=1).ravel())
                        pq.append(np.concatenate(arr))
                    actual=(pq[0]-pq[1])/(2*eps);delta=actual-J@d
                    checks.append(dict(seed=seed,h=eps,relative=float(np.linalg.norm(delta)/max(1.,np.linalg.norm(actual))),
                                       peak=float(np.max(abs(delta)))))
                if max(z['relative'] for z in checks)>cfg['direction_tolerance']:
                    record('operators',dict(level=level,iteration=iteration,checks=checks,valid=False,
                                            spectrum=singular.tolist(),shape=J.shape));break
                deadline=min(begin+cfg['seconds'],time.monotonic()+lev['subproblem_seconds'])
                preds,history=bundle(B,U,w,lev['cut_iterations'],lev['cuts_per_sign'],
                                     lev['cut_tolerance'],lambda:time.monotonic()>deadline)
                preds.extend([(least,'damped-all-rows'),(local,'polar-point-jets')])
                baseq=np.array([coeff.get(l,0.) for l in active])
                record('operators',dict(level=level,iteration=iteration,shape=J.shape,spectrum=singular.tolist(),
                    signed=checks,origins=origins,every_spatial_column=active,convex_cut_history=history))
                options=[]
                for v,method in preds:
                    if not np.any(v):continue
                    for f in cfg['fractions']:
                        dx=v*f;truth=[g.report(g.B+np.einsum('nijk,k->nij',b,dx,optimize=True))
                                      for g,b in zip(grid,blocks,strict=True)]
                        if better(truth,initial):options.append((max(q['eta'] for q in truth),
                            max(q['linewidth'] for q in truth),method,f,dx,truth))
                options.sort(key=lambda z:z[:2]);accepted=False
                for _,__,method,f,dx,predicted in options[:cfg['max_physical_trials']]:
                    x=baseq+dx;T=Shell(W,active,x)
                    actual=[Grid(T,o,P).report() for o in obs]
                    try:
                        go=geometric(T,obs,P)
                        take=better(actual,initial) and physical_ok(go,geometry)
                    except FAIL as ex:go=dict(error=str(ex));take=False
                    record('trials',dict(level=level,iteration=iteration,method=method,fraction=f,
                        coefficient=x.tolist(),predicted=predicted,actual=actual,whole_geometry=go,accepted=take))
                    if take:
                        coeff=dict(zip(active,x,strict=True));S=T
                        record('accepted',dict(level=level,iteration=iteration,method=method,
                                               labels=active,coeff=x.tolist(),actual=actual))
                        accepted=True;break
                if not accepted:break
            hold=Observations(book,dict(lev,ind=lev['holdout']),True)
            extra=np.linspace(0.,np.pi,lev['phase_count']*2-1).tolist()
            tests=[(o,P) for o in obs]+[(hold,extra)]
            end=[];geo=[]
            for j,(o,pb) in enumerate(tests):
                gr=Grid(S,o,pb);end.append(gr.report());geo.extend(geometric(S,[o],pb))
                np.savez_compressed(out/('complete-Gram-%d-%d.npz'%(level,j)),y=gr.y,alpha=gr.p,
                    actual=gr.actual@gr.actual.swapaxes(1,2),fixed=gr.L@gr.L.swapaxes(1,2),
                    target_whitened=gr.B@gr.B.swapaxes(1,2),phase_columns=np.asarray(gr.phase_columns),
                    phases=np.asarray(pb),normalized_tangent=gr.B)
            if (all(g['max_violation']<=1e-10 and g['max_seam']<1e-8 for g in geo)
                    and max(z['eta'] for z in end)<=lev['goal']):
                key=sha(raw([S.tag(),lev['goal']]))
                integral=st['continuous'].setdefault(key,{})
                ans=verify(S,integral,save,Q(str(lev['goal'])),cfg['directed_cells'])
                st['whole_continuous_tolerance']=ans['whole_tolerance'];integral.update(ans);save()
            record('stages',dict(level=level,goal=lev['goal'],true_all_Gram=end,geometry=geo,
                                 validation_grid=hold.id,holdout_used_in_cutting_plane=False,
                                 labels=S.labels,coeff=S.coeff.tolist(),target=st['frozen_sha256']))
            st['last']=dict(level=level,labels=S.labels,coeff=S.coeff.tolist(),actual=end,geometry=geo)
            st['frames']=write_meshes(S,obs[-1],P,out,snapshot);save()
            print('stage',level,'peak',[v['eta'] for v in end],'geometry',[g['max_violation'] for g in geo],
                  'accepted',len(st['accepted']),flush=True)
        st['status']='completed the specified independent spatial levels'
    except Budget as e:st['status']='public execution budget at '+str(e)
    except FAIL as e:st['status']='unresolved actual material operand: '+str(e)
    finally:
        st['work_ns']=dict(book.work);st['calls']=dict(book.calls);st['reuse']=dict(book.reuse)
        st['elapsed_seconds']=time.monotonic()-begin;save()
        print(st['status'],'artifact summary',hashlib.sha256((out/'summary.json').read_bytes()).hexdigest(),flush=True)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True)
    ap.add_argument('--r935-result',type=Path);args=ap.parse_args()
    run(json.loads(args.config.read_bytes()),json.loads(args.r935_result.read_bytes()) if args.r935_result else None)


if __name__=='__main__':main()
