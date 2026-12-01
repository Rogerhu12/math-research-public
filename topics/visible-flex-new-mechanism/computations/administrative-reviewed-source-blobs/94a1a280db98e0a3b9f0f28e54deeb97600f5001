"""Jointly change two physical B1 endpoints on one original material metric and retain their true image loads."""
import argparse
from copy import copy
from fractions import Fraction
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import cKDTree,QhullError
from r940b_restore_the_true_variable_pole_positions_before_freeing_both_spatial_endpoints import restore
from r940b_two_complete_positive_rational_endpoint_surfaces_and_their_native_material_jets import TwoEnds,rational_sites
from r940b_fit_two_moving_physical_ends_at_fixed_metric_with_an_entire_image_shape_load import solve_positions,farthest,keep_whole_image_chord
from r940b_rational_whole_endpoint_hulls_and_two_handed_material_displacements import certificate
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,key,label,native_labels,reading
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_opposite_cap_packets_and_complete_physical_height_twist_controls import packet_certificate
from r940b_minimum_spatial_cost_for_labelled_motion_at_constant_endpoint_cross_covariance import centered,squared_parities
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    compact,diameter,checkpoint_io,measured,SCIENCE,STACK,listify)

ERR=(ValueError,ArithmeticError,np.linalg.LinAlgError,QhullError)


def source_and_material(src,g,t,reg):
    y,_=src.at(g,t,reg)
    s=g.sphere if reg or not src.mp else moved(g.sphere,t,src.mp,True)
    return y,s


def actual_field(model,y,S,t,p):
    out=np.empty_like(y)
    for i in range(0,len(y),640):
        k=slice(i,i+640);out[k]=model.at(y[k],model.field(S[k]),t,p)
    return out


def score(x):
    return (x['gram']+3*max(0.,x['curvature']-1)+60*max(0.,x['ball_over_D_squared'])+
            2*max(0.,.3-x['material'])+2*max(0.,.06-x['image']))


