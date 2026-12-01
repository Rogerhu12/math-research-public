"""Continue the returned joint-endpoint B motions with the true finite positive-frame motion and homogeneous quaternion fields on every time segment."""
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
from r940b_continue_the_two_true_mean_paths_by_nonaffine_anchor_response_and_positive_physical_frames import (
    actual,Fields,Samples,ID,Atlas,carried,sites,assess,brief,good,objective,phase_zero_diameter,SCIENCE,listify)
from r940b_continue_each_true_positive_frame_with_actual_material_pair_deformation import material_contacts
from r940b_continue_the_real_two_coordinate_rotations_using_finite_green_material_loads import RULES as LAST_RULES
from r940b_joint_endpoint_design_for_physical_chord_growth_on_both_saved_positive_frames import Fit
from r940b_directed_material_displacement_upper_over_the_entire_positive_frame_trajectory import prepare,bound
from r940b_homogeneous_rotors_and_time_bernstein_curl_in_the_real_B11_geometry import Homogeneous
from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import to_matrix


RULES=LAST_RULES+((131,256,.633,29),)
def source(path,name):
    a=next(path.rglob(name));return a,json.loads(a.with_name('summary.json').read_text())


def physical(r):
    return np.isfinite([r[k] for k in ('eta','curvature','ball','lower')]).all() and r['curvature']<1. and r['ball']<=3.e-8


def joint_summary(rows,D):
    return dict(eta=max(r['eta'] for r in rows),curvature=max(r['curvature'] for r in rows),
                ball=max(r['ball'] for r in rows),lower_over_sampled_D=max(r['lower'] for r in rows)/D)


def trade(r,base):
    # One objective on the union of actual rules. A candidate may occupy a new physical/metric tradeoff.
    e=r['eta']-base['eta'];a=r['lower_over_sampled_D']-base['lower_over_sampled_D']
    if e>max(.0005,.06*base['eta']) or a<-max(.00015,.035*base['lower_over_sampled_D']):return 1.
    return e-1.25*a


