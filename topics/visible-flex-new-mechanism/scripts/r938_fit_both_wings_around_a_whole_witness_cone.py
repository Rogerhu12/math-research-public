"""Measure complete cone rings, both physical wings and the full closed family from the actual repaired source."""
import argparse
from pathlib import Path
import hashlib
import json
import time
import numpy as np
import r938_normalized_middle_curve_and_two_independent_meridian_bending_planes as world
from r938_joint_macro_ball_and_registered_middle_curve_steps import far_pair,nearest
from r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers import write,PHASES,dist_triangle
from r938_step_all_local_cartesian_two_jets_and_ordered_shell_moments import assess as parent_assess,summary
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import Builder,Observed,N,stack_terms,dot
from r938_place_the_constant_slope_material_sector_on_a_hard_ball_location import rotating_mixed,rotating_rows
from r938_repair_the_turning_sleeve_around_a_hard_ball_anchor import accepted
from r938_spatial_steps_on_the_repaired_inner_layer_and_admissible_plane import score
from r938_match_the_enneper_circumference_and_the_flat_band_tangent_plane import top_rows,DCAP
from r938_full_closed_spherical_directrix_and_two_actual_wings import Directrix,ConeGrid,allposes,shape_score,SL,SR
ID='R938-a-variable-label-full-circle-cone-and-two-physical-wings-v1'
def assess(g,q,offer):
    r=parent_assess(g,q);ss=[g.state(q,b) for b in PHASES]
    D=r['diameter'];k=int(np.argmin(abs(np.asarray(PHASES)-offer['phase_radians'])))
    if abs(PHASES[k]-offer['phase_radians'])>1e-9:raise ValueError('invalid selected physical phase')
    pool=[]
    for j,t in ((k,0),(0,k)):
        src=int(g.anchor+(g.anchor_phi+round(PHASES[j]*g.na/(2*np.pi)))%g.na);P=ss[j][0];Q,n=ss[t][:2]
        D0,pair=(D,r['diameter_pair']) if t==0 else far_pair(Q)
        d,f=dist_triangle(P[src],Q[g.tri]);row=nearest(P,src,Q,n,D,D0,pair)
        row.update(source_phase=j,target_phase=t,source=src,target_triangle=int(f),
                   source_label=g.label(src),target_triangle_distance_ratio=float(d/D),
                   actual_ratio=float(min(d/D,row['upper'])),actual_anchor=P[src].tolist())
        pool.append(row)
    r['joint_macro_pool_best']=r['joint_macro'];r['joint_macro_candidates'].extend(pool)
    r['joint_macro']=max(pool,key=lambda a:a['actual_ratio']);r['both_patch_orders']=pool
    r['rotating_mixed']=rotating_mixed(g,q,D)
    r['hold']=max([r['hold']]+[a['target_triangle_distance_ratio'] for a in pool])
    s=np.flatnonzero((g.s>=SL)&(g.s<=SR))
    p=np.arange(g.na)
    ys=g.jets(q)[np.ix_(s,p)];d=g.d[s,None]
    T=ys[...,1,:];V=ys[...,2,:]/d[...,None];n=np.cross(T,V)
    r['conical_annulus']=dict(material_grid_points=int(len(s)*len(p)),
       max_abs_E_minus_1=float(np.max(abs(np.sum(T*T,axis=-1)-1))),
       max_abs_F=float(np.max(abs(np.sum(T*V,axis=-1)))),
       max_abs_G_minus_1=float(np.max(abs(np.sum(V*V,axis=-1)-1))),
       max_cone_radial_acceleration=float(np.max(np.linalg.norm(ys[...,3,:],axis=-1))))
    return r


