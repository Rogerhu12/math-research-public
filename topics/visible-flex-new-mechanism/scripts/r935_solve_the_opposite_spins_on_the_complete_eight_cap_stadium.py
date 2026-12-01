"""Change actual three-dimensional positions throughout the two-spin stadium while retaining an eight-material amplitude."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from r935_global_upper_and_two_sided_tangent_fits_in_physical_coordinates import methods
from r935_regular_transverse_material_charts_on_both_stadium_poles import FullMesh
from r935_solve_the_eight_cap_stadium_on_its_fixed_initial_tensor import weights,native
from r935_eight_free_witnesses_for_opposite_material_spins import Spin
from r935_exact_eight_witness_amplitudes_for_an_affine_cartesian_field import certificate


def compact(r):
    return {k:v for k,v in r.items() if k not in ('phases','short_long_partners','physical_poles')}


def certified_radius_proposal(W,q,d):
    # Solve the current fixed-support concave amplitude condition in the actual finite coefficients.
    hit=q+d;trace=[]
    for _ in range(7):
        m,rows=W.macro(hit,True);v=m['affine_debt']
        trace.append(float(v))
        if v<=-1e-7:return hit-q,trace
        g=rows[0][2];den=g@g
        if den<1e-20:break
        hit=hit-(v+2e-6)*g/den
    lo,hi=0.,1.
    for _ in range(18):
        t=(lo+hi)*.5
        if W.macro(q+t*d)[0]['affine_debt']<=-1e-7:lo=t
        else:hi=t
    return lo*d,trace


def main(cfg,src,out):
    start=time.monotonic_ns();io_ns=0;costs={};out.mkdir(parents=True,exist_ok=True)
    def pay(k,f):
        a=time.monotonic_ns()
        try:return f()
        finally:
            v=costs.setdefault(k,[0,0]);v[0]+=1;v[1]+=time.monotonic_ns()-a
    def io(f):
        nonlocal io_ns
        a=time.monotonic_ns()
        try:return f()
        finally:io_ns+=time.monotonic_ns()-a
    srcdoc=io(lambda:json.loads((src/'summary.json').read_text()))
    target=hashlib.sha256(json.dumps(cfg['material_descriptor'],sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if target!=cfg['target'] or srcdoc['fixed_sha256']!=target or srcdoc['accepted_steps']!=38:raise ValueError('wrong physical parent')
    W=pay('construct opposite material spins, two-jet coordinates and the original eight material marks',lambda:Spin(cfg))
    q=np.zeros(W.dim)
    old=srcdoc['independent']['phases'];k=max(old,key=lambda a:a['k_tau']);b=min(old,key=lambda a:a['minimum_signed_squared_ball'])
    g=max(old,key=lambda a:a['eta']);extra=[k['curvature_point'],g['gram_point'],*b['ball'][:2],*W.Wlabels.T.tolist()]
    meshes=[pay('actual initial metric and eight-witness chart labels',lambda spec=spec:FullMesh(W,q,spec,extra)) for spec in cfg['training']]
    hold=pay('new independent physical material grid',lambda:FullMesh(W,q,cfg['validation'],[]))
    ph=cfg['times'];times=cfg['validation_times']
    info=dict(identity=cfg['identity'],fixed_sha256=target,descriptor=cfg['material_descriptor'],
              parent_run=cfg['parent_run'],parent_steps=38,parent_exclusive_ns=srcdoc['exclusive_ns'],
              parent_role='same-material Cartesian difference projected once as an optional physical seed',
              analytic_seed_reach_lower=.508,unchanged_initial_upper_diameter=cfg['D_upper'],centers=W.base.centers,
              material_coordinates=W.Wlabels.T.tolist(),seeds=[],accepted_spatial=0,trials=[],continuous_qualification=False,qualified=False)
    def checkpoint():
        name='remaining numerical setup, rank selection and true trial comparisons'
        costs[name]=[1,max(0,time.monotonic_ns()-start-io_ns-sum(v[1] for k,v in costs.items() if k!=name))]
        info.update(controls=q.tolist(),selected_clock=W.edge,costs=costs,exclusive_science_ns=sum(v[1] for v in costs.values()))
        def save():
            f=out/'summary.tmp';f.write_text(json.dumps(info,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(save)
    cache={}
    def read(mesh,t,c,grad):
        key=(id(mesh),tuple(t),W.edge,c.tobytes(),grad)
        if key not in cache:
            if len(cache)>40:cache.clear()
            def model():
                from r935_predict_and_correct_a_material_chord_on_the_full_closed_sphere import pole_report
                obs,rows=mesh.residuals(c,t,grad,cfg['active'])
                pole=[]
                for x in t:
                    pp,j=pole_report(W,c,x,grad,mesh.tau);rows.extend(j)
                    pp['time']=float(x);pole.append(pp)
                m=W.macro(c)[0];obs['eight_material_RMS']=m['exact_equal_weight_O3_rms']
                obs['material_lower_over_initial_upper_D']=m['exact_equal_weight_O3_rms']/cfg['D_upper']
                obs['eight_affine_support_debt']=m['affine_debt'];obs['physical_poles']=pole
                obs['eta']=max(obs['eta'],max(z['eta'] for z in pole));obs['k_tau']=max(obs['k_tau'],mesh.tau*max(z['absolute_curvature_peak'] for z in pole))
                return obs,rows
            cache[key]=pay('same fixed g at true full-shell material points, polar curvature, both ball orders, shared chords and eight-mark RMS',model)
        return cache[key]
    best=None;hint=pay('project the independent H50 spatial corrections at original material positions',lambda:W.parent_hint(srcdoc,meshes[0]))
    for edge in cfg['clock_ramps']:
        W.edge=tuple(edge)
        for mix in (0.,.2):
            c=mix*hint;m=W.macro(c)[0]
            if m['affine_debt']>=0.:
                info['seeds'].append(dict(clock=edge,mix=mix,macro=m['affine_debt'],selected=False));continue
            rs=[read(grid,ph,c,False)[0] for grid in meshes];merit=weights(rs)
            info['seeds'].append(dict(clock=edge,mix=mix,work=[compact(z) for z in rs],score=merit))
            if best is None or merit<best[0]:best=merit,W.edge,c.copy()
    if best is None:raise ValueError('no spin start met the actual eight-point threshold')
    _,W.edge,q=best
    info['opening_independent']=read(hold,times,q,False)[0];checkpoint()
    def print_short(r):return {k:r[k] for k in ('eta','rms','k_tau','ball','shared_chord','material_lower_over_initial_upper_D')}
    print('EIGHT_SPIN_OPEN',target,W.edge,print_short(info['opening_independent']),flush=True)
    for epoch in range(cfg['iterations']):
        if (time.monotonic_ns()-start)/1e9>cfg['seconds']-cfg['reserve']:break
        old=[read(grid,ph,q,True) for grid in meshes]
        dirs,mod=pay('true polar, upper-metric and contact-aware spatial finite steps',lambda:methods(q,W,meshes,ph,old,epoch,cfg))
        rec=dict(before=[compact(z) for z,_ in old],model=mod,attempts=[]);info['trials'].append(rec)
        best_score=weights([z for z,_ in old]);accepted=False
        for name,raw in dirs:
            d,cert=pay('all eight freely varying endpoint locations and both O(3) branches',lambda:certified_radius_proposal(W,q,raw))
            for a in cfg['scales']:
                if abs(a*d).max()<1e-12:continue
                trial=q+a*d;m=W.macro(trial)[0]
                if m['affine_debt']>=0.:
                    rec['attempts'].append(dict(method=name,scale=a,macro=m['affine_debt'],accepted=False));continue
                try:r=[read(grid,ph,trial,False)[0] for grid in meshes]
                except (ValueError,np.linalg.LinAlgError,FloatingPointError) as e:
                    rec['attempts'].append(dict(method=name,scale=a,error=repr(e)));continue
                sc=weights(r);accepted=bool(sc<best_score-1e-8 and all(z['min_distinct_node_distance']>1e-11 for z in r))
                rec['attempts'].append(dict(method=name,scale=a,merit=sc,work=[compact(z) for z in r],macro=m['affine_debt'],
                                            active_eight_steps=cert,accepted=accepted))
                if accepted:q=trial;info['accepted_spatial']+=1;rec['controls']=q.tolist();break
            if accepted:break
        checkpoint();print('EIGHT_SPIN_STEP',epoch,accepted,[print_short(z) for z,_ in old],flush=True)
        if not accepted:break
    end=read(hold,times,q,False)[0];info['independent']=end
    info['terminal_eight_positions']=pay('true eight input coordinates and both extremal branches',lambda:W.macro(q)[0])
    info['exact_amplitude_and_image']=pay('exact four Davenport minors of each sign and an outward small-time marked-distance test',
                                         lambda:{k:certificate(W,q,v) for k,v in [('declared_descriptor',True),('binary_parameters',False)]})
    info['full_subset_O3']=pay('measure both O(3) registrations on a larger set of the entire shell',lambda:hold.registered(q,times[::2]))
    info['horizontal_coordinate_residual']=W.max_error;checkpoint()
    c=max(end['phases'],key=lambda x:x['k_tau']);ball=min(end['phases'],key=lambda x:x['minimum_signed_squared_ball']);gr=max(end['phases'],key=lambda x:x['eta'])
    signs={k:[a['exact_terminal_both_chiralities'],a['initial_mark_derivative_strict']] for k,a in info['exact_amplitude_and_image'].items()}
    print('EIGHT_SPIN_FINAL',target,info['accepted_spatial'],info['exclusive_science_ns'],sum(z[0] for z in costs.values()),print_short(end),
          'gram',gr['beta'],gr['gram_point'],gr['gram_eigenvalues'],'curvature',c['beta'],c['curvature_point'],'ball',ball['beta'],ball['ball'],
          'exact amplitude / noncongruence',signs,'inverse',W.max_error,flush=True)


if __name__=='__main__':
    arg=argparse.ArgumentParser()
    for key in ('config','parent','output'):arg.add_argument('--'+key,type=Path,required=True)
    a=arg.parse_args();main(json.loads(a.config.read_text()),a.parent,a.output)