def main(donor,mean,positive,joint,rotation,previous,out):
    out.mkdir(parents=True,exist_ok=True);store={}
    st=dict(parent=46546835910,fixed_metric=ID,branches=[],complete=False,whole_reach_verified=False,
            continuous_material_metric_verified=False,material_amplitude_verified=False)
    @checkpoint_io
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(out/'summary.json')
        tmp=out/'state.tmp.npz';np.savez_compressed(tmp,**store);tmp.replace(out/'homogeneous-quaternion-positions.npz')
    try:
        path,parent=source(previous,'finite-Green-rotation-bodies.npz');_,g240=source(rotation,'rotation-exact-part-bodies.npz');_,g224=source(joint,'endpoint-design-bodies.npz');_,old=source(mean,'mean-field-registered-shapes.npz')
        _,pframe=source(positive,'physical-positive-frames.npz')
        if not parent['complete'] or parent['parent']!=46543194469 or parent['fixed_metric']!=ID:
            raise ValueError('the actual joint-endpoint parent is required')
        for state,p in ((old,46531047982),(pframe,46535432692),(g224,46537998369),(g240,46540549682)):
            if not state['complete'] or state['fixed_metric']!=ID or state['parent']!=p:raise ValueError('wrong retained contact source')
        with np.load(path,allow_pickle=False) as f:
            d={k:f[k] for k in f.files if not k.startswith(('green_position_modes_','co_'))}
        for k in ('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices'):store[k]=d[k]
        @measured('B11_remaining_homogeneous_rotation_trials_exact_time_polynomials_and_union_scoring')
        def compute_from_received_state():
            f=Fields();w,_=actual(donor);G=[Samples(w,f,*r[:3]) for r in RULES];extra=Samples(w,f,143,272,.813)
            D=max(parent['sampled_D'],phase_zero_diameter(extra));st.update(sampled_D=D,original_material_partners=parent['original_material_partners'])
            projection=Homogeneous(w,d);second=Homogeneous(w,d,15,47);tables=prepare(d)
            for i,prior in enumerate(parent['branches']):
                nodes=d[f'accepted_{i}'] if prior['new_spatial'] else d[f'origin_{i}'];frame=d[f'frame_{i}']
                if np.any(nodes[0]) or np.any(frame[0]):raise ValueError('different frozen first material pose')
                store[f'origin_{i}']=nodes;store[f'frame_{i}']=frame
                b=dict(index=i,new_spatial=0,new_material=0,models=[],full=[]);st['branches'].append(b)
                b['actual_parent_spin_replay']=prior['more_resolved_actual_spin_replay'];save()
                cp176=old['branches'][i]['protected_fine'];cp192,h192=material_contacts(G[4],old['branches'][i]['held_out'])
                cp208,h208=material_contacts(G[5],pframe['branches'][i]['held_out']);cp224,h224=material_contacts(G[6],g224['branches'][i]['held_out']);cp240,h240=material_contacts(G[7],g240['branches'][i]['held_out']);cp256,h256=material_contacts(G[8],prior['held_out'])
                contacts=[carried(G[0],old['original_material_partners']),[],[],cp176['raw']+cp176['registered'],cp192,cp208,cp224,cp240,cp256]
                views=[]
                for k,hot in ((0,[]),(8,h256)):
                    co=contacts[k];ids=np.unique(np.r_[sites(G[k],470),hot,[h for _,u,v,_ in co for h in (u,v)]]).astype(int)
                    lk={int(z):l for l,z in enumerate(ids)}
                    views.append((Atlas(G[k],d,ids),[(lk[u],lk[v],sig) for _,u,v,sig in co]))
                base=prior['final']+[prior['held_out']]
                if D!=parent['sampled_D']:
                    base=[brief(assess(Atlas(g,d,np.arange(g.n)),nodes,frame,D,contacts[k],RULES[k][3])) for k,g in enumerate(G)]
                b['baseline']=[brief(r) for r in base]
                sequences=projection.sequences(nodes,frame,second);modes=[];models=[]
                for j,(quat,detail) in enumerate(sequences):
                    cand,trace=projection.physical(nodes,frame,quat);modes.append(cand-nodes)
                    store[f'quaternion_field_{i}_{j}']=quat
                    models.append(dict(index=j,homogeneous_rotation=detail,recovered_position_on_each_segment=trace))
                b['unusable_homogeneous_targets']=projection.failed
                if not modes:
                    b.update(final=b['baseline'],directed_material_upper=prior['directed_material_upper'],
                             more_resolved_actual_spin_replay=prior['more_resolved_actual_spin_replay'])
                    b['held_out']=assess(Atlas(extra,d,np.arange(extra.n)),nodes,frame,D,(),31)
                    save();continue
                modes=np.stack(modes);store[f'quaternion_position_modes_{i}']=modes
                b['nonlinear_rotations']=models
                if np.any(modes[:,0]):raise ArithmeticError('the spatial recovery changed the initial data')
                system=Fit(views,nodes,frame,modes,D);b['joint_designs']=system.archive;save()
                candidates=[(np.eye(len(modes))[j],dict(type='direct physical rotation',rotation=j)) for j in range(len(modes))]
                for trust,weights in ((.25,(1.,10.,80.,.5,.8)),(.65,(.7,14.,100.,2.,5.)),(1.0,(.4,12.,160.,5.,10.))):
                    c,info=system.solve(trust,weights)
                    if c is not None:candidates.append((c,dict(type='combined physical recovery',trust=trust,detail=info)))
                preview=[]
                for j,(c,info) in enumerate(candidates):
                    store[f'co_{i}_{j}']=c;direction=np.einsum('z,zkmd->kmd',c,modes,optimize=True)
                    rec=dict(index=j,details=info,previews=[]);b['models'].append(rec)
                    for scale in (.0035,.015,.065,.25,.65,1.):
                        q=nodes+scale*direction;z=assess(views[-1][0],q,frame,D,(),13,False,2)
                        rec['previews'].append(dict(scale=scale,observation=brief(z)))
                        if z['curvature']<1.10 and z['eta']<.25:preview.append((j,scale,z))
                    save()
                chosen=[]
                for key in (lambda z:z[2]['eta'],lambda z:-z[2]['lower'],lambda z:objective(z[2],base[-1])):
                    for j,s,_ in sorted(preview,key=key)[:2]:
                        if (j,s) not in chosen:chosen.append((j,s))
                def body(j,s):return nodes+s*np.einsum('z,zkmd->kmd',store[f'co_{i}_{j}'],modes,optimize=True)
                pending={x:[] for x in chosen[:5]}
                for k in (8,7,6,5,0,4,3,1,2):
                    active=[x for x,read in pending.items() if all(physical(val) for kk,val in read)]
                    if not active:break
                    atlas=Atlas(G[k],d,np.arange(G[k].n))
                    for j,s in active:
                        v=assess(atlas,body(j,s),frame,D,contacts[k],RULES[k][3]);pending[(j,s)].append((k,brief(v)))
                    del atlas
                    b['full']=[dict(model=j,scale=s,observations=read) for (j,s),read in pending.items()];save()
                initial=joint_summary(base,D);b['sampled_union_before']=initial;ok=[];b['sampled_unions']=[]
                for (j,s),read in pending.items():
                    if len(read)!=len(G) or not all(physical(v) for _,v in read):continue
                    candidate=joint_summary([v for _,v in read],D);merit=trade(candidate,initial)
                    b['sampled_unions'].append(dict(model=j,gain=s,measure=candidate,change=merit))
                    if merit<-1.e-10:ok.append((merit,j,s,read))
                if ok:
                    _,j,s,read=min(ok,key=lambda row:row[0]);q=body(j,s);store[f'accepted_{i}']=q
                    b.update(new_spatial=1,selected_model=j,selected_scale=s,final=[v for _,v in sorted(read)],
                             directed_material_upper=bound(q,frame,f,d,tables))
                else:q=nodes;b.update(final=b['baseline'],directed_material_upper=prior['directed_material_upper'])
                b['more_resolved_actual_spin_replay']=second.replay(q,frame) if ok else prior['more_resolved_actual_spin_replay']
                b['held_out']=assess(Atlas(extra,d,np.arange(extra.n)),q,frame,D,(),31);save()
            st['complete']=True
        compute_from_received_state()
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),D=st.get('sampled_D'),branches=[
            dict(index=b['index'],new_spatial=b['new_spatial'],full=len(b['full']),held_out=brief(b.get('held_out',{})),
                 directed_material_ratio_upper=b.get('directed_material_upper',{}).get('directed_material_ratio_upper'))
            for b in st['branches']],exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','mean','positive','joint','rotation','previous','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.donor,a.mean,a.positive,a.joint,a.rotation,a.previous,a.out)
