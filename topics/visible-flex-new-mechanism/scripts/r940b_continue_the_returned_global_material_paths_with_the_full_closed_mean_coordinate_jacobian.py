"""Use the actual B11 cross-material return and true derivatives of both global mean trajectories."""
import argparse,json
from pathlib import Path
import numpy as np
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import actual,Fields,Samples,ID
from r940b_compensated_full_sphere_motion_on_refinable_quadratic_time_keyframes import Atlas,carried
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import phase_zero_diameter
from r940b_integrate_the_selected_closed_mean_field_and_fit_both_derivatives_of_the_full_position import Integrate
from r940b_round_material_boosts_and_latitude_twists_with_actual_displaced_two_jets import Actual,material,transformed
from r940b_whole_sphere_trace_free_material_and_joint_spatial_columns_on_the_returned_mean_paths import replay,axes
from r940b_recover_the_two_frame_proposals_with_exact_material_anchors_and_spatial_polar_correction import at_fraction
from r940b_actual_material_derivatives_of_the_global_mean_field_path import State
from r940b_select_closed_mean_fields_using_both_rigid_components_and_original_rolling_partners import constraints,select
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


def flat(r):return {k:v for k,v in r.items() if k!='phases'}


def locate(g,site):
    nm,t,p=site;ds=abs(g.material[:,0]-t)+abs(np.angle(np.exp(1j*(g.material[:,1]-p))))
    i=int(np.argmin(np.where(g.names==nm,ds,np.inf)))
    if g.names[i]!=nm or ds[i]>1.e-10:raise ValueError('the returned material label is not on its original rule')
    return i


def carried_fine(g,r):
    raw=[];reg=[];sites=[]
    for row in r['phases']:
        for name,seq in (('raw_pair',raw),('registered_pair',reg)):
            v=row[name];seq.append((name,locate(g,v['source']),locate(g,v['target']),int(v['sign'])))
        sites.extend((locate(g,row['material_metric_peak']),locate(g,row['material_curvature_peak'])))
    return list(dict.fromkeys(raw)),list(dict.fromkeys(reg)),sites


@measured('B11_replay_original_material_pair_at_the_same_phase_on_each_registered_spatial_trial')
def registered_contacts(actual,atlas,points,nodes,maps,rows,D,count):
    if not rows:return []
    ix=np.unique([i for _,a,b,_ in rows for i in (a,b)]);la={int(v):i for i,v in enumerate(ix)};out=[]
    for t in np.linspace(0,1,count):
        q=at_fraction(nodes,t);rate=at_fraction(maps,t)
        if np.any(rate):z=actual.at(transformed(points[ix],axes(),rate),q)
        else:z=atlas.Y[ix]+np.stack([b[ix]@q for b in atlas.B],axis=1)
        n=np.cross(z[:,1],z[:,2]);ln=np.linalg.norm(n,axis=1)
        if np.any(ln<=1.e-10):raise ArithmeticError('unresolved normal at returned material contact')
        n*=atlas.g.orientation[atlas.ids[ix],None]/ln[:,None]
        for name,a,b,sgn in rows:
            i,j=la[int(a)],la[int(b)];u=z[j,0]-z[i,0]
            out.append((t,a,b,sgn,float(2*sgn*.1*D*(n[i]@u)-u@u)))
    return out


