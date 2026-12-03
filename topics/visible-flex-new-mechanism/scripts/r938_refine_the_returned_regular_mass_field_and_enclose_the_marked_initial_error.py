"""One new same-waist mass refinement and an outward initial-error audit.

The previous 1536-mode evolution is restored, not repeated. The interval
initial data are propagated through saved comparison samples, which alone
do not turn the time/angle evolution into a rigorous existence certificate.
"""
import argparse
import json
import math
import time
import traceback
from pathlib import Path

import numpy as np

import r938_evolve_two_regular_mass_fields_from_the_true_marked_wide_waist as field
import r938_enclose_the_registered_initial_turning_density_of_a_frozen_mass_field as initial


def restored(folder,cfg):
    par=cfg['parents'][1];rr=par['files'][0];sm=folder/'summary.json'
    if field.old.identity(sm)!=dict(name='summary.json',bytes=par['summary_bytes'],sha256=par['summary_sha256']):
        raise ValueError('Changed official normalized-mass receipt')
    doc=json.loads(sm.read_bytes())
    rows=doc['readings']
    if len(rows)!=2 or rows[1]['frozen_definition']!=rr or len(rows[1]['rings'])!=74 or rows[1]['settings']['harmonic_max']!=1536:
        raise ValueError('Not the returned complete 1536-mode reference')
    file=folder/rr['name']
    if field.old.identity(file)!=rr:raise ValueError('Returned 1536-mode field checksum differs')
    with np.load(file,allow_pickle=False) as a:
        return {k:a[k].copy() for k in a.files}


def endpoint_read(d,t,n):
    ts=d['t'];k=int(np.argmin(abs(ts-t)))
    if float(ts[k])!=float(t):raise ValueError('Missing common physical native time')
    w=d['mode'];s=d['field_time_jet'][k,0];J=s[0,0].real
    u=np.zeros_like(s[0]);u[1:]=s[0,1:]/(1j*w[1:]*J)
    return np.stack((*np.fft.irfft(s,n=n,norm='forward'),np.fft.irfft(u,n=n,norm='forward'))),J


def rows_replay(path,U,V):
    with np.load(path,allow_pickle=False) as f:cols=f['columns'].tolist();data=f['rows']
    y=np.array([U,V,0.]);result=[];previous=None;failure=None
    for vector in data:
        r=dict(zip(cols,map(float,vector),strict=True))
        if previous is not None:
            dt=r['t']-previous['t']
            if dt<=0:raise ValueError('Unordered stored residual samples')
            z,bad=field.compare(y,[previous,r],dt)
            if bad is not None:
                failure=dict(t0=previous['t'],t1=r['t'],detail=bad);break
            y=z;result.append([r['t'],*y.tolist(),r['minimum_C']])
        previous=r
    return dict(through=float(result[-1][0]) if result else 0.,last=result[-1] if result else None,
                first_failure=failure,accepted_steps=len(result),angular_and_temporal_suprema_directed=False)


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','parents','out'):ap.add_argument('--'+key,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',readings=[],previous_mass_PDE_repeats=0,old_positions=0,
                         whole_Cauchy_proved=False,continuous_embedded_closed_surface=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-start
        temp=out/'summary.tmp';temp.write_text(json.dumps(doc,allow_nan=False)+'\n');temp.replace(out/'summary.json')
    save()
    try:
        ctrl,t,waist=field.original_parent(a.parents/'0',cfg)
        meta=cfg['parents'][0]['files'][0]
        prior=restored(a.parents/'1',cfg)
        if (not np.array_equal(ctrl,prior['controls']) or not np.array_equal(waist,prior['waist_parameters'])
                or str(prior['reference_sha256'])!=meta['sha256'] or prior['t'][-1]!=t[-1]):
            raise ValueError('The earlier real mass design has a different field boundary or metric')
        opt=cfg['new_reading'];rec=dict(settings=opt,rings=[]);doc['readings'].append(rec);save()
        knots,jets,model=field.read(opt,out,ctrl,t,waist,meta,rec,save)
        new=dict(t=np.asarray(knots),mode=model.wave,field_time_jet=jets,waist_parameters=waist)
        pairs=[]
        for i in (0,55,68,70,71,72,73,74):
            n=2*model.n
            old,j0=endpoint_read(prior,t[i],n);now,j1=endpoint_read(new,t[i],n)
            pairs.append(dict(index=i,t=float(t[i]),C_Y_material_u_sup_at_common_mass=np.max(abs(now-old),axis=1).tolist(),
                              mean_abs_component=np.mean(abs(now-old),axis=1).tolist(),
                              logmass_difference=float(abs(math.log(j1/j0)))))
        doc['same_material_refinement']=pairs;save()
        print('NEW_HIGH_MASS_REFINEMENT',rec['frozen_definition'],rec['initial'],rec['rings'][67],rec['rings'][-1],rec['first_failure'],pairs,flush=True)
        opt0=cfg['initial_certificate']
        cert=initial.certify_initial(new,**opt0);doc['directed_registered_initial']=cert;save()
        # For an upper bound in the exploratory floating propagator explicitly
        # take the upward displayed endpoint of the certified integer decimal.
        U=cert['initial_U']['display_upper'];V=cert['initial_V']['display_upper']
        doc['sampled_evolution_from_directed_true_initial']=rows_replay(out/rec['comparison_archive']['name'],U,V);save()
        print('DIRECTED_REGISTERED_MASS_WAIST',cert,doc['sampled_evolution_from_directed_true_initial'],flush=True)
        doc['status']='completed one new same-waist refinement and its independently enclosed initial error';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
