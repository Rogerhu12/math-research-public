"""Public R934 spatial solver. Keep the metric fixed while enlarging the physical correction space."""
import argparse
from collections import Counter,OrderedDict
from fractions import Fraction as Q
import hashlib
import json
import os
from pathlib import Path
from time import monotonic,monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Pause,aid,raw,put,sha
from r932_released_two_hard_ports_and_whole_geometry import labels
from r932_two_cauchy_routes_full_port_columns_and_angular_metric import Reader
from r934_fixed_orbit_cartesian_gram_and_closed_phases import (
    IDENT,metadata,model,check_direction,correction,closed,sampling,tolerances)
from r934_harmonic_guide_and_exact_gram_line_search import harmonic_step,polynomial_search
from r934_current_ordered_ball_partners_and_curvature_columns import guarded_step
from r934_continuous_same_target_and_closed_geometry import cover


def weight(x):
    if isinstance(x,np.ndarray):return x.nbytes
    if isinstance(x,dict):return 128+sum(weight(v) for v in x.values())
    if isinstance(x,(list,tuple)):return 64+sum(weight(v) for v in x)
    return 64


class Budget:
    """Bounded within-run reuse. Only materially useful continuation state is exported."""
    def __init__(self,limit,cache_mib):
        self.end=monotonic()+limit;self.limit=cache_mib*1024**2;self.cache=OrderedDict();self.size=0
        self.calls=Counter();self.hits=Counter();self.exclusive_ns=Counter();self.partial_ns=Counter()
        self.stack=[];self.next=None
    def unit(self,kind,key,compute):
        token=sha(raw([kind,key]));begin=monotonic_ns()
        try:
            if token in self.cache:
                w,v=self.cache.pop(token);self.cache[token]=(w,v);self.hits[kind]+=1;return v
            if monotonic()>=self.end:self.next=[kind,key];raise Pause
            start=monotonic_ns();self.stack.append(0)
            try:result=compute()
            except Pause:
                self.partial_ns[kind]+=max(0,monotonic_ns()-start-self.stack[-1]);raise
            finally:sub=self.stack.pop()
            self.exclusive_ns[kind]+=max(0,monotonic_ns()-start-sub);self.calls[kind]+=1
            w=weight(result)
            if w<=self.limit:
                while self.cache and self.size+w>self.limit:
                    self.size-=self.cache.popitem(last=False)[1][0]
                self.cache[token]=(w,result);self.size+=w
            return result
        finally:
            if self.stack:self.stack[-1]+=monotonic_ns()-begin


def geo(z):
    return (max(0.,-z['minimum_ball_squared']),max(0.,z['peak_k_tau']-1.),
            max(0.,.3*z['finite_D']-z['finite_held']),max(0.,.3*z['diameter_upper']-z['held_lower']),
            max(0.,.2*z['diameter_upper']-.610))


def better(left,right):
    for a,b in zip(left,right,strict=True):
        if any(x>max(1.e-11,y*(1.+1.e-4)) for x,y in zip(geo(a),geo(b),strict=True)):return False
        if a['all_sampled_times_against_frozen_metric']>=b['all_sampled_times_against_frozen_metric']:return False
        if a['largest_time_rms_against_frozen_metric']>=b['largest_time_rms_against_frozen_metric']:return False
    return True


