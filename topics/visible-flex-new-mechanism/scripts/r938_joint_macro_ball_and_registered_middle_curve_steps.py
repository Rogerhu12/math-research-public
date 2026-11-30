"""Use the real 57-coordinate donor and jointly change the middle curve, routing and all ordered shell tests."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.optimize import lsq_linear
from scipy.spatial.distance import pdist
import r938_normalized_middle_curve_and_two_independent_meridian_bending_planes as world
from r938_normalized_middle_curve_and_two_independent_meridian_bending_planes import Grid,COUNT,MID
from r938_solve_both_middle_lobe_endpoint_moments_on_the_whole_shell import (
    assess as old_assess,residual as original_rows,scores as old_scores,status as old_status)
from r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers import write,candidates,PHASES
ID='R938-middle-angular-normalization-retained-source-with-two-bending-planes-and-joint-macro-balls-v1'

def far_pair(Q):
    n=len(Q);dist=pdist(Q);ix=int(np.argmax(dist))
    starts=np.cumsum(np.r_[0,np.arange(n-1,0,-1)])
    i=int(np.searchsorted(starts,ix,side='right')-1)
    return float(dist[ix]),[i,int(i+1+ix-starts[i])]
def nearest(P,i,Q,N,D,targetD,pair):
    W=P[i];t=.1*D
    d=np.linalg.norm(Q-W,axis=1);im=np.linalg.norm(Q-t*N-W,axis=1);ex=np.linalg.norm(Q+t*N-W,axis=1)
    inside=int(np.argmin(im));outside=int(np.argmin(ex));far=int(np.argmax(d))
    uo=im[inside]/D-.1
    ui=min((targetD-d[far])/D,ex[outside]/D-.1)
    return dict(source=int(i),inward=inside,outward=outside,far=far,
        outside_upper=float(uo),inside_upper=float(ui),upper=float(max(ui,uo)),
        target_phase_diameter=targetD,target_phase_diameter_pair=pair,exterior_forced_at_target=bool(d[far]>targetD-.3*D))
def assess(g,q):
    r=old_assess(g,q);ss=[g.state(q,b) for b in PHASES];D=r['diameter']
    target_d=[(D,r['diameter_pair'])]+[far_pair(s[0]) for s in ss[1:]]
    source=[]
    for _,j,a,b in r['macro']:
        source.extend([(j,0,int(a[1]),a[0]),(0,j,int(b[1]),b[0])])
    mw=r['middle_witness']
    source.extend([(2,0,mw['registered_quarter_turn_vertex'],mw['quarter_turn'][1]/D),
                   (0,2,mw['reference_vertex'],mw['reverse'][1]/D)])
    pool=[]
    for i,j,ind,dist in source:
        a=nearest(ss[i][0],ind,ss[j][0],ss[j][1],D,*target_d[j])
        a.update(source_phase=i,target_phase=j,target_triangle_distance_ratio=float(dist),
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
    r['registered_circle']=dict(s=world.MID,raw_speed_mean=world.clock_data(q.astype('<f8').tobytes())[2],
          retained_angles=priority,true_kappa_range=[float(physical.min()),float(physical.max())],
          geodesic_threshold=abs(world.U/world.D),max_radial=float(np.max(abs(E-1))),
          max_mixed=float(np.max(abs(F))),max_angular=float(np.max(abs(G-1))),
          max_angular_radial_derivative_error=float(np.max(abs(Gs))),
          maximum_normal_curvature_debit=float(.1*D*np.max(abs(normal))))
    return r
def residual(g,q,r,sel):
    base=original_rows(g,q,r,sel)
    a=r['joint_macro'];sp=a['source_phase'];tp=a['target_phase']
    P0=g.state(q,0.)[0];i,j=r['diameter_pair'];D=np.linalg.norm(P0[i]-P0[j]);tau=.1*D
    W=g.state(q,PHASES[sp])[0][a['source']];Q,N=g.state(q,PHASES[tp])[:2]
    ip,op,fp=a['inward'],a['outward'],a['far']
    ou=np.linalg.norm(W-Q[ip]+tau*N[ip])/D-.1
    i,j=a['target_phase_diameter_pair'];td=np.linalg.norm(Q[i]-Q[j])
    iu=min((td-np.linalg.norm(W-Q[fp]))/D,np.linalg.norm(W-Q[op]-tau*N[op])/D-.1)
    idx=r['registered_circle']['retained_angles'];mid=g.jets(q)[np.flatnonzero(g.s==MID)[0],idx]
    _,T,V,_,TV,VV=np.moveaxis(mid,-2,0)
    n=np.cross(T,V);n/=np.linalg.norm(n,axis=-1)[:,None]
    sp2=np.sum(V*V,axis=-1);ks=np.sum(n*VV,axis=-1)/sp2
    return np.r_[base,10*max(0.,.30-max(ou,iu)),1.3*np.sum(T*V,axis=-1)/world.D,
                 1.3*(sp2/world.D**2-1),.6*(np.sum(V*TV,axis=-1)-world.D*world.U)/world.D**2,
                 np.maximum(0.,tau*abs(ks)-1)]
def scores(rr):
    return [a+5*max(0.,.30-r['joint_macro']['actual_ratio'])+
            .3*np.log1p(r['registered_circle']['max_angular']) for a,r in zip(old_scores(rr),rr)]
def status(rr):
    return old_status(rr) and all(r['joint_macro']['actual_ratio']>=.3 for r in rr)
def main():
    p=argparse.ArgumentParser();p.add_argument('request',type=Path);p.add_argument('parent',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();cfg=json.loads(args.request.read_bytes());out=args.out;out.mkdir(parents=True,exist_ok=True)
    if cfg['identity']!=ID or cfg['reach_ratio']!=.1:raise ValueError('different mathematical input')
    cost={'grid':0,'whole':0,'selected_rows_and_two_root_differences':0,'linear_solve':0,'final_original_root_read':0}
    def timed(k,f):
        clk=time.perf_counter_ns()
        try:return f()
        finally:cost[k]+=time.perf_counter_ns()-clk
    grids=timed('grid',lambda:[Grid(**a) for a in cfg['grids']])
    parent=json.loads(args.parent.read_bytes());donor=np.array(parent['q'],dtype='<f8')
    if not(donor.shape==(57,) and parent['identity']==cfg['parent_identity'] and
           hashlib.sha256(donor.tobytes()).hexdigest()==parent['q_sha256']==cfg['parent_q_sha256']):
        raise ValueError('the original integrated 57-state does not match')
    q=np.r_[donor,np.zeros(COUNT-57)];history=[];paths=[];seeds=[];work=whole=0;cur=None;initial=None;active=None
    counts={'full_candidates':0,'directional_points':0,'candidate_root_or_geometry_failures':0}
    def save(stage):
        result={'identity':ID,'status':stage,'q':q.tolist(),'q_sha256':hashlib.sha256(q.astype('<f8').tobytes()).hexdigest(),
               'first':initial,'last':cur,'work_accepts':work,'all_finite_gates':whole,'counts':counts,'history':history,
               'states':paths,'actual_starting_physical_fields':seeds,'chosen_registration':active,'parent_q_sha256':parent['q_sha256'],'exclusive_ns':cost,'total_exclusive_ns':sum(cost.values()),'continuous_complete':False,
               'root_angle_count':world.ANGLES,'panels_each':world.PANELS,'middle_s':MID}
        write(out/'state.json',result);return result
    def full(z):
        counts['full_candidates']+=1
        return timed('whole',lambda:[assess(g,z) for g in grids])
    try:
        best=None
        for i,option in enumerate(cfg['new_starting_fields']):
            z=np.r_[donor,np.zeros(COUNT-57)];z[57:59]=option['crown'];z[59]=option['left_plane'];z[64]=option['right_plane']
            world.configure(option)
            try:
                rr=full(z);ss=scores(rr);value=(max(ss),sum(ss));seeds.append(dict(option=option,
                    merits=ss,measured=[dict(eta=r['strain'],three_gram=r['three_gram_sup'],middle=r['registered_circle'],
                      both_sided_macro=r['joint_macro']['actual_ratio'],K=r['curv'],hold=r['hold']) for r in rr]))
                if best is None or value<best[0]:best=(value,z,rr,option)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                counts['candidate_root_or_geometry_failures']+=1;seeds.append(dict(option=option,exception=repr(exc)))
            save('read actual candidate registration '+str(i))
        if best is None:raise ArithmeticError('no new middle-curve class closed at both spatial boundaries')
        _,q,cur,active=best;initial=cur;world.configure(active);save('two complete meshes at chosen new registered field')
        for iteration,width in enumerate(cfg['subspace_columns']):
            start=time.perf_counter_ns()
            handles=[candidates(g,q,r) for g,r in zip(grids,cur)]
            def rows(z):
                return np.concatenate([residual(g,z,r,h) for g,r,h in zip(grids,cur,handles)])
            base=rows(q);V=np.eye(COUNT) if width==COUNT else np.linalg.qr(
               np.random.default_rng(938197+iteration).normal(size=(COUNT,width)))[0]
            cols=[];directions=[];fd=[]
            for v in V.T:
                h=cfg['directional_step'];pair=[None,None];issues=[]
                for back in range(4):
                    for idx,sign in enumerate((-1,1)):
                        counts['directional_points']+=1
                        try:pair[idx]=rows(q+sign*h*v)
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                            pair[idx]=None;issues.append(str(exc))
                    if any(z is not None for z in pair):break
                    h/=2
                if pair[0] is not None and pair[1] is not None:
                    col=(pair[1]-pair[0])/(2*h);scheme='centered'
                elif pair[0] is not None:col=(base-pair[0])/h;scheme='backward'
                elif pair[1] is not None:col=(pair[1]-base)/h;scheme='forward'
                else:fd.append(['unavailable',h,issues]);continue
                if not np.isfinite(col).all():raise ArithmeticError('nonfinite physical residual differential')
                cols.append(col);directions.append(v);fd.append([scheme,h,issues])
            cost['selected_rows_and_two_root_differences']+=time.perf_counter_ns()-start
            step={'iteration':iteration,'columns':len(cols),'fd':fd,'before':scores(cur),'trials':[]};history.append(step)
            if not cols:save('unavailable block');continue
            J=np.array(cols).T
            def solve():
                reg=.045*np.eye(len(cols))
                return np.array(directions).T@lsq_linear(np.vstack((J,reg)),np.r_[-base,np.zeros(len(cols))],
                                          bounds=(-cfg['trust'],cfg['trust']),max_iter=120).x
            delta=timed('linear_solve',solve)
            for sh in (1.,.5,.25,.125,.0625,.03125):
                z=q+sh*delta
                try:r=full(z)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    counts['candidate_root_or_geometry_failures']+=1
                    step['trials'].append({'scale':sh,'failed_material_domain':str(exc)});continue
                sc=scores(r);step['trials'].append({'scale':sh,'merit':sc,'gram':[a['three_gram_sup'] for a in r],
                         'curvature':[a['curv'] for a in r],'hold':[a['hold'] for a in r],
                         'ball':[a['ball'] for a in r],'all_finite':status(r)})
                if max(sc)<max(step['before'])-1e-7 and sum(sc)<sum(step['before']):
                    work+=1;whole+=int(status(r));q=z;cur=r;paths.append(q.tolist());break
            save('completed joint block '+str(iteration))
        roots=timed('final_original_root_read',lambda:[t[1] for t in world.table(q.astype('<f8').tobytes())])
        write(out/'true-angle-roots.json',roots)
        result=save('completed all spatial blocks')
        for a,g in zip(cur,grids):
            print('R938_REGISTERED_LABELED_GRID',json.dumps({k:a[k] for k in ('diameter','strain','three_gram_sup','curv','ball','complementary','hold','joint_macro','registered_circle','lowest_metric','phase_zero_interior','support')},sort_keys=True))
        print('R938_REGISTERED_LABELED_FINAL',json.dumps({k:result[k] for k in ('identity','chosen_registration','q_sha256','work_accepts','all_finite_gates','counts','exclusive_ns','total_exclusive_ns')},sort_keys=True))
    except Exception as exc:
        save('failed with present original state');write(out/'failure.json',{'exception':repr(exc)});raise
if __name__=='__main__':main()
