"""Recover the actual pre-graph provenance of three unmoved rolling point sets."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import inspect
import json
import sys
import time
import numpy as np
import r940_restore_the_full_source_strength_and_positive_contact_similarities_on_the_complete_spindle_movie as early
import r940_bound_the_complete_polar_of_the_four_spindle_point_sets_and_certify_which_upstream_graphs_vanish_on_their_coordinate_balls as exact


def make_nodes(M):
    chain=[]
    obj=M
    while obj is not None and not any(obj is other for other in chain) and hasattr(obj,'eval'):
        chain.append(obj)
        obj=getattr(obj,'parent',None)
    return chain


def argument_arrays(args,kwargs,n):
    ans={}
    for key,val in [(str(i),v) for i,v in enumerate(args)]+list(kwargs.items()):
        if isinstance(val,(list,tuple,np.ndarray)):
            a=np.asarray(val)
            if a.shape in ((n,),(n,2)) and a.dtype.kind in 'fi':ans[key]=a.copy()
    return ans


def geometry_dict(d,n):
    if not isinstance(d,dict) or np.shape(d.get('X'))!=(n,3):return None
    row={k:np.asarray(d[k]).copy() for k in ('X','N','K','T','frame','acc') if k in d}
    return row if np.isfinite(row['X']).all() else None


def trace_material(M,t,q):
    chain=make_nodes(M)
    registered={};original=[];n=len(q)
    for i,node in enumerate(chain):
        own=node.__dict__.get('eval');old=node.eval
        def wrap(*args,_old=old,_i=i,**kw):
            args_used=argument_arrays(args,kw,n)
            f=_old(*args,**kw)
            row=geometry_dict(f,n)
            if row is not None:
                row.update({f'input_{k}':v for k,v in args_used.items()})
                registered[_i]=row
            return f
        node.eval=wrap;original.append((node,own))
    # Recover additional exact source charts requested internally by the last
    # nested geometry. These arguments are inspection data, never an enclosure.
    ancillary={};seen=set(map(id,chain));queue=[(f'parent_{i}',node) for i,node in enumerate(chain)]
    nested=['initial','s','st','motion','world','source','body','w','native','shoulder','reference','core','p','surface','base','lower','upper','sh','c','profile']
    depth=0
    for _ in range(8):
        future=[]
        for path,node in queue:
            for key in nested:
                item=getattr(node,key,None)
                if item is None or id(item) in seen or not hasattr(item,'__dict__') or not type(item).__module__.startswith('r9'):continue
                seen.add(id(item))
                future.append((path+'.'+key,item))
        for path,node in future:
            for name in ('eval','raw','support','section','radius','normal_chart','physical'):
                old=getattr(node,name,None)
                if not inspect.ismethod(old):continue
                key=path+'.'+name;own=node.__dict__.get(name)
                def extra(*args,_old=old,_key=key,**kw):
                    data=argument_arrays(args,kw,n)
                    f=_old(*args,**kw)
                    if data:
                        row=geometry_dict(f,n)
                        if row is None:
                            row={}
                            if isinstance(f,(list,tuple)):
                                for b,val in enumerate(f):
                                    try:a=np.asarray(val)
                                    except (TypeError,ValueError):continue
                                    if a.shape in ((n,),(n,2),(n,3)) and a.dtype.kind in 'fi':
                                        row[f'output_{b}']=a.copy()
                        if row:
                            row.update({f'input_{k}':v for k,v in data.items()})
                            ancillary[_key]=row
                    return f
                setattr(node,name,extra);original.append((node,own,name))
        queue=future
        if not queue:break
    try:
        f=M.eval(t,q[:,0],q[:,1],True)
        final=geometry_dict(f,n)
    finally:
        for spec in reversed(original):
            node,own=spec[:2];name=spec[2] if len(spec)==3 else 'eval'
            if own is None:delattr(node,name)
            else:setattr(node,name,own)
    return chain,registered,ancillary,final


def upper(point):
    a=np.array([float.fromhex(v) for v in point['position']])
    if point['reflected']:a[2]*=-1
    return a


def read_site(src,j):
    srcfile=src/f'exact-normal-polars-and-rigorous-suffix-support-identities-{j}.json'
    cases=[v for v in json.loads(srcfile.read_text()) if not any(v['possible_later_maps_per_point'])]
    assert len(cases)==(2 if j==3 else 1)
    q=[];points=[];masks=[]
    for item in cases:
        idx=[]
        for p in item['source_and_targets']:
            key=tuple(float.fromhex(x) for x in p['material'])
            if key not in q:q.append(key);points.append(upper(p))
            elif np.linalg.norm(points[q.index(key)]-upper(p))>1e-13:raise ArithmeticError('A shared material point has distinct positions')
            idx.append(q.index(key))
        masks.append(np.array(idx,int))
    return cases,np.asarray(q),np.asarray(points),masks


def exact_stage(P,cases,masks):
    values=[]
    for c,ids in zip(cases,masks,strict=True):
        pos=P[ids].copy()
        for i,ref in enumerate(c['source_and_targets']):
            if ref['reflected']:pos[i,2]*=-1
        pp=[exact.rational(x) for x in pos]
        dirs=[exact.sub(x,pp[0]) for x in pp[1:]]
        lengths=[exact.sqrt_up(exact.dot(d,d)) for d in dirs]
        r=Q(1779,5000)
        result={}
        for δ in (Q(c['shared_source']['certified']),Q()):
            val,details=exact.polar(dirs,lengths,r,δ,True)
            result[str(δ)]=dict(farthest_squared=str(val),enclosed=bool(val<1),farthest_approx=float(val),normal=details['farthest'])
        values.append(dict(source=c['source'],positive_error_exclusion=next(iter(result.values()))['enclosed'],
                           zero_error_exclusion=result['0']['enclosed'],checks=result))
    return values


def evaluate(j,M,src,out):
    cases,uv,P,masks=read_site(src,j)
    t=M.ts[j];chain,trace,aux,final=trace_material(M,t,uv)
    distances=np.linalg.norm(final['X']-P,axis=1)
    if max(distances)>2e-9:raise ArithmeticError(('The measured late-identity witnesses disagree with the specified earlier parent',j,distances))
    arrays=dict(material=uv,archived_upper=P)
    for key,dat in final.items():arrays['original_'+key]=dat
    rows=[];memo={};nearest=None
    for i,node in reversed(list(enumerate(chain))):
        if i not in trace:continue
        dat=trace[i]
        for k,v in dat.items():arrays[f'level_{i}_{k}']=v
        here=dat['X'];key=sha256(here.tobytes()).hexdigest()
        if key not in memo:memo[key]=exact_stage(here,cases,masks)
        change=None if nearest is None else np.max(np.linalg.norm(here-nearest,axis=1))
        rows.append(dict(depth=i,module=type(node).__module__,exact_polar=memo[key],position_hash=key,
                         max_position_change=None if change is None else float(change)))
        nearest=here
    auxnames=[]
    for i,(name,values) in enumerate(sorted(aux.items())):
        auxnames.append(name)
        for k,v in values.items():arrays[f'inner_{i}_{k}']=v
    compact=[]
    for k,c in enumerate(cases):
        passes=[row for row in rows if row['exact_polar'][k]['positive_error_exclusion']]
        onset=[];last=None
        for row in rows:
            val=row['exact_polar'][k]['positive_error_exclusion']
            if last!=val:
                onset.append(dict(depth=row['depth'],module=row['module'],value=val))
                last=val
        compact.append(dict(source=c['source'],points=len(masks[k]),tolerance=c['shared_source']['certified'],
                            measured_prefixes=len(passes),switches=onset))
    fields=out/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz'
    np.savez_compressed(fields,**arrays)
    report=dict(index=j,time=float(t),original_source_evaluations=1,unique_original_material_points=len(uv),
                maximum_original_coordinate_difference=float(max(distances)),tracked_parent_modules=[type(a).__module__ for a in chain],
                source_charts=auxnames,distinct_position_sets=len(memo),prefixes=rows,sites=compact)
    (out/f'upstream-position-obstruction-ancestry-and-material-chart-definitions-{j}.json').write_text(json.dumps(report,allow_nan=False))
    print('REGISTERED_UNMOVED_POINT_ANCESTRY',json.dumps({k:report[k] for k in ('index','unique_original_material_points','maximum_original_coordinate_difference','distinct_position_sets','sites')}),flush=True)
    print('REGISTERED_UNMOVED_CHARTS',j,json.dumps(auxnames),flush=True)
    return report


def main(cfg,src,out):
    tic=time.perf_counter();pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=early.Movie(pc,src);rows=[]
    for j in cfg['anchors']:
        obj=evaluate(j,M,src,out);rows.append({k:obj[k] for k in ('index','unique_original_material_points','maximum_original_coordinate_difference','distinct_position_sets','sites')})
        (out/'summary.json').write_text(json.dumps(dict(anchors=rows,seconds=time.perf_counter()-tic),allow_nan=False))

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
