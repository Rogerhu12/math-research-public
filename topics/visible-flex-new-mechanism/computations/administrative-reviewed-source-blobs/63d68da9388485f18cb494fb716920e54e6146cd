"""Reconstruct two free B0 endpoint surfaces on the original registered B11 metric."""
import argparse
import json
from copy import copy
from fractions import Fraction
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import cKDTree,QhullError
from r940b_both_actual_volume_returns_and_neighborhoods_on_the_original_material import restore,neighborhoods
from r940b_whole_endpoint_control_fits_to_the_registered_connection_and_bounded_curvature_pairs import controls
from r940b_two_complete_positive_rational_endpoint_surfaces_and_their_native_material_jets import TwoEnds,rational_sites
from r940b_fit_two_moving_physical_ends_at_fixed_metric_with_an_entire_image_shape_load import solve_positions,farthest,keep_whole_image_chord
from r940b_rational_whole_endpoint_hulls_and_two_handed_material_displacements import certificate
from r940b_change_both_entire_spatial_endpoints_on_the_frozen_registered_B11_material import score,actual_field
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,key,label,native_labels,reading
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import compact,diameter,checkpoint_io,measured,SCIENCE,STACK,listify
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration

ERRORS=(ValueError,ArithmeticError,np.linalg.LinAlgError,QhullError)


