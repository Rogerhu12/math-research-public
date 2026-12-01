"""Transport the physically measured broad pose with smooth ambient flows and repair the principal curvatures."""
import argparse
import json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import clock
from scipy.spatial import ConvexHull
from r940b_restore_the_two_measured_physical_pose_clocks_before_homogeneous_spatial_updates import restore
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report,load_arrays
from r940b_full_homogeneous_quaternion_pose_controls_on_both_physical_clocks import combined as homogeneous
from r940b_select_moving_osculating_cylinders_by_neighborhood_curvature_and_two_material_loads import Sample
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)
from r940b_spatial_rotations_in_round_shells_and_two_curvature_normal_shears_on_the_true_pose_return import (
    all_six,rotations,shear)
from r940b_fit_the_whole_spatial_flows_at_the_measured_curvature_contact_and_two_material_ends import (
    solve_actual,normal_data)
STATES=('donor','energy','joint','large','beam','two','quotient','chart','polynomial','chords','fermi','normal','dq','both_clocks')

ERRORS=(ArithmeticError,ValueError,np.linalg.LinAlgError)


class Returned:
    def __init__(self,choice,co):
        self.choice=choice;self.co=co;self.cache={}
    def at(self,g,t):
        p=self.choice
        if g not in self.cache:
            self.cache[g]=(p.bank.bank.field(g.sphere),p.model.field(g.sphere))
        W,F=self.cache[g]
        return homogeneous(p.bank,p.model,p.source.at(g,t),W,F,t,self.co,p.old_cart)


def read_sources(paths):
    shell,f,lb,older,(stable,wide),choices,tags,pairs=restore(paths[:-1])
    location,st=read_report(paths[-1],'homogeneous-true-finite-steps-and-all-cartesian-controls.npz')
    if (not st.get('complete') or st['source_run']!=46699630824 or st['new_material']!=0 or
        st['new_physical']!=0 or st['exclusive_scientific_ns']!=2429134509400 or st.get('accepted')):
        raise ValueError('expected the actual completed unselected homogeneous pose return')
    data=load_arrays(location);row=st['independent_large']
    if not row or row[0] not in data:raise ValueError('the separately measured broad physical function was not retained')
    for v in choices:v.bank.D=st['sampled_D']
    broad=Returned(choices[row[1]],data[row[0]])
    tags=set(tags)|set(map(key,st['new_diameter_pair']+st['material_pair']+st['carried_labels']))
    pairs=set((key(a),key(b),int(s)) for a,b,s in list(pairs)+st['carried_pairs'])
    records=[]
    def carry(x):
        if isinstance(x,list):
            for y in x:carry(y)
        elif isinstance(x,dict):
            if 'metric_label' in x and 'curvature_label' in x:
                tags.update((key(x['metric_label']),key(x['curvature_label'])));records.append(x)
                for v in x.get('all_eight_ordered_and_signed_contact_extrema',[]):
                    a,b=key(v['source']),key(v['target']);tags.update((a,b))
                    if a!=b:pairs.add((a,b,int(v['sign'])))
            else:
                for y in x.values():carry(y)
    for k in ('selected_observations','actual_full_observations','independent'):carry(st[k])
    return shell,f,lb,st,(stable,broad),choices[0].model,sorted(tags),sorted(pairs),records