def write_mesh(root,reader,q,obs,level):
    # The lower waist uses the same ring as the upper half. Each true stationary triangulation
    # starts with the real .305 rim, shared here by index with the adjacent annulus.
    from r932_common_closed_phase_flow_and_visible_stationary_caps import wings,free_six,rotate,REFLECT
    from r926_stationary_nonaxisymmetric_cap_and_both_normal_partners import cartesian,disk_mesh
    p=next(sampling(reader))[3][:-1];m=len(p);n=max(4,reader.order+3)
    nodes=sorted({float(x) for patch,t,_,_ in sampling(reader) for x in t})
    for idx,beta in enumerate(obs['phase_angles']):
        G,W=wings(p,n,beta,q[:3]);tt,pp=np.meshgrid(nodes,p+beta,indexing='ij')
        S=rotate(free_six(reader.labels,q,tt,pp),beta)
        rings=np.concatenate([G[:,:,0,:],S[:,:,0,:],W[:,:,0,:]])
        rows=list(rings.reshape(-1,3));top=np.arange(rings.shape[0]*m).reshape(-1,m)
        low=[top[0]]
        for ring in rings[1:]:
            j=len(rows);low.append(np.arange(j,j+m));rows.extend(ring*np.array([1.,1.,-1.]))
        faces=[]
        for sign,grid in ((1,list(top)),(-1,low)):
            xy,fc=disk_mesh(p,sign,max(12,len(p)));j=len(rows);rows.extend(xy);grid.append(np.arange(j,j+m))
            for a,b in zip(grid[:-1],grid[1:],strict=True):
                for k in range(m):
                    l=(k+1)%m
                    f1=(a[k],a[l],b[k]);f2=(a[l],b[l],b[k])
                    faces.extend((f1,f2) if sign==1 else (f1[::-1],f2[::-1]))
            faces.extend(j+fc)
        path=root/f'level-{level}-phase-{idx}.ply'
        with path.open('w') as f:
            f.write(f'ply\nformat ascii 1.0\nelement vertex {len(rows)}\nproperty double x\nproperty double y\nproperty double z\nelement face {len(faces)}\nproperty list uchar int vertex_indices\nend_header\n')
            for v in rows:f.write(' '.join(format(x,'.17g') for x in v)+'\n')
            for face in faces:f.write('3 '+' '.join(str(int(i)) for i in face)+'\n')
        if path.stat().st_size>=5_000_000:
            path.unlink()
            raise ValueError('display triangulation exceeds requested size; use coarser material visualization grid')


def run(config,root,st,book,cert):
    f=st['frozen'];out=root/'current.json'
    def save():put(out,st)
    for n in range(st['level'],len(config['levels'])):
        policy=config['levels'][n];labs=labels(*policy['modes'])
        if st.get('active')!=n:
            old=dict(zip(map(tuple,st['labels']),st['q'],strict=True))
            v=np.array([old.get(tuple(l),0.) for l in labs])
            st.update(active=n,iteration=0,q=v.tolist(),labels=list(map(list,labs)))
            save()
        q=np.array(st['q']);grids=[Reader(book,labs,*policy['work'],False),Reader(book,labs,*policy['ind'],True)]
        tol=Q(policy['tol']);record=st['results'].setdefault(str(n),dict(operators=[],actual_trials=[],accepted=[]))
        for it in range(st['iteration'],policy['iterations']+1):
            base=[closed(r,f,q,policy['phases'])['summary'] for r in grids]
            record['current']=base;record['coordinates']=q.tolist();save()
            if all(v['all_sampled_times_against_frozen_metric']<=float(tol) and max(geo(v))<=1e-11 for v in base):
                proof=record.setdefault('continuous',{})
                cover(book,proof,f,labs[3:],q[3:],tol,config['proof'],cert,save)
                record['finite_threshold_verified']=True
                if proof['full_fixed_target_all_time_gram'] and proof['complete_closed_geometry']['whole_domain_and_all_time_certificate']:
                    record['full_threshold_verified']=True
                    if float(tol)<=1e-6:
                        display=Reader(book,labs,2,17,False)
                        whole=closed(display,f,q,5)
                        write_mesh(root,display,q,whole,n)
                break
            if it>=policy['iterations']:break
            models=[model(r,f,q) for r in grids]
            tests=[]
            for r,m in zip(grids,models,strict=True):
                for seed in config['seeds']:
                    test=check_direction(r,f,q,m,seed,config['fd'])
                    tests.append(dict(seed=seed,reader=r.key(q),analytic=test['assembled'],checks=test['checks']))
            good=all(v['analytic']<config['check_tol'] and any(
                      row['centered']<config['check_tol'] and
                      max(row['minus_polynomial'],row['plus_polynomial'])<config['poly_tol']
                      for row in v['checks']) for v in tests)
            record['operators'].append(dict(it=it,q=aid(q),columns=len(q)-3,
                    spectra=[m['s'].tolist() for m in models],tests=tests,passed=good));save()
            if not good:break
            accepted=False
            for kind in config['directions']:
                try:
                    if kind=='harmonic':
                        h=harmonic_step(grids,f,q,models,policy['width'],policy['harmonics'])
                        d=h['direction'];extra=h['harmonic_reference']
                    elif kind=='active_geometry':
                        d=guarded_step(grids,f,q,models,policy['width'],policy['phases']);extra=None
                    else:
                        d=correction(grids,f,q,models,policy['width'],kind);extra=None
                    proposals=polynomial_search(grids,f,q,d)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    record['actual_trials'].append(dict(it=it,kind=kind,error=str(exc),accepted=False));save();continue
                for row in proposals[:config['max_replays']]:
                    v=q+row['step']*d
                    try:
                        after=[closed(r,f,v,policy['phases'])['summary'] for r in grids]
                        accept=better(after,base)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        after=dict(error=str(exc));accept=False
                    item=dict(it=it,kind=kind,quadratic=row,harmonic_reference=extra,
                              proposed_q=v.tolist(),two_real_grids=after,accepted=accept)
                    record['actual_trials'].append(item);save()
                    if accept:
                        q=v;st['q']=q.tolist();st['iteration']=it+1
                        record['accepted'].append(len(record['actual_trials'])-1);save()
                        accepted=True;break
                if accepted:break
            if not accepted:break
        record['threshold']=str(tol);record['frozen_target_sha256']=sha(raw(f))
        st.update(active=None,level=n+1);save()
    st['complete']=True
    # The distinct increasingly rich spaces are physical. No monotonic continuum claim is made
    # from a stricter upper threshold alone or from merely resampling the same coordinates.
    st['all_continuous_thresholds_verified']=all(st['results'][str(i)].get('full_threshold_verified',False)
                                                 for i in range(len(config['levels'])))
    previous=None;lower=True;changed=True;key0=None
    for i in range(len(config['levels'])):
        rec=st['results'][str(i)]
        measured=max(z['all_sampled_times_against_frozen_metric'] for z in rec['current'])
        active=labels(*config['levels'][i]['modes'])
        key=[(lab,float(value)) for lab,value in zip(active,rec['coordinates'],strict=True) if value!=0.]
        if previous is not None:lower=lower and measured<previous;changed=changed and key!=key0
        previous=measured;key0=key
    st['successive_measured_metric_errors_strictly_decreased']=bool(lower)
    st['successive_spatial_approximants_distinct']=bool(changed)
    st['fixed_material_convergence_observed_through_final_tolerance']=bool(
        lower and changed and st['all_continuous_thresholds_verified'] and previous<=float(Q(config['levels'][-1]['tol'])))
    save()


