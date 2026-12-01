"""Fit the completed B0 sphere with overlapping three-dimensional pose fields and a free terminal chord direction."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.spatial import ConvexHull
from r940b_restore_the_actual_two_coordinate_sphere_and_transport_its_spatial_updates import receive_two,Actual,gallery
from r940b_restore_the_actual_global_material_bend_and_its_local_physical_updates import read_report
from r940b_overlapping_material_charts_with_independent_finite_rigid_poses import PoseGraph,cover,initialize
from r940b_translation_compliance_of_overlapping_material_charts_under_an_exact_terminal_chord import improve
from r940b_restore_the_first_large_trajectory_with_an_integrable_material_bending_field import (
    Labels,key,label,reading,combined,compact,merit,diameter,measured,checkpoint_io,SCIENCE,STACK,listify)


def main(donor,energy,joint,large,beam,two,latest,out):
    out.mkdir(parents=True,exist_ok=True);arrays={};timer={}
    st=dict(source_run=46607149122,complete=False,qualified=False,new_physical=0,new_material=0,
            continuous_three_Gram_verified=False,continuous_reach_verified=False,continuous_amplitude_certified=False,
            charts=[],independent=[])
    @checkpoint_io
    def save():
        fr=STACK[-1] if STACK else None
        extra=max(0,perf_counter_ns()-timer['begin']-fr[0]) if fr is not None and fr is timer.get('frame') else 0
        st.update(exclusive_scientific_ns=sum(v['exclusive_ns'] for v in SCIENCE.values())+extra,science=SCIENCE)
        a=out/'tmp.json';a.write_text(json.dumps(st,default=listify,separators=(',',':'),allow_nan=False)+'\n');a.replace(out/'summary.json')
        a=out/'tmp.npz';np.savez_compressed(a,**arrays);a.replace(out/'complete-overlapping-material-pose-fields.npz')
    @measured('B0_integrable_overlapping_material_disk_poses_and_the_whole_multiphase_physical_response')
    def run():
        _,old=read_report(latest,'two-material-potentials-and-whole-space.npz')
        if old['source_run']!=46602864121 or not old['complete'] or old['new_physical'] or old.get('accepted'):
            raise ValueError('the actual zero-accept B0 quotient state is missing')
        shell,f,lb,bb,body,storage,normal,other,stable,options=receive_two(donor,energy,joint,large,beam,two)
        # The previous independent large state predates the two-potential trial; only its local
        # physical snapshots guide the new charts. The positions to be changed are the selected stable world.
        wide_rec=body.get('exploratory_large_result')
        if wide_rec is None:raise ValueError('the saved earlier large B0 body is absent')
        wide_idx=int(wide_rec[0]) if isinstance(wide_rec,list) else int(wide_rec['index'])
        wide=Actual(normal,other,body,storage,wide_idx)
        tags,pairs=gallery(body);tags.update(key(x) for x in old['labels_in_every_rule'])
        pairs.update((key(a),key(b),int(si)) for a,b,si in old['ordered_contacts'])
        tags.update(key(a) for a in old['new_diameter']['material_labels'])
        def add(rows):
            if isinstance(rows,dict):
                if 'metric_label' in rows and 'curvature_label' in rows:
                    tags.update(key(rows[k]) for k in ('metric_label','curvature_label'))
                    for v in rows.get('all_eight_ordered_and_signed_contact_extrema',[]):
                        a,b=key(v['source']),key(v['target']);tags.update((a,b))
                        if a!=b:pairs.add((a,b,int(v['sign'])))
                else:
                    for v in rows.values():add(v)
            elif isinstance(rows,list):
                for v in rows:add(v)
        add(old['returned_selected_world']);add(old['finalists']);tags=sorted(tags);pairs=sorted(pairs)
        ends=[key(p) for p in old['material_witnesses']];witness=lb['native_large_swing_witnesses']
        rules=((52,71,.459),(69,107,.231),(97,143,.611));limits=(1000,1580,None)
        def grids():return [Labels(shell,f,r,tags,pairs,witness,n) for r,n in zip(rules,limits,strict=True)]
        gg=grids();ii=[ConvexHull(g.Y[:,0]).vertices for g in gg]
        labs=[key(label(g,int(j))) for g,v in zip(gg,ii,strict=True) for j in v]
        D0,dp=diameter(np.vstack([g.Y[v,0] for g,v in zip(gg,ii,strict=True)]));diamlabels=[labs[int(j)] for j in dp]
        D=max(float(D0),old['sampled_D']);tags=sorted(set(tags)|set(diamlabels)|set(ends));gg=grids();g,h,fine=gg
        for grid in gg:
            grid.large_pairs=[tuple(grid.index[p] for p in ends),tuple(grid.index[p] for p in diamlabels)]
        clocks=tuple(tuple(sorted(set(q)|set(extra))) for q,extra in zip(old['sampled_clocks'],
            ((.48,.8),(.376,.718),(.327,.643)),strict=True))
        st.update(actual_selected_physical=old['base_union'],guide_from_previous_large_design=wide_idx,
            previous_science_ns=old['exclusive_scientific_ns'],sampled_D=D,diameter_current_labels=diamlabels,
            inherited_diameter=old['sampled_D'],timing=clocks,material_pair=ends,carried_contacts=pairs,carried_labels=tags)
        def read(grid,tt,op=None,q=None):
            F=op.fields(grid.sphere) if op else None
            return [reading(grid,stable.physical(grid,t) if op is None else op.apply(stable.physical(grid,t),F,t,q),D,t) for t in tt]
        baseline=[read(grid,tt) for grid,tt in zip(gg,clocks,strict=True)];base=combined(sum(baseline,[]),D)
        st['baseline']=[compact(rows,D) for rows in baseline];st['baseline_union']=base;save()
        cands=[];priority=list(g.large_pairs[0]);contact=set(g.carry);special=set(priority)
        for row in baseline[0]+baseline[1]:
            for kind in ('curvature_label','metric_label'):
                k=key(row[kind])
                if k in g.index:
                    i=g.index[k];priority.append(i);special.add(i)
            for b in row['all_eight_ordered_and_signed_contact_extrema']:
                i,j=key(b['source']),key(b['target'])
                if i in g.index and j in g.index and i!=j:
                    a0,a1=g.index[i],g.index[j];contact.add((a0,a1,int(b['sign'])));special.update((a0,a1))
        for i,j,k in contact:special.update((int(i),int(j)))
        ids=np.unique(np.r_[np.linspace(0,g.n-1,min(215,g.n),dtype=int),list(special)]).astype(int)
        locate={int(i):j for j,i in enumerate(ids)}
        contact=np.array([(locate[i],locate[j],k) for i,j,k in contact],dtype=int).reshape(-1,3)
        ia,ib=g.large_pairs[0];h0=np.linalg.norm(g.Y[ia,0]-g.Y[ib,0]);terminal=stable.physical(g,1.)[[ia,ib]]
        guide_states=[(t,stable.physical(g,t),wide.physical(g,t)) for t in (.5,1.)]
        for ix,(size,sharp) in enumerate(((10,3.25),(17,5.0))):
            indices=cover(g.sphere[:,0],priority,size);op=PoseGraph(g.sphere[indices,0],g.Y[indices,0],D,sharp);F=op.fields(g.sphere)
            fitted,rep=initialize(op,guide_states,g.h,F);pair_F=F[[ia,ib]];states=[]
            records=[(t,stable.physical(g,t)[ids],g.sphere[ids],g.h[ids],g.Y[ids,0],g.orientation[ids],contact,True,F[ids]) for t in clocks[0]]
            signed='contract' if h0>.64*D else 'expand'
            starts=[('free_from_selected',np.zeros(op.count),'free',(0.,)),('locally_rigid_from_large',fitted,signed,(.24,.607))]
            detail=dict(index=ix,model=op.spec(),initialization=rep,localized_labels=[label(g,int(i)) for i in indices],fits=[])
            st['charts'].append(detail)
            for tag,q0,mode,levels in starts:
                ret,history=improve(op,records,q0,(terminal,pair_F),h0,D,mode,levels)
                fit=dict(initial=tag,mode=mode,history=history,candidates=[]);detail['fits'].append(fit)
                for level,q,preview in ret:
                    name=f'{ix}_{tag}_{level}';arrays['coeff_'+name]=q
                    tr=read(g,clocks[0],op,q);va=read(h,clocks[1],op,q);z=combined(tr+va,D)
                    fit['candidates'].append(dict(tag=name,level=level,training=compact(tr,D),validation=compact(va,D),union=z))
                    states.append((ix,name,op,q,z,tr+va))
                save()
            if states:cands.extend(states)
        full=[]
        if cands:
            selected=[min(cands,key=lambda u:merit(u[4],D))]
            wide_list=[u for u in cands if u[4]['material_lower_over_sampled_D']>=.3]
            if wide_list:selected.append(min(wide_list,key=lambda u:merit(u[4],D)))
            for ix,tag,op,q,z,rows in {c[1]:c for c in selected}.values():
                fine_rows=read(fine,clocks[2],op,q);z=combined(rows+fine_rows,D)
                st['independent'].append(dict(chart=ix,tag=tag,union=z,untrained=compact(fine_rows,D)))
                full.append((ix,tag,z,bool(np.any(q))));save()
        ok=[s for s in full if s[3] and s[2]['curvature']<=max(1.,base['curvature'])+1.e-8 and
            s[2]['ball']<=max(3.e-8,base['ball'])+1.e-10 and merit(s[2],D)<merit(base,D)-1.e-9]
        if ok:st.update(new_physical=1,accepted=min(ok,key=lambda s:merit(s[2],D))[:3])
        wide_list=[s for s in full if s[2]['material_lower_over_sampled_D']>=.3]
        if wide_list:st['large_exploratory']=min(wide_list,key=lambda s:merit(s[2],D))[:3]
        st.update(complete=True,all_finite_results=[s[:3] for s in full])
    try:run()
    except Exception as er:st['error']=type(er).__name__+': '+str(er);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','source_run','new_physical','accepted','baseline_union',
            'large_exploratory','all_finite_results','exclusive_scientific_ns')},default=listify,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('donor','energy','joint','large','beam','two','latest','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.donor,a.energy,a.joint,a.large,a.beam,a.two,a.latest,a.out)
