"""Fit every active coefficient of a nested periodic cubic spatial model on the circumference-protected material."""
import argparse,json,time
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from r885_complete_named_scientific_operands import aid,sha,raw,put
from r935_circumference_protected_reference_on_the_true_open_wings import fixed_pair
from r935_full_shape_and_material_search_on_the_circumference_reference import Added,geometric,physical_ok,criteria,improve
from r935_positive_local_material_surgery_at_observed_metric_peaks import Registered
from r935_postregistered_shell_and_clamped_spatial_jets import Shell,snapshot
from r935_true_point_polar_correction_and_full_step_gram_bounds import Grid
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_true_core_Gram_and_complete_closed_shell_observations import Observations
from r935_whole_core_sparse_cartesian_spline_differential import Basis,Surface,Differential

FAIL=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def schedule(book,level,which,cfg,basis):
    field=Observations(book,dict(level,ind=level['holdout']) if which==2 else level,which!=0)
    # Distinct deterministic quadratures in every nonuniform basis span. The third remains outside the optimization.
    off=(.22,.63,.43)[which]
    add=basis.breaks[:-1]+off*np.diff(basis.breaks)
    field.y=np.unique(np.r_[field.y,add,cfg['previous_ys'] if which==0 else []])
    step=np.diff(field.y);field.wy=np.r_[step[0],step[:-1]+step[1:],step[-1]]/2
    field.id=['full tensor spatial model',which,field.id,aid(field.y),aid(field.p)]
    return field


def linear_system(grids,surface,basis):
    out=[]
    for g in grids:
        val=surface.orbit(g.y.reshape(g.shape),g.p.reshape(g.shape),0.)['six'].reshape(-1,6,3)
        out.append(Differential(g,val,basis))
    return out


def finite_report(D,co):
    diff=np.stack([m@co for m in D.units],axis=1)
    return D.grid.report(D.grid.B+diff)


def jac_check(grids,diffs,S,basis,seeds,eps):
    result=[]
    for seed in seeds:
        d=np.random.default_rng(seed).normal(size=(basis.size,3));d/=np.linalg.norm(d)
        samples=[]
        for sign in (1,-1):
            shell=Surface(S,basis,sign*eps*d);z=[]
            for g in grids:
                v=Grid(shell,g.observer,g.phases);C=v.B@v.B.swapaxes(1,2)
                z.append(Differential.rows(C))
            samples.append(np.concatenate(z))
        obs=(samples[0]-samples[1])/(2*eps)
        exact=np.concatenate([f.jac@d.T.ravel() for f in diffs])
        result.append(float(np.linalg.norm(obs-exact)/max(1.,np.linalg.norm(obs))))
    return result


