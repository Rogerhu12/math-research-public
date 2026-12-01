"""Continue two complete B1 spatial surfaces with freely varying material level functions and their actual integrated Cartesian positions."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_minimum_spatial_cost_for_labelled_motion_at_constant_endpoint_cross_covariance import squared_parities,centered
from r940b_integrable_spatial_positions_from_distinct_material_time_poles import full_model
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,key,label,reading,merit
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved
from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import packet_certificate
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import compact,diameter,checkpoint_io,measured,SCIENCE,STACK,listify
from r940b_continue_the_measured_cap_poses_using_annular_flux_and_one_corotated_spatial_field import total



from r940b_restore_the_returned_coupled_sheet_positions_for_the_moving_level_curve_solver import restore
from r940b_material_level_curves_and_positive_separated_time_poles_on_the_whole_sphere import changed
from r940b_fit_the_complete_space_time_position_while_its_material_pole_intervals_and_level_curves_move import Fit

ERR=(ValueError,ArithmeticError,np.linalg.LinAlgError)

def main(paths,run_id,out):
    out.mkdir(parents=True,exist_ok=True);tim={};values={}
    state=dict(parent_run=run_id,complete=False,branches=[],new_physical=0,new_material=0,qualified=False,
               continuous_metric_verified=False,complete_reach_verified=False,whole_image_gap_verified=False)
    @checkpoint_io
    def save():
        hull=STACK[-1] if STACK else None
        extra=max(0,perf_counter_ns()-tim['start']-hull[0]) if hull is not None and hull is tim.get('frame') else 0
        state.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+extra)
        f=out/'new.json';f.write_text(json.dumps(state,allow_nan=False,default=listify,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'new.npz';np.savez_compressed(f,**values);f.replace(out/'spatial-shapes-with-variable-real-material-levels.npz')
    @measured('R940B1_complete_material_level_and_spatial_optimization_including_every_actual_metric_and_physical_trial')
    def solve():
        tim.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,orig,old,donors,medium,tags,pairs,inherited_packets=restore(paths)
        rule=((67,107,.421),(95,149,.377),(125,183,.691))
        clocks=[sorted(set(ts)|set(t)|{float(v['time']) for v in inherited_packets}) for ts,t in zip(old['time_grids'],((.413,.641),(.719,),(.677,.927)),strict=True)]
        tags=sorted(set(tags)|{key(p) for group in orig['cap_labels'] for p in group})
        def make():
            return [Labels(shell,f,r,tags,pairs,[],n) for r,n in zip(rule,(910,1480,None),strict=True)]
        gg=make();idx=[ConvexHull(g.Y[:,0]).vertices for g in gg]
        all_labels=[key(label(g,int(k))) for g,ix in zip(gg,idx,strict=True) for k in ix]
        ds,ix=diameter(np.vstack([g.Y[v,0] for g,v in zip(gg,idx,strict=True)]))
        dp=[all_labels[int(i)] for i in ix] if ds>=old['sampled_D'] else list(map(key,old['new_diameter_pair']))
        tags=sorted(set(tags)|set(dp))
        low=Labels(shell,f,rule[0],tags,pairs,[],910)
        # Later shape and packet rows use the actual low-grid extrema and distributed material labels.
        # Carry the whole finite low grid before either independent position grid is assembled.
        refined_tags=sorted(set(tags)|{key(label(low,i)) for i in range(low.n)})
        gg=[low]+[Labels(shell,f,r,refined_tags,pairs,[],n)
                  for r,n in zip(rule[1:],(1480,None),strict=True)]
        D=max(float(ds),float(old['sampled_D']))
        for g in gg:
            g.cap_packets=[np.asarray([g.index[key(v)] for v in group],int) for group in orig['cap_labels']]
            g.large_pairs=[tuple(g.index[key(v)] for v in pair) for pair in (dp,old['new_diameter_pair'])]
        axes=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3.)
        model=full_model(axes,D)

        state.update(fixed_metric=old['fixed_metric'],previous_selected=old.get('accepted'),
                     previous_exclusive_scientific_ns=old['exclusive_scientific_ns'],sampled_D=D,
                     carried_labels=tags,carried_contacts=pairs,new_diameter_pair=dp,time_grids=clocks,
                     inherited_packet_time_labels=inherited_packets,base_model=model.spec(),grids=rule)
        results=[];base=None;Z0=np.zeros(6*len(model.poles.mid)+1)
        for bi,(kin,tag,src) in enumerate(donors):
            b=dict(index=bi,kind=kin,received=tag,local=[],full=[],fine=[],fits=[]);state['branches'].append(b)
            g0=gg[0];cache={}
            def at(g,t,reg):
                if g is g0 and (t,reg) in cache:return cache[t,reg]
                y,_=src.at(g,t,reg);S=g.sphere if reg or not src.mp else moved(g.sphere,t,src.mp,True)
                if g is g0:cache[t,reg]=(y,S)
                return y,S
            def observe(g,ts,mod,q):
                sets=[];hull=[]
                for reg in ((True,False) if src.mp else (True,)):
                    rows=[]
                    for t in ts:
                        y,S=at(g,t,reg)
                        if q is not None and t!=0.:
                            yy=np.empty_like(y)
                            for k in range(0,len(y),768):
                                sl=slice(k,k+768);yy[sl]=mod.apply(y[sl],mod.field(S[sl]),t,q)
                            y=yy
                        row=reading(g,y,D,t)
                        if reg:
                            v=packet_certificate(g.Y[:,0],y[:,0],g.cap_packets)['absolute_lower']
                            for pkt in inherited_packets:
                                if abs(t-pkt['time'])>=1.e-13:continue
                                for p in pkt['packets']:
                                    ii=[g.index[key(l)] for l in p['labels']]
                                    w=np.asarray(p['w'],float);w/=w.sum()
                                    sq,_=squared_parities(centered(g.Y[ii,0],w),centered(y[ii,0],w),w)
                                    v=max(v,np.sqrt(sq.min()))
                            row['material_lower']=max(row['material_lower'],v)
                            if t in (0.,1.):hull.append((t,float(ConvexHull(y[:,0]).volume)))
                        rows.append(row)
                    sets.append(rows)
                z=abs(hull[-1][1]-hull[0][1])/D**3 if len(hull)>=2 else None
                return sets[0],sets[-1],z
            oldrows=[observe(g,cl,None,None) for g,cl in zip(gg,clocks,strict=True)]
            allstable=total(sum([v[0] for v in oldrows],[]),sum([v[1] for v in oldrows],[]),D)
            b['base_full']=allstable;b['base_sampled_endpoint_hull_volume_change']=[a[2] for a in oldrows]
            b['old_observations']=[dict(material=compact(a,D),physical=compact(v,D)) for a,v,z in oldrows]
            if base is None:base=allstable;state['measured_parent']=base
            save()
            rr=oldrows[0][0]+oldrows[0][1]
            pp={(i,j) for i,j,_ in g0.carry if i!=j}
            hot={g0.index[key(v[k])] for v in rr for k in ('metric_label','curvature_label')}
            for v in rr:
                for p in v['all_eight_ordered_and_signed_contact_extrema']:
                    i,j=g0.index[key(p['source'])],g0.index[key(p['target'])]
                    if i!=j:pp.update(((i,j),(j,i)));hot.update((i,j))
            hot.update(i for i,j in pp);hot.update(j for i,j in pp)
            hot.update(i for group in g0.cap_packets for i in group)
            ids=np.unique(np.r_[list(hot),np.linspace(0,g0.n-1,135,dtype=int)]).astype(int)
            memo={n:i for i,n in enumerate(ids)};pairs0=np.array([(memo[i],memo[j]) for i,j in pp],int).reshape(-1,2)
            times=sorted({.19,.41,.64,.82,1.,max(rr,key=lambda x:x['curvature'])['time']})
            body=donors[1-bi][2];third=medium[2]
            rows=[];own=[]
            for t in times:
                for reg in ((True,False) if src.mp else (True,)):
                    y,S=at(g0,t,reg)
                    goal=body.at(g0,t,reg)[0][ids,0];near=third.at(g0,t,reg)[0][ids,0]
                    # The opposing genuine macroscopic body determines position targets
                    # on the stable side. The wider side keeps most of its own spatial displacement.
                    mix=.75 if bi==0 else .17
                    target=(1.-mix)*y[ids,0]+mix*(.75*goal+.25*near)
                    rows.append((t,y[ids],S[ids],g0.Y[ids],g0.h[ids],target))
                    own.append((t,y[ids],S[ids],g0.h[ids],reg))
            solver=Fit(model,rows,D);offers,stats=solver.trials();b['fits']=stats
            offers=[(name+'_'+str(gain),control,gain*q) for name,control,q in offers for gain in (.32,1.)]
            def probe(mod,q):
                eta=cur=ball=low=0.;x=g0.Y[ids,0];w=np.full(len(ids),1./len(ids))
                for t,y,S,g,reg in own:
                    z=mod.apply(y,mod.field(S),t,q);E,K,_,_,N=spectra(z,g)
                    eta=max(eta,float(np.max(abs(E))));cur=max(cur,float(.1*D*np.max(abs(K))))
                    if len(pairs0):
                        i,j=pairs0.T;d=z[j,0]-z[i,0]
                        ball=max(ball,float(np.max(.2*D*abs(np.einsum('ij,ij->i',d,N[i]))-np.einsum('ij,ij->i',d,d))))
                    if reg:
                        sq,_=squared_parities(centered(x,w),centered(z[:,0],w),w)
                        low=max(low,np.sqrt(sq.min()))
                return dict(eta=eta,curvature=cur,ball=ball,material_lower_over_sampled_D=low/D)
            tested=[]
            for k,(name,p,q) in enumerate(offers):
                try:
                    mod=changed(model,p);z=probe(mod,q)
                    tested.append((k,name,p,q,z))
                    b['local'].append(dict(index=k,name=name,physical=z,level_controls=p))
                except ERR as err:b['local'].append(dict(index=k,name=name,error=str(err)))
            if not tested:save();continue
            moderate=[v for v in tested if v[4]['material_lower_over_sampled_D']>=.2]
            picks=[min(tested,key=lambda v:merit(v[4],D)),max(tested,key=lambda v:v[4]['material_lower_over_sampled_D'])]
            if moderate:picks.append(min(moderate,key=lambda v:merit(v[4],D)))
            full=[]
            for k,name,p,q,z in {v[0]:v for v in picks}.values():
                code='b'+str(bi)+'_q'+str(k);values[code]=q;values[code+'_levels']=p
                try:
                    mod=changed(model,p);a,v,h=observe(g0,clocks[0],mod,q);u,w,h2=observe(gg[1],clocks[1],mod,q)
                    zz=total(a+u,v+w,D)
                    b['full'].append(dict(tag=code,source=name,union=zz,material=compact(a+u,D),physical=compact(v+w,D),
                        sampled_endpoint_hull_volume_change=[h,h2],level_geometry=mod.poles.spec(),level_controls=p))
                    full.append((code,mod,q,zz,a+u,v+w))
                except ERR as err:b['full'].append(dict(tag=code,error=str(err)))
                save()
            if not full:continue
            low=min(full,key=lambda v:merit(v[3],D));hi=max(full,key=lambda v:v[3]['material_lower_over_sampled_D'])
            for code,mod,q,z,a,v in {k[0]:k for k in (low,hi)}.values():
                try:
                    u,w,h=observe(gg[2],clocks[2],mod,q);st=total(a+u,v+w,D)
                    b['fine'].append(dict(tag=code,union=st,material=compact(u,D),physical=compact(w,D),
                                         sampled_endpoint_hull_volume_change=h))
                    results.append((bi,code,st))
                except ERR as err:b['fine'].append(dict(tag=code,error=str(err)))
                save()
        keep=[v for v in results if v[2]['curvature']<=max(1.,base['curvature'])+1.e-8
              and v[2]['ball']<=max(3.e-8,base['ball'])+1.e-10 and merit(v[2],D)<merit(base,D)-1.e-9
              and (base['material_lower_over_sampled_D']<.3 or v[2]['material_lower_over_sampled_D']>=.3)]
        if keep:state.update(accepted=min(keep,key=lambda v:merit(v[2],D)),new_physical=1)
        broad=[v for v in results if v[2]['material_lower_over_sampled_D']>=.3]
        if broad:state['wide_actual']=min(broad,key=lambda v:merit(v[2],D))
        state.update(complete=True,results=results,volume_scope='finite convex hulls on the actual labelled grid, without a full image cover')
    try:solve()
    except Exception as err:state['error']=type(err).__name__+' '+str(err);raise
    finally:
        save();print(json.dumps({k:state.get(k) for k in ('complete','parent_run','error','new_physical','measured_parent','accepted','wide_actual','results','exclusive_scientific_ns')},
              default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('paths',nargs=11,type=Path);a.add_argument('parent_run',type=int);a.add_argument('out',type=Path)
    v=a.parse_args();main(v.paths,v.parent_run,v.out)
