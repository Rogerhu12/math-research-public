"""Resume the actual curvature-limited M+ and test a full explicit folded wing with signed contact-aware shape updates."""
import argparse,json
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,aid,put
from r935_area_on_the_shared_r937_open_wings import PORT_PARAMETERS
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import Shell,snapshot
from r935_whole_core_sparse_cartesian_spline_differential import Basis,Surface
from r935_a_flat_full_return_and_bounded_curvature_short_rotational_material import Curved,ID,floatq
from r935_arclength_on_the_pointwise_short_raw_reference import Registration
from r935_whole_shell_search_on_the_bounded_flat_return_material import (
    geometry_passes,score,physical_summary,schedule,linear_system,jac_check,JUNCTION)
from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import geometric
from r935_actual_complete_flat_wing_and_hard_matched_spatial_profiles import ExplicitWing
from r935_positive_two_coordinate_spline_changes_on_the_same_material import material_step,check_chart
from r935_full_log_metric_and_ordered_contact_spline_derivatives import (
    quality,better,proposals,check_log,check_contacts)

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def replay(F,history,cfg):
    S=Shell(F,[],[])
    for h in history:
        if h['kind']=='Cartesian':
            S=Surface(S,Basis(*h['partition']),h['coeff'])
        elif h['kind']=='registration':
            S=Registration(S,h['knots'],h['speed_modes'],h['speed_angles'],cfg['speed_floor'],
                 h['blend'],h['twist'],h['identity_angle'],h['normalize'])
        else:raise ValueError('unknown parent shape operation')
    return S


def fitted(S,nets,angles):
    grids=score(S,nets,angles);ordinary=[g.report() for g in grids]
    return grids,ordinary,quality(grids)


def new_schedule(book,lev,cfg,basis,F,S,which):
    o=schedule(book,lev,which,cfg,basis)
    edge=np.unique(np.r_[float(JUNCTION),[x for a,b,_,_ in F.right for x in (a,b)],S.extra_y if hasattr(S,'extra_y') else []])
    edge=np.unique(np.r_[0.,edge,1.]);q=(.34,.68,.49)[which]
    o.y=np.unique(np.r_[o.y,edge,edge[:-1]+q*np.diff(edge)])
    dy=np.diff(o.y);o.wy=np.r_[dy[0],dy[:-1]+dy[1:],dy[-1]]/2
    o.id=['real folded-return join and distinct whole radial checks',o.id,aid(o.y)]
    return o