def solve_steps(diffs,K,lev,out,j,it):
    # Directional curvatures use the current physical tangent plane and the full normal variation.
    J=sp.vstack([d.jac for d in diffs],format='csr')
    R=sp.vstack([d.physical_bending() for d in diffs],format='csr')
    H=sp.block_diag((R,R,R),format='csr')
    C=[d.grid.B@d.grid.B.swapaxes(1,2) for d in diffs]
    r=np.concatenate([d.rows(c) for d,c in zip(diffs,C,strict=True)])
    P=[np.max(abs(np.linalg.eigvalsh(c)-1),axis=1) for c in C]
    top=max(float(v.max()) for v in P)
    hs=[];rr=[]
    for d in diffs:
        for k in (0,1):
            at=np.flatnonzero(abs(d.curv[:,k])>lev['curvature_warning']*K)
            if not len(at):continue
            hs.append(d.curv_row(k)[at]/K)
            v=d.curv[at,k]
            rr.append(np.sign(v)*np.maximum(0.,abs(v)/K-lev['curvature_target']))
    curvature=sp.vstack(hs,format='csr') if hs else sp.csr_matrix((0,J.shape[1]))
    cr=np.concatenate(rr) if rr else np.array([])
    sp.save_npz(out/('sparse-jacobian-%d-%d.npz'%(j,it)),J)
    np.savez_compressed(out/('linear-residual-%d-%d.npz'%(j,it)),r=r)
    result=[];proposals=[]
    for trade,power in lev['damping']:
        weights=np.concatenate([np.tile(np.sqrt(1.+lev['peak_weight']*(p/max(top,1e-20))**power),3) for p in P])
        Jw=J.multiply(weights[:,None]).tocsr()
        A=sp.vstack((Jw,trade*H,lev['curvature_weight']*curvature),format='csr')
        rhs=np.r_[-r*weights,np.zeros(H.shape[0]),-lev['curvature_weight']*cr]
        norm=np.sqrt(np.asarray(A.multiply(A).sum(axis=0)).ravel())
        inverse=1./np.maximum(norm,lev['column_floor'])
        eq=A.multiply(inverse[None,:]).tocsr()
        v=lsmr(eq,rhs,damp=lev['ridge'],atol=lev['linear_tol'],btol=lev['linear_tol'],maxiter=lev['lsmr_steps'])
        coef=(v[0]*inverse).reshape(3,-1).T
        if not np.isfinite(coef).all():raise ArithmeticError('nonfinite complete spatial step')
        maxmove=float(np.max(np.linalg.norm(coef,axis=1)))
        if maxmove>lev['displacement']:coef*=lev['displacement']/maxmove
        op=dict(hessian_penalty=trade,peak_power=power,flag=int(v[1]),iterations=int(v[2]),
                residual=float(v[3]),normal_residual=float(v[4]),condition=float(v[6]),max_coefficient_before_trust=maxmove)
        result.append(op)
        for step in lev['fractions']:
            c=step*coef
            obs=[finite_report(d,c) for d in diffs]
            proposals.append((criteria(obs),c,dict(hessian_penalty=trade,peak_power=power,scale=step,predicted=obs)))
    return dict(rows=int(J.shape[0]),columns=int(J.shape[1]),nnz=int(J.nnz),moving_curvature_rows=int(curvature.shape[0]),solutions=result),proposals


def restore(S,prior,fixed_hash):
    if prior is None:return S
    if prior['frozen_sha256']!=fixed_hash or sha(raw(prior['frozen']))!=fixed_hash:
        raise ValueError('the completed spatial state belongs to a different frozen tensor')
    for rec in prior['history']:
        if 'maps' in rec:
            if 'names' in rec or not rec['maps']:raise ValueError('ambiguous material map')
            S=Registered(S,rec['maps'])
        else:
            names=[tuple(k[:-1])+(tuple(k[-1]),) for k in rec['names']]
            S=Added(S,names,rec['coeff'])
    return S


