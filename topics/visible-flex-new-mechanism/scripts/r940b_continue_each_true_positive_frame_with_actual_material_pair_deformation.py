"""Continue each returned positive-frame motion on its original cubic-in-segment metric law."""
import argparse,json
from pathlib import Path
import numpy as np
from r940b_continue_the_two_true_mean_paths_by_nonaffine_anchor_response_and_positive_physical_frames import (
    actual,Fields,Samples,ID,Atlas,carried,sites,assess,brief,good,objective,phase_zero_diameter,RULES,SCIENCE,listify)
from r940b_continue_the_returned_global_material_paths_with_the_full_closed_mean_coordinate_jacobian import carried_fine,locate
from r940b_joint_endpoint_design_for_physical_chord_growth_on_both_saved_positive_frames import physical_modes,Fit
from r940b_directed_material_displacement_upper_over_the_entire_positive_frame_trajectory import prepare,bound


GRIDS=RULES+((103,208,.317,21),)
def material_contacts(g,r):
    raw,reg,hot=carried_fine(g,r)
    return list(dict.fromkeys(raw+reg)),np.unique(hot)


def main(donor,mean,parent,out):
    out.mkdir(parents=True,exist_ok=True);f=Fields();arrays={}
    st=dict(parent=46537998369,fixed_metric=ID,complete=False,branches=[],
            whole_reach_verified=False,continuous_relative_Gram_verified=False,material_amplitude_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        p=out/'summary.tmp';p.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        p=out/'state.tmp.npz';np.savez_compressed(p,**arrays);p.replace(out/'endpoint-design-bodies.npz')
    try:
        p=next(parent.rglob('physical-positive-frames.npz'));last=json.loads(p.with_name('summary.json').read_text())
        p0=next(mean.rglob('mean-field-registered-shapes.npz'));old=json.loads(p0.with_name('summary.json').read_text())
        if not last['complete'] or last['parent']!=46535432692 or last['fixed_metric']!=ID or [b['new_spatial'] for b in last['branches']]!=[1,0]:
            raise ValueError('expected the true one/zero positive-frame return')
        if not old['complete'] or old['parent']!=46531047982 or old['fixed_metric']!=ID:
            raise ValueError('expected the original 176/192-angle physical contacts')
        with np.load(p,allow_pickle=False) as file:
            d={k:file[k] for k in file.files if k.startswith('origin_') or k.startswith('accepted_') or
               k in ('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices')}
        for k in ('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices'):arrays[k]=d[k]
        w,_=actual(donor);G=[Samples(w,f,*spec[:3]) for spec in GRIDS];extra=Samples(w,f,111,224,.757)
        D=max(last['sampled_D'],phase_zero_diameter(extra))
        st.update(sampled_D=D,original_material_partners=old['original_material_partners']);tables=prepare(d)
        for i,previous in enumerate(last['branches']):
            nodes=d[f'accepted_body_{i}'] if previous['new_spatial'] else d[f'origin_{i}']
            frame=d[f'accepted_frame_{i}'] if previous['new_spatial'] else np.zeros((len(nodes),6))
            if np.any(nodes[0]) or np.any(frame[0]):raise ValueError('the recovered path moved the frozen initial pose')
            arrays[f'origin_{i}']=nodes;arrays[f'frame_{i}']=frame
            b=dict(index=i,new_spatial=0,new_material=0,proposals=[],full=[]);st['branches'].append(b);save()
            b['directed_parent_displacement_upper']=bound(nodes,frame,f,d,tables)
            c=old['branches'][i]['protected_fine'];old192,hot192=material_contacts(G[4],old['branches'][i]['held_out'])
            new208,hot208=material_contacts(G[5],previous['held_out'])
            contacts=[carried(G[0],old['original_material_partners']),[],[],c['raw']+c['registered'],old192,new208]
            views=[]
            for k,hot in ((0,[]),(5,hot208)):
                pairs=contacts[k];actual_ids=[a for _,u,v,_ in pairs for a in (u,v)]
                ids=np.unique(np.r_[sites(G[k],520),actual_ids,hot]).astype(int)
                lookup={int(v):j for j,v in enumerate(ids)}
                view=Atlas(G[k],d,ids);views.append((view,[(lookup[u],lookup[v],sign) for _,u,v,sign in pairs]))
            base=previous['final']+[previous['held_out']]
            if D!=last['sampled_D']:
                base=[brief(assess(Atlas(g,d,np.arange(g.n)),nodes,frame,D,contacts[k],GRIDS[k][3])) for k,g in enumerate(G)]
            b['baseline']=[brief(r) for r in base]
            modes,source=physical_modes(views[1][0],nodes,frame,D);b['direction_source']=source
            if not np.all(modes[:,0]==0):raise ArithmeticError('a physical design direction changed F0')
            arrays[f'physical_modes_{i}']=modes
            model=Fit(views,nodes,frame,modes,D);b['designs']=model.archive;save()
            preview=[]
            for trial,(trust,weights) in enumerate(((.18,(1.,8.,80.,.2,.2)),(.36,(1.,8.,80.,2.,.5)),
                     (.65,(.5,12.,140.,5.,2.)),(1.,(.18,12.,160.,5.,6.)))):
                x,info=model.solve(trust,weights)
                rec=dict(index=trial,trust=trust,details=info,previews=[]);b['proposals'].append(rec)
                if x is None:continue
                arrays[f'design_coeff_{i}_{trial}']=x
                step=np.einsum('j,jkmd->kmd',x,modes,optimize=True)
                for scale in (.25,.65,1.):
                    q=nodes+scale*step;y=assess(views[1][0],q,frame,D,(),13,False,2)
                    rec['previews'].append(dict(scale=scale,**brief(y)))
                    if y['curvature']<1.08 and y['eta']<.20:preview.append((trial,scale,y))
                save()
            chosen=[]
            for key in (lambda z:z[2]['eta'],lambda z:-z[2]['lower'],lambda z:objective(z[2],base[-1])):
                for u,t,_ in sorted(preview,key=key)[:2]:
                    if (u,t) not in chosen:chosen.append((u,t))
            pending={j:[] for j in chosen[:5]}
            # Reuse each complete spatial atlas across the surviving trials, then release its dense arrays.
            for k in (5,4,0,3,1,2):
                active=[z for z,read in pending.items() if all(good(v,base[kk]) for kk,v in read)]
                if not active:break
                atlas=Atlas(G[k],d,np.arange(G[k].n))
                for u,t in active:
                    q=nodes+t*np.einsum('j,jkmd->kmd',arrays[f'design_coeff_{i}_{u}'],modes,optimize=True)
                    v=assess(atlas,q,frame,D,contacts[k],GRIDS[k][3])
                    pending[(u,t)].append((k,brief(v)))
                del atlas
                b['full']=[dict(trial=u,scale=t,rules=r) for (u,t),r in pending.items()];save()
            ok=[(max(objective(v,base[k]) for k,v in read),u,t,read) for (u,t),read in pending.items()
                if len(read)==len(G) and all(good(v,base[k]) for k,v in read)]
            if ok:
                _,u,t,read=min(ok,key=lambda z:z[0]);q=nodes+t*np.einsum('j,jkmd->kmd',arrays[f'design_coeff_{i}_{u}'],modes,optimize=True)
                arrays[f'accepted_{i}']=q;b.update(new_spatial=1,selected_trial=u,selected_scale=t,final=[v for _,v in sorted(read)])
                b['directed_final_displacement_upper']=bound(q,frame,f,d,tables)
            else:
                q=nodes;b.update(final=b['baseline'],directed_final_displacement_upper=b['directed_parent_displacement_upper'])
            b['held_out']=assess(Atlas(extra,d,np.arange(extra.n)),q,frame,D,(),25);save()
        st['complete']=True
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),D=st.get('sampled_D'),branches=[
            dict(index=b['index'],new_spatial=b['new_spatial'],full=len(b['full']),held_out=brief(b.get('held_out',{})),
                 directed_material_ratio_upper=b.get('directed_final_displacement_upper',{}).get('directed_material_ratio_upper'))
            for b in st['branches']],exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('donor','mean','parent','out'):p.add_argument(name,type=Path)
    a=p.parse_args();main(a.donor,a.mean,a.parent,a.out)
