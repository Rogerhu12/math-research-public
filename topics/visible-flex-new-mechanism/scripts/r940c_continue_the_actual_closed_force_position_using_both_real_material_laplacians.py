"""Continue the actual closed-force sphere with strong tension, rolling and true material displacements."""
import argparse,json
from functools import wraps
from time import perf_counter_ns
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import STACK,measured


def checkpoint_io(fn):
    @wraps(fn)
    def call(*args,**kwargs):
        frame=STACK[-1] if STACK else None;start=perf_counter_ns()
        try:return fn(*args,**kwargs)
        finally:
            if frame is not None:frame[0]+=perf_counter_ns()-start
    return call

from pathlib import Path
import numpy as np
from r940c_restore_the_harmonic_disk_and_take_joint_physical_and_material_steps import current,Meridian,ID
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import old_grid,chart
from r940c_replay_the_bipolar_parent_and_integrate_each_actual_normal_force_time import GreenReturn
from r940c_continue_the_actual_green_body_by_a_zero_resultant_scalar_force_and_three_poisson_positions import material_at,keys
from r940c_the_actual_fixed_metric_laplacian_and_quadratic_hopf_rows_on_the_whole_sphere import Strong,ForceParent,check
from r940c_true_second_order_tangential_force_and_trace_lines_with_both_material_chiralities import Model
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
from r940c_minimax_at_the_true_curvature_and_ordered_shoulder_partner_with_two_alignment_components import observe
from r940c_continue_the_actual_nineteen_step_body_at_the_measured_shoulder_pair_and_material_curvature_peak import small
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


RULES=((49,64,.413,8),(74,120,.785,24),(86,136,.387,17),(95,152,.619,19),(104,168,.481,21),(115,184,.537,23))


@measured('C_all_true_returned_force_sites_both_contact_ends_and_complete_initial_diameter_chords')
def labels(st):
    old=st['material_sites'];hot=list(map(keys,old));cp=list((keys(i),keys(j),s) for i,j,s in st['ordered_pairs'])
    rr=(st['updates'][-1]['observations'] if st['updates'] else st['parent_on_augmented_grids'])+[st['held_out']]
    D=-1.;anchor=[]
    for (n,k,off,_),r in zip(RULES,rr,strict=True):
        pair=[material_at(n,k,off,old,int(v)) for v in r['dp']];hot.extend(pair)
        if r['sampled_D']>D:best_pair=pair;D=r['sampled_D']
        v=r['max_pair'];src,dst=keys(v['source']),keys(v['target']);cp.append((src,dst,v['sign']))
        own_phase=2*np.pi*v['phase']/k
        for peak in (src,dst):
            a=(peak[0],peak[1],float((peak[2]-own_phase)%(2*np.pi)))
            if not any(b[0]==a[0] and abs(b[1]-a[1])<.025 and abs(np.angle(np.exp(1j*(b[2]-a[2]))))<.08 for b in anchor):anchor.append(a)
        for nm,t,p in (src,dst,keys(r['metric_location']),keys(r['curvature_location'])):
            hot.append((nm,t,p))
            if nm in ('tube','upper','lower'):
                end=6.5 if nm=='tube' else 1.
                for u,vv in ((-.008,0.),(-.002,0.),(.002,0.),(.008,0.),(0.,-.032),(0.,.032)):
                    if 0<t+u<end:hot.append((nm,t+u,p+vv))
    selected=[(*s,w) for s in anchor[-5:] for w in (.045,.13)]
    return list(dict.fromkeys(hot)),list(dict.fromkeys(cp)),best_pair,D,selected


