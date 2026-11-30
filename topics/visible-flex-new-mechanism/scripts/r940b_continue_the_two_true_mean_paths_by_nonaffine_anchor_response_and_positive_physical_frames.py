"""Restore the two returned B paths and fit a genuinely moving entire Cartesian frame on each non-affine body."""
import argparse,json
from pathlib import Path
import numpy as np
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,Samples,ID
from r940b_compensated_full_sphere_motion_on_refinable_quadratic_time_keyframes import Atlas,carried
from r940b_continue_the_returned_global_material_paths_with_the_full_closed_mean_coordinate_jacobian import locate,carried_fine
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import sites
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import geometry,label,phase_zero_diameter
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_positive_time_frames_on_actual_nonaffine_keyframes_with_material_chords import (
    Fit,shape_offer,to_matrix,sqrt_matrix,bernstein,step_info)
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


RULES=((59,104,.681,9),(69,136,.391,9),(83,160,.537,9),(87,176,.245,13),(96,192,.693,17))


@measured('B11_exact_composed_cubic_Gram_field_at_every_recorded_space_label_in_geometric_segment_time')
def envelope(a,positions,frames,sub):
    high=0.;where=None
    for seg in range(len(positions)-1):
        z0,z1=positions[seg:seg+2];p0,p1=frames[seg:seg+2]
        for j in range(sub):
            bounds=(j/sub,(j+1)/sub)
            T=[a.L@((1-u)*z0[:,1:3]+u*z1[:,1:3]) for u in bounds]
            P=[(1-u)*p0+u*p1 for u in bounds]
            for k,mat in enumerate(bernstein(T,P)):
                w=np.linalg.eigvalsh(mat);err=np.max(abs(w-1.),axis=1);idx=int(np.argmax(err))
                if err[idx]>high:
                    high=float(err[idx]);where=dict(segment=seg,subcell=j,control=k,
                              true_material=label(a.g,int(a.ids[idx])))
    return high,where


@measured('B11_replay_true_symmetric_square_root_all_space_jets_material_alignment_and_ordered_rolling')
def assess(a,nodes,coeff,D,contacts,count,full=True,sub=3):
    pos=[a.Y+a.delta(q) for q in nodes];P=to_matrix(coeff)
    eta,site=envelope(a,pos,P,sub);peak=0.;idx=None;kap=0.;curve=None;ball=None;lower=upper=0.;dp=None;records=[]
    keep=sites(a.g,730) if full else np.arange(len(a.ids))
    if full and (len(a.ids)!=a.g.n or not np.array_equal(a.ids,np.arange(a.g.n))):raise ValueError('geometry needs its true complete coordinate rule')
    for time in np.linspace(0.,1.,count):
        j,u=step_info(len(pos),time);S=sqrt_matrix((1-u)*P[j]+u*P[j+1])
        y=((1-u)*pos[j]+u*pos[j+1])@S;e,K,_,_,N=spectra(y,a.h)
        err=np.max(abs(e),axis=1);ki=np.max(abs(K),axis=1)*(.1*D);im=int(np.argmax(err));ik=int(np.argmax(ki))
        if err[im]>peak:peak=float(err[im]);idx=(time,label(a.g,int(a.ids[im])))
        if ki[ik]>kap:kap=float(ki[ik]);curve=(time,label(a.g,int(a.ids[ik])))
        v=dict(t=float(time),point_metric=float(err[im]),point_curvature=float(ki[ik]),material_curvature_peak=label(a.g,int(a.ids[ik])),
               material_metric_peak=label(a.g,int(a.ids[im])))
        if full:
            bad,terms=geometry(a.g,y,D);total=float(bad['defect']);v['raw_pair']=bad
            for _,i,k,sign in contacts:
                d=y[k,0]-y[i,0];bd=float(2*.1*D*sign*(N[i]*a.g.orientation[i])@d-d@d)
                if bd>total:
                    total=bd;bad=dict(source=label(a.g,i),target=label(a.g,k),sign=sign,defect=bd,kind='carried')
            v['registered_pair']=bad;v['ordered_ball']=total
            if ball is None or total>ball:ball=total;dp=(time,bad)
        if time:
            reg=registration(a.Y[keep,0],y[keep,0],22 if full else 10)
            v.update(lower=reg['lower'],finite_upper=reg['finite_upper']);lower=max(lower,reg['lower']);upper=max(upper,reg['finite_upper'])
        records.append(v)
    if peak>eta+1.e-8:raise ArithmeticError('a physical time sample exceeds its cubic Gram enclosure')
    vals=[eta,peak,kap,lower,upper]+([ball] if full else [])
    if not np.isfinite(vals).all():raise ArithmeticError('nonfinite full positive-frame observation')
    return dict(eta=eta,point_eta=peak,time_Gram_peak=site,point_metric_peak=idx,curvature=kap,curvature_site=curve,
                ball=ball,ball_site=dp,lower=lower,finite_upper=upper,lower_over_sampled_D=lower/D,
                sampled_D=D,n_labels=len(a.ids),phases=records,time_Bernstein_subdivisions=sub,
                continuous_spatial_metric_verified=False,whole_reach_verified=False)