def main(paths,source_run,out):
    out.mkdir(parents=True,exist_ok=True)
    counters={};arrays={}
    st=dict(source_run=source_run,complete=False,qualified=False,new_physical=0,new_material=0,
            whole_reach_verified=False,continuous_same_metric_verified=False,unlabelled_gap_verified=False,
            seeds=[],pilot=[],actual_full_observations=[],independent=[])
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        plus=max(0,perf_counter_ns()-counters['start']-fr[0]) if fr is not None and fr is counters.get('frame') else 0
        st.update(science=SCIENCE,exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+plus)
        z=out/'working.json';z.write_text(json.dumps(st,separators=(',',':'),allow_nan=False,default=listify)+'\n');z.replace(out/'summary.json')
        z=out/'working.npz';np.savez_compressed(z,**arrays);z.replace(out/'spatial-ball-rotations-and-cylinder-curvature.npz')
    @measured('full_volume_rotations_and_normal_shears_with_actual_cartesian_two_jets_and_independent_spatial_observations')
    def run():
        counters.update(start=perf_counter_ns(),frame=STACK[-1])
        shell,f,lb,old,bodies,model,tags,pairs,records=read_sources(paths)
        witness=lb['native_large_swing_witnesses'];oldpair=list(map(key,old['new_diameter_pair']));mp=list(map(key,old['material_pair']))
        rules=((81,119,.359),(103,161,.569),(131,191,.813));budgets=(930,1320,None)
        def make():
            return [Labels(shell,f,r,tags,pairs,witness,n) for r,n in zip(rules,budgets,strict=True)]
        grids=make();iv=[ConvexHull(g.Y[:,0]).vertices for g in grids]
        lab=[key(label(g,int(i))) for g,ks in zip(grids,iv) for i in ks]
        v,ij=diameter(np.vstack([g.Y[ks,0] for g,ks in zip(grids,iv)]))
        D=max(v,old['sampled_D']);dp=[lab[int(i)] for i in ij] if v>=old['sampled_D'] else oldpair
        tags=sorted(set(tags)|set(dp));grids=make();g,h,fine=grids
        for n in grids:n.large_pairs=[tuple(n.index[i] for i in ps) for ps in (mp,oldpair,dp)]
        clocks=[sorted(set(v)|set(extra)) for v,extra in zip(old['clocks'],((.407,.676),(.696,.851),(.585,.773,.877)))]
        st.update(parent_fee_ns=old['exclusive_scientific_ns'],source_archive_sha256='05569d26713fe68b6623d0eced49787fcdf5694b88d5b703ab22f4c6f3634968',
            source_large=old['independent_large'],sampled_D=D,new_diameter_pair=dp,material_pair=mp,carried_labels=tags,
            carried_pairs=pairs,clocks=clocks)
        cached=[{},{}]
        def pose(side,net,t):
            k=(net,t)
            if k not in cached[side]:cached[side][k]=bodies[side].at(net,t)
            return cached[side][k]
        base=[[reading(net,pose(0,net,t),D,t) for t in ts] for net,ts in zip(grids,clocks)]
        prev=combined(sum(base,[]),D);st.update(actual_selected=prev,selected_observations=[compact(row,D) for row in base]);save()
        hit={(i,j) for i,j,sg in g.carry if i!=j};focus=set(sum((list(v) for v in g.large_pairs),[]))
        for r in base[0]:
            focus.update(g.index[key(r[k])] for k in ('curvature_label','metric_label'))
            for v in r['all_eight_ordered_and_signed_contact_extrema']:
                a,b=g.index[key(v['source'])],g.index[key(v['target'])]
                if a!=b:hit.add((a,b))
        for v in hit:focus.update(v)
        ids=np.unique(np.r_[np.linspace(0,g.n-1,136,dtype=int),list(focus)]).astype(int)
        id_lookup={int(x):i for i,x in enumerate(ids)}
        pp=np.array([(id_lookup[a],id_lookup[b]) for a,b in sorted(hit|{(j,i) for i,j in hit})],int).reshape(-1,2)
        extra=sorted(base[0],key=lambda r:-r['curvature'])[:2]
        ts=sorted({0.,.161,.377,.53,.625,.643,.79,.913,1.}|{float(v['time']) for v in extra})
        Ys=[[pose(side,g,t)[ids] for t in ts] for side in (0,1)]
        F=model.field(g.sphere[ids]);sample=Sample(Ys[0],ts,g.h[ids],D,pp,Ys[1][-1])
        options=[];spec=[];dim=3*model.count
        for side in (0,1):
            Y=Ys[side];target=Ys[1-side][-1]
            items=rotations(Y[-1],target,np.arange(len(ids)),D,4 if side==0 else 3)
            for p in items:
                p['material_label']=label(g,int(ids[p['anchor_index']]))
            nrot=len(items);available=[]
            for ti,(t,y) in enumerate(zip(ts,Y)):
                if t<=0.:continue
                try:k=normal_data(y)[4]
                except ERRORS:continue
                for j in np.argsort(np.max(abs(k),axis=1))[-8:][::-1]:
                    available.append((np.max(abs(k[j])),ti,int(j)))
            used=[]
            for _,ti,j in sorted(available,reverse=True):
                y=Y[ti]
                if any(np.linalg.norm(y[j,0]-c)<.035*D for c in used):continue
                item=shear(y,j,D,.087*D if len(used)%2==0 else .15*D)
                if item is not None:
                    item.update(material_label=label(g,int(ids[j])),design_time=ts[ti]);items.append(item);used.append(y[j,0])
                if len(used)>=4:break
            if not items:continue
            st['seeds'].append(dict(side=side,items=items,rotation_count=nrot))
            spec.append((side,items));index=len(spec)-1;N=len(items)
            poses=[]
            for gain,clip in ((0.,.65),(.42,.35),(.86,.45)):
                c=np.zeros(2*N+dim);c[:nrot]=gain
                for j,item in enumerate(items[nrot:],nrot):
                    z=clock(item['design_time']);a=np.array((z,4*z*(1.-z)));v=clip*a/(a@a)
                    c[j]=v[0];c[N+j]=v[1]
                poses.append(c)
            for start,c in enumerate(poses):
                title='branch%d_pose%d'%(side,start)
                try:
                    dirs,diagnostics=solve_actual(Y,F,model,items,ts,g.h[ids],g.Y[ids],D,pp,c)
                    choices=[('starting_true_pose',c)]+[(name+'_'+str(gain),c+gain*v) for name,v in dirs for gain in (1.,.35,.1,.025)]
                    k=ts.index(.625);direction=np.cos(np.arange(len(c))*.592+.31)
                    pos,J=all_six(Y[k],F,model,items,ts[k],c,True)
                    eps=1.e-6
                    fd=(all_six(Y[k],F,model,items,ts[k],c+eps*direction)-
                        all_six(Y[k],F,model,items,ts[k],c-eps*direction))/(2*eps)
                    st['seeds'][-1].setdefault('true_mixed_spatial_six_jet_differences',[]).append(
                        dict(start=start,time=ts[k],relative=np.max(abs(fd-J@direction),axis=(0,2))/
                             (1.+np.max(abs(fd),axis=(0,2))),physical_initial_values=diagnostics))
                except ERRORS as err:
                    st['pilot'].append(dict(tag=title,error=repr(err)));choices=[('starting_true_pose',c)]
                for name,v in choices:
                    tag=title+'_'+name
                    try:
                        yt=[all_six(y,F,model,items,t,v) for t,y in zip(ts,Y)];m=sample.assess(yt)
                        st['pilot'].append(dict(tag=tag,summary=m))
                        options.append((tag,index,v,sample.objective(m,3.),m['usable_absolute_load_ratio'],m['curvature'],m['eta']))
                    except ERRORS as e:st['pilot'].append(dict(tag=tag,error=repr(e)))
                save()
        if not options:
            st.update(complete=True,finite_results=[],reason='no regular actual volumetric trial');return
        chosen=[min(options,key=lambda r:r[3]),min(options,key=lambda r:r[5]),min(options,key=lambda r:r[6]),max(options,key=lambda r:r[4])]
        for goal in (.1,.22,.30):
            group=[r for r in options if r[4]>=goal]
            if group:chosen.append(min(group,key=lambda r:r[3]))
        def observe(net,tt,i,v):
            side,items=spec[i];field=model.field(net.sphere)
            return [reading(net,all_six(pose(side,net,t),field,model,items,t,v),D,t) for t in tt]
        full=[]
        for name,i,c,*_ in {o[0]:o for o in chosen}.values():
            try:
                a=observe(g,clocks[0],i,c);b=observe(h,clocks[1],i,c);z=combined(a+b,D)
                st['actual_full_observations'].append(dict(tag=name,seed=i,first=compact(a,D),second=compact(b,D),union=z))
                arrays[name]=c;full.append((name,i,c,a+b,z))
            except ERRORS as e:st['actual_full_observations'].append(dict(tag=name,error=repr(e)))
            save()
        result=[]
        if full:
            picks=[min(full,key=lambda p:merit(p[4],D)),min(full,key=lambda p:p[4]['curvature']),
                   max(full,key=lambda p:p[4]['material_lower_over_sampled_D'])]
            for name,i,c,oldrows,_ in {r[0]:r for r in picks}.values():
                try:
                    a=observe(fine,clocks[2],i,c);z=combined(oldrows+a,D)
                    st['independent'].append(dict(tag=name,seed=i,held=compact(a,D),union=z));result.append((name,i,z))
                except ERRORS as e:st['independent'].append(dict(tag=name,error=repr(e)))
                save()
        good=[r for r in result if r[2]['curvature']<=max(1.,prev['curvature'])+1.e-8
              and r[2]['ball']<=max(3.e-8,prev['ball'])+1.e-10 and merit(r[2],D)<merit(prev,D)]
        if good:st.update(new_physical=1,accepted=min(good,key=lambda r:merit(r[2],D)))
        wide=[r for r in result if r[2]['material_lower_over_sampled_D']>=.3]
        if wide:st['independent_large']=min(wide,key=lambda r:merit(r[2],D))
        st.update(complete=True,finite_results=result)
    try:run()
    except BaseException as e:st['error']=repr(e);raise
    finally:
        save()
        print(json.dumps({k:st.get(k) for k in ('source_run','complete','error','new_physical','new_material','actual_selected',
            'accepted','independent_large','finite_results','exclusive_scientific_ns')},default=listify),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in (*STATES,'homogeneous'):p.add_argument(s,type=Path)
    p.add_argument('original_run',type=int);p.add_argument('out',type=Path);a=p.parse_args()
    main([getattr(a,s) for s in (*STATES,'homogeneous')],a.original_run,a.out)
