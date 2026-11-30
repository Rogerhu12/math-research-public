"""Restore the particular C9 child and apply spherical latitude distortions and an independent full material registration."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
from r940c_true_whole_cap_geometry_and_complete_phase_pairs import cloud,UPPER,real_principal,axis_projection,between,within
from r940c_continue_nine_spatial_updates_with_whole_annular_curvature_repairs import (
    receive,inherited_groups,growth,patches,Applied,Correction,Bank)
from r940c_actual_inverse_radius_and_physical_principal_curvature_recovery import (
    ID,SavedJets,material_rule,simple,error,fixed_support)
from r940c_one_meridian_coordinate_and_two_spherical_mass_maps_on_the_disk import Meridian,PositiveMap
from r940c_whole_sphere_area_and_polar_angular_transport_on_the_nine_update_body import anchored,signed_check,subrule
from r940c_exact_spherical_latitude_twists_and_principal_curvature_rate_intervals import (
    Rate,Twist,samples,solve_axis,coupled)
from r940c_whole_meridian_relabeling_and_its_fixed_metric_first_variation import Registered,proposals as maps
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field
from r940c_fixed_metric_squared_distance_and_true_sphere_map_on_the_five_spatial_updates import basis
from r940c_linear_spherical_coordinates_and_their_true_whole_spatial_derivatives import fits
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


def restore(src,child,mer,kind):
    original,_,parent=receive(src);gs=inherited_groups(parent);center=None
    if kind!='annular':raise ValueError('the actual thirteen-update shoulder body is required')
    f=next(child.rglob('r940c-nine-parent-global-meridian-and-shoulder-controls.npz'))
    h=json.loads(f.with_name('summary.json').read_text())
    if (h['material']!=ID or not h['complete'] or h['parent_run']!=46452476486 or h['spatial_parent_count']!=9 or
        len(h['accepted'])!=4 or not all(row['physical'] and not row['material_map'] for row in h['accepted'])):
        raise ValueError('unexpected C13 source or accepted physical fields')
    with np.load(f,allow_pickle=False) as z:arr={k:z[k].copy() for k in z.files}
    center=arr['eliminated_radius_center_0'].copy();world=original
    bank=Bank(arr,original)
    for i in range(4):
        q=arr['broad_physical_'+str(i)];world=Applied(world,[Correction(bank,q)],[1.])
    group=growth(h['initial']['rows']+h['final']+[h['held_out']]);gs.append(group)
    for r in h['rounds']:
        labels=r.get('physical_labels',[])
        if labels:
            z={}
            for k,t,p in labels:z.setdefault(k,[]).append([[t,p]])
            gs.append(patches(z))
    return world,arr,parent,h,gs,center


@measured('spherical_twist_comparison_on_the_full_material_spectrum_hard_support_and_ordered_balls')
def compare_physical(world,gs,rr,geom,c,choices):
    prior=geom['curvature_ratio'];eta=error(rr);sm=[subrule(gs,rr)];rank=[];trace=[]
    for j,(w,meta,state) in enumerate(choices):
        try:r=simple(w,sm)[0]
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            trace.append(dict(info=meta,error=str(exc)));continue
        e=r['eta'];k=r['max_principal']*geom['tau']
        trace.append(dict(info=meta,screen=r))
        if e<=eta+.004 and k<=max(1.0005,prior+.002):
            rank.append((max(0.,k-.994)+1.1*e,j))
    win=[];full=[]
    chosen=sorted(rank)[:5]
    for family in ('coordinates','twist'):
        best=next((v for v in sorted(rank) if choices[v[1]][1]['kind']==family),None)
        if best is not None and best not in chosen:chosen.append(best)
    for _,j in chosen:
        w,meta,state=choices[j];rows=simple(w,gs);e=error(rows);rec=dict(info=meta,eta=e);full.append(rec)
        if e>eta+.004:continue
        raw_cloud=physical_cloud(w,rows,113);g=joint_geometry([raw_cloud]);support=fixed_support(w,[gs[0],gs[-1]],c);rec.update(geometry=g,support=support)
        if (not g['grip_pass'] or g['held_fraction']<.30 or g['partner_margin']<0 or
            g['ball_defect']>2e-8 or support['minimum']<=g['tau']):continue
        repaired=prior>1 and g['curvature_ratio']<prior-.00015
        down=e<eta-.000025 and g['curvature_ratio']<=1.
        if not (repaired or down):continue
        chk=signed_check(w);rec['two_jet_check']=chk
        if max(z['max'] for z in chk)<5e-4:
            win.append((not g['finite_pass'],max(g['curvature_ratio']-.994,0.)+1.1*e,w,rec,state,rows,g,raw_cloud))
    return (min(win,key=lambda a:a[:2]) if win else None),trace,full


@measured('r940c_sample_true_zero_spatial_image_and_all_active_curvature_sources')
def physical_cloud(surface,rows,angle):
    X,N,cap,cn,kmax=cloud(surface,angle)
    t,p=np.meshgrid(np.unique(np.r_[np.linspace(1.13,UPPER,17),1.14,1.59,1.625]),2*np.pi*np.arange(2*angle+1)/(2*angle+1),indexing='ij')
    branches=[('upper-flat',t.ravel(),p.ravel(),1.)]
    for k,a,b in dict.fromkeys(tuple(r['curvature_site']) for r in rows):
        branches.append((k,np.array([a]),np.array([b]),-1. if k in ('upper','lower-flat') else 1.))
    for k,t,p,sign in branches:
        y=surface.six(k,t,p);n,kk=real_principal(y)
        X=np.vstack((X,y[:,0]));N=np.vstack((N,sign*n));kmax=max(kmax,float(np.max(abs(kk))))
    return X,N,cap,cn,max(kmax,max(r['max_principal'] for r in rows))


@measured('r940c_same_spatial_image_union_diameter_both_signed_balls_and_opposite_support')
def joint_geometry(clouds):
    # Every retained cloud refers to precisely the same spatial image. A new physical step clears this collection.
    X,N,cap,cn=(np.vstack([row[j] for row in clouds]) for j in range(4))
    X,N=distinct_oriented_points(X,N)
    cap,cn=distinct_oriented_points(cap,cn)
    kmax=max(row[4] for row in clouds)
    whole=np.vstack((X,cap));hull=whole[ConvexHull(whole).vertices]
    D=0.
    for left in range(0,len(hull),256):
        # Cartesian product with all later vertices computes every candidate chord using bounded storage.
        D=max(D,float(cdist(hull[left:left+256],hull[left:]).max()))
    tau=.1*D
    T=cKDTree(X);C=cKDTree(cap);t2=cKDTree(axis_projection(X));c2=cKDTree(axis_projection(cap))
    pairs=[]
    for sign in (-1,1):
        for kind,row in (('moving-moving',within(X,T,N,sign*tau)),('held-held',within(cap,C,cn,sign*tau)),
                ('moving-to-held',between(axis_projection(X+sign*tau*N),c2,True)),
                ('held-to-moving',between(axis_projection(cap+sign*tau*cn),t2,True))):
            pairs.append(dict(kind=kind,sign=sign,defect=tau*tau-row['distance2'],**row))
    rot=np.array([-1.,-1.,1.]);opp=np.vstack((X*rot,cap));normal=np.vstack((N*rot,cn))
    # Finite supporting slopes retain the actual zeros of their prior selection; choose
    # the strongest raw certificate from this family's full starting and opposite shell.
    candidates=[]
    for tilt in (-.16,-.36,-5/12,-.62,-.85):
        for ang in (0.,.08,-.08):
            e=np.array([np.cos(ang),np.sin(ang),tilt]);e/=np.linalg.norm(e)
            a=int(np.argmax(whole@e));b=int(np.argmax(opp@e));h=float((whole[a]-opp[b])@e)
            inclear=float(np.min(np.linalg.norm(whole[a]-opp+tau*normal,axis=1))-.4*D)
            candidates.append((h,inclear,e,a,b))
    held,inclear,axis,i,j=max(candidates,key=lambda v:v[0])
    maxdef=max(z['defect'] for z in pairs)
    ratio=tau*max(kmax,.82)
    return dict(D0=D,tau=tau,curvature_ratio=ratio,ball_defect=maxdef,all_phase_finite_pairs=pairs,
                held=held,held_fraction=held/D,held_axis=axis,witness=whole[i],other_support=opp[j],
                partner_margin=inclear,grip=2.26,grip_pass=2.26>=.2*D,
                finite_pass=bool(ratio<1 and maxdef<=3e-8 and held>.3*D and inclear>=0 and 2.26>=.2*D),
                moving_samples=len(X),fixed_samples=len(cap),retained_material_rules=len(clouds),
                continuous_reach_verified=False,continuous_held_verified=False)


def distinct_oriented_points(X,N):
    # Duplicate material descriptions of one physical query have zero chord with each other.
    # Finite rolling-ball tests do not certify that different surface points remain separated.
    data=np.column_stack((X,N));ids=np.sort(np.unique(data,axis=0,return_index=True)[1]);return X[ids],N[ids]


def main(src,child,out,kind,run):
    out.mkdir(parents=True,exist_ok=True);arr={}
    st=dict(complete=False,material=ID,parent=run,parent_kind=kind,rounds=[],updates=[],continuous_reach_verified=False,
            continuous_metric_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values())
        path=out/'summary.partial';path.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        path.replace(out/'summary.json');np.savez_compressed(out/'r940c-spherical-twists-whole-registration-and-physical-frame.npz',**arr)
    try:
        if run!=46458281734:raise ValueError('unexpected real thirteen-update run')
        mer=Meridian();w,arr,parent,h,gs,c=restore(src,child,mer,kind)
        gs.append(material_rule(127,271,.619));w=SavedJets(w,gs);rr=simple(w,gs);image=[physical_cloud(w,rr,113)];gg=joint_geometry(image)
        st['initial']=dict(spatial_count=9+len(h['accepted']),map_count=0,rows=rr,geometry=gg,
            official_parent_exclusive_ns=h['exclusive_scientific_ns']);save()
        for it in range(3):
            gs=gs+[growth(rr)];w=SavedJets(w,gs);rr+=simple(w,[gs[-1]]);image.append(physical_cloud(w,rr,113));gg=joint_geometry(image)
            fitgroups=[gs[0],gs[2],gs[5],gs[9],gs[-1]]+([gs[-2]] if it==0 else [])
            fr=[rr[0],rr[2],rr[5],rr[9],rr[-1]]+([rr[-2]] if it==0 else [])
            shots=[];record=dict(initial_eta=error(rr),initial_geometry=gg);st['rounds'].append(record)
            Y,G,points,axes=samples(w,fitgroups,fr,c);record['physical_axis_labels']=points;save()
            options,trace=coupled(Y,G,c,axes,gg['tau'],error(rr),gg['curvature_ratio'])
            record['joint_twist']=trace
            for _,qs,meta in options:
                shots.append((Twist(w,c,axes,qs),dict(kind='twist',joint=meta),('twist',axes,qs)))
            single=[]
            for ax in axes:
                ps,summary=solve_axis(Y,G,c,ax,gg['tau'],error(rr),gg['curvature_ratio'])
                for q,meta in ps[:1]:
                    score=max(0.,meta['model_curvature']-.994)+meta['model_eta'];single.append((score,ax,q,meta))
            for _,ax,q,meta in sorted(single,key=lambda a:a[0])[:6]:
                shots.append((Twist(w,c,[ax],[q]),dict(kind='twist',single=meta),('twist',[ax],[q])))
            sp,edges,count=basis(it);coords,parts,rep=fits(w,sp,fitgroups,c,gg['tau'])
            record['spherical_coordinate_models']=rep;record['spherical_coordinate_accuracy']=parts
            for q,info in coords:
                for gain in (.55,.22,.075,.023,.007):
                    step=q*gain;shots.append((Applied(w,[Field(sp,step)],[1.]),dict(kind='coordinates',gain=gain,model=info),
                                                ('coordinates',edges,count,step)))
            win,record['space_previews'],record['space_trials']=compare_physical(w,gs,rr,gg,c,shots)
            accepted_space=win is not None
            if win is not None:
                _,_,w,rec,state,rr,gg,raw_cloud=win;j=str(len(st['updates']))
                if state[0]=='twist':
                    arr['twist_count_'+j]=len(state[1])
                    for l,(ax,q) in enumerate(zip(state[1],state[2],strict=True)):
                        code=j+'_'+str(l);arr['twist_axis_'+code]=ax.axis;arr['twist_knots_'+code]=ax.knots;arr['twist_control_'+code]=q
                else:
                    _,edges,count,q=state;arr['cartesian_edges_'+j]=edges;arr['cartesian_angular_'+j]=count;arr['cartesian_shape_'+j]=q
                image=[raw_cloud]
                st['updates'].append(dict(kind=state[0],spatial=True,material=False,trial=rec));save()
            w=SavedJets(w,gs);opts,mreport=maps(w,mer,fitgroups,it);record['material_model']=mreport
            order=[];sm=subrule(gs,rr)
            for chart,meta in opts:
                for gain in (1.,.48,.17):
                    ma=PositiveMap(chart.cuts,gain*chart.co);ww=Registered(w,mer,ma);a=simple(ww,[sm])[0]
                    order.append((a['eta'],ma,ww,dict(meta,gain=gain,preview=a)))
            geom0=gg;old=error(rr);best=None;record['map_trials']=[]
            for _,ma,ww,rec in sorted(order,key=lambda v:v[0])[:4]:
                other=anchored(mer,ma,rr);ng=gs+[other];ne=simple(ww,ng);eta=error(ne)
                rec=dict(rec,actual_eta=eta);record['map_trials'].append(rec)
                if eta>=old-.00001:continue
                new_image=image+[physical_cloud(ww,ne,113)];g=joint_geometry(new_image);rec.update(measured=g,retained_physical_geometry=geom0,
                    same_whole_spatial_image_at_every_phase=True)
                chk=signed_check(ww);rec['two_jet_check']=chk
                if max(z['max'] for z in chk)>5e-4:continue
                # A diffeomorphism leaves the original geometry exactly unchanged; keep any additional discovered peaks.
                if best is None or eta<best[0]:best=(eta,ww,ma,ng,ne,g,rec,new_image)
            if best is not None:
                _,w,ma,gs,rr,gg,rec,image=best;j=str(len(st['updates']));arr['material_cuts_'+j]=ma.cuts;arr['material_controls_'+j]=ma.co
                st['updates'].append(dict(kind='full material',spatial=False,material=True,trial=rec));save()
            if best is None and not accepted_space:record['exit']='no metric or physically retained spatial progression';save();break
        held=simple(w,[material_rule(139,293,.631)])[0];image.append(physical_cloud(w,rr+[held],123));st.update(complete=True,final=rr,held_out=held,geometry=joint_geometry(image))
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','updates','held_out','geometry','exclusive_scientific_ns')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('original',type=Path);p.add_argument('child',type=Path)
    p.add_argument('out',type=Path);p.add_argument('kind',choices=['annular']);p.add_argument('run',type=int)
    a=p.parse_args();main(a.original,a.child,a.out,a.kind,a.run)