def run(cfg,prior):
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    book=PublicRun(cfg['seconds'],cfg['cache_mb'])
    st=dict(initial='specified zero-core R937 reference; one fixed circumference-protected metric',
            stages=[],operators=[],trials=[],accepted=[],whole_qualification=False,exact_isometry_established=False)
    save=lambda:put(out/'summary.json',st)
    try:
        W,F=fixed_pair(book,cfg);S=Shell(W,[],[])
        st.update(frozen=F.desc,frozen_sha256=sha(raw(F.desc)));S=restore(S,prior,st['frozen_sha256'])
        st['parent']=None if prior is None else dict(run=prior['run'],head=prior['head'],artifact=prior['artifact'],
            summary_sha256=prior['summary_sha256'],history=prior['history'],parent_status=prior['status'])
        print('fixed tensor',st['frozen_sha256'],'parent operations',0 if prior is None else len(prior['history']),flush=True);save()
        breaks=set([0.,1.])
        for j,lev in enumerate(cfg['levels']):
            breaks.update(lev['radial_knots']);breaks.update(np.linspace(0.,1.,lev['radial_intervals']+1).tolist())
            b=Basis(sorted(breaks),lev['angular_modes'])
            obs=[schedule(book,lev,k,cfg,b) for k in range(3)]
            phases=np.linspace(0.,np.pi,lev['phases']).tolist();extended=np.linspace(0.,np.pi,2*lev['phases']+1).tolist()
            active=obs[:2]
            for i in range(lev['iterations']):
                gs=[Grid(S,o,phases) for o in active];before=[g.report() for g in gs];bounds=geometric(S,active,phases)
                st['current']=dict(level=j,iteration=i,three_Gram=before,physical=bounds);save()
                print('center',j,i,[(r['eta'],r['location'],r['physical_at_worst']) for r in before],flush=True)
                if criteria(before)[0]<=lev['goal']:break
                D=linear_system(gs,S,b)
                checks=jac_check(gs,D,S,b,cfg['directions'],cfg['signed_step'])
                if not np.isfinite(checks).all() or max(checks)>cfg['jac_tol']:
                    st['operators'].append(dict(level=j,iteration=i,signed=checks,reason='directional verification'));save();break
                K=1./max(p['radius'] for z in bounds for p in z['phases'])
                op,options=solve_steps(D,K,lev,out,j,i)
                st['operators'].append(dict(level=j,iteration=i,signed=checks,curvature_budget=K,**op));save()
                best=None
                for score,c,details in sorted(options,key=lambda q:q[0]):
                    if not improve(details['predicted'],before):continue
                    candidate=Surface(S,b,c)
                    # Re-enter through full spatial jets and complete shell for every promising finite amplitude.
                    try:
                        actual=[Grid(candidate,o,phases).report() for o in active]
                        phys=geometric(candidate,active,phases)
                        yes=improve(actual,before) and physical_ok(phys,bounds)
                        record=dict(level=j,iteration=i,actual=actual,geometry=phys,passed=yes,**details)
                        st['trials'].append(record);save()
                        print('trial',j,i,details['hessian_penalty'],details['scale'],[(a['eta'],a['location']) for a in actual],
                              [(g['max_violation'],g['max_seam'],g['unidentified_vertex_coincidences']) for g in phys],yes,flush=True)
                        if yes:
                            st['accepted'].append(dict(level=j,iteration=i,partition=b.name,coeff=c.tolist()))
                            S=candidate;best=score;save();break
                    except FAIL as err:
                        st['trials'].append(dict(level=j,iteration=i,unresolved=str(err),**details));save()
                if best is None:break
            direct=[];geometry=[]
            for k,(o,phase) in enumerate(((obs[0],phases),(obs[1],phases),(obs[2],extended))):
                g=Grid(S,o,phase);direct.append(g.report());geometry+=geometric(S,[o],phase)
                np.savez_compressed(out/('whole-metrics-%d-%d.npz'%(j,k)),y=g.y,angle=g.p,
                                    spatial=g.actual@g.actual.swapaxes(1,2),M=g.L@g.L.swapaxes(1,2))
            st['stages'].append(dict(level=j,active_dimension=3*b.size,all_Gram=direct,all_physical=geometry,
                                     holdout_selected_steps=False,target_sha=st['frozen_sha256']))
            st['meshes']=write_meshes(S,obs[2],extended,out,snapshot);save()
            print('complete',j,[(r['eta'],r['location']) for r in direct],flush=True)
        st['status']='scheduled finite levels completed'
    except Budget as e:st['status']='public scientific budget at '+str(e)
    except FAIL as e:st['status']='unresolved '+str(e)
    finally:
        st['exclusive_nanoseconds']=dict(book.work);st['fresh_calls']=dict(book.calls);save()
        print(st.get('status','unexpected interruption'),len(st['accepted']),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True)
    ap.add_argument('--prior',type=Path)
    args=ap.parse_args();run(json.loads(args.config.read_bytes()),json.loads(args.prior.read_bytes()) if args.prior else None)
