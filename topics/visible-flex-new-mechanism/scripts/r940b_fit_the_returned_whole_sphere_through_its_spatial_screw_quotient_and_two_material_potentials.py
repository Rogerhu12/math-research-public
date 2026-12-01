"""Recover both material gradients on the measured B0 sphere and update its actual spatial positions."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_actual_two_coordinate_sphere_and_transport_its_spatial_updates import (
    receive_two,Actual,gallery,transported_frame,initialize_two_on_return)
from r940b_recover_two_material_gradients_from_the_true_spatial_velocity_plane import fit_polar
from r940b_time_dependent_material_coordinates_and_the_horizontal_screw_metric import recover,TimeCoordinates
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)
from r940b_physical_curvature_and_contact_jet_updates_with_free_terminal_tangents import offers


def main(donor,energy,joint,large,beam,latest,out):
    out.mkdir(parents=True,exist_ok=True);timer={};arrays={}
    st=dict(source_run=46602864121,complete=False,qualified=False,continuous_Gram_verified=False,
        continuous_reach_verified=False,strict_material_amplitude_verified=False,new_physical=0,new_material=0,
        designs=[],finalists=[])
    @checkpoint_io
    def save():
        frame=STACK[-1] if STACK else None
        pending=max(0,perf_counter_ns()-timer['begin']-frame[0]) if frame is not None and frame is timer.get('frame') else 0
        st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())+pending;st['science']=SCIENCE
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
        tmp=out/'fields.tmp.npz';np.savez_compressed(tmp,**arrays);tmp.replace(out/'two-material-potentials-and-whole-space.npz')
    @measured('R940B0_common_physical_position_recovery_from_the_two_spatial_velocity_plane_and_the_screw_quotient')
    def compute():
        timer.update(begin=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,bb,old,oa,normal,other,prev,options=receive_two(donor,energy,joint,large,beam,latest)
        tags,pairs=gallery(old);ends=[key(a) for a in old['two_material_points']];tags.update(ends)
        witnesses=lb['native_large_swing_witnesses'];tags.update(key(v) for w in witnesses for v in w['source_material'])
        gs=[Labels(shell,f,rule,sorted(tags),sorted(pairs),witnesses,cap) for rule,cap in
            (((48,67,.213),1050),((66,97,.519),1750),((91,137,.377),None))]
        for g in gs:g.large_pairs=[tuple(g.index[q] for q in ends)]
        g,v,held=gs
        hull=[ConvexHull(h.Y[:,0]).vertices for h in gs]
        keys=[label(h,int(k)) for h,ii in zip(gs,hull,strict=True) for k in ii]
        Dnew,ij=diameter(np.vstack([h.Y[i,0] for h,i in zip(gs,hull,strict=True)]))
        D=max(float(Dnew),old['sampled_D'])
        clocks=(tuple(sorted(set(old['sampled_clocks'][0])|{.265,.715})),
                tuple(sorted(set(old['sampled_clocks'][1])|{.335,.735})),
                tuple(sorted(set(old['sampled_clocks'][2])|{.431,.827})))
        st.update(source_physical=old['new_physical'],previous_science_ns=old['exclusive_scientific_ns'],
            previous_accepted=old.get('accepted'),previous_large=old.get('exploratory_large_result'),
            sampled_D=D,new_diameter=dict(distance=Dnew,material_labels=[keys[int(i)] for i in ij]),
            diameter_floor_from_parent=old['sampled_D'],labels_in_every_rule=sorted(tags),ordered_contacts=sorted(pairs),
            sampled_clocks=clocks,material_witnesses=ends)
        def view(h,ts,loc):return [reading(h,loc(h,float(t)),D,float(t)) for t in ts]
        baserows=[view(h,ts,prev.physical) for h,ts in zip(gs,clocks,strict=True)]
        base=combined(sum(baserows,[]),D)
        st['returned_selected_world']=[compact(rows,D) for rows in baserows];st['base_union']=base;save()
        menu=[(0,'returned_selected_world',prev.physical,baserows[0],baserows[1])]
        # Every loaded potential is an actual design in the received scientific output.
        if not options:
            options=[(d['index'],d['train']['union']) for d in old['designs'] if 'second_spatial_axis' in d.get('description',{}) and 'co' in d]
        sel=[]
        if options:
            sel.append(min(options,key=lambda z:merit(z[1],D))[0])
            expansive=[z for z in options if z[1]['material_lower_over_sampled_D']>=.3]
            which=min(expansive,key=lambda z:merit(z[1],D)) if expansive else max(options,key=lambda z:z[1]['material_lower_over_sampled_D'])
            if which[0] not in sel:sel.append(which[0])
        st['received_two_coordinate_indices']=list(sel)
        new_seed=None
        if not sel:
            new_seed,st['two_coordinate_initialization']=initialize_two_on_return(normal,other,old,oa,prev,g,ends,D)
            sel=[-30]
        for oldidx in sel:
            src=new_seed if oldidx==-30 else Actual(normal,other,old,oa,oldidx)
            op=transported_frame(src)
            for h in gs:op.first.register(h.sphere,h)
            train=view(g,clocks[0],src.physical)
            seen=set(g.carry);important={g.index[k] for k in ends}
            for row in train+baserows[0]:
                important.update(g.index[key(row[k])] for k in ('metric_label','curvature_label'))
                for w in row['all_eight_ordered_and_signed_contact_extrema']:
                    a,b=g.index[key(w['source'])],g.index[key(w['target'])];important.update((a,b))
                    if a!=b:seen.add((a,b,int(w['sign'])))
            # Retain the previously localized worst contacts in the linear model itself.
            scored=[]
            for j,row in enumerate(train):
                T=src.physical(g,clocks[0][j]);N=np.cross(T[:,1],T[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
                pairlist=np.array(sorted(seen),dtype=int).reshape(-1,3)
                if len(pairlist):
                    ia,ib,sg=pairlist.T;d=T[ib,0]-T[ia,0]
                    sr=.2*D*sg*g.orientation[ia]*np.einsum('nc,nc->n',N[ia],d)-np.sum(d*d,axis=1)
                    scored.extend(pairlist[k] for k in np.argsort(sr)[-16:])
            for a,b,_ in scored:important.update((int(a),int(b)))
            ids=np.unique(np.r_[np.linspace(0,g.n-1,260,dtype=int),list(important)]).astype(int)
            locidx={int(i):k for k,i in enumerate(ids)}
            pairs_in=np.asarray([(locidx[a],locidx[b],s) for a,b,s in sorted(seen) if a in locidx and b in locidx],int).reshape(-1,3)
            S=g.sphere[ids];op.first.register(S,g,ids)
            ph=[(t,src.root(g,t)[ids]) for t in clocks[0]];hh=g.h[ids]
            residual=[]
            for t,X in ph:
                ref=src.physical(g,t)[ids]
                trial=op.apply(X,S,t,src.co)
                residual.append((t,np.max(abs(trial-ref),axis=(0,2))))
            st.setdefault('received_two_jet_reconstruction',[]).append(dict(index=oldidx,actual_error=residual))
            for k,mode in enumerate(('nearest','reversing')):
                entry=dict(old_index=oldidx,mode=mode,index=10*oldidx+k+1);st['designs'].append(entry)
                try:
                    co,polar=fit_polar(op,src.co,S,ph,hh,D,pairs_in,g.orientation[ids],mode)
                    frame,q,quot=recover(op,co,S,ph,hh,D,pairs_in,g.orientation[ids],
                                         'nearest' if k==0 else 'opposite')
                    arrays['potentials_'+str(entry['index'])]=q
                    def loc(h,t,src=src,frame=frame,q=q):return frame.apply(src.root(h,t),h.sphere,t,q)
                    tr=view(g,clocks[0],loc);va=view(v,clocks[1],loc)
                    z=combined(tr+va,D)
                    entry.update(polar=polar,screw_quotient=quot,training=compact(tr,D),validation=compact(va,D),union=z)
                    menu.append((entry['index'],'integrable_two_coordinate_recovery',loc,tr,va))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:entry['unresolved']=str(err)
                save()
        score=lambda k:merit(combined(k[3]+k[4],D),D)
        wins=[menu[0]]
        if len(menu)>1:
            wins.append(min(menu[1:],key=score))
            full=[k for k in menu[1:] if combined(k[3]+k[4],D)['material_lower_over_sampled_D']>=.3]
            if full:wins.append(min(full,key=score))
        results=[]
        for idx,kind,basefn,train,val in {w[0]:w for w in wins}.values():
            corrections=[];hist=dict(index=idx,kind=kind,rounds=[]);st['finalists'].append(hist)
            def loc(h,t):
                y=basefn(h,t)
                for field,gain in corrections:y=y+gain*field.value(h,t)
                return y
            for it in range(2):
                start=combined(train+val,D);here=merit(start,D)
                fields,model=offers(g,[(t,loc(g,t)) for t in clocks[0]],train,D,g.sphere[list(g.large_pairs[0]),0])
                rr=dict(model=model,trials=[]);hist['rounds'].append(rr);take=None
                for j,(field,desc) in enumerate(fields):
                    for gain in (.08,.31,.76,1.):
                        def trial(h,t):return loc(h,t)+gain*field.value(h,t)
                        tr=view(g,clocks[0],trial);z=combined(tr,D);row=dict(field=j,gain=gain,training=z);rr['trials'].append(row)
                        if merit(z,D)>here+.015:continue
                        va=view(v,clocks[1],trial);b=combined(tr+va,D);p=merit(b,D);row['both']=b
                        if p<here-1.e-10 and (take is None or p<take[0]):take=p,field,gain,desc,tr,va
                if take is None:save();break
                _,field,gain,desc,train,val=take;corrections.append((field,gain));tag=f'{idx}_{it}'
                for name,a in [('sites',field.sites),('times',field.times),('coeff',field.coeff),('anchors',field.locks)]:
                    arrays[name+'_'+tag]=a
                rr['chosen']=dict(desc,gain=gain);save()
            fine=baserows[2] if idx==0 and not corrections else view(held,clocks[2],loc)
            z=combined(train+val+fine,D);hist.update(full=z,fine=compact(fine,D),physical_updates=len(corrections))
            results.append((idx,len(corrections),z));save()
        good=[z for z in results if z[2]['curvature']<=max(1.,base['curvature'])+1.e-8
              and z[2]['ball']<=max(3.e-8,base['ball'])+1.e-10 and merit(z[2],D)<merit(base,D)-1.e-9]
        if good:
            idx,j,z=min(good,key=lambda r:merit(r[2],D));st.update(new_physical=1,accepted=dict(index=idx,spatial_updates=j,full=z))
        big=[z for z in results if z[2]['material_lower_over_sampled_D']>=.3]
        if big:st['large_exploratory']=min(big,key=lambda r:merit(r[2],D))
        st.update(complete=True,full_finite_results=results)
    try:compute()
    except Exception as er:st['error']=type(er).__name__+': '+str(er);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('complete','error','source_run','previous_science_ns','new_physical',
            'accepted','large_exploratory','base_union','full_finite_results','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('donor','energy','joint','large','beam','latest','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();main(a.donor,a.energy,a.joint,a.large,a.beam,a.latest,a.out)