def main(paths,run,out):
    out.mkdir(parents=True,exist_ok=True)
    arrays={};frame={}
    st=dict(parent_run=run,complete=False,qualified=False,new_selections=0,branches=[],continuous_reach_verified=False)
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        extra=max(0,perf_counter_ns()-frame['start']-fr[0]) if fr is not None and fr is frame.get('ref') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(a['exclusive_ns'] for a in SCIENCE.values())+extra)
        z=out/'new.npz';np.savez_compressed(z,**arrays);z.replace(out/'two-complete-B0-physical-ends.npz')
        z=out/'new.json';z.write_text(json.dumps(st,separators=(',',':'),allow_nan=False,default=listify)+'\n')
        z.replace(out/'summary.json')
    @measured('B0_whole_endpoint_bodies_frozen_material_jet_fit_and_all_physical_returns')
    def solve():
        frame.update(start=perf_counter_ns(),ref=STACK[-1])
        shell,f,lb,old,bodies,tags,pairs,peaks,history=restore(paths)
        sites=rational_sites(4);parts,uv=native_labels(np.asarray(sites,float))
        scan=[key((k,*p)) for k,p in zip(parts,uv,strict=True)]
        tags=sorted(set(tags)|set(scan));wit=lb['native_large_swing_witnesses']
        rules=[(81,119,.359),(103,161,.569),(131,191,.813),(111,177,.187)]
        g=Labels(shell,f,rules[0],tags,pairs,wit,930)
        all_tags=sorted(set(tags)|{key(label(g,i)) for i in range(g.n)})
        nets=[g]+[Labels(shell,f,r,all_tags,pairs,wit,cap) for r,cap in zip(rules[1:],(1320,None,2490),strict=True)]
        actual_times=sorted({float(max(history,key=lambda r:r[k])['time']) for k in ('curvature','eta','ball')})
        clocks=[sorted(set(row)|{0.,1.}) for row in old['clocks']]+[sorted({0.,.177,.439,.703,.918,1.}|set(actual_times))]
        inherited=[old['material_pair'],old['new_diameter_pair']]
        for net in nets:net.large_pairs=[tuple(net.index[key(v)] for v in pair) for pair in inherited]
        ring=neighborhoods(peaks,peaks)
        keep=set(g.index[k] for k in ring+scan)
        keep.update(np.linspace(0,g.n-1,150,dtype=int))
        for a,b,_ in pairs:keep.update((g.index[a],g.index[b]))
        for w in g.witnesses:keep.update(w)
        ids=np.array(sorted(keep));idx={int(v):i for i,v in enumerate(ids)}
        oldpairs={(idx[g.index[a]],idx[g.index[b]]) for a,b,_ in pairs if a!=b}
        model=TwoEnds.around([g.sphere[g.index[k],0] for k in peaks],3)
        F=model.field(g.sphere);packet=F[[g.index[k] for k in scan],0,:]
        st.update(frozen_metric='original B0 registered physical B11.Y and its first form',field=model.spec(),
            received_scientific_ns=old['exclusive_scientific_ns'],received_actual_selected=old['actual_selected'],
            received_broad=old['independent_large'],carried_labels=all_tags,carried_contacts=pairs,
            rules=rules,clocks=clocks,peak_neighborhood_centres=peaks,registered_target_at_peaks=[])
        Kref=spectra(g.Y,g.h)[1]
        for tag in peaks:
            k=Kref[g.index[tag]];st['registered_target_at_peaks'].append(dict(label=tag,principal=k,Gauss=float(np.prod(k))))
        save()
        end0=bodies[0].at(g,0.);goal=bodies[1].at(g,1.)
        pilot_times=sorted({0.,.22,.48,.625,.643,.84,1.}|set(actual_times))
        for branch,src in enumerate(bodies):
            log=dict(source_branch=branch,controls=[],pilot=[],full=[]);st['branches'].append(log)
            source_end=src.at(g,1.)
            try:
                seed,report=controls(model,F,g.sphere,g.Y,g.h,end0,source_end,.1*old['sampled_D'])
            except ERRORS as err:log['initial_error']=repr(err);save();continue
            log['controls']=report
            P=packet@seed[3];i,j,d=farthest(P);coef=packet[i]-packet[j];u=(P[i]-P[j])/max(d,1.e-15)
            macro=seed.copy()
            if d>0.:
                gain=max(1.,1.62*farthest(seed[0])[2]/d)
                macro[3]+=(gain-1.)*((seed[3]-seed[3].mean(axis=0))@u)[:,None]*u
            candidates=[('two_complete_fits',seed),('whole_spatial_chord',macro)]
            dataset=[]
            for t in pilot_times:
                Y=src.at(g,t)[ids];Fsub=F[ids];V=model.at(Y,Fsub,t,seed)
                contacts=set(oldpairs)
                try:
                    _,_,_,_,N=spectra(V,g.h[ids])
                    tree=cKDTree(V[:,0]);D=farthest(seed[0])[2]
                    for sg in (-1,1):
                        _,near=tree.query(V[:,0]+sg*.1*D*N,k=min(3,len(V)))
                        for a,others in enumerate(near):
                            for b in np.ravel(others):
                                if a!=b:contacts.update(((a,int(b)),(int(b),a)));break
                except ERRORS as err:
                    # These pairs only propose partners. Every offer still receives its own
                    # regularity, metric, curvature and signed contact tests on this time slice.
                    log.setdefault('contact_proposal_errors',[]).append(dict(time=t,error=repr(err)))
                dataset.append((t,Y,Fsub,g.h[ids],np.array(sorted(contacts),int).reshape(-1,2),True))
            for tag,q in tuple(candidates):
                try:
                    steps,rep=solve_positions(model,q,dataset,F[ids],F[ids],end0[ids,0],goal[ids,0])
                    log.setdefault('fit',[]).append(dict(tag=tag,metrics=rep))
                    for name,dq in steps:
                        for h in (.12,.48,1.):candidates.append((tag+name+str(h),q+h*dq))
                        if tag=='whole_spatial_chord' and d>0.:
                            pro,_=keep_whole_image_chord(q,dq,coef,u,1.60)
                            candidates.extend((tag+name+key0,z) for key0,z in pro)
                except ERRORS as err:log.setdefault('fit_errors',[]).append(repr(err))
            offers=[]
            for tag,q in candidates:
                try:
                    X=packet@q[0];Y=packet@q[3];DU=farthest(q[0])[2];DV=farthest(q[3])[2]
                    m=dict(gram=0.,curvature=0.,ball_over_D_squared=0.,
                        material=registration(X,Y,11)['lower']/DU,
                        image=max(0.,farthest(Y)[2]-DU,farthest(X)[2]-DV)/(2*DU))
                    for t,y,A,h,ij,_ in dataset:
                        Z=model.at(y,A,t,q);E,K,_,_,N=spectra(Z,h)
                        m['gram']=max(m['gram'],float(abs(E).max()))
                        m['curvature']=max(m['curvature'],float(abs(K).max()*.1*DU))
                        a,b=ij.T;v=Z[b,0]-Z[a,0]
                        if len(v):m['ball_over_D_squared']=max(m['ball_over_D_squared'],float(np.max(
                            .2*DU*abs((N[a]*v).sum(axis=1))-(v*v).sum(axis=1)))/DU**2)
                    log['pilot'].append(dict(tag=tag,metrics=m));offers.append((score(m),m['image'],tag,q))
                except ERRORS as err:log['pilot'].append(dict(tag=tag,error=repr(err)))
            if not offers:save();continue
            stable=min(offers,key=lambda a:a[0]);broad=[v for v in offers if v[1]>=.3]
            wide=min(broad,key=lambda a:a[0]) if broad else max(offers,key=lambda a:a[1])
            for _,_,tag,q in {a[2]:a for a in (stable,wide)}.values():
                name='b%d_'%branch+tag;arrays[name]=q
                row=dict(tag=name,grids=[]);log['full'].append(row)
                try:
                    cert=certificate(model,q);row['end_certificate']=cert;D=float(np.nextafter(float(Fraction(cert['initial_diameter_upper'])),np.inf))
                    m=dict(gram=0.,curvature=0.,ball_over_D_squared=0.,
                        material=float(Fraction(cert['material_over_whole_D_lower'])),image=float(Fraction(cert['image_over_whole_D_lower'])))
                    for net,ts in zip(nets,clocks,strict=True):
                        initial=actual_field(model,net.Y,net.sphere,0.,q);view=copy(net);view.Y=initial
                        sample,ij=diameter(initial[:,0]);view.large_pairs=list(net.large_pairs)+[ij];read=[]
                        for t in ts:
                            original=net.Y if t in (0.,1.) else src.at(net,t)
                            Y=initial if t==0 else actual_field(model,original,net.sphere,t,q)
                            r=reading(view,Y,D,t);read.append(r);m['gram']=max(m['gram'],r['eta'])
                            m['curvature']=max(m['curvature'],r['curvature'])
                            m['ball_over_D_squared']=max(m['ball_over_D_squared'],r['ball']/D**2)
                        row['grids'].append(dict(sampled_D=sample,diameter_labels=[label(net,k) for k in ij],observations=compact(read,D)))
                        save()
                    row['union']=m;row['score']=score(m)
                except ERRORS as err:row['error']=repr(err)
                save()
        allrows=[z for b in st['branches'] for z in b['full'] if 'union' in z]
        if allrows:
            best=min(allrows,key=lambda z:z['score']);wide=max(allrows,key=lambda z:(z['union']['image'],z['union']['material']))
            st['best']=[best['tag'],best['union']];st['independent_broad']=[wide['tag'],wide['union']]
            oldm=old['actual_selected'];m=best['union']
            oldscore=dict(gram=oldm['eta'],curvature=oldm['curvature'],ball_over_D_squared=max(0.,oldm['ball'])/old['sampled_D']**2,
                          material=oldm['material_lower_over_sampled_D'],image=0.)
            if (best['score']<score(oldscore) and m['gram']<=oldscore['gram'] and
                m['curvature']<=max(1.,oldscore['curvature']) and m['ball_over_D_squared']<=max(1.e-10,oldscore['ball_over_D_squared'])):
                st['accepted']=st['best'];st['new_selections']=1
        st['complete']=True
    try:solve()
    except BaseException as err:st['error']=repr(err);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('parent_run','complete','error','new_selections','best','independent_broad',
            'registered_target_at_peaks','exclusive_scientific_ns')},default=listify),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('paths',nargs=16,type=Path);p.add_argument('run',type=int);p.add_argument('out',type=Path)
    a=p.parse_args();main(a.paths,a.run,a.out)
