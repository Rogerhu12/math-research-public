"""A simultaneous true material two-jet Cartesian step from the official registered 69-state."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import r938_normalized_middle_curve_and_two_independent_meridian_bending_planes as world
from r938_joint_macro_ball_and_registered_middle_curve_steps import far_pair,nearest,scores as old_scores,status
from r938_solve_both_middle_lobe_endpoint_moments_on_the_whole_shell import assess as old_assess
from r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers import write,PHASES
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import Grid,Builder,Observed,N,EDGE,END,FLAT,material,dot
MID=world.MID
ID='R938-registered-69-parent-with-702-local-physical-columns-and-geodesic-acceleration-v1'
def assess(g,q,kept=None):
    r=old_assess(g,q) if kept is None else dict(kept);ss=[g.state(q,b) for b in PHASES];D=r['diameter']
    target_d=[(D,r['diameter_pair'])]+[far_pair(s[0]) for s in ss[1:]]
    source=[]
    for _,j,a,b in r['macro']:
        source.extend([(j,0,int(a[1]),a[0],int(a[2])),(0,j,int(b[1]),b[0],int(b[2]))])
    mw=r['middle_witness']
    source.extend([(2,0,mw['registered_quarter_turn_vertex'],mw['quarter_turn'][1]/D,int(mw['quarter_turn'][2])),
                   (0,2,mw['reference_vertex'],mw['reverse'][1]/D,int(mw['reverse'][2]))])
    pool=[]
    for i,j,ind,dist,face in source:
        a=nearest(ss[i][0],ind,ss[j][0],ss[j][1],D,*target_d[j])
        a.update(source_phase=i,target_phase=j,target_triangle=face,target_triangle_distance_ratio=float(dist),
                 actual_ratio=float(min(dist,a['upper'])),source_label=g.label(ind),
                 inward_label=g.label(a['inward']),outward_label=g.label(a['outward']),far_label=g.label(a['far']))
        pool.append(a)
    best=max(pool,key=lambda a:a['actual_ratio']);r['joint_macro']=best
    r['joint_macro_candidates']=pool
    y=g.jets(q)[int(np.flatnonzero(g.s==MID)[0])]
    p,t,v,aa,tv,acc=np.moveaxis(y,-2,0);speed=np.linalg.norm(v,axis=-1)
    if np.min(speed)<=1e-9:raise ArithmeticError('unresolved middle angular derivative')
    n=np.cross(t,v);n/=np.linalg.norm(n,axis=-1)[:,None]
    physical=np.linalg.norm(np.cross(v,acc),axis=-1)/speed**3
    normal=np.sum(n*acc,axis=-1)/speed**2
    E=np.sum(t*t,axis=-1);F=np.sum(t*v,axis=-1)/world.D
    G=speed**2/world.D**2;Gs=2*(np.sum(v*tv,axis=-1)-world.D*world.U)
    terr=np.maximum.reduce((abs(F),abs(G-1),abs(Gs)/world.D**2))
    priority=np.argsort(terr)[-6:].tolist()
    r['registered_circle']=dict(s=world.MID,physical_speed_sample_mean=float(np.mean(speed)),
          retained_angles=priority,true_kappa_range=[float(physical.min()),float(physical.max())],
          geodesic_threshold=abs(world.U/world.D),max_radial=float(np.max(abs(E-1))),
          max_mixed=float(np.max(abs(F))),max_angular=float(np.max(abs(G-1))),
          max_angular_radial_derivative_error=float(np.max(abs(Gs))),
          maximum_normal_curvature_debit=float(.1*D*np.max(abs(normal))))
    ss=g.s;sel=(ss>=EDGE)&(ss<=END-FLAT);s=ss[sel];yy=g.jets(q)[sel]
    _,T,V,Xss,Xsp,_=np.moveaxis(yy,-2,0)
    ds,us,_=material(s);ds=ds[:,None]
    Eprime=2*dot(T,Xss);normaltrans=dot(V,Xss)/ds
    Fprime=(dot(V,Xss)+dot(T,Xsp))/ds
    Gprime=dot(V,Xsp)/ds-us[:,None]
    r['geodesic']={}
    for key,f in [('radial_gram_derivative',Eprime),('angular_acceleration_component',normaltrans),
                  ('mixed_gram_derivative_over_d',Fprime),('half_angular_gram_derivative_over_d',Gprime)]:
        ii=np.unravel_index(np.argmax(abs(f)),f.shape)
        r['geodesic'][key]=dict(s=float(s[ii[0]]),phi=float(g.phi[ii[1]]),signed=float(f[ii]),
                                rms=float(np.sqrt(np.mean(f*f))))
    return r

def merits(rr):
    return [v+.28*sum(np.log1p(w['rms']) for w in r['geodesic'].values())
             for v,r in zip(old_scores(rr),rr)]

def summary(reports):
    return [dict(strain=r['strain'],gram=r['three_gram_sup'],curvature=r['curv'],
         ball=r['ball'],complementary=r['complementary'],interior=r['phase_zero_interior']['max_ratio'],
         smallest_metric=r['lowest_metric'],macro=r['hold'],joint_macro=r['joint_macro']['actual_ratio'],
         diameter=r['diameter'],geodesic=r['geodesic']) for r in reports]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('request',type=Path);ap.add_argument('parent',type=Path);ap.add_argument('out',type=Path)
    args=ap.parse_args();cfg=json.loads(args.request.read_bytes());parent=json.loads(args.parent.read_bytes())
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    prior=np.asarray(parent['q'],dtype='<f8')
    if (cfg['identity']!=ID or cfg['reach_ratio']!=.1 or prior.shape!=(69,) or
        parent['identity']!=cfg['parent_identity'] or
        hashlib.sha256(prior.tobytes()).hexdigest()!=parent['q_sha256'] or
        cfg['parent_q_sha256']!=parent['q_sha256'] or len(parent['last'])!=2):
        raise ValueError('mismatched original retained integrated state')
    world.configure(parent['chosen_registration'])
    cost=dict(grid=0,whole=0,retained_parent_rows_and_new_observations=0,
              mixed_sparse_jacobian=0,measured_directional_check=0,sparse_solve=0)
    def timed(k,f):
        t=time.perf_counter_ns()
        try:return f()
        finally:cost[k]+=time.perf_counter_ns()-t
    grids=timed('grid',lambda:[Grid(**g,parent=prior) for g in cfg['grids']])
    confirm=timed('grid',lambda:Grid(**cfg['independent_grid'],parent=prior))
    q=np.zeros(N,dtype='<f8');cur=None;first=None;steps=[];work=0;whole=0
    probe=None;paths=[];counts=dict(original_parent_reports=0,full_optimization_grid_pairs=0,
          independent_whole_meshes=0,analytic_jacobians=0,linear_proposals=0,failed_domains=0)
    def save(stage):
        data=dict(identity=ID,status=stage,q=q.tolist(),q_sha256=hashlib.sha256(q.astype('<f8').tobytes()).hexdigest(),
           parent_identity=parent['identity'],parent_q_sha256=parent['q_sha256'],parent_q=prior.tolist(),
           chosen_registration=parent['chosen_registration'],first=first,last=cur,independent=probe,states=paths,
           counts=counts,steps=steps,work_accepts=work,all_three_finite_gates=whole,continuous_complete=False,
           exclusive_ns=cost,total_exclusive_ns=sum(cost.values()))
        write(out/'state.json',data);return data
    def full(z):
        counts['full_optimization_grid_pairs']+=1
        return timed('whole',lambda:[assess(g,z) for g in grids])
    def independent(z):
        counts['independent_whole_meshes']+=1
        return timed('whole',lambda:assess(confirm,z))
    def directional():
        v=np.random.default_rng(9381173).normal(size=N);v/=np.linalg.norm(v)
        h=2e-5;result=[]
        for g in grids:
            idx=(len(g.s)//2,g.na//3);y=g.jets(q)[idx];yb=g.B[idx]@v.reshape(-1,3)
            def select(x):
                _,T,V,A,B,C=x;n=np.cross(T,V);n/=np.linalg.norm(n)
                return np.array([T@T,T@V,V@V,T@A,V@A,V@B,n@C])
            _,T,V,A,B,C=y;_,a,b,aa,ab,bb=yb
            n=np.cross(T,V);area=np.linalg.norm(n);n/=area
            dn=np.cross(a,V)+np.cross(T,b);dn=(dn-(dn@n)*n)/area
            deriv=np.array([2*T@a,a@V+T@b,2*V@b,a@A+T@aa,b@A+V@aa,b@B+V@ab,dn@C+n@bb])
            cmp=(select(g.jets(q+h*v)[idx])-select(g.jets(q-h*v)[idx]))/(2*h)
            err=float(np.max(abs(cmp-deriv)));result.append(dict(s=float(g.s[idx[0]]),phi=float(g.phi[idx[1]]),
                     exact=deriv.tolist(),measured=cmp.tolist(),maximum_absolute_error=err))
            if not np.isfinite(err) or err>3e-6:raise ArithmeticError('different registered two-jet directional values')
        return result
    try:
        counts['original_parent_reports']=2
        first=cur=timed('retained_parent_rows_and_new_observations',
                         lambda:[assess(g,q,r) for g,r in zip(grids,parent['last'])])
        probe=independent(q);dc=timed('measured_directional_check',directional)
        write(out/'directional-check.json',dc);save('retained two original reports and measured a third independent mesh')
        for it,pars in enumerate(cfg['steps']):
            before=merits(cur);old=old_scores(cur);third=merits([probe])[0]
            def assemble():
                b=Builder();duals=[]
                for g,r in zip(grids,cur):
                    ob=Observed(g,q,r);ob.continuum_rows(b,pars['acceleration'],pars['thin_plate']);ob.pair_rows(b)
                    duals.append(ob.moment_rows(b))
                return b,duals
            (buf,duals)=timed('mixed_sparse_jacobian',assemble);counts['analytic_jacobians']+=1
            z0,record=timed('sparse_solve',lambda:buf.solve(pars['regularizer'],pars['trust']))
            counts['linear_proposals']+=1
            step=dict(iteration=it,parameters=pars,linear=record,trapezoid_moment_duals=duals,before=before,independent_before=third,trials=[])
            steps.append(step)
            for h in (1.,.5,.25,.125,.0625,.03125):
                z=q+h*z0
                try:r=full(z)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as error:
                    counts['failed_domains']+=1;step['trials'].append(dict(scale=h,exception=str(error)));continue
                m=merits(r);trial=dict(scale=h,merit=m,measured=summary(r),two_finite=status(r));step['trials'].append(trial)
                if max(m)>=max(before)-1.e-7 or sum(m)>=sum(before) or max(old_scores(r))>max(old)*1.015:continue
                try:extra=independent(z)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as error:
                    counts['failed_domains']+=1;trial['independent_exception']=str(error);continue
                score=merits([extra])[0];trial.update(independent=summary([extra])[0],independent_merit=score)
                if score>third*1.015:continue
                q=z;cur=r;probe=extra;work+=1;whole+=int(status(r+[extra]));paths.append(q.tolist());break
            save('completed true spatial step '+str(it))
        result=save('completed')
        print('R938_GEODESIC_FINAL',json.dumps({k:result[k] for k in ('identity','q_sha256','counts','work_accepts','all_three_finite_gates','total_exclusive_ns','exclusive_ns')},sort_keys=True))
        print('R938_GEODESIC_THREE_GRIDS',json.dumps(summary(cur+[probe]),sort_keys=True))
    except Exception as exc:
        save('failed at retained true state');write(out/'failure.json',{'exception':repr(exc)});raise
if __name__=='__main__':main()