@measured('B11_entire_keyframe_time_polynomials_at_the_genuine_raw_curvature_and_rolling_sites')
def raw_segments(atlas,nodes,ids,partners,D):
    # Exact rational interpolation of stored binary endpoint jets; the source evaluator is floating point.
    from fractions import Fraction
    from r938_finite_curvature_and_ordered_ball_polynomials_for_registered_Cartesian_steps import curvature_line,ball_line,sign_table
    from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
    tau=Fraction.from_float(float(D))/10
    ids=np.unique(np.asarray(ids,dtype=int));lookup={int(v):i for i,v in enumerate(ids)}
    values=[atlas.Y[ids]+np.stack([op[ids]@q for op in atlas.B],axis=1) for q in nodes]
    out=[]
    def rational(x):
        return np.array([Fraction.from_float(float(v)) for v in x.ravel()],dtype=object).reshape(x.shape)
    def summary(table):
        data=sign_table(table,0,1,3);states=[v['status'] for v in data]
        status='violated' if 'violated' in states else ('unresolved' if 'unresolved' in states else 'verified')
        return dict(status=status,leaves=[(v['interval'],v['status']) for v in data])
    for k,(Y0,Y1) in enumerate(zip(values[:-1],values[1:],strict=True)):
        m=(Y0+Y1)/2;K=spectra(m,atlas.h[ids])[1]
        peak=np.argsort(np.max(abs(K),axis=1))[-2:];a=rational(Y0);v=rational(Y1)-a
        curvature=[dict(site=int(ids[i]),**summary(curvature_line(a[i],v[i],1/tau))) for i in peak]
        pairs=[]
        for _,i,j,_ in partners:
            ii,jj=lookup[int(i)],lookup[int(j)];y=m[ii];u=m[jj,0]-y[0]
            W=np.cross(y[1],y[2]);n=W/np.linalg.norm(W)
            if float(u@u)>1e-18:pairs.append((2*float(tau)*abs(n@u)-u@u,ii,jj))
        unique=list(dict.fromkeys((i,j) for _,i,j in sorted(pairs,reverse=True)))[:2]
        balls=[dict(source=int(ids[i]),target=int(ids[j]),**summary(ball_line(a[i],v[i],a[j,0],v[j,0],tau,1))) for i,j in unique]
        out.append(dict(segment=k,curvature=curvature,balls=balls))
    return out


def passes(r,base):
    vals=[r['eta'],r['curvature'],r['ball'],r['lower'],r['finite_upper']]
    return np.isfinite(vals).all() and r['curvature']<=1. and r['ball']<=3.e-8 and (
        (r['eta']<.97*base['eta'] and r['lower']>=.98*base['lower']) or
        (r['eta']<=1.05*base['eta'] and r['lower']>1.08*base['lower']))


def score(r,base):return r['eta']/max(.001,base['eta'])-.35*r['lower']/max(.001,base['lower'])


