"""Reopen all eighteen measured loads, each with unchanged material, time interval and binary first two jets."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path as File
from time import monotonic_ns

import numpy as np
from r935_material_and_time_newton_products_on_a_signed_octic_ray import Path,direction,gram_time_hull
from r935_load_each_certified_mixed_ray_from_its_own_metric_initial_octic import sparse_end
from r935_the_complete_two_legged_binary_octic_for_the_simultaneous_meridians import Geometry
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import read
from r935_directed_endpoints_of_the_two_affine_reproducing_spherical_paths import both_ends
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native


def run(cfg,old,out,part):
    start=monotonic_ns();excluded=0;cost={}
    doc=dict(identity=cfg['identity'],part=part,states=[],qualified=False)
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def pay(tag,fn):
        t=monotonic_ns();ex=excluded
        try:return fn()
        finally:
            r=cost.setdefault(tag,[0,0]);r[0]+=1;r[1]+=monotonic_ns()-t-(excluded-ex)
    def save():
        ns=monotonic_ns()-start-excluded
        doc.update(exclusive_science_ns=ns,costs={**cost,'other current work':[1,ns-sum(r[1] for r in cost.values())]})
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
            p.replace(out/'summary.json')
        io(write)
    def log(*v):io(lambda:print(*v,flush=True))
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    try:
        ray=old['ray'];pin=cfg['rays'][ray]
        if (old['identity']!=cfg['parent_identity'] or old['static']!=cfg['static']
                or old['frozen_binary_metric']!=pin['metric'] or old['exclusive_science_ns']!=pin['fee']
                or sum(r[1] for r in old['costs'].values())!=pin['fee']
                or [r['accepted'] for r in old['rungs']]!=pin['updates']
                or any(r['status']!='returned' for r in old['rungs'])):
            raise ValueError('different physical source, complete controls, or cost')
        D=Q(old['diameter_upper']);opt=cfg['physical'];parent_modes=list(map(tuple,old['modes']))
        model=old['model'];V=old['first'];W=old['second'];axis=old['descriptor']['axis']
        moment=old['binary_centered_third_moment']
        doc.update(ray=ray,source=pin,static=cfg['static'],metric=pin['metric'],initial_D=str(D),
                   parent_moment=moment,model=model,axis=axis,first=V,second=W,original_modes=parent_modes)
        log('RESTORED_TRUE_OCTIC_MOMENT',ray,moment)
        save()
        for ix in cfg['parts'][part]:
            source=old['rungs'][ix]
            base=np.asarray(source['base']);free=np.asarray(source['free'])
            strict=Q(source['endpoint']['lower_ratio'])>=Q(3,10)
            st=dict(rung=ix,ell=source['ell'],target=source['displacement'],initial_base=base,initial_free=free,
                    parent_return=source['held']['metrics'],parent_initial=source['physical_initial']['eta'],
                    parent_time_hull=source['time_hull'],parent_endpoint=source['endpoint'],
                    short_load_image=source['short_load_image_witness'],must_keep_directed_macro=strict,levels=[])
            doc['states'].append(st);save()
            fields=[];modes=parent_modes.copy();alpha=0;known=source['endpoint']
            try:
                for level,spec in enumerate(cfg['levels']):
                    modes=list(dict.fromkeys([*modes,*[(j,k,t) for j in range(spec['radial']) for k in range(spec['angular']+1)
                                                     for t in range(1+int(k>0))]]))
                    geo=Geometry(model,V,W,axis,modes)
                    path=Path(geo,base,free,len(parent_modes),alpha)
                    train,held=[pay('new independent space grid and enlarged physical direction dictionary',
                                    lambda rule=rule:path.chart(rule)) for rule in (spec['train'],spec['held'])]
                    train_t=np.linspace(0,1,spec['train_times']).tolist()
                    held_t=np.linspace(0,1,2*spec['held_times']-1).tolist()
                    degree=spec['time_degree'];count=len(modes)
                    rec=dict(level=level,spatial_modes=modes,time_degree=degree,trials=[],accepted=0)
                    st['levels'].append(rec)
                    def obs(grid,y,loads):
                        return read(grid,None,y,None,loads,opt,whole=D,piece=path.piece)
                    def metrics(o):
                        return [float(v) for v in o['metrics']]
                    def merit(o):
                        e,k,g,m=metrics(o)
                        if part=='small':return np.log1p(e)+.12*np.mean([np.log1p(r['rms']) for r in o['phases']])
                        return np.log1p(e)+.75*np.log1p(max(0,k-1))+2.5*max(0,-g)+3*max(0,.3-m)
                    def cert(y):
                        A=sparse_end(geo,[np.zeros(1+6*path.width)],0)
                        B=sparse_end(geo,path.ends(y),1)
                        c,d=held[:2]
                        v=both_ends(A,B,path.at(c,1.,y),path.at(d,1.,y),opt)
                        initial=Q(v['diameter_upper']);bound=min(initial,D)
                        v.update(diameter_upper=str(bound),lower_ratio=str(Q(v['lower_ratio'])*initial/bound),
                                 image_gap=str(max(Q(0),(Q(v['terminal_chord_lower'])-bound)/2)))
                        return v
                    current=pay('new grid and existing true trajectory at this unchanged finite load',lambda:obs(train,fields,train_t))
                    score=merit(current);initial=metrics(current);rec['starting']=initial
                    if level==0 and part=='large':
                        best_alpha=0;chosen=None
                        for a in cfg['saturation']:
                            path.alpha=a;row=dict(saturation=a);rec['trials'].append(row)
                            try:
                                v=pay('higher-power saturation on the full original motion',lambda:obs(train,fields,train_t))
                                val=merit(v);row.update(metrics=metrics(v),score=val)
                                if val>=score or (strict and metrics(v)[3]<.29):continue
                                if strict:
                                    endpoint=pay('directed new material witness on the actual saturation trial',lambda:cert(fields))
                                    row['endpoint']=endpoint
                                    if Q(endpoint['lower_ratio'])<Q(3,10):continue
                                score=val;best_alpha=a;chosen=v
                                if strict:known=endpoint
                            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:row['error']=repr(ex)
                        alpha=best_alpha;path.alpha=alpha
                        if chosen is not None:current=chosen
                    rec['alpha']=alpha;rec['after_saturation']=metrics(current);save()
                    active=dict(degree=degree,coeff=np.zeros((degree-2,count,3)))
                    fields.append(active)
                    for it in range(spec['steps']):
                        delta,info=pay('matrix-free full three-Gram coupled spatial and time correction',
                            lambda:direction(path,train[1],fields,degree,train_t[1:],spec))
                        trust=spec['small_trust'] if part=='small' else spec['large_trust']
                        delta*=min(1.,trust/max(1.e-16,float(np.max(abs(delta)))))
                        previous=active['coeff'].copy();best=None
                        for gain in cfg['scales']:
                            active['coeff']=previous+gain*delta
                            row=dict(iteration=it,gain=gain,newton=info);rec['trials'].append(row)
                            try:
                                data=pay('actual nonlinear output on the fixed physical interval',lambda:obs(train,fields,train_t))
                                mm=metrics(data);val=merit(data);row.update(metrics=mm,score=val)
                                if val>=score:continue
                                if part=='small' and (mm[3]<.94*initial[3] or mm[1]>max(1.,initial[1])
                                                     or mm[2]<min(0.,initial[2])-1.e-10):continue
                                if strict:
                                    if mm[3]<.29:continue
                                    v=pay('complete registered endpoints before accepting a strict macro correction',lambda:cert(fields))
                                    row['endpoint']=v
                                    if Q(v['lower_ratio'])<Q(3,10):continue
                                best=(active['coeff'].copy(),row,data);score=val
                            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:row['error']=repr(ex)
                        if best:
                            coef,row,current=best;active['coeff']=coef;row['accepted']=True;rec['accepted']+=1
                            if strict:known=row['endpoint']
                        else:active['coeff']=previous
                        rec['coefficients']=active['coeff'];save()
                    new=pay('larger and independently shifted held grid over all newly added load samples',
                            lambda:obs(held,fields,held_t))
                    hull=pay('whole native-time rational Gram hull on all held material positions',
                             lambda:gram_time_hull(path,held[1],fields,opt['time_splits']))
                    end=pay('fresh exact endpoint rows after this fixed-load refinement',lambda:cert(fields))
                    if strict:
                        # Initial X is common, and every accepted change of a macro endpoint obtained its own known certificate.
                        d=min(Q(known['diameter_upper']),Q(end['diameter_upper']))
                        mat=max(Q(known['diameter_upper'])*Q(known['lower_ratio']),Q(end['diameter_upper'])*Q(end['lower_ratio']))
                        end.update(diameter_upper=str(d),lower_ratio=str(mat/d),
                                   image_gap=str(max(Q(known['image_gap']),Q(end['image_gap']))),
                                   includes_previous_bound_on_same_endpoint=True)
                    known=end;strict=strict or Q(end['lower_ratio'])>=Q(3,10)
                    rec.update(status='returned',held=new,endpoint=end,temporal_hull=hull,coefficients=active['coeff'],
                               image_positive=bool(st['short_load_image'] or Q(end['image_gap'])>0))
                    save();log('TRUE_OCTIC_FIXED_LOAD_REFINEMENT',ray,ix,level,alpha,rec['accepted'],metrics(new),
                               hull['absolute_relative_eigenvalue_upper'],end['lower_ratio'],end['image_gap'],rec['image_positive'])
                    del train,held
                st['status']='all levels returned'
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                st.update(status='completed levels retained; remaining geometry unresolved',error=repr(ex))
                log('FIXED_LOAD_STOP',ray,ix,repr(ex))
            save()
        doc['status']='all assigned original loads visited'
    except Exception as ex:
        doc.update(status='interrupted with earlier corrections retained',error=repr(ex));raise
    finally:
        save();log('FIXED_TRUE_OCTIC_LADDER_EXCLUSIVE_NS',doc['exclusive_science_ns'])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','parent','out'):p.add_argument('--'+k,type=File,required=True)
    p.add_argument('--part',choices=('small','large'),required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),json.loads(a.parent.read_text()),a.out,a.part)
