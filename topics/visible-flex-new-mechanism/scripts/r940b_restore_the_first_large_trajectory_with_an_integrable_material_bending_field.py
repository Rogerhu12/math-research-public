"""Recover the first large B0 trial and spread its labelled displacement over a full material bending field."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_continue_a_real_multitime_B11_return_with_large_material_rotations_and_joint_xyz import restore
from r940b_continue_each_physical_quaternion_return_by_a_global_energy_preserving_angular_velocity import (
    source,checkpoint_io,MomentProjection,SCIENCE,listify,measured)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import STACK
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,ID
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import (
    DeformedSurface,Labels,key,label,reading,combined,merit,endpoint_shape,gather)
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import diameter
from r940b_three_physical_fibre_translations_of_true_material_constellations import Anchors,UnitSpeedBend
from r940b_spatial_hessians_and_two_alignment_components_on_a_large_material_swing import SpatialModes,speed
from r940b_initial_diameter_from_a_closed_vertex_cycle_and_normal_ball_winding import full_mesh_diameter
from r940b_a_two_dimensional_material_coordinate_for_a_whole_surface_circular_bend import MaterialBend,optimize_material
from r940b_physical_curvature_and_contact_jet_updates_with_free_terminal_tangents import offers


def compact(rows,D):
    return dict(union=combined(rows,D),phases=[{k:r[k] for k in ('time','eta','metric_label','curvature','curvature_label',
        'ball','free_ball','all_eight_ordered_and_signed_contact_extrema','original_ordered_contact',
        'material_lower','material_finite_upper','single_chord_certificates')} for r in rows])


class Source:
    def __init__(self,surface,path,state,coords):
        self.surface=surface;self.path=path;self.nodes={};self.large={};self.modes={}
        row=state['recoverable_large_motion_restoration_seed'];self.index=row['index'];j,k,self.gain=self.index
        self.co=coords[row['full_spatial_coefficients_key']];self.centres=coords[row['spatial_kernel_centres_key']]
        self.slow=bool(row['spatial_slow_release']);self.donor_info=row['ambient_motion'];self.op=None
        self.axis=state['axis_trials'][j]['axis'];self.angle=state['axis_trials'][j]['angle']
        if self.donor_info:
            a=self.donor_info;self.labels=[key(x) for x in a['labels']]
            if a['kind']=='unit-speed contracted material chord':
                ratio=a['prescribed_terminal_chord']/a['source_diameter_chord']
                self.op=UnitSpeedBend(surface,path,self.labels,ratio,a['width_fraction'],a['orientation_radians'],a['hand'],
                                      a['preserves_original_first_geometric_velocity'])
            else:
                self.op=Anchors(surface,path,self.labels,a['kind'],a['width_fraction'],a['contraction'],a['turn_axis'],
                                a['turn_radians'],a['preserves_original_first_geometric_velocity'])
        else:self.labels=[]
    def base(self,g,t):
        key0=g,float(t)
        if key0 not in self.nodes:self.nodes[key0]=endpoint_shape(self.surface,g,self.path,float(t),(1.,0.,0.),0.)[0]
        return self.nodes[key0]
    def original_large(self,g,t):
        key0=g,float(t)
        if key0 not in self.large:
            if self.op is None:y=endpoint_shape(self.surface,g,self.path,float(t),self.axis,self.angle)[0]
            else:y=self.op.apply(self.base(g,t),float(t),[g.index[v] for v in self.labels])[0]
            if g not in self.modes:self.modes[g]=SpatialModes(g.sphere,self.centres,.23,4)
            m=self.modes[g]
            if self.co.shape!=(2*m.k,3):raise ValueError('original all-Cartesian degree or stored coefficient shape differs')
            gain=self.gain*((1.-(1.-speed(t))**8) if self.slow else 1.)
            self.large[key0]=y+gain*m.delta(t,self.co)
        return self.large[key0]


def main(donor,energy,joint,large,out):
    out.mkdir(parents=True,exist_ok=True)
    ep,eb=source(energy,'two-unitary-exact-position-arcs.npz');jp,jb=source(joint,'joint-material-time-xyz-rotations.npz')
    lp,lb=source(large,'large-material-and-cartesian-state.npz')
    if (not lb['complete'] or lb['parent_joint_run']!=46575635667 or lb['fixed_metric']!=ID or lb['branch_index']!=0 or
        lb['accepted_material'] or lb['accepted_spatial'] or not jb['complete'] or eb['complete'] or len(eb['branches'])!=1):
        raise ValueError('expected the completed first large B0 observations and actual stable first trajectory')
    def arrays(p):
        with np.load(p,allow_pickle=False) as f:return {k:f[k] for k in f.files}
    en=arrays(ep);jt=arrays(jp);lg=arrays(lp)
    st=dict(complete=False,source_run=46586296460,source_fixed_metric=ID,previous_report=lb['measured_large_amplitude_trial_and_its_actual_geometry'],
        previous_science_ns=lb['exclusive_scientific_ns'],new_physical=0,new_material=0,qualified=False,designs=[],recoveries=[],
        continuous_Gram_verified=False,continuous_reach_verified=False,directed_material_amplitude_verified=False)
    accum={};timer={}
    @checkpoint_io
    def save():
        frame=STACK[-1] if STACK else None
        open_ns=max(0,perf_counter_ns()-timer['begin']-frame[0]) if frame is not None and frame is timer.get('frame') else 0
        st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())+open_ns;st['science']=SCIENCE
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(st,separators=(',',':'),default=listify,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
        tmp=out/'coords.tmp.npz';np.savez_compressed(tmp,**accum);tmp.replace(out/'material-bend-and-Hermite.npz')
    @measured('B0_full_surface_bending_in_one_material_coordinate_and_spatiotemporal_neighborhood_restoration')
    def compute():
        timer.update(begin=perf_counter_ns(),frame=STACK[-1])
        world,_=actual(donor);f=Fields();surface=DeformedSurface(world,f,en)
        path,current=restore(MomentProjection(world,en),en,eb,jt,jb);src=Source(surface,path,lb,lg)
        tags,pairs,aliases=gather(eb['branches'][0],current,jb);tags=set(tags);pairs=set(pairs);tags.update(src.labels)
        witnesses=lb['native_large_swing_witnesses']
        for w in witnesses:tags.update(key(v) for v in w['source_material'])
        for table in lb['full']:
            for q in table['actual']:
                if len(table['index'])!=3:raise ValueError('incomplete physical trial identity')
                tags.update((key(q['metric_label']),key(q['curvature_label'])))
                for z in q['all_eight_ordered_and_signed_contact_extrema']:
                    a,b=key(z['source']),key(z['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(z['sign'])))
        pair=[key(p) for _,p in jb['initial_D_witness']['sites']];tags.update(pair)
        gs=[Labels(surface,f,r,sorted(tags),sorted(pairs),witnesses,size) for r,size in
            (((40,59,.328),900),((59,86,.714),1400),((83,118,.216),None))]
        for g in gs:g.large_pairs=[tuple(g.index[v] for v in pair)]
        g,h,fine=gs;D=max(lb['sampled_D'],float(diameter(np.vstack([k.Y[ConvexHull(k.Y[:,0]).vertices,0] for k in gs]))[0]))
        clocks=((.21,.42,.62,.82,1.),(.13,.34,.51,.71,.91,1.),tuple(np.linspace(0.,1.,15)))
        st.update(sampled_D=D,labels_in_every_rule=sorted(tags),all_carried_ordered_contacts=sorted(pairs),seam_aliases=aliases)
        st['conditional_initial_full_diameter']=full_mesh_diameter(surface,f,44);save()
        ia,ib=g.large_pairs[0];Yend=src.original_large(g,1.);goal=float(np.linalg.norm(Yend[ib,0]-Yend[ia,0]))
        st['two_material_points']=pair;st['restored_actual_large_chord']=goal
        st['true_donor_constituent']=dict(index=src.index,physical_design=src.donor_info,periodic_width=.23,degree=4,gain=src.gain,
                                         matching_saved_spatial_coefficients=True,slow=src.slow)
        def shape(k,t,candidate,updates):
            mode,op,co=candidate
            y=src.original_large(k,t) if mode=='previous large' else src.base(k,t)
            if mode=='material bend':y=op.apply(y,k.sphere,t,co)
            for step,gain in updates:y=y+gain*step.value(k,t)
            return y
        def views(k,tt,candidate,updates):
            return [reading(k,shape(k,float(t),candidate,updates),D,float(t)) for t in tt]
        stable=('true stable',None,None);old=('previous large',None,None)
        baselines=[views(k,tt,stable,[]) for k,tt in zip(gs,clocks,strict=True)]
        previous_large=views(g,clocks[0],old,[])
        st.update(stable_on_new_rules=[compact(x,D) for x in baselines],previous_large_on_training=compact(previous_large,D));save()
        fit_ids=np.unique(np.r_[np.linspace(0,g.n-1,190,dtype=int),
            [g.index[key(q[k])] for table in (baselines[0],previous_large) for q in table for k in ('metric_label','curvature_label')]]).astype(int)
        sparse=[(t,src.base(g,t)[fit_ids]) for t in clocks[0]];offers0=[]
        plans=((0.,0.,.06,1.),(.5*np.pi,0.,.06,1.),(np.pi,.48,.08,1.),(1.5*np.pi,-.48,.08,1.),
               (.23*np.pi,.6,.11,.80),(1.23*np.pi,-.55,.10,.86),(.50*np.pi,.22,.06,.43),(.08*np.pi,0.,.04,.20))
        for i,(angle,spin,rim,ratio) in enumerate(plans):
            rec=dict(index=i,parameters=(angle,spin,rim,ratio));st['designs'].append(rec)
            try:
                b=MaterialBend(surface,path,pair,goal,angle,spin,rim,ratio)
                co,hist=optimize_material(b,sparse,g.sphere[fit_ids],g.h[fit_ids],D,np.zeros(3))
                candidate=('material bend',b,co);rows=views(g,clocks[0],candidate,[]);tot=combined(rows,D)
                rec.update(description=b.description(),co=co,rate_fit=hist,observations=compact(rows,D))
                offers0.append((i,candidate,rows,tot))
            except (ArithmeticError,np.linalg.LinAlgError,ValueError) as e:rec['unresolved']=str(e)
            save()
        offers0.append((-1,old,previous_large,combined(previous_large,D)))
        far=[v for v in offers0 if v[3]['material_lower_over_sampled_D']>=.3]
        a=min(far or offers0,key=lambda v:merit(v[3],D));b=min(offers0,key=lambda v:merit(v[3],D))
        # Preserve an opportunity to update the genuinely small-strain body with completely free XYZ as well.
        candidates={i:(i,c,r) for i,c,r,_ in (a,b)}
        candidates[-2]=(-2,stable,baselines[0])
        finalists=[]
        for i,candidate,train in candidates.values():
            valid=views(h,clocks[1],candidate,[]);updates=[];history=dict(index=i,rounds=[]);st['recoveries'].append(history)
            for turn in range(3):
                snapshots=[(t,shape(g,t,candidate,updates)) for t in clocks[0]]
                fields,meta=offers(g,snapshots,train,D,g.sphere[[ia,ib],0] if i!=-2 else np.empty((0,3)))
                before=merit(combined(train+valid,D),D);rec=dict(models=meta,trial=[]);history['rounds'].append(rec)
                best=None
                for k,(field,info) in enumerate(fields):
                    for gain in (.13,.45,1.):
                        update=(field,gain);r=views(g,clocks[0],candidate,updates+[update]);v=combined(r,D)
                        tr=dict(k=k,gain=gain,training=v);rec['trial'].append(tr)
                        if merit(v,D)>before+.015:continue
                        vv=views(h,clocks[1],candidate,updates+[update]);total=combined(r+vv,D);score=merit(total,D)
                        tr['both']=total
                        if score<before-1.e-9 and (best is None or score<best[0]):best=(score,update,info,r,vv)
                if best is None:save();break
                _,update,info,train,valid=best;field,gain=update;updates.append(update);prefix=f'{i}_{turn}'
                for name,v in (('sites',field.sites),('times',field.times),('co',field.coeff),('anchors',field.locks)):
                    accum[f'{name}_{prefix}']=v
                rec.update(accepted=dict(info,gain=gain),endpoint_position_changes_on_the_two_actual_witnesses=np.linalg.norm(
                    gain*field.value(g,1.)[[ia,ib],0],axis=1));save()
            fine_rows=views(fine,clocks[2],candidate,updates);joint=combined(train+valid+fine_rows,D)
            history.update(fine=compact(fine_rows,D),full=joint,steps=len(updates))
            finalists.append((i,candidate,updates,joint));save()
        old_union=combined(sum(baselines,[]),D)
        def is_active(row):
            return row['curvature']<=max(1.,old_union['curvature'])+1e-8 and row['ball']<=max(3e-8,old_union['ball'])+1e-10
        feasible=[v for v in finalists if is_active(v[3]) and merit(v[3],D)<merit(old_union,D)-1e-9]
        large_offers=[v for v in finalists if v[3]['material_lower_over_sampled_D']>=.3]
        if large_offers:
            i,c,v,q=min(large_offers,key=lambda s:merit(s[3],D))
            st['measured_large_recovery']=dict(index=i,steps=len(v),final=q,kept_as_exploratory=not is_active(q))
        if feasible:
            i,c,v,q=min(feasible,key=lambda s:merit(s[3],D));st.update(new_physical=1,accepted=dict(index=i,mode=c[0],steps=len(v),final=q))
        st.update(complete=True,independent_whole_phase_rules=clocks,original_new_rule_union=old_union)
    try:compute()
    except Exception as error:st['error']=type(error).__name__+': '+str(error);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','new_physical','new_material','accepted','measured_large_recovery',
            'original_new_rule_union','conditional_initial_full_diameter','exclusive_scientific_ns')},separators=(',',':'),default=listify),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('donor','energy','joint','large','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();main(a.donor,a.energy,a.joint,a.large,a.out)