@measured('C_full_force_phase_preview_with_common_material_and_both_components_of_rigid_registration')
def preview(d,q):
    v=small(observe(d,q,8,False));ix=np.linspace(0,d.n-1,460,dtype=int);parts=d.parts(q)
    a=0.
    for j in (d.angles//4,d.angles//2,3*d.angles//4):
        x=d.value(parts,d.shift(ix,j),0,False)[:,0];y=d.value(parts,ix,j,False)[:,0]
        a=max(a,registration(x,y,12)['lower'])
    v['trial_ratio']=a/v['D'];return v


def cost(r):return 2*r['eta']+2.5*max(0.,r['curvature']-.998)+55*max(0.,r['ball'])+1.4*max(0.,.3-r['ratio'])


def useful(a,b):
    if not np.isfinite([a[z] for z in ('eta','curvature','ball','ratio')]).all():return False
    return (a['eta']<=1.012*b['eta'] and a['curvature']<=max(1.,b['curvature']+.00015) and
            a['ball']<=max(1.e-8,b['ball']+2.e-8) and a['ratio']>=b['ratio']-.0008 and cost(a)<cost(b)-1.e-6)


@measured('R940C_true_multiple_material_sheets_near_one_Gauss_value_and_localized_spatial_controls')
def sheet_controls(old,mer,D):
    from itertools import combinations
    from scipy.spatial import cKDTree
    ix=np.unique(np.linspace(0,old.n-1,min(4200,old.n),dtype=int));all_best=[]
    for j in (0,old.angles//4,old.angles//2):
        ids=old.shift(ix,j);world=old.current(ix,j);T=world[:,1:3];N=np.cross(T[:,0],T[:,1])
        N*=old.orientation[ix,None]/np.linalg.norm(N,axis=1)[:,None]
        J=np.linalg.inv(T@T.swapaxes(1,2))@T;sh=(world[:,3:]@N[:,:,None])[:,:,0]
        S=J.swapaxes(1,2)@sh[:,[0,1,1,2]].reshape(-1,2,2)@J
        material_sphere=chart(mer,old.names[ids],old.material[ids])[:,0]
        kd=cKDTree(N);P=world[:,0];sigma_floor=1.e-4
        for first in np.linspace(0,len(ids)-1,min(360,len(ids)),dtype=int):
            distances,near=kd.query(N[first],k=min(128,len(ids)))
            eligible=[first]
            for rho,q in zip(distances,near,strict=True):
                if rho>.11:break
                if all(np.linalg.norm(P[q]-P[r])>.052*D and np.linalg.norm(material_sphere[q]-material_sphere[r])>.18 for r in eligible):
                    eligible.append(q)
                if len(eligible)>=8:break
            if len(eligible)<3:continue
            use=np.array(eligible);n=N[first];axis=np.eye(3)[np.argmin(abs(n))]
            a=np.cross(n,axis);a/=np.linalg.norm(a);E=np.stack((a,np.cross(n,a)))
            # Bring each test vector in n-perp back to the tangent plane at the actual nearby normal.
            moved=E[None,:,:]-(N[use]@E.T)[:,:,None]*(n+N[use])[:,None,:]/(1+N[use]@n)[:,None,None]
            mats=moved@S[use]@moved.swapaxes(1,2)
            row=D*np.stack((mats[:,0,1],mats[:,1,1],-mats[:,0,0]),axis=1)
            det=np.linalg.det(mats)
            for u,v in combinations(range(1,len(use)),2):
                ks=[0,u,v];dets=det[ks]
                if np.min(dets)>=0 or np.max(dets)<=0 or min(abs(dets))*D*D<.005:continue
                singular=np.linalg.svd(row[ks],compute_uv=False)
                qq=use[ks];delta=float(np.max(np.linalg.norm(N[qq]-n,axis=1)))
                score=float(singular[-1]/(1+singular[0])/(1+12*delta))
                if score<=sigma_floor:continue
                true_sites=[(str(old.names[h]),float(old.material[h,0]),float(old.material[h,1])) for h in ids[qq]]
                all_best.append((score,dict(j=j,sites=true_sites,normals=N[qq],world_points=P[qq],angular_chord_error=delta,
                        transported_shape_operators=mats[ks],scaled_singular_values=singular,exact_common_value_proved=False)))
    selected=[];field=[]
    for score,row in sorted(all_best,key=lambda p:-p[0]):
        sites=row['sites']
        if any(row['j']==v['j'] and any(a[0]==b[0] and abs(a[1]-b[1])<.06 and abs(np.angle(np.exp(1j*(a[2]-b[2]))))<.2 for a in sites for b in v['sites']) for v in selected):continue
        selected.append(row)
        field.extend((*a,.16) for a in sites)
        if len(selected)==2:break
    return field,selected


def main(orig,child,screw,disk,shoulder,boost,green,force,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(parent=46532535492,fixed_metric=ID,complete=False,proposals=[],full=[],updates=[],continuous_metric_verified=False,
            continuous_material_verified=False,reach_verified=False,positive_unlabelled_rigid_gap_verified=False)
    @checkpoint_io
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'motion.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'true-tangential-force.npz')
    try:
        sp=next(force.rglob('normal-force-position.npz'));parent=json.loads(sp.with_name('summary.json').read_text())
        if not parent['complete'] or parent['parent']!=46524895684 or parent['fixed_metric']!=ID:raise ValueError('wrong whole-force parent')
        gp=next(green.rglob('whole-sphere-green.npz'));gr=json.loads(gp.with_name('summary.json').read_text())
        if gr['updates'] or not gr['complete'] or gr['parent']!=46516958610:raise ValueError('wrong authenticated zero-update Green return')
        retained=None;gain=0.
        if parent['updates']:
            if len(parent['updates'])!=1:raise ValueError('unexpected number of closed physical updates')
            v=parent['updates'][0];gain=v['step']
            with np.load(sp,allow_pickle=False) as ab:retained=ab[f"profile_{v['index']}"]
        base=json.loads(next(shoulder.rglob('summary.json')).read_text())
        with np.load(next(boost.rglob('boosts.npz')),allow_pickle=False) as f:previous={k:f[k] for k in f.files}
        @measured('R940C_remaining_strong_sphere_assembly_all_direction_mixes_and_true_trial_selection')
        def compute_from_received_state():
            mer=Meridian();w,*_=current(orig,child,screw,disk,mer);hot,contact,dp,D,anchors=labels(parent)
            st.update(physical_parent_count=parent['physical_parent_count']+len(parent['updates']),old_D=D,diameter_labels=dp,
                      material_sites=hot,ordered_pairs=contact,centres=anchors,force_gain=gain)
            def raw_body(n,k,off):
                raw=old_grid(w,k,n,off,hot,base,previous);gparent=GreenReturn(raw,mer,gr['basis_degree'],None,0.)
                return ForceParent(gparent,mer,parent['basis_degree'],retained,gain)
            first=raw_body(*RULES[0][:3]);more,multiple=sheet_controls(first,mer,D);anchors.extend(more)
            st.update(centres=anchors,nearby_normal_groups=multiple)
            def mesh(n,k,off,origin=None):
                if origin is None:origin=raw_body(n,k,off)
                d=Strong(origin,mer,anchors)
                d.oldpair=[site(d.names,d.material,v) for v in dp];d.hot=np.array([site(d.names,d.material,v) for v in hot],dtype=int)
                d.contact=[(site(d.names,d.material,i),site(d.names,d.material,j),sig) for i,j,sig in contact]
                found=float(np.linalg.norm(np.diff(origin.current(np.array(d.oldpair),0)[:,0],axis=0)))
                if abs(found-D)>1.e-8:raise ArithmeticError('a true physical diameter label or parent changed')
                d.located=True;d.old_d=found;return d
            ds=[mesh(n,k,off,first if i==0 else None) for i,(n,k,off,s) in enumerate(RULES)];q0=np.zeros(ds[0].count)
            # Only the first and latest inherited rule enter this actual linear program.
            use=[0,len(ds)-1];fit=[];before=[]
            for i,(d,rule) in enumerate(zip(ds,RULES,strict=True)):
                u=observe(d,q0,rule[3],True);before.append(small(u))
                if i in use:fit.append(u)
            st.update(parent_on_augmented_grids=before,fixed_metric_identity_errors=[d.fixed_metric_difference for d in ds],sampled_background_metric_eigenvalue_lowers=[float(d.ell.min()) for d in ds]);save()
            positions=np.unique(np.r_[ds[0].hot[::5],np.linspace(0,ds[0].n-1,32,dtype=int)])
            signed=check(ds[0],positions);st['signed_quadratic_checks']=signed;save()
            if not np.isfinite([[v['relative_FD'],v['finite_quadratic_error']] for v in signed]).all() or max(v['relative_FD'] for v in signed)>3e-5 or max(v['finite_quadratic_error'] for v in signed)>2e-8:
                raise ArithmeticError('actual material strong-force derivatives disagree with the physical positions')
            model=Model([ds[i] for i in use],fit);st['strong_parent']=model.stats;st['affine_material_chords']=[m for _,m in model.anchors];st['joint_endpoint_designs']=model.design;best=None;save()
            for i,(direction,detail) in enumerate(model.proposals()):
                arrays[f'direction_{i}']=direction;poly,roots=model.polynomial(direction)
                choices=list(dict.fromkeys(roots+[1.,.50,.16,.05,.012,.003,-.035]))
                row=dict(index=i,lp=detail,quartic=poly,stationary=roots,trials=[]);st['proposals'].append(row)
                short=[]
                for s in choices:
                    try:
                        v=preview(ds[0],s*direction);row['trials'].append(dict(step=s,preview=v,two_changing_endpoint_chords=model.material_chords(s*direction)))
                        if np.isfinite([v['trial_ratio'],v['eta'],v['curvature']]).all():short.append((s,v))
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['trials'].append(dict(step=s,error=str(e)))
                take=[]
                for r in (sorted(short,key=lambda z:z[1]['eta']+2*max(0.,z[1]['curvature']-1.)),
                          sorted(short,key=lambda z:max(0.,z[1]['curvature']-1.)+.5*z[1]['eta']-.5*z[1]['trial_ratio']),
                          sorted(short,key=lambda z:-z[1]['trial_ratio']+max(0.,z[1]['curvature']-1.03))):
                    if r and r[0][0] not in take:take.append(r[0][0])
                for s in take:
                    res=[];trial=s*direction;good=True
                    for j in (5,0,4,2,1,3):
                        rr=small(observe(ds[j],trial,RULES[j][3],True));res.append((j,rr))
                        if not useful(rr,before[j]):good=False;break
                    st['full'].append(dict(index=i,gain=s,read=res,passed=good))
                    if good:
                        obj=max(cost(v)-cost(before[j]) for j,v in res)
                        if best is None or obj<best[0]:best=(obj,i,s,trial,[r for _,r in sorted(res)])
                    save()
                save()
            if best is None:q=q0
            else:
                _,i,s,q,obs=best;arrays['accepted']=q
                st['updates']=[dict(index=i,spatial=True,material=False,gain=s,observations=obs)]
            h=mesh(127,200,.369);st['held_out']=small(observe(h,q,25,True));st['complete']=True
        compute_from_received_state()
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('parent','physical_parent_count','complete','error','updates','held_out','exclusive_scientific_ns')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for x in ('orig','child','screw','disk','shoulder','boost','green','force','out'):p.add_argument(x,type=Path)
    a=p.parse_args();main(a.orig,a.child,a.screw,a.disk,a.shoulder,a.boost,a.green,a.force,a.out)
