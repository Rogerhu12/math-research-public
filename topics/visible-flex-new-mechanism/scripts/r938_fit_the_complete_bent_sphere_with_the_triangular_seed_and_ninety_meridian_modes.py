"""Continue a measured earlier-hinge shell using angularly coupled endpoint moments at all bend phases."""
import argparse
import hashlib
import json
import os
import time
import zipfile
from functools import lru_cache
from pathlib import Path
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import configure
from r938_an_earlier_physical_hinge_on_the_actual_initial_marked_disk import HingeMesh
import r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk as grid_source
from r938_intrinsic_upper_material_phase_and_time_interpolation import instantaneous,time_interpolant
from r938_continue_the_frozen_scale_four_metric_with_the_earlier_hinge_and_new_upper_pose import blend,aid
from r938_a_cubic_velocity_primitive_with_three_endpoint_moments_on_the_earlier_hinge import RadialTable,Displacement
from r938_complete_material_and_contact_rows_on_the_moment_corrected_bent_sphere import Grid,ActiveRows

def main():
    ap=argparse.ArgumentParser();ap.add_argument('request',type=Path);ap.add_argument('archive',type=Path);ap.add_argument('out',type=Path)
    args=ap.parse_args();cfg=json.loads(args.request.read_bytes());pin=cfg['parent'];out=args.out;out.mkdir(parents=True,exist_ok=True)
    blob=args.archive.read_bytes();assert len(blob)==pin['bytes'] and hashlib.sha256(blob).hexdigest()==pin['sha256']
    with zipfile.ZipFile(args.archive) as z:
        name,=[n for n in z.namelist() if n.split('/')[-1]=='state.json'];st=json.loads(z.read(name))
    assert st['identity']==pin['identity'] and st['status']==pin['terminal_status']
    base,prior,inc,clocks=[np.asarray(st[k]) for k in ('base','prior_q','physical_increment','clock')]
    for v,k in zip((base,prior,inc,clocks),('base_sha256','prior_sha256','increment_sha256','clock_sha256'),strict=True):
        assert aid(v)==st[k]==pin[k]
    oldtime=np.asarray(st['prior_times']);ts=np.asarray(st['time_nodes']);factor=float(st['seed_factor'])
    tau=cfg['radius'];embedded=0.;fees={k:0 for k in ('setup','parent_evaluation','moment_tables','shape_map','directions','solve','whole','holdout')}
    def paid(k,fn):
        t0=time.perf_counter_ns()
        try:return fn()
        finally:fees[k]+=time.perf_counter_ns()-t0
    configure(4.)
    curve=paid('setup',lambda:time_interpolant(oldtime,prior))
    def grids():
        previous=grid_source.lift_nodes
        def add_hot(nr,na):
            s,p=previous(nr,na)
            return np.unique(np.r_[s,1.1237862870096171,1.6286796236979553]),np.unique(np.r_[p,4.349897520355098,4.5110048359238055])
        grid_source.lift_nodes=add_hot
        try:return [HingeMesh(**m) for m in cfg['meshes']]
        finally:grid_source.lift_nodes=previous
    meshes=paid('setup',grids);coeff=np.zeros((len(ts),91))
    def old(t):
        b=factor*base;d=factor*curve(t)+blend(ts,inc,t);b[:,-2:]=0.;d[-2:]=0.
        b[0,-2]=[0,.65,0];b[0,-1]=[.10,0,-.36]
        return instantaneous(b,t,d),blend(ts,clocks,t)
    @lru_cache(maxsize=8)
    def table(t):
        return paid('moment_tables',lambda:RadialTable(*old(t),t,cfg['angular_table'],cfg['radial_level'],tau,embedded))
    @lru_cache(maxsize=15)
    def grid(i,t,fix):
        return paid('parent_evaluation',lambda:Grid(meshes[i],*old(t),t,fixed=fix,embedded_fraction=embedded))
    @lru_cache(maxsize=20)
    def construct(t,raw):
        v=np.frombuffer(raw,dtype=float)
        if t==0 or v[-1]==0:return None
        T=table(t)
        # The same 64-angle physical primitive is used on every validation grid.
        return paid('shape_map',lambda:Displacement(T,v[:-1].reshape(30,3),v[-1]))
    def at(t,x):return blend(ts,x,t)
    def entire(i,t,x,fix,fee):
        G=grid(i,t,fix);D=construct(t,at(t,x).tobytes())
        return paid(fee,lambda:G.evaluate(D,tau,exact_alignment=(fee=='holdout')))
    priority=list(dict.fromkeys(int(np.argmin(abs(ts-f))) for f in cfg['priority_times']+ts[::-1].tolist() if f>0))
    compare=[];hist=[];held=[];untouched=[];steps=trials=cursor=0
    def save(status):
        state=dict(identity=cfg['identity'],parent=pin,status=status,base=base.tolist(),prior_q=prior.tolist(),
            previous_physical_increment=inc.tolist(),previous_clock=clocks.tolist(),parent_fraction=factor,embedded_fraction=embedded,prior_times=oldtime.tolist(),
            time_nodes=ts.tolist(),shape_modes=list(coeff.shape),attained_coefficients=coeff.tolist(),coefficients_sha256=aid(coeff),
            table_modes=cfg['angular_table'],radial_level=cfg['radial_level'],comparison=compare,steps=hist,working_retained=steps,
            trials=trials,cursor=cursor,unvisited_order=priority[cursor:],full_fixed_grid=held,untouched=untouched,
            finite_geometry_passed=bool(len(held)==len(ts) and len(untouched)==len(cfg['holdout_times']) and all(r['passed'] for r in held+untouched)),
            material_amplitude_binary_lower_millionths=max([0]+[r['delta_mat_sample']['binary_lower_millionths'] for r in held+untouched]),
            complete_finite_comparison=bool(len(held)==len(ts) and len(untouched)==len(cfg['holdout_times']) and
                all(r['passed'] for r in held+untouched) and
                max(r['delta_mat_sample']['binary_lower_millionths'] for r in held+untouched)>=804600 and
                max(r['delta_E_diameter_lower'] for r in held+untouched)>0.),
            continuous_certificate=False,complete_problem=False,
            exclusive_ns=dict(fees),total_exclusive_ns=sum(fees.values()))
        tmp=out/'state.tmp';tmp.write_text(json.dumps(state,allow_nan=False)+'\n');os.replace(tmp,out/'state.json')
        return state
    try:
        save('complete earlier-hinge Cartesian and material donor')
        probes=cfg['seed_times']
        for embedded,amplitude in cfg['seed_fractions']:
            grid.cache_clear();table.cache_clear();construct.cache_clear()
            candidate=coeff.copy();candidate[:,-1]=amplitude*ts
            scores=[]
            try:
                for t in probes:
                    r,_=entire(0,t,candidate,False,'whole');v,_=entire(1,t,candidate,True,'whole')
                    disp=construct(t,at(t,candidate).tobytes())
                    scores.append(dict(t=t,coarse=r,fixed_material=v,moments=disp.meta if disp else None))
                compare.append(dict(embedded=embedded,amplitude=amplitude,actual=scores,score=np.mean([e['coarse']['merit']+e['fixed_material']['merit'] for e in scores])))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                compare.append(dict(embedded=embedded,amplitude=amplitude,actual=scores,error=repr(exc)))
            save('measured complete initial moment candidates')
        choice=min((v for v in compare if 'score' in v),key=lambda x:x['score']);embedded=choice['embedded'];coeff[:,-1]=choice['amplitude']*ts
        grid.cache_clear();table.cache_clear();construct.cache_clear()
        save('selected true whole ambient and radial seed on both grids')
        for stage,i in enumerate(priority):
            if sum(fees.values())>=cfg['fit_seconds']*1.e9:break
            t=float(ts[i]);between=[t,float((ts[i]+ts[i-1])/2)]
            if i+1<len(ts):between.append(float((ts[i+1]+ts[i])/2))
            v=coeff[i];G=grid(0,t,False);D=construct(t,v.tobytes());r,pack=paid('whole',lambda:G.evaluate(D,tau))
            rows=paid('directions',lambda:ActiveRows(G,pack,tau));y=paid('directions',lambda:rows.residual(D))
            try:
                T=table(t);anchor=v.copy()
                if anchor[-1]==0.:anchor[-1]=.10
                at_anchor=construct(t,anchor.tobytes())
                ya=paid('directions',lambda:rows.residual(at_anchor))
                # At a zero seed, the conditional .10-amplitude proposal admits visible tangent rotations.
                active=np.r_[np.mod(np.linspace(0,89,16,dtype=int)+13*stage,90),90]
                def directions():
                    out=[]
                    for j in active:
                        h=2.e-4;delta=np.zeros(91);delta[j]=h
                        def trial(z):
                            if z[-1]==0:return None
                            return Displacement(T,z[:-1].reshape(30,3),z[-1],at_anchor.multipliers if at_anchor is not None else None)
                        out.append((rows.residual(trial(anchor+delta))-rows.residual(trial(anchor-delta)))/(2*h))
                    return np.stack(out,axis=1)
                J=paid('directions',directions)
                def solve():
                    reg=np.r_[np.full(len(active)-1,.08),.045]
                    return np.linalg.lstsq(np.vstack((J,np.diag(reg))),np.r_[-ya,np.zeros(len(active))],rcond=1.e-9)[0]
                dx=paid('solve',solve);dx*=min(1.,cfg['trust']/max(np.max(abs(dx)),1.e-12))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                hist.append(dict(t=t,error=repr(exc),stage='endpoint closure or restricted linear fit'))
                cursor+=1;save('saved actual unavailable direction and progressed to next node');continue
            def read(x):return [entire(j,T0,x,j==1,'whole')[0] for T0 in between for j in (0,1)]
            before=read(coeff);record=dict(t=t,before=before,columns=active.tolist(),linear_residual=float(np.linalg.norm(J@dx+ya)),anchor_amplitude=float(anchor[-1]),
                old_linear_residual=float(np.linalg.norm(y)),attempts=[]);hist.append(record)
            for f in cfg['fractions']:
                c=coeff.copy();proposal=anchor.copy();proposal[active]+=dx;c[i]=v+f*(proposal-v);c[i,-1]=np.clip(c[i,-1],-.35,1.25);trials+=1
                try:
                    after=read(c);a=np.array([x['merit'] for x in before]);b=np.array([x['merit'] for x in after])
                    accept=(np.max(b)<=max(a)*1.015+1.e-9 and np.mean(b)<np.mean(a)-1.e-6 and
                            max(x['metric'] for x in after)<=1.075*max(x['metric'] for x in before)+1.e-8)
                    record['attempts'].append(dict(fraction=f,accepted=bool(accept),after=after))
                    if accept:
                        coeff=c;steps+=1;break
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    record['attempts'].append(dict(fraction=f,error=repr(exc)))
            cursor+=1;save('tested coupled radial moments on neighboring true time intervals')
        for t in ts:
            held.append(entire(1,float(t),coeff,True,'holdout')[0]);save('measured original fixed-material time nodes')
        for t in cfg['holdout_times']:
            untouched.append(entire(2,float(t),coeff,True,'holdout')[0]);save('measured untouched original labels and times')
        result=save('completed' if cursor==len(priority) else 'budget with exact next node')
        print('R938_RADIAL_MOMENTS_FINAL',json.dumps({k:result[k] for k in ('identity','status','coefficients_sha256','working_retained',
            'trials','cursor','finite_geometry_passed','material_amplitude_binary_lower_millionths','complete_finite_comparison','exclusive_ns','total_exclusive_ns')}))
        def summary(r):
            m=r['delta_mat_sample']
            return dict(t=r['t'],metric=r['metric'],components=r['components'],curvature_at=r['curvature_at'],
                curvature=r['curvature'],ball=r['ball'],D0_sample=r['D0'],D_sample=r['D'],
                E_from_diameter=r['delta_E_diameter_lower'],mat_sample_bounds=[m['lower'],m['upper']],
                binary_mat_lower_millionths=m['binary_lower_millionths'],material_component_labels=r['component_labels'],
                hard_disks=r['hard_disks'],disk_comparisons=r['shoulder_to_disk'],passed_geometry=r['passed'])
        print('R938_RADIAL_MOMENTS_TERMINAL',json.dumps(summary(held[-1])))
        print('R938_RADIAL_MOMENTS_HOLDOUTS',json.dumps([summary(r) for r in untouched]))
    except Exception as ex:
        save('exception with actual operand and cost state');(out/'failure.json').write_text(repr(ex)+'\n');raise

if __name__=='__main__':main()
