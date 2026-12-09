"""Allow the actual selected anchored chart and all off-knot focal loads to steer the next physically different closed torus."""
import io,json,hashlib,zipfile
from pathlib import Path
import numpy as np
from flint import arb,ctx
from selected_embedded_reference import load_world,material
from real_quadratic_world_trial import sample_H,period_record,get_coeff,val
from spatial_quadratic_world import apply_movie,class_directions,two_signed_rows,COUNT,FIELD_DEN
from off_knot_physical_rows import station,fit_step,preserved
from next_anisotropic_torus import price
from affine_conformal_rows import Basis,points,SH,DEN,Periods,mix
from actual_focal_samples import sample,centers
from constant_area_parallel_repair import report

def hot_sites(K,ts,g):
    with zipfile.ZipFile(Path('..')/'saved.zip') as z:
        member={Path(n).name:n for n in z.namelist()}
        proof=json.loads(z.read(member['directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json']))
        for j,sha in proof['physical_hashes'].items():
            if hashlib.sha256(K[int(j)].astype('<i8').tobytes()).hexdigest()!=sha:raise ArithmeticError('actual phase identity')
        table=np.load(io.BytesIO(z.read(member['slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz'])))
        txt=z.read(member['remaining-full-step-focal.txt'])
    if not txt.strip():return np.empty((0,3))
    R=np.loadtxt(io.BytesIO(txt),dtype=np.int64,ndmin=2);seeds=[]
    for phase in np.unique(R[:,0]):
        rows=R[R[:,0]==phase];y=centers(np.column_stack((rows,np.zeros((len(rows),2),np.int64))))
        y[:,0]=.5-np.sin(np.arcsin(1-2*y[:,0])/3)
        sc=np.concatenate([sample(K,ts,g['maps'],int(phase),block,table['area'][phase],1.) for block in np.array_split(y,max(1,int(np.ceil(len(y)/500))))])
        used=set()
        for j in np.argsort(-sc):
            u,x,v=y[j];key=tuple(np.rint(np.array([4*u,SH[0]*x,SH[1]*v])).astype(int))
            if key in used:continue
            used.add(key);seeds.append([ts[phase]+u*(ts[phase+1]-ts[phase]),x,v])
            if len(used)>=7:break
    return np.array(seeds).reshape(-1,3)

def main():
    ctx.prec=186;o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    K,ts,g,held0=load_world();proof=g['proof']
    g['material_map']=lambda q,t:material(q,t,g)
    z=np.load(p/'positive_anchored_material_layers_on_the_actual_returned_torus.npz')
    hotspots=hot_sites(K,ts,g)
    if len(hotspots):
        pos=np.vstack((g['BG'].x,hotspots[:,1:]))
        _,ids=np.unique(np.rint(pos*1e8).astype(np.int64),axis=0,return_index=True)
        g['BG']=Basis(pos[np.sort(ids)],*SH,2)
    tpeak=z['held'][np.unique(np.r_[np.argsort(-z['after'][:,0])[:7],np.argsort(-z['after'][:,1])[:7]])]
    nodes=np.unique(np.r_[ts[::11],ts[[0,1,2,3,4,24,139,140,141,150,-1]],ts[[np.argmin(abs(ts-t)) for t in tpeak]]])
    active=np.unique(np.r_[nodes,tpeak,hotspots[::3,0],(np.arange(20)+.361)/20])
    H0=sample_H(K,ts,active,g['BH'],g['hgrid'])
    rau=float(g['frozen']['section']);T=g['BH'].jets(mix(g['f']['time'],rau,g['source'])/DEN)[:,1:3]
    Hr=Periods(T.reshape(*g['hgrid'],2,3)).H;vs=class_directions(H0,Hr)
    rows=[];ends=[]
    for t in active:
        work,st=station(K,ts,float(t),nodes,g,vs,keep=(t==0 or t==1));rows.append(work)
        if st is not None:ends.append(st)
    motions=two_signed_rows(*ends,proof)
    delta=fit_step(rows,motions,vs,.0035,len(nodes))
    tests=np.unique(np.r_[held0,active,hotspots[:,0],(np.arange(63)+.417)/63])
    hg=(33,39);B=Basis(points(hg),*SH,1);ht=np.unique(np.r_[active,ts[::5],ts[[0,140,-1]]])
    hb=period_record(sample_H(K,ts,ht,B,hg),ht,ts)
    baseline,_=price(K,ts,tests,g,());base=val(baseline,hb,1)
    work_base,_=price(K,ts,active,g,())
    fields=dict(controls_times=nodes,work_times=active,held=tests,period_times=ht,direction=delta,
                spatial_hotspots=hotspots,reference=baseline,denominator=FIELD_DEN)
    trials=[];rank=[]
    for gain in (1.,.5,.25,.125,.0625,.03125):
        coeff=get_coeff(ts,nodes,delta,gain);Y=apply_movie(K,coeff)
        pr,_=price(Y,ts,active,g,());H=sample_H(Y,ts,ht,B,hg);hh=period_record(H,ht,ts)
        v=val(pr,hh,pr[0,4]/work_base[0,4]);qual=v[0]+v[2]+.35*v[3]+60*max(0.,v[1]-.9997)
        rank.append((qual,len(trials)));trials.append(dict(gain=gain,work=v,period_max_pair=hh[2:]))
        fields[f'period_{len(trials)-1}']=H
    selected=None;final=proof
    starting=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    for _,j in sorted(rank):
        rec=trials[j];v=rec['work']
        if v[0]>base[0]+.002 or v[1]>1.003 or v[2]>=base[2] or v[3]>=base[3]:continue
        coeff=get_coeff(ts,nodes,delta,rec['gain']);Y=apply_movie(K,coeff)
        pr,_=price(Y,ts,tests,g,())
        end=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],starting,proof)
        D=float(arb(end['initial_physical_diameter']).upper());vv=val(pr,period_record(fields[f'period_{j}'],ht,ts),D/g['D'])
        sg=[float(arb(a['lower']).lower()) for a in end['signed']]
        rec.update(held=vv,D=D,signed=sg,image=end['image_motion'])
        if vv[0]<base[0]-1e-6 and vv[1]<1 and vv[2]<base[2]-1e-6 and vv[3]<base[3]-1e-6 and min(sg)>.3 and arb(end['image_motion'])>0:
            selected=j;final=end;fields['accepted_control']=coeff;fields['accepted_prices']=pr;break
    np.savez_compressed(o/'world_changes_steered_by_the_actual_anchored_chart_and_all_off_knot_contact_rows.npz',**fields)
    report(o,'true_off_knot_physical_update_on_the_actual_quadratic_registered_torus.json',
        dict(selected=selected,accepted=selected is not None,prior_extra_layers=g['selected_layers'],baseline=base,actual_held=len(tests),
             exact_control_times=nodes.tolist(),off_knot_rows=len(active)-len(nodes),trial_worlds=trials,endpoint_proof=final))
    print('actual world under the new full registered metric with off-knot rows',base,trials,selected,flush=True)
if __name__=='__main__':main()
