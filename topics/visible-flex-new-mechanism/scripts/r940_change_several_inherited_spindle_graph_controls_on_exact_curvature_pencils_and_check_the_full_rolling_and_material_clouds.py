"""Revise the interior coefficient nets that contain the measured physical curvature defects."""
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_pull_back_the_curved_cell_flux_and_both_complete_material_metric_derivatives_to_the_actual_upstream_spindle_graph_controls as covectors
import r940_attribute_the_global_spindle_area_grid_peaks_on_the_same_final_curvature_rays_to_each_verified_earlier_spatial_block_and_contact_motion as ancestor
import r940_modify_the_original_spindle_graph_coefficients_that_generate_the_measured_transition_peaks_and_replay_all_later_physical_fields as old_fit
import r940_form_exact_curvature_pencils_for_simultaneous_changes_of_inherited_spindle_controls_at_preserved_physical_material_one_jets as pencils
import r940_read_both_signed_extrema_of_a_complete_spindle_contact_cloud_by_a_single_target_box_traversal as ordered

fit,inv,full,core,old,area=old_fit.fit,old_fit.recovery,old_fit.full,old_fit.core,old_fit.old,old_fit.area


def mesh_data(src,j):
    with np.load(src/'physical-area-adaptive-material-partition.npz') as q:partition=q['final']
    with np.load(src/'bare-and-complete-physical-area-nodes-0.npz') as d:
        x,u,ids=d['x'],d['u'],d['ids']
        reader=old_fit.bare_area.Sampling(None,x,u)
        reader.valid[ids]=True;reader.W[0][:,ids]=d['W']
    init=reader.cells(0,partition)
    uv=np.column_stack((x[ids//len(u)],u[ids%len(u)]))
    def compare(W):
        reader.W[j][:,ids]=W
        v=reader.cells(j,partition)
        return [float((v[k]-init[k]).sum()/(core.HARD+init[k].sum())) for k in ('curved','direct')]
    def first(W):
        cotangent,value=covectors.area_loads(reader,partition,W,ids)
        denominator=np.array([core.HARD+init[k].sum() for k in ('curved','direct')])
        ratios=(value-np.array([init[k].sum() for k in ('curved','direct')]))/denominator
        if np.max(abs(ratios-compare(W)))>2e-13:raise ArithmeticError("The differentiated and direct curved-cell rules disagree")
        return cotangent/denominator[:,None,None,None]
    return uv,compare,first


def selected_witnesses(raw,hard,chief,preserve):
    # Cloud indexing is the actual Marked[], bare shell+area, hard concatenation,
    # then its reflected half. All active ball endpoint first jets are frozen.
    ww,normals=[],[]
    for a,i in chief:
        w,n=raw[a]
        ww.append(w[:,i]);normals.append(n[i])
    lengths=[len(n) for _,n in raw];interfaces=np.r_[0,np.cumsum(lengths)]
    upper=interfaces[-1]+len(hard[0])
    seen=set()
    for row in preserve:
        for k in ('source','target'):
            i=int(row[k])%upper
            if i>=interfaces[-1] or i in seen:continue
            seen.add(i);a=int(np.searchsorted(interfaces,i,side='right')-1)
            w,n=raw[a];ii=int(i-interfaces[a]);ww.append(w[:,ii]);normals.append(n[ii])
    # An additional diagnostic trace records whether the original tangent
    # coefficient box can affect the highest marked metric directions here.
    return np.stack(ww,axis=1),np.asarray(normals),len(seen)


def run(j,cfg,src,out,M,cloud,emit):
    t,H0,D,meshes,refs,_,_,_,_=old_fit.original.read_start(cfg,src,j,M.parent)
    stages,_=old_fit.split_stages(M,t);outer,H=M.layers(t)
    with np.load(src/f'true-upstream-horizontal-graph-spindle-source-{j}.npz') as d:
        U=d['W'];coord=d['coordinate'];source_normal=d['N']
    grid,area_read,area_dual=mesh_data(src,j);index={tuple(q):a for a,q in enumerate(coord)}
    area_ids=np.array([index[tuple(q)] for q in grid])
    if len(np.unique(area_ids))!=len(grid):raise ArithmeticError('The adaptive physical area mesh lost a source coordinate')
    stages=[[tuple(q) for q in stage] for stage in stages]
    initial=[[(f,c.copy(),b) for f,c,b in st] for st in stages]
    owner=old_fit.Strengths(stages)
    revisions=cfg.get('starting_graph_updates',{})
    if str(j) in revisions:
        with np.load(src/revisions[str(j)]) as fix:
            keys=[tuple(map(int,q)) for q in fix['groups']]
            if keys!=owner.items:raise ArithmeticError('Old graph controls are attached to another group')
            change=owner.updater(fix['weights'].ravel())
            for k,stage in enumerate(stages):
                for i,(field,c,b) in enumerate(stage):stage[i]=(field,change(k,i,field,c),b)
    profile=full.base.old.initial.axial.profile
    d0=[];m0=[]
    for cat,collection,arrays in [('marked',D,d0),('mesh',meshes,m0)]:
        for i,d in enumerate(collection):
            name=out/f'actual-upstream-incident-{cat}-{j}-{i}.npz'
            raw=d['W'] if cat=='marked' else d[0]
            if (src/name.name).exists():
                with np.load(src/name.name) as z:w=z['W']
            else:
                w=inv.upstream(raw,initial,profile)
                np.savez_compressed(name,W=w)
            arrays.append(w)

    def mapping(w,ops):return fit.replay(inv.forward(w,ops,full.height),outer)
    def score(ops):
        sw=fit.replace_data(dict(coordinate=coord,N=source_normal),mapping(U,ops))
        mark=[dict(d,W=mapping(p,ops)) for d,p in zip(D,d0)]
        meshes_new=[(mapping(p,ops),n,side,fc) for p,(_,n,side,fc) in zip(m0,meshes)]
        V,h,L,_=fit.prev.checked.physical(j,t,mark,H,meshes_new,0.,[],np.zeros(0),sw['W'][:,:1],sw['N'][:1])
        K,G,A=old.diag(V);near,far=old_fit.original.experiment.ball(
            fit.earlier.measured.all_pairs.ordered_chords(V,dict(X=h[0],N=h[1]),cfg['radius']))
        measures=dict(curvature=max(float(abs(sw['K']).max()),float(K.max())),signed=[float(sw['K'].min()),float(sw['K'].max())],
                      metric=G[-2:].tolist(),area=A[-2:].tolist(),bare_area=area_read(sw['W'][:,area_ids]),
                      pl=[area.pl(x,f)/ref['pl']-1 for (x,n,f),ref in zip(L,refs)],
                      short=float(near),far=far.tolist())
        return measures,V,sw,L,h

    def certify(v,sw,h,seeds):
        p,n=fit.oriented_data(v,sw,h);mirror=np.array([1.,1.,-1.])
        return cloud.read(np.vstack((p,p*mirror)),np.vstack((n,n*mirror)),cfg['radius'],seed=seeds)

    def eig(L):
        data=core.old.middle.systems(L,refs,cfg['loads'])
        return [float(max(v['ratios'])) for v in data],data

    def record(a,result):
        a.update(inverse=[v['maximum_inverse_radius'] for v in result['signs']],
                 full_penetration=[v['maximum_penetration'] for v in result['signs']])
        return [r[k] for r in result['signs'] for k in ('ratio_witness','gap_witness')]

    baseline,v,s,mesh,h=score(stages)
    rolling=certify(v,s,h,[]);witnesses=record(baseline,rolling);baseline['spectra'],_=eig(mesh)
    (out/f'full-baseline-graph-pencil-rolling-extrema-{j}.json').write_text(json.dumps(rolling,allow_nan=False))
    emit('baseline',index=j,measure=baseline,cloud_points=rolling['points'],target_boxes=rolling['target_boxes'],rolling_seconds=rolling['seconds'])
    original_controls=[[(f,c.copy(),b) for f,c,b in st] for st in stages]
    for step in range(cfg.get('maximum_new_graph_pencils',4)):
        # Select maxima belonging to distinct physical patches. A second trial
        # uses a wider patch only after the previous full measurements improved.
        raw=[(w,rec['N']) for w,rec in zip(d0,v)]+[(U,s['N'])]
        choices=[]
        for a,rec in enumerate([*v,s]):
            values=np.array(rec['K'])
            hit=np.argsort(abs(values).max(axis=1))[-240:][::-1]
            choices.extend((float(abs(values[i]).max()),a,int(i),rec['W'][0,i]) for i in hit)
        choices.sort(key=lambda row:-row[0])
        chief=[];locations=[]
        for val,a,i,x in choices:
            if all(np.linalg.norm(x-y)>.015 for y in locations):locations.append(x);chief.append((a,i))
            if len(chief)>=cfg.get('focal_sites_per_pencil',6):break
        P,N,guard=selected_witnesses(raw,h,chief,witnesses)
        L=pencils.LockedGraphs(P,N,stages,outer,full.height)
        if not L.count:
            emit('no_free_original_coefficient',index=j,step=step,protected_points=len(N));break
        coords={key:Z for key,(_,Z,_) in zip(L.dimensions,L.blocks)}
        load=area_dual(s['W'][:,area_ids]);a0=np.array(baseline['bare_area'])
        A=covectors.area_control_rows(U[:,area_ids],stages,outer,full.height,coords,load)
        bounds=np.maximum(abs(a0)+.20e-6,1.e-6)
        limits=[A,-A];rhs=[bounds-a0,bounds+a0];metric_tests=[]
        for a in (len(D)-2,len(D)-1):
            current=fit.wavelengths(v[a]['W'],D[a]['reference_G'])
            ids=fit.choose(current,160,80)
            e,grad,rays=covectors.metric_control_rows(d0[a][:,ids],v[a]['W'][:,ids],D[a]['reference_G'][ids],stages,outer,full.height,coords)
            b=float(abs(e).max())+.000025
            arr=grad.reshape(-1,L.count);limits.extend((arr,-arr));rhs.extend((b-e.ravel(),b+e.ravel()))
            metric_tests.append((a,ids,grad,rays))
        if step==0:
            # Test one genuine full coefficient direction, holding the actual
            # initial reference and both independently assembled area rules fixed.
            direction=np.sin(np.arange(L.count)+.37);direction/=max(np.linalg.norm(direction),1.)
            at=0;change={}
            for key,Z in coords.items():
                change[key]=Z@direction[at:at+Z.shape[1]];at+=Z.shape[1]
            num=[];mu=2.e-6
            for alpha in (-mu,mu):
                test=[[(f,c+alpha*change[(k,i)] if (k,i) in change else c,b) for i,(f,c,b) in enumerate(st)]
                      for k,st in enumerate(stages)]
                area_here=area_read(mapping(U[:,area_ids],test))
                metrics=[]
                for a,ids,grad,rays in metric_tests:
                    V=mapping(d0[a][:,ids],test)[1:3].transpose(1,0,2)
                    ref=np.linalg.cholesky(D[a]['reference_G'][ids]);Uproj=np.linalg.solve(ref,V)
                    fixed=rays.transpose(0,2,1)@Uproj
                    metrics.append(np.sum(fixed*fixed,axis=2)-1.)
                num.append((np.array(area_here),metrics))
            predicted=A@direction;actual=(num[1][0]-num[0][0])/(2*mu)
            err=float(np.max(abs(predicted-actual)/(1+abs(predicted))))
            merr=[]
            for a,(_,_,grad,_) in enumerate(metric_tests):
                predicted_m=grad@direction;actual_m=(num[1][1][a]-num[0][1][a])/(2*mu)
                merr.append(float(np.max(abs(actual_m-predicted_m)/(1+abs(predicted_m)))))
            emit('physical_cotangent_check',index=j,area_error=err,metric_errors=merr,material_points=[len(ids) for _,ids,_,_ in metric_tests],
                 actual_quadrature_nodes=len(area_ids),area_covectors=A.tolist())
            if max(err,*merr)>4e-5:raise ArithmeticError(('The measured area or metric covector missed a true graph directional derivative',err,merr))
        proposal=L.proposal(cfg['radius'],trust=.24,extra_constraints=(np.vstack(limits),np.concatenate(rhs)))
        if proposal is None:
            emit('no_finite_change',index=j,step=step,sites=len(N),planned_centers=len(chief),columns=L.count)
            break
        changes,model=proposal
        if max(model['residual'].values())>3e-7 or model['peak_before']-model['peak_measured']<1.5e-6:
            emit('no_finite_improvement',index=j,step=step,model=model,participating_groups=L.dimensions,sites=len(N))
            break
        emit('finite_curvature_pencil',index=j,step=step,model=model,participating_groups=L.dimensions,
             suffix_audits=L.suffix_audits,protected_rolling_points=guard)
        passed=False;reasons=[]
        for alpha in (1.,.43,.16,.055):
            test=[[(f,c+alpha*changes[(k,i)] if (k,i) in changes else c,b) for i,(f,c,b) in enumerate(st)]
                  for k,st in enumerate(stages)]
            a,V,sw,mes,hard=score(test);rejected=[]
            if a['curvature']>=baseline['curvature']-4e-6:rejected.append('global_curvature')
            for k,eps in [('metric',.00006),('short',.00010)]:
                if np.any(np.array(a[k])>np.asarray(baseline[k])+eps):rejected.append(k)
            for k,eps in [('area',2.5e-6),('bare_area',1.e-6),('pl',2.5e-6)]:
                if np.any(abs(np.asarray(a[k]))>abs(np.asarray(baseline[k]))+eps):rejected.append(k)
            if np.any(np.array(a['far'])>np.maximum(0,baseline['far'])+3e-8):rejected.append('far')
            if not rejected:
                result=certify(V,sw,hard,[(x['source'],x['target']) for x in witnesses])
                new_w=record(a,result)
                if np.any(np.asarray(a['inverse'])>np.array(baseline['inverse'])+.0002):rejected.append('cloud_inverse')
                if np.any(np.asarray(a['full_penetration'])>np.maximum(0,baseline['full_penetration'])+4e-8):rejected.append('cloud_penetration')
            if not rejected:
                a['spectra'],data=eig(mes)
                if np.any(np.array(a['spectra'])>np.array(baseline['spectra'])+.000065):rejected.append('spectrum')
            reasons.append(dict(alpha=alpha,rejected=rejected,curvature=a['curvature'],metric=a['metric']))
            if rejected:continue
            stages=test;baseline,v,s,mesh,h=a,V,sw,mes,hard;witnesses=new_w;passed=True
            for i,q in enumerate(V):np.savez_compressed(out/f'fixed-first-jet-revised-marked-spindle-{j}-{i}.npz',**q)
            for i,q in enumerate(data):np.savez_compressed(out/f'fixed-first-jet-revised-closed-mesh-{j}-{i}.npz',**q)
            np.savez_compressed(out/f'fixed-first-jet-revised-spindle-on-entire-shell-and-area-cloud-{j}.npz',**sw)
            fields={}
            for k,st in enumerate(test):
                for i,(_,c,b) in enumerate(st):
                    if not np.array_equal(c,original_controls[k][i][1]):fields[f'coefficient_{k}_{i}']=c
            np.savez_compressed(out/f'accepted-simultaneous-inherited-spindle-graph-controls-{j}.npz',
                                index=j,time=t,**fields)
            (out/f'accepted-fixed-first-jet-full-rolling-extrema-{j}.json').write_text(json.dumps(result,allow_nan=False))
            emit('accepted',index=j,step=step,alpha=alpha,measure=a,cloud_seconds=result['seconds'])
            break
        if not passed:
            emit('full_step_rejected',index=j,step=step,trials=reasons)
            break
    emit('complete',index=j,measure=baseline)


def main(cfg,src,out):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=fit.shells.live.Movie(pc,src);cloud=ordered.RollingPairs();events=[];tic=time.perf_counter()
    def emit(event,**kw):
        row=dict(event=event,seconds=time.perf_counter()-tic,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
        print('REGISTERED_EARLIER_GRAPH_PENCILS',json.dumps(row),flush=True)
    emit('rolling_box_exhaustive_fixture',results=cloud.fixture())
    for j in cfg['anchors']:
        if cfg.get('trace_scientific_source',True):
            report=ancestor.source_report(j,M,src,out)
            emit('principal_ray_ancestry',index=j,blocks=report['blocks'],oldest_complete_prefix=report['oldest_complete_prefix'],
                 maximum_closing_error=report['scalar_closing_error'],same_worst_material_point=report['witnesses'][0])
        run(j,cfg,src,out,M,cloud,emit)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
