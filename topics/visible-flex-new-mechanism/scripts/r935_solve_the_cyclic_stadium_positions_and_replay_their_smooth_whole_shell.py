"""Use a cyclic surface solve with a free intermediate cap translation, then replay its actual smooth space-time positions."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r935_material_stadium_between_two_displaced_parallel_planar_ports import MovingSlab,HEIGHT,D_UPPER,MATERIAL,MARKS
from r935_actual_time_dependent_geometry_on_the_rounded_stadium_sphere import Mesh
from r935_cyclic_triangular_arap_with_two_rigid_material_caps import CyclicAnnulus
from r935_smooth_periodic_fields_from_the_complete_triangle_cycle import fit,Full


def native(o):
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    raise TypeError(type(o).__name__)


def directions(q,world,obs,epoch,cfg):
    names=('metric','curvature','ball','chord');rows=[r for batch in obs for r in batch]
    ix=np.array([names.index(a[0]) for a in rows]);v=np.array([a[1] for a in rows]);J=np.stack([a[2] for a in rows])
    freq=np.tile(np.r_[0,np.repeat(np.arange(1,world.m+1),2)],world.cfg['radial'])
    scale=np.r_[.19,np.tile(np.repeat(cfg['xyz_trust']/(1+.24*freq),3),len(world.temporal)),np.full(len(world.fields),cfg['global_trust'])]
    if epoch%2==0:w=np.array([2.2,1.4,3.5,1.2])
    else:w=np.array([1.4,2.1,5.,1.6])
    n=len(q);I=np.eye(n);Z=J*scale
    A=np.block([[Z,-np.eye(4)[ix],np.zeros((len(ix),n))],[I,np.zeros((n,4)),-I],
                [-I,np.zeros((n,4)),-I],[np.zeros((1,n+4)),np.ones((1,n))]])
    bounds=[(-1.,1.)]*n+[(0.,None)]*(n+4)
    lp=linprog(np.r_[np.zeros(n),w,np.full(n,.0001)],A_ub=A,b_ub=np.r_[-v,np.zeros(2*n),cfg['step_norm']],
               bounds=bounds,method='highs',options={'time_limit':12})
    ds=[]
    if lp.x is not None:ds.append(('joint finite-time minimax',scale*lp.x[:n]))
    weights=np.sqrt(w[ix]/np.bincount(ix,minlength=4)[ix]);A=Z*weights[:,None]
    for tag,active in [('all physical coefficients',np.arange(n)),('independent time-dependent Cartesian bridge',np.arange(1,n))]:
        M=A[:,active];g=np.linalg.solve(M.T@M+cfg['ridge']*np.eye(len(active)),-M.T@(weights*np.maximum(v,0.)))
        step=np.zeros(n);step[active]=g/max(1.,abs(g).max(),abs(g).sum()/cfg['step_norm'])
        ds.append((tag,step*scale))
    return ds,dict(lp=lp.message,slacks=None if lp.x is None else lp.x[n:n+4].tolist())


def score(r):
    return float(np.log1p(r['eta'])+.18*np.log1p(r['rms'])+2*np.log1p(max(0,r['k_tau']-1))+
                 1.5*np.log1p(max(0,r['shared_chord']))+4*np.log1p(max(0,-r['ball'])/(.1*r['sample_D'])**2))


def main(cfg,out,parent):
    out.mkdir(exist_ok=True,parents=True);start=time.monotonic_ns();io_ns=0;costs={}
    def pay(name,f):
        t=time.monotonic_ns()
        try:return f()
        finally:
            c=costs.setdefault(name,[0,0]);c[0]+=1;c[1]+=time.monotonic_ns()-t
    source=json.loads((parent/'summary.json').read_text())
    base=pay('reconstruct the actual H43 physical motion space',lambda:MovingSlab(cfg))
    parent_q=np.asarray(source['controls'])
    if source['fixed_sha256']!=cfg['actual_target'] or len(parent_q)!=base.dim or source['accepted_steps']!=cfg['parent_steps']:
        raise ValueError('the returned H43 state or frozen material is inconsistent')
    arap=pay('original triangles, full fixed metric and the true terminal positions at all coupled times',
             lambda:CyclicAnnulus(base,parent_q,cfg))
    fields=[];pieces={};diagnostics=[]
    for i,(bend,temporal,rounds) in enumerate(cfg['cycles']):
        displacement,roundlog=pay('cyclic three-dimensional local rotations and joint sparse positions with translating upper cap',
                                 lambda:arap.fit(bend,temporal,rounds,.1*D_UPPER))
        pieces['nodal_'+str(i)]=displacement
        for mode in cfg['fit_modes']:
            field,report,co=pay('common C2 Cartesian position fit of the whole cyclic space path and its rigid upper cap',
                               lambda:fit(arap,displacement,cfg,mode))
            for k,v in co.items():pieces['field_'+str(len(fields))+'_'+k]=v
            fields.append(field)
            diagnostics.append(dict(cycle=i,curvature_weight=bend,temporal_weight=temporal,rounds=roundlog,fit=report))
    zstart=time.monotonic_ns()
    np.savez_compressed(out/'cyclic-space-fields.npz',**pieces)
    io_ns+=time.monotonic_ns()-zstart
    W=Full(base,fields);q0=np.zeros(W.dim)
    opening=np.r_[parent_q,np.zeros(len(fields))]
    grids=[pay('evaluate actual initial tensor and diameter on the material labels',lambda g=g:Mesh(W,q0,g))
           for g in cfg['training']+[cfg['validation']]]
    train=grids[:-1];hold=grids[-1]
    phase=np.pi*np.asarray(cfg['training_phases']);ind=np.pi*np.asarray(cfg['independent_phases'])
    desc=source['fixed_descriptor']
    SHA=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    doc=dict(identity=cfg['identity'],parent_run=cfg['parent_run'],parent_accepted=source['accepted_steps'],
             parent_summary_metrics=source['independent'],cyclic_fields=diagnostics,fixed_descriptor=desc,fixed_sha256=SHA,initial_D_upper=D_UPPER,
             hard_two_handed_lower=MATERIAL,controls=None,seeds=[],accepted_steps=0,history=[],
             finite_input_only=True,continuous_qualification=False,qualified=False)
    q=opening.copy()
    def cp():
        nonlocal io_ns
        t=time.monotonic_ns();outer='unblocked numerical setup and trial selection'
        rest=t-start-io_ns-sum(v[1] for k,v in costs.items() if k!=outer);costs[outer]=[1,max(0,rest)]
        doc.update(controls=q.tolist(),costs=costs,exclusive_ns=sum(v[1] for v in costs.values()))
        f=out/'summary.tmp'
        f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
        f.replace(out/'summary.json');io_ns+=time.monotonic_ns()-t
    cached={}
    def read(x,g,ph,j=False):
        key=(x.tobytes(),id(g),tuple(ph),j)
        if key not in cached:
            val=pay('three metric entries, signed curvature, ordered normal balls and marked contacts at actual times',
                    lambda:g.residuals(x,ph,j,cfg['rows']))
            if len(cached)>12:cached.clear()
            cached[key]=val
        return cached[key]
    def compact(r):return {k:v for k,v in r.items() if k not in ('phases','short_long_partners')}
    initial=read(q,hold,ind)[0];doc['actual_parent_on_new_independent_grid']=initial
    parent_score=max(score(read(q,g,phase)[0]) for g in train)
    best=None
    for j in range(len(fields)):
        for amp in cfg['cyclic_opening_scales']:
            x=opening.copy();x[base.dim+j]=amp
            try:obs=[read(x,g,phase)[0] for g in train]
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                doc['seeds'].append(dict(field=j,amplitude=amp,error=repr(ex)));continue
            rec=dict(field=j,amplitude=amp,observations=[compact(r) for r in obs],worst_score=max(map(score,obs)))
            doc['seeds'].append(rec)
            if best is None or rec['worst_score']<best[0]:best=(rec['worst_score'],x.copy(),len(doc['seeds'])-1)
    # The full new finite periodic body is compared directly to this real parent; no reference tensor changes.
    doc['accepted_opening']=False
    if best is not None and best[0]<parent_score:
        q=best[1];doc['opening_index']=best[2];doc['accepted_opening']=True
    doc['opening_controls']=q.tolist();cp()
    print('CYCLIC_STADIUM_OPEN',SHA,compact(initial),len(fields),None if best is None else [best[0],best[2]],doc['accepted_opening'],flush=True)
    for e in range(cfg['iterations']):
        if (time.monotonic_ns()-start)/1e9>cfg['seconds']-cfg['reserve']:break
        old=[read(q,g,phase,True) for g in train]
        ds,model=pay('full nonlinear Cartesian directions from actual fixed-material and geometry rows',
                     lambda:directions(q,W,[rows for r,rows in old],e,cfg))
        rec=dict(base=[compact(r) for r,rows in old],model=model,trials=[]);doc['history'].append(rec);ok=False
        for name,d in ds:
            for t in cfg['scales']:
                if np.max(abs(t*d))<1e-12:continue
                x=q+t*d
                try:obs=[read(x,g,phase)[0] for g in train]
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                    rec['trials'].append(dict(method=name,scale=t,error=repr(ex)));continue
                ok=bool(all(score(r)<score(z)-1e-7 and r['min_distinct_node_distance']>1e-11 for r,(z,_) in zip(obs,old)))
                rec['trials'].append(dict(method=name,scale=t,readings=[compact(r) for r in obs],accepted=ok))
                if ok:q=x;doc['accepted_steps']+=1;rec['accepted_controls']=q.tolist();break
            if ok:break
        cp();print('CYCLIC_STADIUM_STEP',e,ok,[compact(r) for r,_ in old],flush=True)
        if not ok:break
    final=read(q,hold,ind)[0];doc['independent']=final
    doc['independent_registration']=pay('register the same two-handed material labels on independent phase specimens',
                                       lambda:hold.registered(q,ind[::2]))
    # The hard interface makes all these traces directly observable from a single physical definition.
    def seams():
        p=2*np.pi*(np.arange(63)+.289)/63
        ret=[]
        for y in [1.,4.]:
            for b in ind:
                u=np.full_like(p,y);v=W.six(u,p,b,q);z=W.six(u,p,0.,q)
                if y==1:
                    z[:,0,0]+=2*(np.cos(b)-1);z[:,0,1]-=2*np.sin(b)
                    # The added upper pose is one translation, determined at the real cap center.
                    top=W.six(np.array([0.]),np.array([0.]),b,q)[0,0]
                    oldtop=base.six(np.array([0.]),np.array([0.]),b,q[:base.dim])[0,0]
                    z[:,0]+=top-oldtop
                ret.append(dict(u=y,beta=b,peak=np.max(abs(z-v),axis=(0,2))))
        return ret
    doc['port_traces']=pay('check all six real planar disk interface traces',seams)
    cp();bad=max(final['phases'],key=lambda r:r['eta']);kg=max(final['phases'],key=lambda r:r['k_tau'])
    ball=min(final['phases'],key=lambda r:r['minimum_signed_squared_ball'])
    print('CYCLIC_STADIUM_FINAL',SHA,doc['accepted_steps'],sum(c[0] for c in costs.values()),doc['exclusive_ns'],compact(final),
          'gram',bad,'curvature',kg['beta'],kg['curvature_point'],'contact',ball['beta'],ball['ball'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--parent',type=Path,required=True)
    args=ap.parse_args();main(json.loads(args.config.read_text()),args.output,args.parent)
