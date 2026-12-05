"""Build and bend complete two-legged height graphs about the hard-contact-admitted cylindrical insert."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.interpolate import BPoly
import r938_insert_a_true_constant_speed_nonround_cylinder_between_two_registered_polar_rims_and_compute_its_separation_cost as strut
import r938_select_two_positive_radial_metric_segments_with_an_exact_prismatic_middle_latitude_and_three_shape_mean_anchors as clocks
import r938_bound_the_distances_between_all_marked_hard_rim_pairs_through_an_exact_nonround_cylindrical_band as passage
import r938_fit_a_smooth_ambient_barrier_inside_the_complete_diameter_slabs_of_two_reflected_nonround_polar_caps as proximal
import r938_measure_the_complete_displaced_polar_worlds_after_restoring_the_true_boundary_speed_and_preserving_the_diameter_ball as spatial
import r938_bound_every_pair_of_displaced_polar_caps_and_clip_the_free_spatial_surface_to_a_diameter_controlled_convex_hull as hull


def spectrum(W,s,M):
    v=np.unique(s);p=M.radius(v);rate=M.lapse(v)
    ix=np.searchsorted(v,s);T=W[1]/rate[ix,None];U=W[2]/p[ix,None]
    E=np.sum(T*T,axis=-1);F=np.sum(T*U,axis=-1);G=np.sum(U*U,axis=-1)
    gap=np.hypot(E-G,2*F);hi=(E+G+gap)/2;det=np.sum(np.cross(T,U)**2,axis=-1)
    lo=det/np.maximum(hi,1e-300)
    return dict(low=float(lo.min()),high=float(hi.max()),relative=float(max(hi.max()-1,1-lo.min())),
                mid_relative=float(max(abs(hi[(s>=M.c.s0)&(s<=M.c.s1)]-1).max(),
                                       abs(lo[(s>=M.c.s0)&(s<=M.c.s1)]-1).max())) if np.any((s>=M.c.s0)&(s<=M.c.s1)) else None)


def cap_mean(cp):
    # The two reciprocal principal curvatures are bounded uniformly by the actual sphere latitude.
    A=proximal.a;S,h,cut,eta=map(lambda v:A(float(v)),(cp.S,cp.h,cp.cut,cp.eta))
    t=cut+abs(eta);ratio=(1-h*h*t.sin()**2).sqrt()/(S*h*t.cos())
    if not (0<h and h<=1 and t<arb.pi()/2):raise ValueError('Nonround chart of the true receiving rim')
    bound=(-S*cut.sin()*ratio).lower().union((-S*cut.sin()/(S*S*ratio)).upper())
    detailed,_=spatial.donor.Exact(cp).mean(float(cp.cut),1024)
    return bound.intersection(detailed) if detailed.is_finite() else bound



import r938_test_all_rotational_metrics_against_two_direct_short_hard_rim_routes_through_the_prescribed_nonround_cylinder as short
import r938_build_two_strictly_ordered_log_radius_height_graphs_between_a_tilted_nonround_cylinder_and_both_actual_wide_hard_collars as legs
import r938_fit_two_independent_positive_radial_lapses_between_the_hard_shortcuts_and_the_all_phase_cylindrical_lower_bound as fitclock
import r938_reduce_the_actual_curvature_of_both_positive_radial_height_graphs_with_two_ordered_normal_ball_and_metric_shape_constraints as bend
import r938_enclose_the_entire_displaced_polar_cap_and_its_reflection_against_both_signed_normal_offsets_of_a_nonround_cylinder as balls


def merit(gap,k,rb,r):
    return np.log(max(1.,gap['high'],1/max(1e-14,gap['low'])))+1.15*np.log1p(r*k)+1.2*max(0.,rb)


def thin_grid(L,c,ends,angles,section_count):
    # The additional points concentrate on both sides of all four literal collar restores.
    radii=[]
    breaks=[0.,c.s0,c.s1,L]
    for start,finish in ((0.,c.s0),(c.s1,L)):
        d=finish-start
        t=ends['seam']*d*np.linspace(.13,2.4,section_count)
        radii.extend(start+t);radii.extend(finish-t)
    return np.meshgrid(np.asarray(sorted(radii)),angles,indexing='ij')


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):
        ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    spec=cfg['diameter_hull'];mark=cfg['donor_difference'];arc=cfg['offset_caps']
    start=time.perf_counter_ns();doc=dict(status='constructing a new full cylinder and two curved transitions',bodies=[])
    def write():
        doc['inner_ns']=time.perf_counter_ns()-start
        (out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,k):
        pin=cfg[slot][k];f=args.input/slot/pin['name'];raw=f.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Changed physical input')
        if f.suffix=='.json':return json.loads(raw)
        with np.load(f,allow_pickle=False) as z:return {x:z[x] for x in z.files}
    def save(n,**fields):
        f=out/n;np.savez_compressed(f,**fields);b=f.read_bytes()
        return dict(name=n,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    write()
    try:
        ctx.prec=144
        if not (sum(spec['anchor_sample'])/2<spec['cap_depth']<=sum(arc['sample'])/2 and
                min(spec['anchor_sample'])>0 and spec['anchor_sample'][0]<spec['anchor_sample'][1]):
            raise ValueError('The moving auxiliary cap point must belong to the entire certified extension')
        n=read('native','samples');definition=read('native','definition')
        off=read('displaced_return','summary');previous=read('carry_return','summary'); proof=read('hull_return','summary');archives=read('relocated_return','summary');opt=cfg['spatial_cones']
        ring=cfg['shifted']['ring'];t0=n['t'][ring]
        mesh=n['jets'][:ring+1,:,::13];lower=np.moveaxis(mesh,1,0).reshape(6,-1,3)
        normals,_,_,lower_k,_=spatial.parent.diam.fit.W.geometry(lower)
        belt=lower[0,:mesh.shape[2]].copy();belt[:,2]=0.
        fixed=np.vstack((lower[0],belt)),np.vstack((normals,normals[:len(belt)]))
        lower_rim=[row[0] for row in spatial.donor.ends.lower_rims(n,ring,256)[0]]
        for i,choices in enumerate(spec['parents']):
            pre=str(i)+'_';state=read('pose_return',pre+'state')
            cap=state['cap'].tolist();S,H,cut,h,axis,_=cap;L=float(state['L'])
            edges=spatial.parent.previous.ref.build.Edges(definition['controls'],Q(float(t0)),L,S,cut)
            prof=spatial.parent.previous.ref.build.Profiles(edges,state['knots'],10.42)
            law=BPoly(np.array([v@state['metric'][1] for v in prof.B]).T,prof.x)
            radial=spatial.iso.Radial(law,L);rep=dict(cap=cap,coordinate_length=L,parents=[])
            doc['bodies'].append(rep);write()
            for vindex in choices:
                k=pre+str(vindex)+'_';old=previous['bodies'][i]['variants'][vindex]
                full=[read('carry_return',k+'full'+str(j)) for j in (0,1)]
                thin=[read('carry_return',k+'thin'+str(j)) for j in (0,1)]
                g=full[0];beta=float(g['beta']);center=g['center'];section=spatial.beam.Beam(g['beam'],g['speed'],cfg['section_beam'])
                cp=spatial.donor.Cap(cap,state['shift'],g['old_pose'],section,*old['pose'])
                paid=off['bodies'][i]['cap_trials'][old['pose_id']]
                if list(g['displaced_cap'])!=old['pose'] or old['pose']!=arc['poses'][i][old['pose_id']]:
                    raise ValueError('The physical source pose and directed cap certificate must match')
                same=[x for x in proof['bodies'][i]['parents'] if x['parent']==vindex and x['pose']==old['pose']]
                if len(same)!=1:raise ValueError('A certified cap and its material pose must agree')
                cf=same[0]['certificate']
                if cf['center']!=center.tolist() or not arb(cf['upper'])<hull.a(float(spec['diameter_goal'])):
                    raise ValueError('The previously certified diameter enclosure does not transfer')
                rec=dict(parent=vindex,pose=old['pose'],certificate=cf,variants=[])
                rep['parents'].append(rec);write()
                if not cf['strict']:continue
                t,u=np.meshgrid(np.linspace(0.,cut,35),np.arange(129)*2*np.pi/129,indexing='ij')
                X,N=cp.samples(t,u);hard=(np.vstack((fixed[0],X[0].reshape(-1,3))),np.vstack((fixed[1],N.reshape(-1,3))))
                r=float(np.nextafter(float(arb(paid['pole_necessary_radius']).lower()),0.))
                kh=max(float(abs(lower_k).max()),float(np.nextafter(1/float(arb(paid['cap_normal_radius_lower']).lower()),np.inf)))
                sp=[np.meshgrid(z['x']*L,z['v'],indexing='ij') for z in full]
                th=[(z['s'],z['v']) for z in thin]

                original=[f['W'] for f in full]+[f['W'] for f in thin]
                coords=sp+th
                poly=proximal.Polytope(cf,paid,center,spec['free_radius'],spec['padding'],opt['barrier'])
                rec['polytope']=poly.cert
                plan=cfg['new_graph'];case=archives['bodies'][i]['parents'][0]
                if case['pose']!=old['pose'] or case['parent']!=vindex:raise ValueError('The archived rigid cap pose changed')
                rec['evaluated']=[];rec['family_decisions']=[]
                newpaid=dict(paid,end_shape_mean=str(cap_mean(cp)))
                cap_cells=balls.cap_cells(cp,*plan['cap_atlas'])
                rad=opt['barrier']['diameter']/10;op=proximal.Barrier(poly,plan['barrier_strength'])
                possibilities=[];s0,u0=sp[0]
                mark_count=plan['rim_nodes']
                native_src,trace_error=spatial.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
                # Evaluate the same complete trigonometric Hermite trace at this chart's own marks.
                ug=2*np.pi*np.arange(mark_count)/mark_count
                parts=np.array_split(ug,max(1,(len(ug)+95)//96))
                wlower=np.concatenate([native_src(np.full_like(v,1/512),v) for v in parts],axis=1)
                wupper=cp.collar(np.full_like(ug,L),ug,L,beta,arc['sample'])
                rec['registered_native_trace']=dict(original_marks=len(n['u']),new_chart_marks=mark_count,
                        six_max_errors_at_original_marks=np.asarray(trace_error).tolist())
                delta_native=float(n['t'][ring+1]-n['t'][ring])
                def donors(s,u,c,seam):
                    out=np.zeros((6,)+s.shape+(3,))
                    left=s<=2.001*seam*c.s0
                    right=s>=L-2.001*seam*(L-c.s1)
                    if np.any(left):
                        if s[left].max()>=delta_native:raise ValueError('Restored native collar leaves its physical spline')
                        ids=np.flatnonzero(left)
                        for ix in np.array_split(ids,max(1,(len(ids)+95)//96)):
                            out.reshape(6,-1,3)[:,ix]=native_src(1/512+s.ravel()[ix],u.ravel()[ix])
                    if np.any(right):out[:,right]=cp.collar(s[right],u[right],L,beta,arc['sample'])
                    return out
                for kk,test in enumerate(case['tests']):
                    if not test['central']['all_slabs_inactive'] or test['upper'].get('any_rotational_metric_excluded',False):
                        rec['family_decisions'].append(dict(original_index=kk,status='Exact diameter or all-phase distance gate excludes this retained cylinder'));continue
                    if test['ordered_balls']['some_intersection']:
                        rec['family_decisions'].append(dict(original_index=kk,status='A true hard-cap tangent ball is penetrated'));continue
                    c=short.restore(test['central'])
                    bk=balls.balls(c,cap_cells,plan['cylinder_atlas'],r,complementary=True)
                    cert=dict(original_index=kk,complementary=bk);rec['family_decisions'].append(cert)
                    if bk['align_excluded'] and bk['reverse_excluded']:cert['status']='Opposite-side hard balls overlap for both possible orientations';write();continue
                    for allow in plan['leg_shapes']:
                        recipe=dict(allow,seam=min(allow['seam'],.42*delta_native/c.s0))
                        try:world=legs.World(c,L,ug,wlower,wupper,recipe)
                        except ValueError as e:rec['evaluated'].append(dict(rigid=kk,shape=recipe,issue=str(e)));continue
                        s,u=sp[0];mask=np.r_[np.arange(0,s.shape[0]-1,2),s.shape[0]-1];vsel=np.arange(0,s.shape[1],2)
                        sx=s[mask][:,vsel];ux=u[mask][:,vsel];base=original[0][:,mask][:,:,vsel]
                        W,measured=world.field(sx,ux,donors(sx,ux,c,recipe['seam']))
                        if not np.isfinite(W).all():continue
                        circumference=np.linalg.norm(W[2],axis=-1).mean(axis=1)
                        k0=float(abs(spatial.targets.geom.curvature(W)[3]).max())
                        row=dict(rigid=kk,shape=recipe,physical=k0,charts=measured,references=[])
                        rec['evaluated'].append(row)
                        for alpha in fitclock.propose(edges,c,L,cfg['strut'],test['lower'],test['upper']):
                            M=fitclock.Clock(edges,c,L,cfg['strut'],alpha)
                            G=M.fit(sx[:,0],circumference,plan['degree'],plan['gauss'],plan['depth'])
                            item=dict(alpha=list(alpha),pass_gauss=G['gauss'])
                            row['references'].append(item)
                            if not G['gauss'] or not fitclock.admits(M,test['lower'],test['upper']):continue
                            T=clocks.mean_budget(M,newpaid,r);item.update(mean=T,ricci=G)
                            if any(q['excluded'] for q in T):continue
                            gram=spectrum(W,sx,M);item['gram']=gram
                            score=merit(gram,k0,0.,rad)+3*max(0.,-min(v['final_physical_height_bearing_jacobian'] for v in measured))
                            possibilities.append((score,kk,len(rec['evaluated'])-1,len(row['references'])-1,world,M))
                        write()
                if not possibilities:
                    rec['status']='No retained cylinder, chart and two-curved-leg reference met all preceding gates'
                    write();continue
                _,kk,ii,jj,world,M=min(possibilities,key=lambda v:v[:4])
                rec['selected']=[kk,ii,jj];c=world.c
                pre=[];map_read=[]
                extra=thin_grid(L,c,world.options,2*np.pi*(np.arange(plan['seam_angles'])+.37)/plan['seam_angles'],plan['seam_depth'])
                coords=list(coords)+[extra]
                for s,u in coords:
                    v,row=world.field(s,u,donors(s,u,c,world.options['seam']));pre.append(v);map_read.append(row)
                rec['initial_material_maps']=map_read
                def applymap(P):
                    tmp=[op.apply(w) for w in P]
                    return [a[0] for a in tmp],[a[1] for a in tmp]
                def calculate(ws):
                    out=[]
                    k=[float(abs(spatial.targets.geom.curvature(y)[3]).max()) for y in ws]
                    for j in (0,1):
                        form=spectrum(ws[j],sp[j][0],M)
                        contact=float(spatial.cone.bends.contacts(ws[j],hard,rad,18)[0].max())
                        bend0=max(k[j],*k[2:]);out.append(dict(metric=form,curvature=bend0,regular_curvature=k[j],thin=k[2:],
                            contact=contact,score=merit(form,bend0,contact,rad)))
                    return out
                fields,initial_ambient=applymap(pre)
                current=calculate(fields);rec.update(initial=current,initial_ambient=initial_ambient,steps=[])
                step_opt=plan['shape_steps']
                for stage in range(step_opt['stages']):
                    coef,step=bend.choose([fields[0],*fields[2:]],[coords[0],*coords[2:]],M,hard,r,L,op,step_opt,c,stage)
                    drift=[bend.apply(w,chart,c,L,step_opt,stage,coef)-w for w,chart in zip(pre,coords)]
                    step['amplitudes']=[];best=None
                    for amp in step_opt['amplitudes']:
                        nxt=[v+amp*d for v,d in zip(pre,drift)]
                        post,reports=applymap(nxt);actual=calculate(post)
                        step['amplitudes'].append(dict(scale=amp,readings=actual,ambient=reports))
                        if all(x['score']<y['score']-1e-6 for x,y in zip(actual,current)):
                            score=max(x['score'] for x in actual)
                            if best is None or score<best[0]:best=(score,amp,nxt,post,actual)
                    step['accepted']=0
                    if best is not None:_,step['accepted'],pre,fields,current=best
                    step['control']=save(f'height-graph-step-{i}-{stage}.npz',coeff=coef);rec['steps'].append(step);write()
                sx,ux=coords[-1];edgefield=fields[-1]
                rec['additional_seams']=dict(peak=spatial.rescue.peak_info(edgefield,sx,ux),archive=save(f'four-actual-seams-{i}.npz',s=sx,v=ux,W=edgefield))
                rec['full']=[];rec['thin']=[]
                def post_chart(w):
                    V=legs.rigid(w,c,False);h=V[...,0]+1j*V[...,1]
                    js=V[1,...,2]*(h[2]/h[0]).imag-V[2,...,2]*(h[1]/h[0]).imag
                    return dict(minimum_horizontal_radius=float(abs(h[0]).min()),minimum_bearing_height_jacobian=float(js.min()))
                rec['final_cylinder_chart']=[post_chart(w) for w in fields]
                for j in (0,1):
                    s,u=sp[j];w=fields[j];actual=spatial.parent.actual(w,hard,kh)
                    source=cp.collar(s[-1],u[-1],L,beta,arc['sample'])
                    rec['full'].append(dict(reading=current[j],actual=actual,
                        peak=spatial.rescue.peak_info(w,s,u),hard_error=dict(lower=np.max(abs(w[:,0]-full[j]['W'][:,0]),axis=(1,2)).tolist(),
                            upper=np.max(abs(w[:,-1]-source),axis=(1,2)).tolist()),
                        archive=save(f'positive-two-leg-cylindrical-world-{i}-{j}.npz',**dict(full[j],W=w,preimage=pre[j],
                                     quaternion=c.Q,axis_center=c.center,clock_weights=M.weights,
                                     left_clock=M.segments[0]['coeff'],right_clock=M.segments[1]['coeff']))))
                    s,u=th[j];w=fields[j+2]
                    rec['thin'].append(dict(peak=spatial.rescue.peak_info(w,s,u),metric=spectrum(w,s,M),
                        archive=save(f'positive-two-leg-cylindrical-collar-{i}-{j}.npz',s=s,v=u,W=w)))
                rec['status']='Complete positive height graphs built, both material layouts and their true hard collars measured';write()
        doc.update(status='complete',scope='The new physical body uses two independent positive radial graphs and the same exact cylinder. The final true boundary restoration and the final ambient diameter map are read after the regular graph construction. All selected lapse and radius data stay fixed during physical shape steps. Finite metric, curvature and ball samples are separated from the proved hard distances and cap contact conditions.');write()
    except BaseException as exc:
        doc.update(status='partial',issue=repr(exc));write();raise
if __name__=='__main__':main()