def main(paths,run,out):
    out.mkdir(parents=True,exist_ok=True);arrays={};timer={}
    st=dict(parent_run=run,complete=False,new_spatial_acceptances=0,independent_endpoint_constructions=0,
            qualified=False,all_time_metric_verified=False,continuous_reach_verified=False,branches=[])
    @checkpoint_io
    def save():
        H=STACK[-1] if STACK else None
        extra=max(0,perf_counter_ns()-timer['start']-H[0]) if H is not None and H is timer.get('frame') else 0
        st.update(exclusive_scientific_ns=sum(x['exclusive_ns'] for x in SCIENCE.values())+extra,science=SCIENCE)
        v=out/'new.npz';np.savez_compressed(v,**arrays);v.replace(out/'two-full-rational-physical-endpoint-positions.npz')
        v=out/'new.json';v.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');v.replace(out/'summary.json')
    @measured('R940B1_complete_two_moving_physical_endpoints_whole_hull_partner_and_all_cartesian_updates')
    def solve():
        timer.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,orig,old,donors,tags,pairs,packets,peaks,oldtimes=restore(paths)
        rp=rational_sites(4);parts,uv=native_labels(np.asarray(rp,float))
        packet_tags=[key([k,*p]) for k,p in zip(parts,uv,strict=True)]
        cap=[[key(p) for p in rows] for rows in orig['cap_labels']]
        tags=sorted(set(tags)|set(packet_tags)|set(v for rows in cap for v in rows))
        rules=((69,111,.473),(97,151,.317),(127,187,.715))
        low=Labels(shell,f,rules[0],tags,pairs,[],980)
        all_low=[key(label(low,i)) for i in range(low.n)]
        extra=sorted(set(tags)|set(all_low))
        grids=[low]+[Labels(shell,f,r,extra,pairs,[],b) for r,b in zip(rules[1:],(1560,None),strict=True)]
        times=[sorted(set(ts)|{0.,1.,new}|{float(z['time']) for z in packets})
               for ts,new in zip(old['time_grids'],(.381,.729,.873),strict=True)]
        for g in grids:g.cap_packets=[np.array([g.index[k] for k in rows],int) for rows in cap]
        peak_items=[]
        for kind in ('metric_label','curvature_label','ball'):
            seen=set()
            for val,tag,keyname in sorted(peaks,key=lambda z:-z[0]):
                if keyname==kind and tag not in seen:
                    peak_items.append(tag);seen.add(tag)
                if len(seen)>=7:break
        peak_idx=[low.index[v] for v in peak_items]
        s_extra=list(low.sphere[peak_idx,0])
        model=TwoEnds.around(s_extra,3)
        reference=[]
        for g in grids:
            K=spectra(g.Y,g.h)[1].prod(axis=1);i,j=int(np.argmin(K)),int(np.argmax(K))
            reference.append(dict(minimum=float(K[i]),maximum=float(K[j]),minimum_label=label(g,i),maximum_label=label(g,j)))
        st.update(frozen_metric=old['fixed_metric'],fixed_reference_source='the original full registered B11.Y first form',
            previous_exclusive_scientific_ns=old['exclusive_scientific_ns'],sampled_original_reference_Gauss=reference,
            registered_and_physical_times=times,old_material_labels=tags,old_normal_contacts=pairs,
            rational_field=model.spec(),grid_rules=rules)
        oldpair=list(map(key,old['new_diameter_pair']))
        held=[(low.index[a],low.index[b]) for a,b,_ in pairs]
        for branch,(kind,identity,src) in enumerate(donors):
            log=dict(donor_kind=kind,selected_parent=identity,local=[],complete_fields=[],recorded_spatial_trials=0)
            st['branches'].append(log)
            # Add genuinely changed initial and terminal geometries. The reference h never changes.
            Y1,_=source_and_material(src,low,1.,True)
            Ygoal,_=source_and_material(donors[1][2],low,1.,True)
            F=model.field(low.sphere);seed,other=model.initial_controls(F,low.sphere,low.Y,Y1,low.h)
            log['original_initial_replaced_by_a_complete_material_position']=True
            st['independent_endpoint_constructions']+=1
            core=set(peak_idx)
            for u,v in held:core.update((u,v))
            for row in low.cap_packets:core.update(map(int,row))
            core.update(low.index[p] for p in packet_tags)
            core.update(np.linspace(0,low.n-1,min(100,low.n),dtype=int))
            ids=np.array(sorted(core));idx={int(z):i for i,z in enumerate(ids)}
            train_times={0.,.22,.43,.68,.86,1.}
            oldbr=old['branches'][branch]
            for obs in oldbr.get('old_observations',[]):
                for group in obs.values():
                    rows=group.get('phases',[])
                    for k in ('eta','ball','curvature'):
                        if rows:train_times.add(float(max(rows,key=lambda a:a[k])['time']))
            data=[];ends=[F[ids]]*2
            for t in sorted(train_times):
                for registered in ((True,False) if src.mp and t>0 else (True,)):
                    y,s=source_and_material(src,low,t,registered)
                    field=model.field(s[ids])
                    # Both signs and both physical orders of every old contact enter the model.
                    pp={(idx[u],idx[v]) for u,v in held if u!=v}
                    cur=model.at(y[ids],field,t,seed);P=cur[:,0]
                    T=cur[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.maximum(1.e-20,np.linalg.norm(N,axis=1))[:,None]
                    tree=cKDTree(P);D=farthest(seed[0])[2]
                    for n in (-1,1):
                        _,found=tree.query(P+n*.1*D*N,k=min(3,len(P)))
                        for i,near in enumerate(found):
                            j=next((int(v) for v in near if v!=i),None)
                            if j is not None:pp.update(((i,j),(j,i)))
                    data.append((t,y[ids],field,low.h[ids],np.asarray(sorted(pp),int).reshape(-1,2),registered))
            options=[('physical_endpoint_point_fit',seed),('material_control_samples',other)]
            # Produce a genuinely large unregistered endpoint change, even if the
            # received lower material amplitude came from angular registration.
            # Every terminal control is moved by the same invertible physical axial stretch.
            witness_ids=[low.index[k] for k in packet_tags]
            hints=F[witness_ids,0]@seed[3];i,j,span=farthest(hints)
            macro=seed.copy()
            if span>1.e-10:
                u=(hints[i]-hints[j])/span
                init_upper=farthest(seed[0])[2]
                gain=max(1.,1.64*init_upper/span)
                arm=(seed[3]-seed[3].mean(axis=0))@u
                macro[3]+=(gain-1.)*arm[:,None]*u
                options.append(('genuine_whole_image_diameter_change',macro))
                chord_weights=F[witness_ids[i],0]-F[witness_ids[j],0]
                log['physical_axial_seed']=dict(axis=u,scale=gain,initial_control_hull_diameter=init_upper,
                    source_same_labels=[packet_tags[i],packet_tags[j]],pre_stretch_terminal_chord=span)
            log['spatial_systems']=[]
            for tag,initial_field in (('direct_fit',seed),('large_physical_endpoint',macro)):
                try:
                    steps,rep=solve_positions(model,initial_field,data,*ends,low.Y[ids,0],Ygoal[ids,0])
                    log['spatial_systems'].append(dict(seed=tag,report=rep))
                    for name,step in steps:
                        for gain in (.22,.65,1.):options.append((tag+'_'+name+'_'+str(gain),initial_field+gain*step))
                        if tag=='large_physical_endpoint' and span>1.e-10:
                            protected,receipt=keep_whole_image_chord(initial_field,step,chord_weights,u)
                            log.setdefault('physical_chord_constraints',[]).append(dict(direction=name,**receipt))
                            options.extend((tag+'_'+name+'_'+k,p) for k,p in protected)
                except ERR as err:log['spatial_systems'].append(dict(seed=tag,error=str(err)))
            offers=[]
            for name,q in options:
                try:
                    DU=farthest(q[0])[2];DV=farthest(q[3])[2]
                    X=F[ids,0]@q[0];Y=F[ids,0]@q[3];ww=np.full(len(ids),1./len(ids))
                    z=dict(gram=0.,curvature=0.,ball_over_D_squared=0.,
                        material=float(np.sqrt(squared_parities(centered(X,ww),centered(Y,ww),ww)[0].min()))/DU,
                        image=max(0.,farthest(Y)[2]-DU,farthest(X)[2]-DV)/(2*DU))
                    for t,y,field,h,pr,reg in data:
                        yy=model.at(y,field,t,q);E,K,_,_,N=spectra(yy,h)
                        if reg:z['gram']=max(z['gram'],float(np.max(abs(E))))
                        z['curvature']=max(z['curvature'],float(.1*DU*np.max(abs(K))))
                        if len(pr):
                            a,b=pr.T;d=yy[b,0]-yy[a,0];nd=np.einsum('nd,nd->n',N[a],d)
                            gap=.2*DU*abs(nd)-np.einsum('nd,nd->n',d,d)
                            z['ball_over_D_squared']=max(z['ball_over_D_squared'],float(gap.max())/DU**2)
                    log['local'].append(dict(name=name,metrics=z));offers.append((name,q,z))
                except ERR as err:log['local'].append(dict(name=name,error=str(err)))
            if not offers:save();continue
            broad=[v for v in offers if max(v[2]['image'],v[2]['material'])>=.3 and v[2]['image']>=.055]
            winners=[min(offers,key=lambda z:score(z[2])),min(broad,key=lambda a:score(a[2])) if broad else
                     max(offers,key=lambda a:(a[2]['image'],a[2]['material']))]
            # Every full trial conservatively uses the directed upper of its changed complete initial body.
            for name,q,z in {v[0]:v for v in winners}.values():
                code=f'b{branch}_{name}';arrays[code]=q
                result=dict(tag=code,per_grid=[]);log['complete_fields'].append(result)
                try:
                    direct=certificate(model,q);result['entire_endpoint_certificate']=direct
                    DU=float(np.nextafter(float(Fraction(direct['initial_diameter_upper'])),np.inf))
                    u=dict(gram=0.,curvature=0.,ball_over_D_squared=-np.inf,
                        material=float(Fraction(direct['material_over_whole_D_lower'])),
                        image=float(Fraction(direct['image_over_whole_D_lower'])))
                    for g,ts in zip(grids,times,strict=True):
                        initial=actual_field(model,g.Y,g.sphere,0.,q)
                        ds,ij=diameter(initial[:,0]);view=copy(g);view.Y=initial
                        view.large_pairs=[ij,tuple(g.index[k] for k in oldpair)]
                        rows=[];geo=[]
                        for t in ts:
                            for reg in ((True,False) if src.mp and t else (True,)):
                                if t in (0.,1.):
                                    S=g.sphere if reg or not src.mp else moved(g.sphere,t,src.mp,True)
                                    yy=initial if t==0. else actual_field(model,g.Y,S,t,q)
                                else:
                                    yy,S=source_and_material(src,g,t,reg);yy=actual_field(model,yy,S,t,q)
                                obs=reading(view,yy,DU,t)
                                if reg:
                                    lo=packet_certificate(initial[:,0],yy[:,0],g.cap_packets)['absolute_lower']
                                    for bind in packets:
                                        if abs(float(t)-bind['time'])>1.e-13:continue
                                        for pkt in bind['packets']:
                                            ix=[g.index[key(l)] for l in pkt['labels']];w=np.array(pkt['w'],float);w/=w.sum()
                                            d,_=squared_parities(centered(initial[ix,0],w),centered(yy[ix,0],w),w)
                                            lo=max(lo,np.sqrt(d.min()))
                                    obs['material_lower']=max(obs['material_lower'],lo)
                                    rows.append(obs);u['gram']=max(u['gram'],obs['eta'])
                                geo.append(obs);u['curvature']=max(u['curvature'],obs['curvature'])
                                u['ball_over_D_squared']=max(u['ball_over_D_squared'],obs['ball']/DU**2)
                        result['per_grid'].append(dict(actual_initial_sampled_diameter=ds,diameter_labels=[label(g,k) for k in ij],
                            material=compact(rows,DU)['phases'],physical=compact(geo,DU)['phases']))
                        save()
                    result['union']=u;result['score']=score(u);log['recorded_spatial_trials']+=1
                except ERR as err:result['unresolved']=repr(err)
                save()
        measured=[(b['donor_kind'],v) for b in st['branches'] for v in b['complete_fields'] if 'union' in v]
        if measured:
            best=min(measured,key=lambda pair:pair[1]['score'])
            wide=max(measured,key=lambda pair:(pair[1]['union']['image'],pair[1]['union']['material']))
            st['best_observed_new_endpoint_body']=[best[0],best[1]['tag'],best[1]['union']]
            st['independent_physical_image_proposal']=[wide[0],wide[1]['tag'],wide[1]['union']]
            # Keep the stable received body available even when no new endpoint body improves on it.
            parent=old.get('accepted') or [None,None,old['measured_parent']]
            v=parent[2];dd=old['sampled_D']
            source_objective=dict(gram=v['eta'],curvature=v['curvature'],ball_over_D_squared=v['ball']/dd**2,
                material=v['material_lower_over_sampled_D'],image=0.)
            st['parent_finite_comparison']=source_objective
            if (best[1]['score']<score(source_objective) and best[1]['union']['gram']<=v['eta'] and
                best[1]['union']['curvature']<=max(1.,v['curvature']) and
                best[1]['union']['ball_over_D_squared']<=max(1.e-10,source_objective['ball_over_D_squared']) and
                (v['material_lower_over_sampled_D']<.3 or best[1]['union']['material']>=.3)):
                st['accepted']=st['best_observed_new_endpoint_body'];st['new_spatial_acceptances']=1
        st['complete']=True
    try:solve()
    except Exception as err:st['error']=type(err).__name__+' '+str(err);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('complete','parent_run','frozen_metric','error',
            'independent_endpoint_constructions','new_spatial_acceptances','best_observed_new_endpoint_body',
            'independent_physical_image_proposal','exclusive_scientific_ns')},default=listify),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('paths',nargs=12,type=Path);parser.add_argument('run',type=int);parser.add_argument('out',type=Path)
    args=parser.parse_args();main(args.paths,args.run,args.out)
