"""Choose a spatial velocity at the actual initial sphere and continue free material loads."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from r935_fit_both_coordinate_spheremaps_and_three_dimensional_fields_on_a_fixed_stadium import native
from r935_load_the_initial_stadium_by_unprescribed_spatial_velocities import Family,NewMesh
from r935_initial_strain_velocity_spectra_and_the_round_sphere_force import systems,pick,mode_table,correction
from r935_exact_loaded_stadium_moments_and_marked_distance import exact
from r935_fit_both_saddle_integrals_on_the_entire_closed_sphere import label_set,short
from r935_predict_and_correct_a_material_chord_on_the_full_closed_sphere import pole_report


def continuation_step(W,p,d,goal):
    if not np.isfinite(d).all() or np.linalg.norm(d)<1e-12:return None
    # The chosen family is affine in its endpoint controls. The eight actual XYZ points on this ray suffice.
    u,ph=W.Wlabels
    X=W.spatial(u,ph,np.zeros(W.dim))[:,0];X-=X.mean(axis=0)
    y=W.spatial(u,ph,p)[:,0];z=W.spatial(u,ph,p+d)[:,0]
    v=z-y;v-=v.mean(axis=0);y-=y.mean(axis=0)
    def fun(a):
        Y=y+a*v;U,_,V=np.linalg.svd(Y.T@X);R=U@V
        return np.sqrt(np.mean(np.sum((Y-X@R.T)**2,axis=1)))-goal
    if fun(0)>=0:return None
    if np.linalg.norm(v)<1e-12:return None
    h=max(.00001,(goal+np.linalg.norm(y)/np.sqrt(8))/max(np.linalg.norm(v)/np.sqrt(8),1e-12))
    for _ in range(16):
        if fun(h)>=0:
            a=brentq(fun,0.,h,xtol=1e-12)
            return p+a*d
        h*=2
    return None


def segment_grams(W,grid,p,q):
    i=grid.interior;Y=W.spatial(grid.u[i],grid.p[i],p);Z=W.spatial(grid.u[i],grid.p[i],q)
    a=grid.inv[i]@Y[:,1:3];b=grid.inv[i]@Z[:,1:3];e=b-a
    ka=np.linalg.eigvalsh(a@a.swapaxes(1,2));kb=np.linalg.eigvalsh(b@b.swapaxes(1,2))
    ke=np.linalg.eigvalsh(e@e.swapaxes(1,2))[:,-1]
    hi=np.maximum(ka[:,-1],kb[:,-1]);lo=np.minimum(ka[:,0],kb[:,0])-.25*ke
    true_bound=np.maximum(hi-1,1-lo);k=int(np.argmax(true_bound))
    return dict(finite_material_time_upper=float(true_bound[k]),label=grid.location(i[k]),
                actual_end_spectra=[ka[k].tolist(),kb[k].tolist()],relative_tangent_jump_squared=float(ke[k]))


def main(cfg,src,out):
    start=time.monotonic_ns();iow=0;costs={}
    def pay(key,fn):
        a=time.monotonic_ns()
        try:return fn()
        finally:
            row=costs.setdefault(key,[0,0]);row[0]+=1;row[1]+=time.monotonic_ns()-a
    def io(fn):
        nonlocal iow
        a=time.monotonic_ns()
        try:return fn()
        finally:iow+=time.monotonic_ns()-a
    par=io(lambda:json.loads((src/'summary.json').read_text()))
    h=hashlib.sha256(json.dumps(cfg['material_descriptor'],sort_keys=True,ensure_ascii=False,separators=(',',':')).encode('utf-8')).hexdigest()
    if par['fixed_sha256']!=h or cfg['target']!=h:raise ValueError('wrong fixed material')
    previous=next(r for r in par['search_branches'] if r['kind']=='spin')
    extra,_=label_set(previous['independent']);W=pay('fixed complete saddle and nested free velocity dictionaries',lambda:Family(cfg))
    zero=np.zeros(W.dim);extra+=W.Wlabels.T.tolist()
    grids=[pay('actual training shape and two transverse poles',lambda s=s:NewMesh(W,zero,s,extra)) for s in cfg['training']]
    hold=pay('independent registered material chart and both true poles',lambda:NewMesh(W,zero,cfg['validation'],[]))
    modes,reports,ob,oc=pay('two full-shell dictionaries, actual rigid modes, independent samples and both quotient spectra',
                              lambda:mode_table(W,grids[0],hold,zero,cfg))
    if not modes:raise ValueError('no nonrigid finite velocity remained')
    msorted=sorted(modes,key=lambda m:m[3]['hold_strain_and_force']+m[3]['train_strain_and_force'])
    selected=[]
    for item in msorted:
        v=item[2];u=v/max(1e-16,np.linalg.norm(v))
        if all(abs(np.dot(u,z[2])/max(1e-16,np.linalg.norm(z[2])))<.998 for z in selected):selected.append(item)
        if len(selected)>=cfg['guide_count']:break
    doc=dict(identity=cfg['identity'],fixed_sha256=h,old_branch_used_only_for_material_test_labels=previous['accepted'],
             old_exclusive_ns=par['exclusive_science_ns'],new_initial_shape='original exact X0 of the same descriptor',
             basis_dimension=W.dim,original_coordinates=W.Wlabels.T.tolist(),supplemental_centers=W.centers,
             free_degrees=cfg['null_degrees'],registered_initial_velocity_spectra=reports,
             initial_observations=[ob,oc],selected_directions=[dict(type=a,mode=b,coefficients=c.tolist(),cross=d) for a,b,c,d in selected],
             levels=[],successful_corrections=0,continuous_qualification=False,qualified=False)
    io(lambda:out.mkdir(exist_ok=True,parents=True))
    def save():
        k='remaining numerical shape construction, load selection and model comparisons'
        costs[k]=[1,max(0,time.monotonic_ns()-start-iow-sum(v[1] for n,v in costs.items() if n!=k))]
        doc.update(costs=costs,exclusive_science_ns=sum(v[1] for v in costs.values()),physical_knots=W.t,
                   retained_controls=[z.tolist() for z in W.co],clock_Bezier=[0,0,0,1,1,1])
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,allow_nan=False,default=native,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(write)
    print('FREE_VELOCITY',h,'dim',W.dim,'checked',[(a,b,d['train_strain_and_force'],d['hold_strain_and_force']) for a,b,_,d in selected],flush=True)
    save()
    def measures(g,t,q,der):
        def calc():
            r,rows=g.residuals(q,t,der,cfg['active']);r['poles']=[]
            for tt in t:
                pol,J=pole_report(W,q,tt,der,g.tau);r['poles'].append(pol);rows+=J
                r['eta']=max(r['eta'],pol['eta']);r['k_tau']=max(r['k_tau'],g.tau*pol['absolute_curvature_peak'])
            return r,rows
        return pay('actual global metric, curvature, two signed balls, shared material chords and polar charts',calc)
    def merit(read):
        def val(r):
            d=r['sample_D'];tau=.1*d
            return (np.log1p(r['eta'])+.23*np.log1p(r['rms'])+2.2*np.log1p(max(0,r['k_tau']-1))
                +2.5*np.log1p(max(0.,-r['ball'])/tau**2)+1.7*np.log1p(max(0.,r['shared_chord'])))
        a=[val(r) for r in read];return float(max(a)+.25*np.mean(a))
    for li,gam in enumerate(cfg['goal_fractions']):
        if time.monotonic_ns()-start>(cfg['seconds']-cfg['reserve'])*1e9 and li>0:
            # Still evaluate one true terminal load from the last available state.
            if gam!=cfg['goal_fractions'][-1]:continue
        goal=gam*cfg['certified_initial_diameter_upper']*(1+cfg['load_margin'])
        p=W.co[-1];W.trial=gam/cfg['goal_fractions'][-1];left=W.t[-1]
        # Include actual previous stages when forming cross-time chord inequalities.
        ph=sorted(set(W.t[1:]+[left+.5*(W.trial-left),W.trial]))
        level=dict(requested_fraction=gam,actual_requested_rms=goal,predictors=[],attempts=[],accepted_corrections=0)
        doc['levels'].append(level)
        choices=[(a+' #'+str(k)+' '+str(sign),sign*d) for a,k,d,rr in selected for sign in (1,-1)]
        if li and len(W.co)>1:choices.insert(0,('extrapolate the previous actual accepted load',W.co[-1]-W.co[-2]))
        ranked=[]
        for name,d in choices:
            candidate=pay('advance the material load using the full two-handed rigid quotient',
                          lambda d=d:continuation_step(W,p,d,goal))
            if candidate is None:continue
            try:
                one=measures(grids[0],ph,candidate,False)[0]
                if one['min_distinct_node_distance']<=1e-11:continue
                cost=merit([one]);level['predictors'].append(dict(name=name,cost=cost,actual=short(one)))
                ranked.append((cost,name,candidate))
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as error:
                level['predictors'].append(dict(name=name,error=repr(error)))
        if not ranked:
            level['outcome']='no regular trial at requested load';save();continue
        best=None
        for _,name,trial in sorted(ranked,key=lambda z:z[0])[:cfg['shortlist']]:
            try:vals=[measures(g,ph,trial,False)[0] for g in grids]
            except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
            if min(r['min_distinct_node_distance'] for r in vals)<=1e-11:continue
            cost=merit(vals)
            if best is None or cost<best[0]:best=(cost,name,trial,vals)
        if best is None:
            level['outcome']='second grid has no regular proposed path';save();continue
        value,name,q,vals=best;level['chosen_predictor']=name
        for j in range(cfg['fit_iterations']):
            if time.monotonic_ns()-start>(cfg['seconds']-cfg['reserve'])*1e9:break
            rows=[]
            for g in grids:rows+=measures(g,ph,q,True)[1]
            try:d,obs=pay('fixed metric and full round-force correction with the true material-amplitude differential',
                lambda:correction(W,q,grids,rows,goal,cfg))
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as error:
                level['attempts'].append(dict(error=repr(error)));break
            take=False
            for a in cfg['scales']:
                c=pay('restore true O(3) load after spatial correction',lambda:continuation_step(W,p,q+a*d-p,goal))
                if c is None:continue
                try:v=[measures(g,ph,c,False)[0] for g in grids]
                except (ValueError,np.linalg.LinAlgError,FloatingPointError) as error:
                    level['attempts'].append(dict(step=j,scale=a,error=repr(error)));continue
                sc=merit(v);take=bool(sc<value-1.e-8 and min(r['min_distinct_node_distance'] for r in v)>1e-11)
                level['attempts'].append(dict(step=j,scale=a,score=sc,accepted=take,true_grids=[short(r) for r in v],models=obs))
                if take:q=c;value=sc;level['accepted_corrections']+=1;doc['successful_corrections']+=1;break
            if not take:break
        sub=sorted(set(W.t[1:]+[left+(W.trial-left)*v for v in (.125,.29,.5,.71,.875,1.)]))
        try:
            ind=measures(hold,sub,q,False)[0];level['independent']=ind
            bound=pay('all-time metric envelope at each actual independent-grid material on this segment',lambda:segment_grams(W,hold,p,q))
            level['segment_gram']=bound;level['endpoint']=W.quotient(q)[0];level['outcome']='sampled path at requested load'
            W.co.append(q.copy());W.t.append(W.trial)
            print('FREE_LOAD',gam,name,level['accepted_corrections'],short(ind),'all_segment_gram',bound['finite_material_time_upper'],flush=True)
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as error:
            level['outcome']='new independent path could not be measured';level['error']=repr(error)
        save()
    if len(W.co)>1:
        last=W.co[-1];doc['final_eight']=W.quotient(last)[0]
        doc['rational_witnesses']=pay('exact two-handed full finite covariance and first marked-distance variation',
             lambda:{str(c):exact(W,last,W.co[1],c) for c in (True,False)})
        # Re-evaluate the independent entire chronological trajectory in one physical world.
        finaltimes=sorted(set([a+(b-a)*u for a,b in zip(W.t[:-1],W.t[1:]) for u in (.16,.36,.59,.87,1.)]))
        doc['entire_retained_trajectory']=measures(hold,finaltimes,last,False)[0]
        doc['independent_rigid_fits']=pay('independent material point rigid fits throughout the retained path',lambda:hold.registered(last,W.t[1:]))
    save()
    print('FREE_COMPLETE',h,len(W.co)-1,doc['successful_corrections'],W.t[-1],
          short(doc['entire_retained_trajectory']) if 'entire_retained_trajectory' in doc else None,
          doc.get('rational_witnesses'),sum(r[0] for r in costs.values()),doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('config','parent','output'):ap.add_argument('--'+k,type=Path,required=True)
    ns=ap.parse_args();main(json.loads(ns.config.read_text()),ns.parent,ns.output)
