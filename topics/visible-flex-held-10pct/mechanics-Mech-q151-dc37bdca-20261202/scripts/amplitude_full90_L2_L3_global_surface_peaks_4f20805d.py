"""Compare two signed full90 fields on the whole G5 meridian with interleaved angular peak sampling."""
import argparse
import json
from pathlib import Path
import tempfile
import time

import numpy as np
import amplitude_actual_L2_L3_full90_fields_4f20805d as parent
from q151_ritz import forms
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial

require=parent.require
METRICS=('mid','exterior','interior','surface')
STATES=('L2','L3')


def principal(metric,tensor):
    A,B,C=metric
    e,f,g=tensor
    det=A*C-B*B
    require(np.min(det)>0,'Singular physical metric')
    mean=(C*e-2*B*f+A*g)/(2*det)
    rad=np.sqrt(np.maximum(0.,mean**2-(e*g-f*f)/det))
    return mean-rad,mean+rad


def data_for(view,x,sign,natural,h,detail=False):
    A,B=natural
    a,b,_,jac=forms(view.jets(x))
    require(np.all(np.isfinite(jac)) and np.min(jac)>0,'Singular current surface')
    e=(np.asarray(a)-A)/2
    k=np.asarray(b)-B
    eigs={key:principal(A,value) for key,value in
        [('mid',e),('exterior',e-sign*h*k/2),('interior',e+sign*h*k/2)]}
    peaks={k:np.maximum(abs(sm),abs(lg)) for k,(sm,lg) in eigs.items()}
    peaks['surface']=np.maximum(peaks['exterior'],peaks['interior'])
    if detail:
        eigs.update(outward_reference_principal_curvatures_per_mm=principal(A,sign*B),
            outward_current_principal_curvatures_per_mm=principal(a,sign*np.asarray(b)),
            outward_curvature_change_in_natural_metric_per_mm=principal(A,sign*k))
    return peaks,eigs


def sample(model,xs,chart,q,u,side,detail=False):
    view=model.sample(chart,q,u,side)
    a,b,_,jac=forms(view.grid.y0)
    require(np.all(np.isfinite(jac)) and np.min(jac)>0,'Singular natural surface')
    sign=side if chart=='cap' else -side
    return [data_for(view,x,sign,(np.asarray(a),np.asarray(b)),model.h,detail) for x in xs]


def loc(value,side,chart,q,u,category):
    return dict(value=float(value),side=int(side),chart=chart,q=float(q),azimuth_radian=float(u),
                azimuth_deg=float(np.rad2deg(u)),sampling=category)


def update(peak,values,side,chart,q,u,category):
    for metric,a in values.items():
        ir,iu=np.unravel_index(np.argmax(a),a.shape)
        if metric not in peak or a[ir,iu]>peak[metric]['value']:
            peak[metric]=loc(a[ir,iu],side,chart,q[ir],u[iu],category)


def original(d):
    o=d['G5']
    entry={}
    for metric in METRICS[:3]:
        key='quadrature_'+metric+'_abs'
        hit=o['G5_sampled_peak_locations'][key]
        entry[metric]=loc(o[key],hit['side'],hit['chart'],hit['source_q'],np.deg2rad(hit['azimuth_deg']),'saved_G5_128')
    entry['surface']=max((entry['exterior'],entry['interior']),key=lambda r:r['value']).copy()
    return entry


def compare(lo,hi):
    output={}
    for key in METRICS:
        a,b=lo[key]['value'],hi[key]['value']
        d=abs(b-a)
        output[key]=dict(coarse=a,fine=b,absolute_difference=d,
                         relative_to_fine=d/abs(b) if b else None,passes_2pct=bool(b and d<=.02*abs(b)))
    return output