def brief(r):return {k:v for k,v in r.items() if k!='phases'}


def good(r,old):
    return r['curvature']<1. and r['ball']<=3.e-8 and (
        r['eta']<.985*old['eta'] and r['lower']>=.97*old['lower'] or
        r['eta']<=max(.065,1.04*old['eta']) and r['lower']>1.20*old['lower'])


def objective(r,old):return r['eta']/max(.005,old['eta'])-.6*r['lower']/max(.012,old['lower'])


def main(donor,parent,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(parent=46535432692,fixed_metric=ID,complete=False,branches=[],F0_fixed=True,
            continuous_relative_Gram_verified=False,continuous_reach_verified=False,material_amplitude_verified=False,
            positive_unlabelled_shape_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(out/'summary.json')
        tmp=out/'state.tmp.npz';np.savez_compressed(tmp,**arrays);tmp.replace(out/'physical-positive-frames.npz')
    try:
        p=next(parent.rglob('mean-field-registered-shapes.npz'));old=json.loads(p.with_name('summary.json').read_text())
        if not old['complete'] or old['parent']!=46531047982 or old['fixed_metric']!=ID or len(old['branches'])!=2:
            raise ValueError('expected the two true 192-angle B11 returns')
        with np.load(p,allow_pickle=False) as f:d={k:f[k] for k in f.files}
        for k in ('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices'):arrays[k]=d[k]
        w,_=actual(donor);f=Fields();G=[Samples(w,f,n,k,a) for n,k,a,_ in RULES]
        extra=Samples(w,f,103,208,.317);D=max(old['sampled_D'],phase_zero_diameter(extra))
        st.update(sampled_D=D,original_material_partners=old['original_material_partners'])
        AA=[Atlas(g,d,np.arange(g.n)) for g in G];hold=Atlas(extra,d,np.arange(extra.n))
        old104=carried(G[0],old['original_material_partners'])
        for i,parent_branch in enumerate(old['branches']):
            o=d[f'accepted_{i}'] if parent_branch['new_spatial'] else d[f'origin_{i}']
            if np.any(d[f'maps_{i}']) or np.any(o[0]):raise ValueError('the received B paths used a different material map or first pose')
            origin=np.zeros((len(o),6));arrays[f'origin_{i}']=o
            c176=parent_branch['protected_fine'];raw,reg,hot192=carried_fine(G[4],parent_branch['held_out'])
            contacts=[old104,(),(),c176['raw']+c176['registered'],raw+reg]
            sets=[];pairs=[]
            for j in (0,4):
                h=[a for _,b,c,_ in contacts[j] for a in (b,c)]
                ids=np.unique(np.r_[sites(G[j],450),h,hot192 if j==4 else [],d['fit_indices'][::10] if j==0 else []]).astype(int)
                lookup={v:k for k,v in enumerate(ids)}
                sets.append(Atlas(G[j],d,ids));pairs.append(list(dict.fromkeys((lookup[b],lookup[c]) for _,b,c,_ in contacts[j])))
            prior=parent_branch['final']+[parent_branch['held_out']]
            base=[]
            for j,(a,v) in enumerate(zip(AA,prior,strict=True)):
                if D>old['sampled_D']:
                    base.append(brief(assess(a,o,origin,D,contacts[j],RULES[j][3])))
                else:
                    R,W=envelope(a,[a.Y+a.delta(q) for q in o],to_matrix(origin),3)
                    base.append(dict(eta=R,time_Gram_peak=W,curvature=v['curvature'],ball=v['ball'],lower=v['lower'],finite_upper=v['finite_upper']))
            b=dict(index=i,parent_received=True,new_spatial=0,new_material=0,baseline=base,models=[],full=[]);st['branches'].append(b);save()
            choices=[]
            for model,(ratio,anchor) in enumerate(((1.,False),(1.,True),(1.7,True),(4.,True),(12.,True))):
                if anchor:nodes,detail=shape_offer(sets[0],o,ratio,D)
                else:nodes,detail=o,dict(used=False)
                system=Fit(sets,nodes,pairs,D);row=dict(index=model,body_amplitude=ratio,anchor=detail,
                    material_fit=system.info,trials=[]);b['models'].append(row)
                arrays[f'body_{i}_{model}']=nodes
                for j,(trust,weights) in enumerate(((.055,(9.,65.,9.,.5)),(.22,(4.,35.,8.,5.)))):
                    c,rep=system.solve(trust,weights)
                    if c is None:row['trials'].append(rep);continue
                    arrays[f'frame_{i}_{model}_{j}']=c
                    if not anchor and np.max(abs(c))<1.e-12:row['trials'].append(dict(detail=rep,unchanged=True));continue
                    preview=assess(sets[-1],nodes,c,D,(),9,False,2)
                    row['trials'].append(dict(frame=j,detail=rep,preview=brief(preview)))
                    if preview['curvature']<1.16 and preview['eta']<.26:choices.append((model,j,preview))
                save()
            best=None;todo=[]
            for order in (lambda r:r[2]['eta'],lambda r:-r[2]['lower'],lambda r:objective(r[2],base[4])):
                for row in sorted(choices,key=order)[:2]:
                    if row[:2] not in todo:todo.append(row[:2])
            for model,j in todo[:5]:
                nodes=arrays[f'body_{i}_{model}'];c=arrays[f'frame_{i}_{model}_{j}'];read=[]
                for k in (4,0,3,1,2):
                    v=assess(AA[k],nodes,c,D,contacts[k],RULES[k][3]);read.append((k,brief(v)))
                    if not good(v,base[k]):break
                b['full'].append(dict(model=model,frame=j,rules=read))
                if len(read)==len(G) and all(good(v,base[k]) for k,v in read):
                    merit=max(objective(v,base[k]) for k,v in read)
                    if best is None or merit<best[0]:best=(merit,model,j,nodes,c,read)
                save()
            if best is None:nodes,c=o,origin;b['final']=base
            else:
                _,m,j,nodes,c,read=best;arrays[f'accepted_body_{i}']=nodes;arrays[f'accepted_frame_{i}']=c
                b.update(new_spatial=1,selected_model=m,selected_frame=j,final=[v for _,v in sorted(read)])
            b['held_out']=assess(hold,nodes,c,D,(),21);save()
        st['complete']=True
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),D=st.get('sampled_D'),
            branches=[dict(index=b['index'],new_spatial=b['new_spatial'],full=len(b['full']),held_out=brief(b.get('held_out',{}))) for b in st['branches']],
            exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('donor','parent','out'):p.add_argument(name,type=Path)
    a=p.parse_args();main(a.donor,a.parent,a.out)
