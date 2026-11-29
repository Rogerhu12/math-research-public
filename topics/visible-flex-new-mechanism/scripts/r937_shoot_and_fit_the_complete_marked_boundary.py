"""Continue the fixed R937 metric on complete marked circles and test its Cartesian shape proposals."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r937_periodic_two_route_cauchy_shooting import Material,shot,compare,LEFT,RIGHT,norm
from r937_actual_fixed_target_and_whole_shell_principal_steps import (
    read,space,Tables,product_six,gate_six,column,T)
from r937_solve_the_fixed_metric_on_both_true_collars import improves


def write(path,value):
    temp=path.with_suffix('.tmp')
    temp.write_text(json.dumps(value,separators=(',',':'),allow_nan=False)+'\n')
    temp.replace(path)


def fit(material,table,out,rule):
    # On a fixed orthogonal ray s -> (t,alpha), the registered pair is
    # phi=alpha-integral(B/C)dt and X_t|phi=m X_s+c X_alpha.
    # Both observed position and unit radial derivative receive actual shape columns.
    labs=space(*rule['modes'],rule['scales'],rule['local_modes']);start=np.zeros(len(labs))
    if len(table['t'])<3:return dict(applied=False,reason='less than two propagated circles')
    idx=np.unique(np.linspace(1,len(table['t'])-1,min(rule['fit_circles'],len(table['t'])-1),dtype=int))
    t=table['t'][idx];alp=table['alpha']
    sh=np.array([material.integrals(LEFT,tt)[0] for tt in t])
    tt,aa=np.broadcast_arrays(t[:,None],alp[None,:]-sh[:,None])
    c=np.array([material.at(v)[0] for v in t])[:,None,None]
    m=np.array([material.at(v)[1] for v in t])[:,None,None]
    def rows(z):
        return np.r_[z[...,0,:].ravel(),(rule['radial_weight']*(z[...,1,:]-c*z[...,2,:])/m).ravel()]
    want=np.r_[table['position'][idx].ravel(),(rule['radial_weight']*table['unit_radial'][idx]).ravel()]
    y,_=read(labs,start,start,tt,aa)
    base=rows(y);cols=[]
    for l in labs[3:]:
        direction=np.zeros_like(y)
        for patch,on in (('bridge',tt<T),('return',tt>=T)):
            if np.any(on):
                direction[on]=product_six(column(l,tt[on],aa[on],patch),gate_six(patch,tt[on],aa[on]))
        cols.append(rows(direction))
    mat=np.stack(cols,axis=-1);u,sv,vh=np.linalg.svd(mat,full_matrices=False)
    ridge=max(rule['relative_ridge']*sv[0],1.e-12)
    d=vh.T@((u.T@(want-base))*sv/(sv*sv+ridge*ridge))
    d*=min(1.,rule['trust']/max(1.e-15,np.max(abs(d))))
    direction=np.r_[np.zeros(3),d]
    gs=[Tables(labs,*g,bool(k),start[:3]) for k,g in enumerate(rule['grids'])]
    phases=np.linspace(0.,np.pi,rule['observation_phases'])
    before=[g.close(start,phases) for g in gs]
    steps=[];accepted=None
    for h in rule['scales_for_trial']:
        q=start+h*direction;after=[g.close(q,phases) for g in gs]
        good=improves(after,before)
        steps.append(dict(scale=h,observations=after,improves=good))
        if good:
            accepted=q
            break
    arrays=out/'cartesian-fit.npz'
    np.savez_compressed(arrays,spectrum=sv,direction=direction,accepted=np.array([]) if accepted is None else accepted,
                        rows_residual=want-base,action=mat@d,radial_coordinates=t)
    return dict(applied=True,accepted=accepted is not None,labels=[list(x) for x in labs],
                initial=start.tolist(),proposal=direction.tolist(),before=before,steps=steps,
                scratch_q_sha256=hashlib.sha256(arrays.read_bytes()).hexdigest(),
                source_upper_t=float(t[-1]),full_six_trace_match_proved=False)


def main():
    args=argparse.ArgumentParser();args.add_argument('parameters',type=Path);args.add_argument('output',type=Path)
    a=args.parse_args();cfg=json.loads(a.parameters.read_bytes());out=a.output;out.mkdir(exist_ok=True,parents=True)
    result=dict(commit=os.getenv('GITHUB_SHA'),run=os.getenv('GITHUB_RUN_ID'),complete=False,
        fixed_r937_target=True,notes='same eight-angle frozen zero-shape tensor and terminal meridian rule at every level',
        rigorous_endpoint_match=False,rigorous_obstruction=False,whole_shell_verified=False,stages=[],comparisons=[])
    tables=[];err=None;begin=monotonic_ns()
    try:
        for i,p in enumerate(cfg['levels']):
            m=Material(p['subintervals']);mfile=out/('material-%d.npz'%i)
            np.savez_compressed(mfile,t=m.nodes,metric=m.values,metric_t=m.rates,independent_midpoints=m.midpoint,
                                log_m_shear_log_D=m.factor_values,original_factor_slopes=m.actual_factor_slopes,
                                used_factor_slopes=m.used_factor_slopes)
            record=dict(level=i,nodes=len(m.nodes),angular=p['angles'],interpolation=m.interpolation,
                        limited_slopes=int(np.count_nonzero(m.actual_factor_slopes!=m.used_factor_slopes)),material_midpoint_value_error=float(max(m.midpoint[:,1])),
                        material_midpoint_derivative_error=float(max(m.midpoint[:,2])),routes=[])
            result['stages'].append(record);pair=[]
            for name in ('Gauss-Codazzi','Frenet'):
                mark=monotonic_ns()
                row,table=shot(m,p['angles'],name,cfg['integration'])
                file=out/('level-%d-%s.npz'%(i,name))
                np.savez_compressed(file,**table)
                row.update(seconds=(monotonic_ns()-mark)/1.e9,data_sha256=hashlib.sha256(file.read_bytes()).hexdigest())
                record['routes'].append(row);pair.append(table)
                write(out/'summary.json',result)
            result['comparisons'].append(dict(type='two methods on common visited interval',level=i,**compare(*pair)))
            if tables:
                for k,route in enumerate(('Gauss-Codazzi','Frenet')):
                    result['comparisons'].append(dict(type='refinement on common visited interval',level=i,
                                                       route=route,**compare(tables[-1][k],pair[k])))
            tables.append(pair)
            write(out/'summary.json',result)
        # Use the last level's finite traces only where both methods actually reported a full circle.
        # Trim the endpoint that caused a numerical guard rejection and compare both on the common core.
        limit=min(z['t'][-1] for z in tables[-1])
        for z,row in zip(tables[-1],result['stages'][-1]['routes'],strict=True):
            if not row['retained_endpoint_passed_chart_tests'] and len(z['t'])>1:limit=min(limit,z['t'][-2])
        ref=tables[-1][0];keep=ref['t']<=limit
        observed=dict(alpha=ref['alpha'],**{k:ref[k][keep] for k in ('t','position','unit_radial')})
        result['fit']=fit(m,observed,out,cfg['cartesian'])
        result['complete']=True
    except Exception as exc:
        err=type(exc).__name__+': '+str(exc);raise
    finally:
        result['error']=err;result['elapsed_ns']=monotonic_ns()-begin
        write(out/'summary.json',result)
        print(json.dumps(dict(complete=result['complete'],error=err,
              routes=[[dict(name=h['route'],t=h['last_parameter'],reason=h['reason'],end=h['end']) for h in r['routes']]
                      for r in result['stages']],fit_accepted=result.get('fit',{}).get('accepted'),
              whole_shell_verified=False,summary_sha256=hashlib.sha256((out/'summary.json').read_bytes()).hexdigest()),
              separators=(',',':')),flush=True)


if __name__=='__main__':main()