def main():
    parser=argparse.ArgumentParser();parser.add_argument('parameters',type=Path);parser.add_argument('output',type=Path)
    parser.add_argument('--resume',type=Path);a=parser.parse_args()
    cfg=json.loads(a.parameters.read_bytes());root=a.output;root.mkdir(exist_ok=True,parents=True)
    public=Path(cfg['original_geometry_path']).read_bytes()
    if sha(public)!=cfg['original_geometry_sha256']:raise ValueError('different R932 public geometry certificate')
    original=json.loads(public)
    if original['ordered_pairs']!=676 or original.get('error') or not original['complete']:raise ValueError('uncertified seed')
    cert=dict(selected=original['selected'],original_input=original['identity'])
    q0=np.zeros(3);from r932_released_two_hard_ports_and_whole_geometry import PORTS
    f=metadata(list(PORTS),q0,cfg['meridian_excess'],cfg['angular_count'])
    identity=sha(raw([IDENT,cfg,f]))
    st=json.loads(a.resume.read_bytes()) if a.resume else dict(identity=identity,frozen=f,labels=list(map(list,PORTS)),
                q=q0.tolist(),level=0,active=None,iteration=0,results={},complete=False)
    if st['identity']!=identity or st['frozen']!=f:raise ValueError('a continuation must keep the same material and limits')
    book=Budget(cfg['seconds'],cfg['cache_mib']);error=None
    try:run(cfg,root,st,book,cert)
    except Pause:pass
    except Exception as exc:error=type(exc).__name__+': '+str(exc);raise
    finally:
        put(root/'current.json',st)
        if (root/'current.json').is_file():
            digest=sha((root/'current.json').read_bytes())
            report=dict(run=os.environ.get('GITHUB_RUN_ID'),commit=os.environ.get('GITHUB_SHA'),
                      identity=identity,frozen_metric_sha256=sha(raw(f)),current_sha256=digest,completed_levels=st['level'],
                      complete=st['complete'],true_next=book.next,error=error,operations=book.calls,
                      cache_hits=book.hits,exclusive_scientific_ns=book.exclusive_ns,partial_ns=book.partial_ns)
            put(root/'run.json',report);print(json.dumps(report,separators=(',',':')),flush=True)


if __name__=='__main__':main()
