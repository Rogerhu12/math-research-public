"""Continue from all genuine accepted anisotropic gains with spatial quadratic knot fields and full marked-period constraints."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.linalg import eigh
from affine_conformal_rows import Sheet,Basis,points,SH,DEN,compiled,Periods,mix
from end_fixed_conformal import receiver
from next_anisotropic_torus import net,price
from geometry_of_half_anisotropic_step import actual_half
from successive_anisotropic_world import context
from spatial_quadratic_world import Patch,class_directions,two_signed_rows,fit_step,FIELD_DEN,COUNT,apply_movie
from endpoint_conformal_proof import end_proof
from constant_area_parallel_repair import report

def parent():
    p=Path('previous');K,ts,b,proof=actual_half()
    path=p/'three_slab_active_period_spectrum_and_directed_motion_exchange_on_the_actual_anisotropic_half_torus.json'
    rec=json.loads(path.read_text());z=np.load(p/'successive_real_anisotropic_period_and_motion_steps.npz')
    number=0
    for i,step in enumerate(rec['histories']):
        if step['accepted']:
            c=z[f'control_{i}'];K=net(K,c);number+=1
    if rec['histories'] and number!=sum(x['accepted'] for x in rec['histories']):raise ArithmeticError('parent reconstruction')
    return K,ts,b,rec['endpoints'],z,number

def sample_H(K,ts,times,B,hg):
    H=[]
    for t in times:
        T=B.jets(mix(ts,t,K)/DEN)[:,1:3].reshape(*hg,2,3)
        H.append(Periods(T).H)
    return np.asarray(H)

def period_record(H,times,ts):
    dists=[]
    for i in range(len(H)):
        L=np.linalg.inv(np.linalg.cholesky(H[i]))
        ev=np.linalg.eigvalsh(L@H@L.T)
        j=int(np.argmax(np.max(abs(np.log(ev)),axis=1)))
        dists.append((float(np.max(abs(np.log(ev[j])))),i,j))
    d,i,j=max(dists)
    inds=[int(np.argmin(abs(t-times))) for t in (0.,ts[140])]
    if any(abs(times[k]-t)>1e-14 for k,t in zip(inds,(0.,ts[140]))):raise ArithmeticError('actual class endpoints')
    v=np.array([11.,12.]);single=np.log((v@H[inds[1]]@v)/(v@H[inds[0]]@v))
    return [d,float(single),float(times[i]),float(times[j])]

def get_coeff(ts,knots,delta,gain):
    vals=np.stack([np.interp(ts,knots,col) for col in delta.T],axis=1)
    return np.rint(FIELD_DEN*gain*vals).astype(np.int64)

def val(pr,h,factor):
    return [float(pr[:,:2].max()),float(factor*pr[:,2:4].max()),h[0],h[1],float(pr[:,:2].max(axis=1).mean())]

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=188
    read=lambda n:np.load(p/n);K,ts,origin,proof,cache,number=parent()
    f,source,_,_,_,_=receiver(read)
    marks=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    a=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    frozen=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    spots=cache['sites_from_true_pending_cells'];g=context(source,f,origin,marks,a,c,frozen,proof,spots)
    latest=cache[f'prices_{number-1}'] if number else cache['initial_prices'];held=cache['times']
    loc=np.unique(np.concatenate([np.argsort(-latest[:,i])[:6] for i in range(4)]))
    more=np.r_[np.linspace(0,1,29),held[loc],ts[[0,1,2,3,4,24,139,140,141,150,-1]]]
    kk=np.unique([np.argmin(abs(ts-t)) for t in more]);tn=ts[kk]
    Htrain=sample_H(K,ts,tn,g['BH'],g['hgrid'])
    rau=float(frozen['section']);T=g['BH'].jets(mix(f['time'],rau,source)/DEN)[:,1:3]
    Href=Periods(T.reshape(*g['hgrid'],2,3)).H
    vs=class_directions(Htrain,Href);allrows=[];ends=[]
    for j in kk:
        st=Patch(K[j],ts[j],g,vs);allrows.append(st.cuts())
        if j==0 or j==len(ts)-1:ends.append(st)
    motions=two_signed_rows(*ends,proof)
    delta=fit_step(allrows,motions,vs,.0045)
    fine=tuple((33,39));B=Basis(points(fine),*SH,1);ht=np.unique(np.r_[tn,ts[::6],ts[[0,139,140,141,-1]]])
    tests=np.unique(np.r_[held,tn,(np.arange(31)+.731)/31])
    work=np.unique(np.r_[tn,held[loc],spots[::8,0]])
    hbase=sample_H(K,ts,ht,B,fine);hb=period_record(hbase,ht,ts)
    ref,_=price(K,ts,tests,g,());p0,_=price(K,ts,work,g,());baseline=val(ref,hb,1.)
    fields=dict(training=tn,held=tests,energy_times=ht,reference_prices=ref,reference_H=hbase,directions=delta,
            period_rays=vs,quadratic_denominator=FIELD_DEN,parent_steps=number)
    trials=[];order=[]
    for gain in (1.,.5,.25,.125,.0625,.03125):
        coeff=get_coeff(ts,tn,delta,gain);Y=apply_movie(K,coeff);pr,_=price(Y,ts,work,g,())
        h=sample_H(Y,ts,ht,B,fine);hs=period_record(h,ht,ts)
        v=val(pr,hs,pr[0,4]/p0[0,4])
        quality=v[0]+.9*v[2]+.35*v[3]+32*max(0.,v[1]-.9996)
        trials.append(dict(gain=gain,work=v,peak_H_times=hs[2:],quality=quality))
        fields[f'work_{len(trials)-1}']=pr;fields[f'H_{len(trials)-1}']=h
        order.append((quality,len(trials)-1))
    selected=None;qualified=None;qualified_proof=None;endpoint=proof
    for _,j in sorted(order):
        s=trials[j];weak=s['work']
        if weak[0]>baseline[0]+.025 or weak[1]>1.003 or weak[2]>=hb[0] or weak[3]>=hb[1]:continue
        coeff=get_coeff(ts,tn,delta,s['gain']);Y=apply_movie(K,coeff)
        full,_=price(Y,ts,tests,g,())
        hp=period_record(fields[f'H_{j}'],ht,ts)
        actual=end_proof(Y,source,f,c,g['ix'],g['chart'],origin['centers'][[0,-1]],marks['weights'])
        D=float(arb(actual['initial_physical_diameter']).upper());v=val(full,hp,D/g['D'])
        signs=[float(arb(z['lower']).lower()) for z in actual['signed']]
        s.update(held=v,signs=signs,D=D,image=actual['image_motion'])
        geometric=bool(v[1]<1 and v[2]<baseline[2]-1.e-6 and v[3]<baseline[3]-1.e-6 and min(signs)>.3 and arb(actual['image_motion'])>0)
        if geometric and (qualified is None or v[0]+v[2]<trials[qualified]['held'][0]+trials[qualified]['held'][2]):
            qualified=j;qualified_proof=actual;fields['qualified_coefficients']=coeff;fields['qualified_held_prices']=full
        if geometric and v[0]<baseline[0]-1.e-6:
            selected=j;fields['selected_coefficients']=coeff;fields['selected_held_prices']=full;endpoint=actual;break
    print('twenty-three actual spatial world fields and full periods',number,baseline,trials,selected,flush=True)
    np.savez_compressed(o/'complete_quadratic_world_step_and_all_real_harmonic_matrices.npz',**fields)
    report(o,'actual_spatially_quadratic_world_with_true_markers_tube_and_complete_period_spectrum.json',
           dict(accepted=selected is not None,selected=selected,parent_steps=number,training=len(tn),held=len(tests),
               period_times=len(ht),world_columns=COUNT*len(tn),baseline=baseline,baseline_peak_times=hb[2:],
               trials=trials,endpoint_proof=endpoint,physically_qualified=qualified,qualified_endpoints=qualified_proof))
if __name__=='__main__':main()