def global_stage(a,model,xs,rule,old,N,contract):
    u=np.arange(N)*2*np.pi/N
    prev=np.arange(N//2)*2*np.pi/(N//2)
    require(np.array_equal(u[::2],prev),'Even angular coordinates differ from the preceding grid')
    odd=u[1::2]
    part=a.out/f'odd_to_{N}.json'
    if part.exists():
        z=json.loads(part.read_bytes())
        require(z['contract']==contract and z['target']==N,'Different partial peak sweep')
    else:
        z=dict(contract=contract,target=N,old_angles=N//2,old_u_sha256=radial.digest(prev),
               new_odd_u_sha256=radial.digest(odd),done=0,added_peaks={k:{} for k in STATES},complete=False)
        radial.save(part,z)
    total=0
    stride=max(1,2048//len(odd))
    for side in (1,-1):
        for chart,(allq,_) in rule.axes.items():
            for i in range(0,len(allq),stride):
                total+=1
                if total<=z['done']:
                    continue
                if time.monotonic()>=a.deadline:
                    radial.save(part,z)
                    raise TimeoutError('Saved a partial full-meridian odd-angle sweep')
                q=allq[i:i+stride]
                fields=sample(model,xs,chart,q,odd,side)
                for tag,(values,_) in zip(STATES,fields,strict=True):
                    update(z['added_peaks'][tag],values,side,chart,q,odd,f'new_odd_to_{N}')
                z['done']=total
                if total%16==0:
                    radial.save(part,z)
    require(z['done']==total and total>0,'Full angular sweep incomplete')
    out={}
    for tag in STATES:
        out[tag]={metric:max((old[tag][metric],z['added_peaks'][tag][metric]),key=lambda hit:hit['value'])
                  for metric in METRICS}
    z.update(total_blocks=total,complete=True,full_combined_peak=out,
             angular_adjacent={tag:compare(old[tag],out[tag]) for tag in STATES})
    radial.save(part,z)
    return z


def three_material_points(model,xs,docs):
    points=[]
    for state,metric in [(0,'exterior'),(1,'exterior'),(1,'interior')]:
        key='quadrature_'+metric+'_abs'
        hit=docs[state]['G5']['G5_sampled_peak_locations'][key]
        q=np.array([hit['source_q']])
        u=np.array([np.deg2rad(hit['azimuth_deg'])])
        fields=sample(model,xs,hit['chart'],q,u,hit['side'],True)
        actual=fields[state][0][metric][0,0]
        expected=docs[state]['G5'][key]
        require(abs(actual-expected)<=1e-12+1e-7*abs(expected),'Signed peak did not replay at its own location')
        points.append(dict(original_maximum=STATES[state]+'/'+metric,saved=expected,independent_replay=float(actual),
            **hit,fields={tag:dict(principal_values={k:[float(x[0,0]),float(y[0,0])] for k,(x,y) in eigs.items()},
                absolute_strain={k:float(v[0,0]) for k,v in peaks.items()})
                for tag,(peaks,eigs) in zip(STATES,fields,strict=True)}))
    return points


def local_read(model,xs,rule,bands,angular):
    u=np.arange(angular)*2*np.pi/angular
    records=[]
    for lo,hi in bands:
        g=rule.axes['shoulder'][0]
        previous=np.r_[lo,g[(g>lo)&(g<hi)],hi]
        q=np.unique(np.r_[previous,(previous[1:]+previous[:-1])/2])
        for side in (1,-1):
            peaks={k:{} for k in ('L2','L3','absolute_pointwise_change')}
            for i in range(0,len(q),max(1,2048//len(u))):
                qs=q[i:i+max(1,2048//len(u))]
                fields=sample(model,xs,'shoulder',qs,u,side)
                for tag,(values,_) in zip(STATES,fields,strict=True):
                    update(peaks[tag],values,side,'shoulder',qs,u,'local_G5_rows_and_between_row_midpoints')
                difference={k:abs(fields[1][0][k]-fields[0][0][k]) for k in METRICS}
                update(peaks['absolute_pointwise_change'],difference,side,'shoulder',qs,u,'local_G5_rows_and_between_row_midpoints')
            records.append(dict(band=[lo,hi],side=side,material_rows=len(q),angular_nodes=angular,peaks=peaks))
    return records


def traces(model,xs,nt):
    u=np.arange(nt)*2*np.pi/nt
    result={tag:{} for tag in STATES}
    for side in (1,-1):
        ring=model.grid.q[model.rings[model.grid.side[model.rings]==side]][0]
        q=np.array([0.,ring])
        for tag,(v,_) in zip(STATES,sample(model,xs,'shoulder',q,u,side),strict=True):
            update(result[tag],v,side,'shoulder',q,u,'original_ring_and_equator')
    return result


def run(a,r,tmp):
    model,xs,rule,docs,proof=parent.states(a,r,tmp)
    initial={k:original(d) for k,d in zip(STATES,docs,strict=True)}
    signature=nested.signature(dict(request=radial.sha(a.plan),script=radial.sha(Path(__file__)),source=proof,
        loader=radial.sha(Path(parent.__file__)),old=initial,source_G5=rule.meta))
    if a.resume:
        run_id,att,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results'/'runs'/run_id/f'extension-{att}-{case}'/'run.json').read_bytes())
        names=[k for k in ('odd_to_256.json','odd_to_512.json') if k in mf['outputs']]
        if names:
            root,_=spectrum.fetch_members(a,a.resume,names,tmp)
            for name in names:
                raw=(root/name).read_bytes()
                require(json.loads(raw)['contract']==signature,'Wrong resumed half-grid sweep')
                (a.out/name).write_bytes(raw)
    points=three_material_points(model,xs,docs)
    two=global_stage(a,model,xs,rule,initial,256,signature)
    recent=two
    if any(not row['passes_2pct'] for k in STATES for row in two['angular_adjacent'][k].values()):
        recent=global_stage(a,model,xs,rule,two['full_combined_peak'],512,signature)
    nt=recent['target']
    local=local_read(model,xs,rule,r['local_q_bands'],nt)
    both=traces(model,xs,nt)
    global_max=recent['full_combined_peak']
    combined={tag:{k:max((global_max[tag][k],both[tag][k],*[v['peaks'][tag][k] for v in local]),
        key=lambda t:t['value']) for k in METRICS} for tag in STATES}
    out=dict(schema='q151-L2-L3-full90-whole-physical-surface-peak-read-v1',contract=signature,
        actual_sources=proof,reused_g5_128=initial,target_nt=nt,final_whole_G5_peak=global_max,
        whole_G5_angular_adjacent=recent['angular_adjacent'],final_same_grid_L2_to_L3=compare(global_max['L2'],global_max['L3']),
        including_local_rows_and_original_ring=combined,spatial_comparison_with_extra_rows=compare(combined['L2'],combined['L3']),
        same_material_three_points=points,local_bands=local,new_equilibria=0,new_energy_or_gradient_integrations=0,
        new_total_Hessian_assemblies=0,scope='The whole-domain read measures angular changes in sampled strain peaks on the same radial rule. Local midpoints and equator/ring traces are supplemental material samples. The fixed fields are the original H060 full90 L2 and L3 states.')
    radial.save(a.out/'full90_L2_L3_surface_peaks.json',out)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--minutes',type=float,default=230.)
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and np.isfinite(a.minutes) and a.minutes>0,'Different signed field pair or budget')
    a.deadline=time.monotonic()+60*a.minutes
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:
            run(a,json.loads(a.plan.read_bytes()),Path(t))
    except TimeoutError as e:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        radial.save(a.out/'incomplete.json',dict(status='failed',type=type(e).__name__,reason=str(e)))
        raise


if __name__=='__main__':
    main()
