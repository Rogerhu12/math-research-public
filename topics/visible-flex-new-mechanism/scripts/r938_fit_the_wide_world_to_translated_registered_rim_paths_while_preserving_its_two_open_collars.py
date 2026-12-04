"""Change one registered wide body using the paths between its true two rims, actual curvature and two-sided balls."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r938_compare_translated_wide_rim_distances_and_vary_the_physical_lengths_of_their_registered_paths as path
import r938_move_the_wide_distance_paths_with_both_ordered_ball_constraints_and_real_second_form_trust as fit
import r938_measure_the_complete_wide_surface_with_two_open_rims_in_true_transverse_spatial_coordinates as physical
import r938_return_the_squared_transverse_distance_and_the_physical_wide_rim_slope_by_separate_moments as compact

old=physical.prev;geom=physical.geom
def main():
    parser=argparse.ArgumentParser()
    for key in ('config','input','out'):parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='restoring physical input',stages=[],counts=dict(interpolated_path_searches=0,physical_path_pair_reads=0,new_physical_LPs=0,new_real_trials=0),old_moment_returns=0,old_material_fits=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;geom.write_json(out/'summary.json',doc)
    def load(g,k):
        pin=cfg[g][k];p=a.input/g/pin['name'];b=p.read_bytes()
        if hashlib.sha256(b).hexdigest()!=pin['sha256'] or len(b)!=pin['bytes']:raise ValueError('Unexpected archived member')
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**kw):
        p=out/name;np.savez_compressed(p,**kw);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        D=load('port','selected');ld=load('left','summary')
        H=load('compact','summary');w=H['joins'][H['selected']];core=w['core'];extent=w['outer_extent']
        if not (core==.000008 and extent==.0104 and all(k['certified'] for c in H['centerline_tubes'] for k in c['radii'])):raise ValueError('Incorrect physically joined surface')
        body,rims=physical.setup(o,load('prior','physical'),load('prior','coordinates'),D,load('left','field'),ld,load('disk','state'))
        graph=[compact.MomentReturn(p,core,extent) for p in rims]
        states=[load('compact',n) for n in ('work','held')];sections=[load('compact',n) for n in ('lower','upper')]
        for z,pin in zip(H['whole_fields'],('work','held')):
            if z!=cfg['compact'][pin]:raise ValueError('Mismatched physical field')
        def real(x,u):
            v=body.geometry(x,u)[2]
            for j,g in enumerate(graph):
                sel=np.flatnonzero(rims[j].sign*(x-j)<o['material_chart_extent'])
                for i in range(0,len(sel),64):
                    ids=sel[i:i+64];v[:,ids]=g.registered(x[ids],u[ids],v[:,ids])
            return v
        basis=path.Space(o['distance_shape_breaks'],o['distance_shape_modes']);c=np.zeros(basis.n)
        full=[]
        for z in states:
            x,u=np.meshgrid(z['fraction'],z['u'],indexing='ij');x=x.ravel();u=u.ravel()
            ff=z['six'].reshape(6,-1,3);full.append((ff,basis(x,u),x,u,len(z['u'])))
        jp=np.array([0,6,-11,-1]);kp=np.array([3,14,26,7])
        replay=real(states[1]['fraction'][jp],states[1]['u'][kp])-states[1]['six'][:,jp,kp]
        if np.max(abs(replay))>3e-6:raise ValueError('Material data replay failed')
        hard0=geom.cloud(D,o['hard_angles']);Hpts=[hard0[0]];HN=[hard0[1]];hardk=0.;hardR=0.
        for z in sections:
            pts,n,ks,*_=old.measures(z['six']);Hpts.append(pts);HN.append(n);hardk=max(hardk,float(max(ks)));hardR=max(hardR,float(max(path.norm(pts))))
        # Old raw canal sites outside the new tube may enter a free spatial band.
        raw=load('prior','witness');s0,a0=old.old_labels(body,raw['rows'])
        extra=[]
        for side,p in enumerate(rims):
            ix=np.flatnonzero(raw['rows'][:,0]==side);tmp=np.zeros((6,len(ix),3));tmp[0]=raw['X'][ix]
            y,q=p.project(tmp,raw['rows'][ix,3]);ix=ix[p.sign*y[0]>=extent]
            active=(s0[ix]>basis.lo)&(s0[ix]<basis.hi)
            if np.any(active):
                ia=ix[active];extra.append((body.geometry(s0[ia],a0[ia])[2],basis(s0[ia],a0[ia])))
            ia=ix[~active]
            if len(ia):
                Hpts.append(raw['X'][ia]);HN.append(raw['N'][ia])
                hardk=max(hardk,float(np.max(abs(raw['rows'][ia,-2:]))));hardR=max(hardR,float(np.max(path.norm(raw['X'][ia]))))
        hard=(np.concatenate(Hpts),np.concatenate(HN));r=o['design_reach'];B=10/(2*o['height'])
        offsets=np.array(o['registered_offsets']);us=[np.unique(np.r_[0.,np.pi/2,(np.arange(o['path_phases'])+.27)*np.pi/o['path_phases']]) for h in offsets]
        gmin=[];bounds=[];G=o['hard_chord_read_angles'];grid=2*np.pi*np.arange(G)/G
        for d in offsets:
            f0=old.paid.S.sample(D['rim'][0],grid);f1=old.paid.S.sample(D['rim'][1],grid+d)
            n0=geom.unit(np.cross(f0[2],f0[1]));n1=geom.unit(np.cross(f1[2],f1[1]))
            chord,lower=path.turns(f0[0],f1[0],n0,n1,B);i=int(np.argmax(lower))
            bounds.append(dict(offset=float(d),largest_sampled_chord=float(max(chord)),reach_conditional_lower=float(lower[i]),phase=float(grid[i])))
            gmin.append(lower[i])
        gmin=np.array(gmin)
        doc.update(parent=cfg['compact']['held'],original_surface_controls=cfg['prior']['physical'],max_parent_replay=np.max(abs(replay),axis=(1,2)).tolist(),
            angle_offsets=bounds,curvature_necessary_B_from_poles=B,free_space_dimension=basis.n,fixed_physical_section_peak=hardk)
        save()
        def world(a,write=False):
            reports=[];X=[];N=[];pk=hardk;R=hardR;flow=np.full(2,np.inf);fields=[]
            for f,b,t,u,nu in full:
                h,_=path.shape(f,b,a);rec=old.stats(h,t,u,r,nu);reports.append(rec);pts,n,kk,*_=old.measures(h)
                X.append(pts);N.append(n);pk=max(pk,rec['peak_curvature']);R=max(R,rec['maximum_radius']);flow=np.minimum(flow,rec['flow'])
                fields.append(h)
            for f,b in extra:
                h,_=path.shape(f,b,a);P,n,kk,*_=old.measures(h);X.append(P);N.append(n);pk=max(pk,float(max(kk)));R=max(R,float(max(path.norm(P))));flow=np.minimum(flow,geom.flow(P,n,r))
            X=np.concatenate(X);N=np.concatenate(N);pairs=old.paid.probe.test_contacts(X,N,hard,[r,o['auxiliary_radius']])
            rec=dict(layouts=reports,curvature=pk,radius=R,active_flow=flow.tolist(),balls=pairs,
                coefficient_enclosure=basis.amplitude_bound(a),finite_static_lower_bounds=[hardk,hardR])
            return rec,fields
        def paths_from(current,stage):
            st=dict(states[1],six=current.reshape(states[1]['six'].shape));run=path.Paths(st,o['path_cut_nodes'],o['surrogate_order'],o['path_modes'])
            paths=[];groups=[];catalog=[];details=[];actuals=[path.Paths(st,o['path_cut_nodes'],k,o['path_modes']) for k in o['true_orders']]
            analytic=[[],[]]
            checkpoints=doc.setdefault('route_checkpoints',[])
            for j,(d,u0) in enumerate(zip(offsets,us)):
                tests=[run.solve(u,d) for u in u0];doc['counts']['interpolated_path_searches']+=len(tests)
                catalog.extend(tests);values=np.array([y['length'] for y in tests]);rank=np.argsort(values)
                sel=np.unique(np.r_[rank[:2],rank[-2:],0,np.argmin(abs(u0-np.pi/2))]);groups.append([])
                checkpoints.append(dict(stage=stage,offset=float(d),interpolated_searches=len(tests),selected_indices=sel.tolist(),completed=0,
                    proposed=file('wide-route-proposals-'+str(stage)+'-'+str(j)+'.npz',c=[z['c'] for z in tests],u=[z['u'] for z in tests],length=values)))
                save()
                for i in sel:
                    route=tests[i];groups[-1].append(len(paths));paths.append(route)
                    for k,g in enumerate(actuals):analytic[k].append(g.actual(real,basis,route))
                    doc['counts']['physical_path_pair_reads']+=1;checkpoints[-1]['completed']+=1
                    save()
                details.append(dict(offset=float(d),phase_searches=len(tests),selected=len(sel),interpolated_extrema=[float(min(values)),float(max(values))]))
            pathfile=file('wide-registered-distance-paths-'+str(stage)+'.npz',phase=[z['u'] for z in catalog],offset=[z['offset'] for z in catalog],
                path_coefficients=np.array([z['c'] for z in catalog]),surrogate_length=[z['length'] for z in catalog],
                actual_phase=[z['u'] for z in paths],actual_offset=[z['offset'] for z in paths],actual_coefficients=np.array([z['c'] for z in paths]))
            return analytic,groups,details,pathfile
        def metrics(datas,groups,a):
            lengths=np.array([[path.length(x,a) for x in dataset] for dataset in datas])
            vals=[];cost=0.;eps=0.;diffs=[]
            for j,ix in enumerate(groups):
                x=lengths[1,ix];la=float(min(x));lb=float(max(x));g=float(gmin[j]);center=max(g,(la+lb)/2)
                e=(g*g-la*la)/(g*g+la*la);gap=(center-la)/g;cost=max(cost,gap,(lb-center)/g);eps=max(eps,e)
                vals.append(dict(shortest=la,longest=lb,hard_floor=g,equivariant_midpoint=center,signed_epsilon_estimate=e,shortest_index=int(ix[np.argmin(x)])))
            return dict(per_offset=vals,path_range_merit=cost,worst_positive_epsilon_estimate=eps,
                largest_quadrature_difference=float(np.max(abs(lengths[0]-lengths[1])))),lengths
        base,fields=world(c);doc['baseline_world']=base;save()
        for stage in range(o['physical_path_stages']+1):
            data,groups,detail,src=paths_from(fields[1],stage);cur,meas=metrics(data,groups,c)
            item=dict(stage=stage,route_catalog=detail,selected_routes=src,initial=cur,trials=[],initial_lengths=file('wide-registered-actual-lengths-'+str(stage)+'.npz',length=meas,coefficient=c))
            doc['stages'].append(item);save()
            if stage==o['physical_path_stages']:break
            f,b,_,_,_=full[0];delta,lp=fit.step(data[1],groups,gmin,f,b,c,hard,o,o['trust_grid_stride'],1.)
            doc['counts']['new_physical_LPs']+=1;item['solver']=lp
            if delta is None:save();break
            item['direction']=file('wide-registered-path-shape-direction-'+str(stage)+'.npz',direction=delta,anchor=c);save()
            best=None
            for fac in o['path_line']:
                trial=c+fac*delta
                true,ff=world(trial);v,lc=metrics(data,groups,trial);doc['counts']['new_real_trials']+=1
                pen=max(x['penetration'] for x in true['balls'][0]['ordered'])
                valid=(true['curvature']<=1/r and true['radius']<=o['outer_radius_budget'] and min(true['active_flow'])>0 and pen<=o['ball_tolerance'] and
                    true['coefficient_enclosure']<.25 and v['path_range_merit']<cur['path_range_merit']-1e-10 and
                    v['worst_positive_epsilon_estimate']<=cur['worst_positive_epsilon_estimate']+1e-7)
                item['trials'].append(dict(factor=fac,world=true,registered_distances=v,accepted_by_budget=bool(valid)))
                if valid and (best is None or v['path_range_merit']<best[0]):best=(v['path_range_merit'],fac,trial,ff)
                save()
            if best is None:item['selected']=None;save();break
            _,fac,c,fields=best;item['selected']=fac;save()
        doc['controls']=file('wide-registered-path-spatial-controls.npz',control=c,breaks=o['distance_shape_breaks'],modes=o['distance_shape_modes'],core=core,extent=extent)
        doc['retained_material_fields']=[file('wide-distance-shape-material-'+str(i)+'.npz',six=f.reshape(z['six'].shape),u=z['u'],fraction=z['fraction'],control=c)
            for i,(f,z) in enumerate(zip(fields,states))]
        doc['scope']='Route searches use positive interpolants only to propose actual paths. The two physical quadratures then integrate the complete material surface. The displayed reach-conditional lower bounds include both hard end normals and the fixed pole diameter. A positive comparison with numerical path lengths is a candidate obstruction pending certified upper quadrature. Matching sampled lengths is a physical design objective; equality does not prove a common metric. Normal balls and surface curvature are sampled.'
        doc['status']='complete';save()
    except BaseException as e:doc.update(status='failure',error=repr(e));save();raise
if __name__=='__main__':main()
