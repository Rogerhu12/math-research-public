"""Fit the entire fixed exterior-saddle sphere from separate rotational and ruled spatial seeds."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from r935_global_upper_and_two_sided_tangent_fits_in_physical_coordinates import methods
from r935_fit_both_coordinate_spheremaps_and_three_dimensional_fields_on_a_fixed_stadium import native
from r935_solve_the_eight_cap_stadium_on_its_fixed_initial_tensor import weights
from r935_solve_the_opposite_spins_on_the_complete_eight_cap_stadium import certified_radius_proposal,compact
from r935_predict_and_correct_a_material_chord_on_the_full_closed_sphere import pole_report
from r935_global_saddle_face_spins_and_spatial_fields import World,NewMesh
from r935_interval_material_amplitudes_on_rolled_saddle_faces import exact


def main(cfg,src,out):
    start=time.monotonic_ns();ios=0;costs={}
    def io(f):
        nonlocal ios
        a=time.monotonic_ns()
        try:return f()
        finally:ios+=time.monotonic_ns()-a
    def pay(key,f):
        a=time.monotonic_ns()
        try:return f()
        finally:
            z=costs.setdefault(key,[0,0]);z[0]+=1;z[1]+=time.monotonic_ns()-a
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    par=io(lambda:json.loads((src/'summary.json').read_text()))
    desc=cfg['material_descriptor'];sha=hashlib.sha256(json.dumps(desc,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode('utf-8')).hexdigest()
    if par['fixed_sha256']!=cfg['archived_metric'] or par['accepted_spatial']!=14 or sha!=cfg['target']:raise ValueError('inconsistent input')
    W=pay('build new thicken-and-shear material, both full saddle faces and eight labelled witnesses',lambda:World(cfg))
    q0=np.zeros(W.dim);qold=np.array(par['controls'])
    if qold.shape!=q0.shape:raise ValueError('different coefficient dimensions')
    v=par['independent']['phases'];ku=max(v,key=lambda z:z['k_tau']);gb=max(v,key=lambda z:z['eta']);bl=min(v,key=lambda z:z['minimum_signed_squared_ball'])
    labels=[ku['curvature_point'],gb['gram_point'],*bl['ball'][:2],*W.Wlabels.T.tolist()]
    mesh=[pay('new fixed metric and carried original material labels',lambda spec=spec:NewMesh(W,q0,spec,labels)) for spec in cfg['training']]
    hold=pay('new independent reference and physical surface',lambda:NewMesh(W,q0,cfg['validation'],[]))
    hrs=hold.side_K
    info=dict(identity=cfg['identity'],fixed_sha256=sha,material_descriptor=desc,old_shape_run=cfg['parent_run'],
              archived_metric=par['fixed_sha256'],archived_steps=14,archived_exclusive_ns=par['exclusive_science_ns'],
              physical_basis_centers=W.centers,original_witnesses=W.Wlabels.T.tolist(),fixed_g_sampled_shoulder_K_min=float(min(hrs)),
              sampled_negative_K_materials=[hold.location(i) for i in hold.side[np.argsort(hrs)[:4]]],
              search_branches=[],qualified=False,continuous_qualification=False)
    def save():
        key='other numerical set-up, selecting candidates and comparing full shape observations'
        costs[key]=[1,max(0,time.monotonic_ns()-start-ios-sum(v[1] for k,v in costs.items() if k!=key))]
        info.update(costs=costs,exclusive_science_ns=sum(v[1] for v in costs.values()))
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(info,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(write)
    cache={}
    def read(grid,t,c,grad=False):
        key=id(grid),W.kind,W.par,tuple(t),c.tobytes(),grad
        if key not in cache:
            def calc():
                z,rows=grid.residuals(c,t,grad,cfg['active']);pol=[]
                for v in t:
                    p,j=pole_report(W,c,v,grad,grid.tau);rows+=j;pol.append(p)
                z['eta']=max(z['eta'],max(p['eta'] for p in pol));z['k_tau']=max(z['k_tau'],grid.tau*max(p['absolute_curvature_peak'] for p in pol))
                z['physical_poles']=pol
                return z,rows
            if len(cache)>36:cache.clear()
            cache[key]=pay('fixed-metric full position, both curvature directions, ordered balls, all eight positions and cross-time chords',calc)
        return cache[key]
    ph=cfg['times'];ind=cfg['validation_times']
    def out_short(v):
        return {k:v[k] for k in ('eta','rms','k_tau','ball','shared_chord','material_lower_over_initial_upper_D')}
    for bi,(kind,options) in enumerate([('spin',cfg['spin_clocks']),('ruled',cfg['ruled_settings'])]):
        W.kind=kind;best=None
        rec=dict(kind=kind,candidates=[],trials=[],accepted=0);info['search_branches'].append(rec)
        for par0 in options:
            W.par=tuple(par0)
            for mult in cfg['previous_shape_mixes']:
                q=mult*qold
                m=W.macro(q)[0]
                if m['affine_debt']>=0:
                    rec['candidates'].append(dict(parameters=W.par,coefficient_fraction=mult,amplitude=m['exact_equal_weight_O3_rms'],available=False));continue
                rs=[read(g,ph,q)[0] for g in mesh];sc=weights(rs)
                rec['candidates'].append(dict(parameters=W.par,coefficient_fraction=mult,work=[compact(z) for z in rs],score=sc,available=True))
                if best is None or sc<best[0]:best=sc,W.par,q.copy()
        if best is None:rec['outcome']='no eight-point amplitude seed passed';save();continue
        _,W.par,q=best;rec['parameters']=W.par;rec['initial_controls']=q.tolist()
        rec['initial_independent']=read(hold,ind,q)[0];save()
        print('SADDLE_START',kind,W.par,out_short(rec['initial_independent']),flush=True)
        deadline=start/1e9+float(cfg['seconds']-cfg['reserve'])*(bi+1)/2
        for epoch in range(cfg['iterations']):
            if time.monotonic()>deadline:break
            old=[read(g,ph,q,True) for g in mesh];prev=weights([z for z,_ in old])
            ds,model=pay('fit all three physical tangent rows and both ordered-ball inequalities in one spatial field',
                         lambda:methods(q,W,mesh,ph,old,epoch,cfg))
            step=dict(model=model,attempts=[]);rec['trials'].append(step);acc=False
            for name,dr in ds:
                d,_=pay('two-handed eight-point amplitude for the finite correction',lambda:certified_radius_proposal(W,q,dr))
                for a in cfg['scales']:
                    if max(abs(a*d))<1e-12:continue
                    n=q+a*d
                    if W.macro(n)[0]['affine_debt']>=0:continue
                    try:z=[read(g,ph,n)[0] for g in mesh]
                    except (ValueError,np.linalg.LinAlgError,FloatingPointError) as e:
                        step['attempts'].append(dict(method=name,scale=a,error=repr(e)));continue
                    sc=weights(z);acc=bool(sc<prev-1e-8 and all(v['min_distinct_node_distance']>1e-11 for v in z))
                    step['attempts'].append(dict(method=name,scale=a,score=sc,work=[compact(v) for v in z],accepted=acc))
                    if acc:q=n;rec['accepted']+=1;step['controls']=q.tolist();break
                if acc:break
            rec['controls']=q.tolist();save()
            if not acc:break
        rec['controls']=q.tolist();v=read(hold,ind,q)[0];rec['independent']=v
        rec['registration']=pay('whole material proper and improper fits',lambda:hold.registered(q,ind[::2]))
        rec['exact']=pay('two Davenport pencils and the lower marked distance in both parameter models and integral conventions',
            lambda:{str((canon,cont)):exact(W,q,canon,cont) for canon in (True,False) for cont in ((True,False) if kind=='ruled' else (True,))})
        k=max(v['phases'],key=lambda z:z['k_tau']);b=min(v['phases'],key=lambda z:z['minimum_signed_squared_ball']);g=max(v['phases'],key=lambda z:z['eta'])
        print('SADDLE_FINAL',kind,W.par,rec['accepted'],out_short(v),'gram',g['beta'],g['gram_point'],g['gram_eigenvalues'],
              'curvature',k['beta'],k['curvature_point'],'ball',b['beta'],b['ball'],'certificates',
              {a:[z['terminal_two_chiralities'],z['noncongruence']] for a,z in rec['exact'].items()},flush=True)
        save()
    print('SADDLE_COMPLETE',sha,info['fixed_g_sampled_shoulder_K_min'],info['exclusive_science_ns'],sum(v[0] for v in costs.values()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','parent','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()),a.parent,a.output)