def main():
    ap=argparse.ArgumentParser()
    for k in ('request','base','patch','closure','region','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();cfg,base,patch,closure,region=[json.loads(p.read_bytes()) for p in
        (a.request,a.base,a.patch,a.closure,a.region)];out=a.out;out.mkdir(parents=True,exist_ok=True)
    h=lambda v:hashlib.sha256(np.asarray(v,dtype='<f8').tobytes()).hexdigest()
    p,local,older,repair=[np.asarray(v,float) for v in (base['parent_q'],base['q'],patch['q'],closure['q'])]
    if (cfg['identity']!=ID or cfg['reach_ratio']!=.1 or cfg['hard_leaves_sha256']!=region['leaves_sha256']
        or digest_error(base,patch,closure,cfg,h) or h(p)!=closure['retained69_sha256']):
        raise ValueError('the completed preceding fields or the actual hard region differ')
    world.configure(base['chosen_registration'])
    cost={k:0 for k in ('material','position_search','full_cone_fit','whole','jacobian','linear')}
    def tm(k,f):
        st=time.perf_counter_ns()
        try:return f()
        finally:cost[k]+=time.perf_counter_ns()-st
    count=dict(apex_pose_comparisons=0,full_spherical_curves=0,working_pairs=0,independent=0,work=0,whole=0)
    plans=[];seeds=[];q=np.zeros(N);states=[];history=[];active=None;cur=None;indrow=None
    def save(status):
        dr=dict(identity=ID,status=status,counts=count,exclusive_ns=cost,total_exclusive_ns=sum(cost.values()),
          pose_screen=plans,seed_measurements=seeds,chosen=active,q=q.tolist(),q_sha256=h(q),states=states,
          steps=history,last=cur,independent=indrow,retained_short_layer_q_sha256=h(repair),
          continuous_complete=False)
        write(out/'state.json',dr);return dr
    def ev(g,z):
        return assess(g,z,active)
    def full(z):
        count['working_pairs']+=1;return tm('whole',lambda:[ev(g,z) for g in grids])
    def watch(z):
        count['independent']+=1;return tm('whole',lambda:ev(ind,z))
    try:
        poses,seen=tm('position_search',lambda:allposes(region,cfg['positions_after_left_edge']))
        count['apex_pose_comparisons']=seen;angles=np.arange(cfg['screen_angles'])*2*np.pi/cfg['screen_angles']
        def order():
            row=[]
            for coeff in cfg['shapes']:
                try:curve=Directrix(coeff,cfg['clock_panels'])
                except ValueError as exc:
                    plans.append(dict(shape=coeff,error=repr(exc)));continue
                for pose in poses:
                    value,stats=shape_score(pose,curve,angles);count['full_spherical_curves']+=1
                    c={**pose,'shape':coeff,'cone_score':value,'whole_spherical_readout':stats}
                    plans.append(c);row.append(c)
            row.sort(key=lambda c:c['cone_score']);unique=[]
            for c in row:
                if any(c['slot']==d['slot'] and abs(c['s0']-d['s0'])<.1 and c['shape']==d['shape'] for d in unique):continue
                unique.append(c)
                if len(unique)==cfg['complete_shape_options']:break
            return unique
        candidate=tm('full_cone_fit',order);save('ranked complete spherical curves and actual two-ended requirements')
        if not candidate:raise ArithmeticError('no regular positive spherical directrix in these inputs')
        def grid(c):
            c=dict(c);c['extra_rings']=sorted(set(c['extra_rings']+[SL,SR]+[o['s0'] for o in candidate]))
            g=ConeGrid(**c,parent=p,start=local);g.prepare(closure,older,repair);return g
        grids=tm('material',lambda:[grid(v) for v in cfg['grids']]);ind=tm('material',lambda:grid(cfg['independent_grid']))
        def pose(c):
            tm('full_cone_fit',lambda:[g.setcone(c,cfg['clock_panels']) for g in grids+[ind]])
        best=None
        for x in candidate:
            active={**x,**cfg['transition']};pose(active)
            try:r=full(q)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                seeds.append(dict(chosen=active,exception=repr(err)));continue
            v=[score(b) for b in r]
            seeds.append(dict(chosen=active,measured=summary(r),conical=[b['conical_annulus'] for b in r],merit=v))
            if best is None or (max(v),sum(v))<best[0]:best=((max(v),sum(v)),active,r)
            save('assessed a full cone and both attached wings')
        if best is None:raise ArithmeticError('all closed spherical options failed on an attached wing')
        _,active,cur=best;pose(active);indrow=watch(q);save('selected complete material placement')
        for j,par in enumerate(cfg['steps']):
            was=np.array([score(v) for v in cur]);keep=score(indrow)
            def rows():
                b=Builder()
                for g,r in zip(grids,cur,strict=True):
                    ob=Observed(g,q,r);ob.continuum_rows(b,par['acceleration'],par['thin_plate'])
                    ob.pair_rows(b);ob.moment_rows(b);rotating_rows(ob,b);top_rows(ob,b,cfg['active_rows'])
                    T=ob.Y[:,1];d=np.repeat(g.d,g.na);V=ob.Y[:,2]/d[:,None]
                    metric=np.stack((dot(T,T),dot(T,V),dot(T,V),dot(V,V)),axis=1).reshape(-1,2,2)
                    lam,evec=np.linalg.eigh(metric);idx=np.argsort(lam[:,0])[:cfg['active_rows']]
                    a0=evec[idx,0,0];a1=evec[idx,1,0]/d[idx]
                    vv=a0[:,None]*T[idx]+a1[:,None]*ob.Y[idx,2]
                    b.add('minimum actual tangent singular directions',stack_terms(ob.b,idx,{1:2*a0[:,None]*vv,
                         2:2*a1[:,None]*vv}),np.minimum(lam[idx,0]-.72,0.),2.7/np.sqrt(len(idx)))
                return b
            b=tm('jacobian',rows);step,diag=tm('linear',lambda:b.solve(par['regularizer'],par['trust']))
            rec=dict(index=j,before=was.tolist(),independent_before=keep,linear=diag,trials=[]);history.append(rec)
            for v in (1.,.5,.25,.125,.0625,.03125):
                z=q+v*step
                try:r=full(z)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                    rec['trials'].append(dict(scale=v,exception=repr(ex)));continue
                ms=np.array([score(u) for u in r]);trial=dict(scale=v,merits=ms.tolist(),results=summary(r));rec['trials'].append(trial)
                if max(ms)>=max(was)-1.e-6 or sum(ms)>=sum(was):continue
                try:wr=watch(z)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                    trial['independent_error']=repr(ex);continue
                trial['independent_score']=score(wr)
                if trial['independent_score']>keep*1.008:continue
                q=z;cur=r;indrow=wr;states.append(q.tolist());count['work']+=1
                count['whole']+=int(accepted(r+[wr]) and max(w['diameter'] for w in r+[wr])<=DCAP);break
            save('checked the complete two-wing spatial update '+str(j))
        end=save('completed')
        print('R938_ENTIRE_CONE_FINAL',json.dumps({k:end[k] for k in ('identity','chosen','counts',
             'q_sha256','exclusive_ns','total_exclusive_ns')},sort_keys=True))
        print('R938_ENTIRE_CONE_SHELL',json.dumps(summary(cur+[indrow]),sort_keys=True))
        print('R938_ENTIRE_CONE_BAND',json.dumps([w['conical_annulus'] for w in cur+[indrow]],sort_keys=True))
    except Exception as err:
        save('failed at saved state');write(out/'failure.json',dict(exception=repr(err)));raise

def digest_error(base,patch,closure,cfg,h):
    return (h(base['q'])!=cfg['parent_q_sha256'] or h(patch['q'])!=cfg['patch_q_sha256']
      or h(closure['q'])!=cfg['closure_q_sha256'] or closure['identity']!=cfg['closure_identity']
      or closure['patch_q_sha256']!=h(patch['q']) or closure['parent_q_sha256']!=h(base['q'])
      or closure['status']!='completed')
if __name__=='__main__':main()
