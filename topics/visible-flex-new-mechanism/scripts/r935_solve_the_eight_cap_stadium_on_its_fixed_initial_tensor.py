"""Three-dimensional fields with only two position constraints, measured on either original fixed material."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import HEIGHT,D_UPPER,MATERIAL
from r935_fit_both_coordinate_spheremaps_and_three_dimensional_fields_on_a_fixed_stadium import native,score
from r935_global_upper_and_two_sided_tangent_fits_in_physical_coordinates import methods
from r935_regular_transverse_material_charts_on_both_stadium_poles import archived_pair,FullMesh
from r935_two_moving_material_points_and_eight_curvature_caps import TwoLabels
from r935_eight_wide_curvature_caps_on_the_rounded_stadium import witness_height


def compact(r):return {k:v for k,v in r.items() if k not in ('phases','short_long_partners')}


def weights(rs):
    return max(score(r) for r in rs)+.35*np.mean([score(r) for r in rs])


def extras(parent):
    r=parent['independent'];bad=max(r['phases'],key=lambda a:a['eta']);K=max(r['phases'],key=lambda a:a['k_tau'])
    N=min(r['phases'],key=lambda a:a['minimum_signed_squared_ball'])
    return [bad['gram_point'],K['curvature_point'],*N['ball'][:2],[1.,np.pi],[4.,0.]], [bad['beta'],K['beta'],N['beta']]


def main(cfg,parent,out):
    s=time.monotonic_ns();io_ns=0;costs={};out.mkdir(parents=True,exist_ok=True)
    def io(f):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return f()
        finally:io_ns+=time.monotonic_ns()-t
    def pay(name,f):
        t=time.monotonic_ns()
        try:return f()
        finally:
            c=costs.setdefault(name,[0,0]);c[0]+=1;c[1]+=time.monotonic_ns()-t
    par=io(lambda:json.loads((parent/'summary.json').read_text()));desc=cfg['material_descriptor']
    target=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if target!=cfg['target'] or par['fixed_sha256']!=cfg['archived_target'] or par['accepted_steps']!=0:
        raise ValueError('different marked mother or parent')
    W=pay('construct global material map, both-label interpolation and free whole-shell spaces',lambda:TwoLabels(cfg))
    q=np.zeros(W.dim)
    static=pay('read the actual transverse normal of the retained H48 lower-pole contact',lambda:archived_pair('four wide negative rings'))
    labels,old_ph=extras(par)
    grids=[pay('read true initial material, both witnesses and carried physical labels',lambda spec=spec:FullMesh(W,q,spec,labels)) for spec in cfg['training']]
    hold=pay('reserve independent initial material labels',lambda:FullMesh(W,q,cfg['validation'],[]))
    ph=np.unique(np.r_[np.pi*np.asarray(cfg['training_phases']),old_ph]);ind=np.pi*np.asarray(cfg['independent_phases'])
    doc=dict(identity=cfg['identity'],fixed_sha256=target,fixed_descriptor=desc,previous_input_run=cfg['parent_run'],previous_input_metric=cfg['archived_target'],
             true_old_pole_pair=static,parent_actual=compact(par['independent']),parent_costs=par['costs'],seeds=[],
             accepted_steps=0,history=[],continuous_qualification=False,qualified=False)
    def cp():
        outer='numerical setup, weighted selection, and remaining solver operations'
        costs[outer]=[1,max(0,time.monotonic_ns()-s-io_ns-sum(v[1] for k,v in costs.items() if k!=outer))]
        doc.update(controls=q.tolist(),sphere_parameters=W.opt,costs=costs,exclusive_ns=sum(v[1] for v in costs.values()))
        def w():
            tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(out/'summary.json')
        io(w)
    cache={}
    def read(g,b,x,J=False):
        key=(id(g),tuple(b),W.opt,x.tobytes(),J)
        if key not in cache:
            if len(cache)>=40:cache.clear()
            cache[key]=pay('true transported marked sphere, three Gram entries, signed curvatures, physical two-order balls and shared chords',
                           lambda:g.residuals(x,b,J,cfg['rows']))
        return cache[key]
    best=None
    for opt in cfg['sphere_maps']:
        W.opt=tuple(opt)
        try:r=[read(g,ph,q)[0] for g in grids]
        except (ValueError,np.linalg.LinAlgError,FloatingPointError) as ex:
            doc['seeds'].append(dict(opt=opt,error=repr(ex)));continue
        val=weights(r);doc['seeds'].append(dict(opt=opt,score=val,work=[compact(a) for a in r]))
        if best is None or val<best[0]:best=(val,W.opt)
    if best is None:raise ValueError('all released two-label seeds failed')
    W.opt=best[1];doc['opening_independent']=read(hold,ind,q)[0];cp()
    print('TWO_LABEL_OPEN',target,W.opt,compact(doc['opening_independent']),static,flush=True)
    for epoch in range(cfg['iterations']):
        if (time.monotonic_ns()-s)/1e9>cfg['seconds']-cfg['reserve']:break
        old=[read(g,ph,q,True) for g in grids]
        dirs,model=pay('finite tangent targets, curvature and polar-normal derivatives on only two pinned points',
                        lambda:methods(q,W,grids,ph,old,epoch,cfg))
        def descent():
            rr=[]
            for r,rows in old:
                metric=max((a for a in rows if a[0]=='metric'),key=lambda a:a[1])
                rr.append(metric[2]*W.scales/(1+r['eta']))
            rr=np.stack(rr);weight=.5
            diff=rr[0]-rr[1]
            if diff@diff>1e-24:weight=np.clip(-(diff@rr[1])/(diff@diff),0.,1.)
            d=-(weight*rr[0]+(1-weight)*rr[1])
            return W.scales*d/max(1e-10,np.max(abs(d)),abs(d).sum()/cfg['step_norm'])
        dirs.append(('two true full metric peaks at the released labels',pay('common finite-peak steepest direction',descent)))
        base=weights([r for r,_ in old]);rec=dict(base=[compact(r) for r,_ in old],model=model,trials=[])
        doc['history'].append(rec);accepted=False
        for name,d in dirs:
            for t in cfg['scales']:
                if abs(t*d).max()<1e-11:continue
                trial=q+t*d
                try:obs=[read(g,ph,trial)[0] for g in grids]
                except (ValueError,np.linalg.LinAlgError,FloatingPointError) as ex:
                    rec['trials'].append(dict(method=name,scale=t,error=repr(ex)));continue
                val=weights(obs)
                accepted=bool(val<base-1e-8 and all(r['min_distinct_node_distance']>1e-11 for r in obs))
                rec['trials'].append(dict(method=name,scale=t,score=val,work=[compact(r) for r in obs],accepted=accepted))
                if accepted:
                    q=trial;doc['accepted_steps']+=1;rec['controls']=q.tolist();break
            if accepted:break
        cp();print('TWO_LABEL_STEP',epoch,accepted,rec['base'],flush=True)
        if not accepted:break
    end=read(hold,ind,q)[0];doc['independent']=end
    def probes():
        out=[]
        for t in ind:
            Y=W.six(np.array([1.,4.]),np.array([np.pi,0.]),t,q)[:,0]
            Hb=witness_height(t);want=np.array([[2*(np.cos(t)-1),-2*np.sin(t),Hb],[0.,0.,-Hb]])
            out.append(dict(beta=t,actual=Y.tolist(),both_label_residual=float(abs(Y-want).max())))
        return out
    doc['two_labels']=pay('measure the two actual material labels at every independent phase',probes)
    doc['registration']=pay('register the actual material in both O(3) branches',lambda:hold.registered(q,ind[::2]))
    doc['largest_ray_residual']=W.max_root_error;cp()
    bad=max(end['phases'],key=lambda r:r['eta']);curve=max(end['phases'],key=lambda r:r['k_tau']);ball=min(end['phases'],key=lambda r:r['minimum_signed_squared_ball'])
    print('TWO_LABEL_FINAL',target,W.opt,doc['accepted_steps'],sum(v[0] for v in costs.values()),doc['exclusive_ns'],compact(end),
          'gram',bad,'curvature',curve['beta'],curve['curvature_point'],'ball',ball['beta'],ball['ball'],'old pair',static,flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('config','parent','output'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();main(json.loads(a.config.read_text()),a.parent,a.output)