def main(cfg,parent):
    b=PublicRun(cfg['seconds'],cfg['cache_mb']);out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    data=json.loads(parent.read_bytes());desc=data['material_descriptor']
    if desc['identity']!=ID or sha(raw(desc))!=data['fixed'] or data['fixed']!=cfg['fixed_hash']:raise ValueError('actual parent fixed-material identity differs')
    F=Curved(b,desc);seed=Shell(F,[],[]);S=replay(F,data['history'],cfg)
    st=dict(fixed=data['fixed'],parent_status=data.get('status'),parent_accepted=data['history'],parent_costs=data['costs'],
            stages=[],history=[],trials=[],operators=[],warm=[],continuous_certificate=False,material_descriptor=desc)
    save=lambda:put(out/'summary.json',st)
    try:
        radial_knots=np.unique(np.r_[0.,1.,F.sample_knots,[1.-floatq(a) for a,p,v in desc['return_speed_terms']],
                                   [floatq(a) for a,p,v in desc['left_speed_squares']],cfg['previous_ys'],
                                   np.linspace(0.,1.,4097)])
        zz=F.reference(radial_knots);v=zz['m']/zz['material_radius'];i=int(np.argmax(v))
        st['actual_prior_V_observation']=dict(radial_nodes=len(v),maximum_sample=float(v[i]),y=float(radial_knots[i]),
             radius_at_complete_return=F.rj,plateau=F.dm,bridge_speed=F.cr)
        print('real prior V grid',st['actual_prior_V_observation'],flush=True)
        partitions={0.,1.};extra=set();selected='actual_parent'
        for j,lev in enumerate(cfg['levels']):
            partitions.update(lev['radial_knots']);partitions.update(np.linspace(0.,1.,lev['radial_intervals']+1))
            # Explicit full wing joins and thin final velocity ramp are maintained on all three physical grids.
            facing=next(a for a,b,v,g in F.right if any(g));cuts=[float(JUNCTION),facing,F.right[-1][0]]
            extra.update(cuts);extra.update(facing-w for w in cfg['widths'])
            partitions.update(1.-d for d in cfg['rim_distances'][j])
            # Do not force an ill-conditioned Cartesian spline into an ulp-sized knot span.
            knots=sorted(partitions|{k for k in extra if k not in (F.right[-1][0],) and min(abs(k-v) for v in partitions)>1e-5})
            basis=Basis(knots,lev['angular_modes'])
            class Mark:pass
            mark=Mark();mark.extra_y=sorted(extra)
            nets=[new_schedule(b,lev,cfg,basis,F,mark,k) for k in range(3)]
            angles=np.linspace(0.,np.pi,lev['phases']).tolist()
            if j==0:
                grids,old,lo=fitted(S,nets[:2],angles);geometry=geometric(S,nets[:2],angles)
                if not geometry_passes(geometry):
                    st['warm'].append(dict(source='actual_parent',reason='actual new grid geometry',geometry=geometry))
                    S=seed;selected='actual unchanged registered shell';grids,old,lo=fitted(S,nets[:2],angles)
                for width in cfg['widths']:
                    for amplitude,shift in cfg['amplitude_shift_pairs']:
                        try:
                            trial=ExplicitWing(F,width,amplitude,cfg['vertical_panels'],shift)
                            G,r,l=fitted(trial,nets[:2],angles)
                            geom=geometric(trial,nets[:2],angles)
                            ok=geometry_passes(geom) and better(r,l,old,lo)
                            tail=[]
                            for g in G:
                                mask=g.y>=float(JUNCTION)
                                c=g.B[mask]@g.B[mask].swapaxes(1,2);tail.append(float(np.max(abs(np.linalg.eigvalsh(c)-1.))))
                            st['warm'].append(dict(width=width,amplitude=amplitude,waist_shift=shift,Gram=r,log_metric=l,
                                geometry=geom,full_return_eta=tail,accepted=ok))
                            print('whole-wing trial',width,amplitude,shift,[a['eta'] for a in r],tail,physical_summary(geom),ok,flush=True)
                            if ok:S=trial;selected=[width,amplitude,shift];old=r;lo=l
                        except FAIL as ex:st['warm'].append(dict(width=width,amplitude=amplitude,waist_shift=shift,failed=str(ex)))
                        save()
            st['start']=selected
            chart_count=0
            for i in range(lev['iterations']):
                G,before,lb=fitted(S,nets[:2],angles);geom=geometric(S,nets[:2],angles)
                D=linear_system(G,S,basis);K=1./max(ph['radius'] for p in geom for ph in p['phases'])
                fd=jac_check(G,D,S,basis,cfg['directions'],cfg['signed_step'])
                fl=check_log(G,D,basis,S,cfg['directions'],cfg['signed_step'])
                fc=check_contacts(S,G,basis,lev['pairs_per_sign'],lev['contact_band'],cfg['directions'][0],cfg['signed_step'])
                controls=dict(level=j,it=i,Gram=fd,log_Gram=fl,contact=fc)
                st['operators'].append(controls);save()
                if not np.isfinite([*fd,*fl,fc['relative']]).all() or max(*fd,*fl,fc['relative'])>cfg['jac_tol']:
                    print('directional failure',controls,flush=True);break
                changed_chart=False
                if chart_count<lev['chart_updates']:
                    checked=check_chart(S,G,D,basis,cfg['directions'][1],cfg['signed_step'])
                    controls['two_coordinate_signed_errors']=checked
                    if np.isfinite(checked).all() and max(checked)<cfg['jac_tol']:
                        for _,cand,record,co in material_step(S,D,basis,nets[:2],angles,lev,before,lb):
                            row=dict(level=j,it=i,kind='triangular registration',**record);st['trials'].append(row)
                            if not record['within_metric_acceptance']:continue
                            ng=geometric(cand,nets[:2],angles);row['geometry']=ng
                            if geometry_passes(ng):
                                row['accepted']=True;S=cand;changed_chart=True;chart_count+=1
                                st['history'].append(dict(kind='two-coordinate spline',partition=basis.name,coeff=co.tolist()))
                                print('accepted chart',j,i,record['min_Dy_and_Dp'],[v['eta'] for v in record['Gram']],flush=True);break
                if changed_chart:
                    G,before,lb=fitted(S,nets[:2],angles);geom=geometric(S,nets[:2],angles)
                    D=linear_system(G,S,basis);K=1./max(ph['radius'] for p in geom for ph in p['phases'])
                    fd=jac_check(G,D,S,basis,cfg['directions'],cfg['signed_step'])
                    fl=check_log(G,D,basis,S,cfg['directions'],cfg['signed_step'])
                    fc=check_contacts(S,G,basis,lev['pairs_per_sign'],lev['contact_band'],cfg['directions'][0],cfg['signed_step'])
                    controls['post_chart_directional']=[fd,fl,fc];save()
                    if not np.isfinite([*fd,*fl,fc['relative']]).all() or max(*fd,*fl,fc['relative'])>cfg['jac_tol']:break
                sys,contacts,candidates=proposals(S,D,basis,K,lev);controls.update(systems=sys,contact_observations=contacts)
                improve=False
                for _,coeff,pred,lp,params in sorted(candidates,key=lambda v:v[0]):
                    if not better(pred,lp,before,lb):continue
                    cand=Surface(S,basis,coeff);_,r,l=fitted(cand,nets[:2],angles)
                    geo=geometric(cand,nets[:2],angles);ok=geometry_passes(geo) and better(r,l,before,lb)
                    st['trials'].append(dict(level=j,it=i,parameters=params,Gram=r,log_metric=l,physics=geo,accepted=ok))
                    print('physical trial',j,i,params,[a['eta'] for a in r],physical_summary(geo),ok,flush=True)
                    if ok:
                        st['history'].append(dict(kind='Cartesian',partition=basis.name,coeff=coeff.tolist()))
                        S=cand;improve=True;break
                save()
                if not improve and not changed_chart:break
            reads=[]
            for k in range(3):
                ph=angles if k<2 else np.linspace(0.,np.pi,2*lev['phases']+1).tolist()
                G,q,l=fitted(S,[nets[k]],ph);g=G[0]
                geometry=geometric(S,[nets[k]],ph);reads.append(dict(Gram=q,log_metric=l,physical=geometry))
                np.savez_compressed(out/('actual-%d-%d.npz'%(j,k)),y=g.y,phi=g.p,first=g.actual@g.actual.swapaxes(1,2),
                                    target=g.L@g.L.swapaxes(1,2))
            st['stages'].append(dict(level=j,grids=reads,holdout_used_to_select=False))
            st['meshes']=write_meshes(S,nets[2],angles,out,snapshot);save()
            print('whole-wing stage',j,[(z['Gram'][0]['eta'],z['Gram'][0]['location'],physical_summary(z['physical'])) for z in reads],flush=True)
        st['status']='finite schedule completed on original bounded-curvature material'
    except Budget as ex:st['status']='public time budget at '+str(ex)
    except FAIL as ex:st['status']='unresolved '+str(ex)
    finally:
        st['costs']=dict(b.work);st['calls']=dict(b.calls);save()
        print(st.get('status','unexpected termination'),len(st['history']),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--parent',type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_bytes()),a.parent)