def main(donor,parent,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(parent=46531047982,complete=False,fixed_metric=ID,branches=[],fixed_F0=True,continuous_metric=False,
            continuous_reach=False,material_threshold_verified=False,delta_E_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(q['exclusive_ns'] for q in SCIENCE.values())
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(out/'summary.json')
        tmp=out/'state.tmp.npz';np.savez_compressed(tmp,**arrays);tmp.replace(out/'mean-field-registered-shapes.npz')
    try:
        p=next(parent.rglob('full-material-motion.npz'));old=json.loads(p.with_name('summary.json').read_text())
        if not old['complete'] or old['fixed_metric']!=ID or old['parent']!=46525836522 or len(old['branches'])!=2:
            raise ValueError('the two completed whole-material registrations are required')
        with np.load(p,allow_pickle=False) as f:d={k:f[k] for k in f.files}
        for name in ('ambient_centres','ambient_widths','coordinate_origin','scale','fit_indices','retained_136_indices'):arrays[name]=d[name]
        w,_=actual(donor);sp=Fields();act=Actual(w,sp,d);G=Integrate(w,sp,d,24)
        rules=((59,104,.681,9),(69,136,.391,9),(83,160,.537,9),(87,176,.245,13),(96,192,.693,17))
        grids=[Samples(w,sp,n,k,a) for n,k,a,_ in rules]
        D=max(old['sampled_D'],phase_zero_diameter(grids[-1]));st.update(sampled_D=D,retained_D=old['sampled_D'],
             original_material_partners=old['original_material_partners'],mean_graph=dict(meridians=24,labels=G.n,edges=len(G.i)))
        AA=[Atlas(g,d,np.arange(g.n)) for g in grids];P=[material(g.names,g.material) for g in grids]
        contacts=carried(grids[0],old['original_material_partners'])
        def read(j,nodes,maps,raw=(),reg=()):
            o=replay(act,AA[j],P[j],nodes,maps,raw,D,rules[j][3],True)
            extra=registered_contacts(act,AA[j],P[j],nodes,maps,reg,D,rules[j][3])
            if extra:o['ball']=max(o['ball'],max(v[-1] for v in extra));o['carried_registered_pairs']=extra
            return o
        save()
        for i,b in enumerate(old['branches']):
            if b['new_material_maps']:
                nodes=d[f'selected_nodes_{i}'];maps=d[f'selected_maps_{i}']
            else:
                nodes=d[f'origin_{i}'];maps=np.zeros((len(nodes),len(axes()),6))
            if np.any(nodes[0]) or np.any(maps[0]):raise ValueError('the frozen material F0 changed')
            arrays[f'origin_{i}']=nodes;arrays[f'maps_{i}']=maps
            raw,reg,sites=carried_fine(grids[3],b['held_out']);base=b['final']+[flat(b['held_out'])]
            carried_rows=[contacts,(),(),raw];registered=[(),(),(),reg]
            if D>old['sampled_D']:
                base=[flat(read(j,nodes,maps,carried_rows[j],registered[j])) for j in range(4)]
            br=dict(index=i,parent_spatial=b['new_spatial'],parent_maps=b['new_material_maps'],new_spatial=0,new_material=0,
                    baseline=base,proposals=[],full=[],protected_fine=dict(raw=raw,registered=reg));st['branches'].append(br);save()
            state=State(G,nodes);br['signed_derivative_checks']=state.checks;arrays[f'base_mean_{i}']=state.c
            solved=all(z['verified'] is None or bool(z['verified']) for z in state.checks)
            if not solved:br['direction_status']='signed derivatives failed the original ratio'
            choices=[]
            if solved:
                pts0=np.unique(np.r_[np.linspace(0,grids[0].n-1,670,dtype=int),d['fit_indices'][::7],[s for _,u,v,_ in contacts for s in (u,v)]])
                pts3=np.unique(np.r_[np.linspace(0,grids[3].n-1,700,dtype=int),sites,[s for _,u,v,_ in raw+reg for s in (u,v)]])
                systems=[constraints(state,act,AA[j],maps,np.asarray(ix,dtype=int),D,carried_rows[j],registered[j]) for j,ix in ((0,pts0),(3,pts3))]
                br['active_models']=[u[3] for u in systems];offers=select(systems)
                small=Atlas(grids[3],d,pts3);sub=P[3][pts3]
                for k,(direction,model) in enumerate(offers):
                    arrays[f'direction_{i}_{k}']=direction
                    for step in (1.,.4,.12,.035,-.12):
                        try:
                            y=state.realize(step*direction)
                            s=flat(replay(act,small,sub,y,maps,(),D,5,False))
                            br['proposals'].append(dict(direction=k,step=step,model=model,observed=s))
                            if np.isfinite([s['eta'],s['curvature'],s['lower']]).all():choices.append((k,step,y,s))
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                            br['proposals'].append(dict(direction=k,step=step,error=type(exc).__name__+': '+str(exc)))
                    save()
            best=None;trial=[]
            for ceiling in (.02,.06,.18,.4):
                rows=[r for r in choices if r[3]['eta']<=ceiling and r[3]['curvature']<=1.045]
                if rows:
                    for z in (min(rows,key=lambda v:v[3]['eta']),max(rows,key=lambda v:v[3]['lower'])):
                        if (z[0],z[1]) not in [(q[0],q[1]) for q in trial]:trial.append(z)
            for k,step,y,small_read in trial[:4]:
                res=[]
                for j in (0,3,1,2):
                    r=read(j,y,maps,carried_rows[j],registered[j]);res.append((j,r))
                    if not passes(r,base[j]):break
                br['full'].append(dict(direction=k,step=step,observations=[(j,flat(r)) for j,r in res]))
                if len(res)==4 and all(passes(v,base[j]) for j,v in res):
                    cost=max(score(v,base[j]) for j,v in res)
                    if best is None or cost<best[0]:best=(cost,k,step,y,res)
                save()
            if best is not None:
                _,k,step,y,res=best;br.update(new_spatial=1,direction=k,gain=step,final=[flat(z) for _,z in sorted(res)])
                arrays[f'accepted_{i}']=y
            else:y=nodes;br['final']=base
            rawids=np.unique(np.r_[sites,[b for _,a,c,_ in raw for b in (a,c)],np.linspace(0,grids[3].n-1,250,dtype=int)])
            br['full_time_on_stored_raw_jets']=raw_segments(AA[3],y,rawids,raw,D)
            br['held_out']=read(4,y,maps);save()
        st['complete']=True
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),D=st.get('sampled_D'),
            branches=[dict(index=b['index'],new_spatial=b['new_spatial'],proposals=len(b['proposals']),full=len(b['full']),
            final=b.get('final'),held_out=flat(b.get('held_out',{}))) for b in st['branches']],
            exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','parent','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.donor,a.parent,a.out)
