"""Continue the two measured rational B1 endpoint bodies with actual three-dimensional affine paths."""
import argparse
from copy import copy
from fractions import Fraction
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import QhullError
from r940b_restore_the_true_variable_pole_positions_before_freeing_both_spatial_endpoints import restore
from r940b_restore_both_registered_and_physical_sides_of_the_returned_cap_packet_positions import read_report,load_arrays
from r940b_change_both_entire_spatial_endpoints_on_the_frozen_registered_B11_material import source_and_material,actual_field,score
from r940b_two_complete_positive_rational_endpoint_surfaces_and_their_native_material_jets import TwoEnds
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,key,label,reading
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    compact,diameter,checkpoint_io,measured,SCIENCE,STACK,listify)
from r940b_positive_physical_matrix_paths_from_the_two_measured_rational_endpoint_shapes import balanced,fit,frame_at,end_certificate,strictly_positive

ERRORS=(ArithmeticError,ValueError,np.linalg.LinAlgError,QhullError)


def main(paths,out):
    out.mkdir(parents=True,exist_ok=True)
    st=dict(complete=False,qualified=False,source_run=46739532659,branches=[],all_time_verified=False)
    frame={};arrays={}
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        extra=max(0,perf_counter_ns()-frame['start']-fr[0]) if fr is not None and fr is frame.get('ref') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+extra)
        tmp=out/'tmp.npz';np.savez_compressed(tmp,**arrays);tmp.replace(out/'positive-whole-physical-matrices.npz')
        tmp=out/'tmp.json';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json')
    @measured('B1_physical_spatial_matrices_on_the_two_returned_closed_positions')
    def solve():
        frame.update(start=perf_counter_ns(),ref=STACK[-1])
        shell,f,orig,old,donors,tags,pairs,packets,_,_=restore(paths[:-1])
        loc,prev=read_report(paths[-1],'two-full-rational-physical-endpoint-positions.npz')
        parent_arrays=load_arrays(loc)
        if (not prev['complete'] or prev['new_spatial_acceptances'] or prev['parent_run']!=46727691711 or
                prev['frozen_metric']!=old['fixed_metric'] or prev['exclusive_scientific_ns']!=3237758771524):
            raise ValueError('different official two-body return, reference material, or exclusive fee')
        model=TwoEnds(prev['rational_field']['centres'],prev['rational_field']['squared_radii'])
        cases=[prev[k] for k in ('best_observed_new_endpoint_body','independent_physical_image_proposal')]
        tags=set(map(key,tags))|set(map(key,prev['old_material_labels']))
        pairs={(key(a),key(b),int(s)) for a,b,s in list(pairs)+prev['old_normal_contacts']}
        for row in prev['branches']:
            for field in row['complete_fields']:
                for grid in field['per_grid']:
                    tags.update(map(key,grid['diameter_labels']))
                    for obs in grid['material']+grid['physical']:
                        tags.update((key(obs['metric_label']),key(obs['curvature_label'])))
                        for v in obs['all_eight_ordered_and_signed_contact_extrema']:
                            a=key(v['source']);b=key(v['target']);tags.update((a,b))
                            if a!=b:pairs.add((a,b,int(v['sign'])))
        pairs=sorted(pairs);tags=sorted(tags)
        rules=prev['grid_rules']+[[113,157,.237]]
        grids=[Labels(shell,f,rules[0],tags,pairs,[],980)]
        tags=sorted(set(tags)|{key(label(grids[0],i)) for i in range(grids[0].n)})
        for r,cap in zip(rules[1:],(1560,None,2300),strict=True):
            grids.append(Labels(shell,f,r,tags,pairs,[],cap))
        times=prev['registered_and_physical_times']+[sorted({0.,.143,.337,.573,.773,.911,1.})]
        knots=np.array([0.,.23,.49,.74,1.])
        train=sorted(set(knots)|{.12,.36,.62,.88}|
                     {float(row['time']) for b in prev['branches'] for v in b['complete_fields']
                      for g in v['per_grid'] for k in ('eta','curvature','ball')
                      for obs in (g['material'],g['physical']) if obs for row in [max(obs,key=lambda x:x[k])]})
        st.update(frozen_metric=prev['frozen_metric'],received_fee_ns=prev['exclusive_scientific_ns'],
                  original_frozen_metric_source=prev['fixed_reference_source'],rules=rules,times=times,
                  knots=knots,training_times=train,carried_labels=tags,carried_pairs=pairs,
                  previous_accepted_variable_pole=old.get('accepted'))
        def body(net,t,reg):
            if t in (0.,1.):
                S=net.sphere if reg or not src.mp else moved(net.sphere,t,src.mp,True)
                return actual_field(model,net.Y,S,t,P)
            Y,S=source_and_material(src,net,t,reg)
            return actual_field(model,Y,S,t,P)
        for branch,(_,tag,parent) in enumerate(cases):
            i=next(i for i,b in enumerate(prev['branches']) if any(v['tag']==tag and 'union' in v for v in b['complete_fields']))
            src=donors[i][2];P=parent_arrays[tag]
            log=dict(parent=tag,parent_union=parent,source_lineage=i,pilot=[],full=[])
            st['branches'].append(log);save()
            low=grids[0];white=np.linalg.inv(np.linalg.cholesky(low.h))
            samples={t:body(low,t,True) for t in train}
            tangent={t:white@Y[:,1:3] for t,Y in samples.items()};allT=np.concatenate(list(tangent.values()))
            sim=balanced(allT);single,one=fit(allT)
            variable=[];piece=[]
            for t in knots:
                L,r=fit(tangent[t]);variable.append(L);piece.append(r)
            fix=np.array(variable);fix[[0,-1]]=sim
            frames={'common_scale':np.tile(sim,(len(knots),1,1)),
                    'one_physical_matrix':np.tile(single,(len(knots),1,1)),
                    'five_physical_matrices':np.array(variable),'common_ends_independent_middle':fix}
            log.update(global_fit=one,individual_knot_fits=piece)
            direct={};offers=[]
            active=np.array([(low.index[a],low.index[b]) for a,b,_ in pairs],int).reshape(-1,2)
            for name,A in frames.items():
                try:
                    if not all(strictly_positive(v) for v in A):raise ArithmeticError('nonpositive physical knot')
                    cert=end_certificate(model,P,A);D=float(np.nextafter(float(Fraction(cert['initial_diameter_upper'])),np.inf))
                    m=dict(gram=0.,curvature=0.,ball_over_D_squared=0.,
                        material=float(Fraction(cert['material_over_whole_D_lower'])),image=float(Fraction(cert['image_over_whole_D_lower'])))
                    for t,Y in samples.items():
                        Z=Y@frame_at(knots,A,t);E,K,_,_,N=spectra(Z,low.h)
                        m['gram']=max(m['gram'],float(abs(E).max()));m['curvature']=max(m['curvature'],float(.1*D*abs(K).max()))
                        if len(active):
                            a,b=active.T;v=Z[b,0]-Z[a,0]
                            value=.2*D*abs((N[a]*v).sum(axis=1))-(v*v).sum(axis=1)
                            m['ball_over_D_squared']=max(m['ball_over_D_squared'],float(value.max())/D**2)
                    direct[name]=cert;offers.append((score(m),name,m));log['pilot'].append(dict(name=name,metrics=m))
                except ERRORS as exc:log['pilot'].append(dict(name=name,error=repr(exc)))
            if not offers:save();continue
            best=min(offers,key=lambda e:e[0]);large=[e for e in offers if e[2]['material']>=.3 and e[2]['image']>0]
            wide=min(large,key=lambda e:e[0]) if large else max(offers,key=lambda e:(e[2]['image'],e[2]['material']))
            # Include the minimax-Gram trial separately when it differs from the geometry choice.
            gram=min(offers,key=lambda e:e[2]['gram'])
            for _,name,_ in {v[1]:v for v in (best,wide,gram)}.values():
                code=f'b{branch}_'+name;A=frames[name];arrays[code]=A
                cert=direct[name];D=float(np.nextafter(float(Fraction(cert['initial_diameter_upper'])),np.inf))
                m=dict(gram=0.,curvature=0.,ball_over_D_squared=0.,
                    material=float(Fraction(cert['material_over_whole_D_lower'])),image=float(Fraction(cert['image_over_whole_D_lower'])))
                report=dict(tag=code,complete_endpoint_certificate=cert,observations=[]);log['full'].append(report)
                try:
                    for g,ts in zip(grids,times,strict=True):
                        initial=body(g,0.,True)@A[0];ds,ij=diameter(initial[:,0])
                        view=copy(g);view.Y=initial;view.large_pairs=[ij]
                        registered=[];physical=[]
                        for t in ts:
                            for reg in ((True,False) if src.mp and t else (True,)):
                                Z=initial if t==0. else body(g,t,reg)@frame_at(knots,A,t)
                                row=reading(view,Z,D,t);physical.append(row)
                                if reg:
                                    registered.append(row);m['gram']=max(m['gram'],row['eta'])
                                m['curvature']=max(m['curvature'],row['curvature'])
                                m['ball_over_D_squared']=max(m['ball_over_D_squared'],row['ball']/D**2)
                        report['observations'].append(dict(sampled_initial_D=ds,diameter_labels=[label(g,x) for x in ij],
                            registered=compact(registered,D)['phases'],physical=compact(physical,D)['phases']))
                        save()
                    report['union']=m;report['merit']=score(m)
                except ERRORS as exc:report['error']=repr(exc)
                save()
            done=[v for v in log['full'] if 'union' in v]
            if done:
                win=min(done,key=lambda v:v['merit']);broad=max(done,key=lambda v:(v['union']['image'],v['union']['material']))
                log['best']=[win['tag'],win['union']];log['broad']=[broad['tag'],broad['union']]
                m=win['union']
                log['joint_improvement_over_own_received_field_on_reported_rules']=bool(m['gram']<parent['gram'] and
                    m['curvature']<=parent['curvature'] and m['ball_over_D_squared']<=max(0.,parent['ball_over_D_squared']) and
                    (parent['material']<.3 or m['material']>=.3) and (parent['image']<=0. or m['image']>0.))
        st['complete']=True
    try:solve()
    except BaseException as exc:st['error']=repr(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),source_run=st['source_run'],
            outcomes=[{k:r.get(k) for k in ('parent','best','broad','joint_improvement_over_own_received_field_on_reported_rules')}
                      for r in st['branches']],exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('paths',nargs=13,type=Path);parser.add_argument('out',type=Path)
    args=parser.parse_args();main(args.paths,args.out)
