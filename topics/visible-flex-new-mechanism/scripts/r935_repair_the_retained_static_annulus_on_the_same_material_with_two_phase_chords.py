"""Recover the true 25-step body and make finite 3D changes on its fixed three-component material."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r935_freeze_the_selected_static_rotor_metric_and_refine_the_complete_physical_family import Ledger,save,weld,write_mesh
from r935_static_annulus_physical_shell_and_all_relative_cap_angles import Closed,measure
from r935_shared_material_chords_across_all_observed_rotations import extremal
from r935_compact_cartesian_patches_on_the_independent_static_annulus_peaks import ExtendedRotor,sites


def energy(v,w,tight=False):
    return np.dot(w,[v['eta'],max(0.,v['k_tau']-1.),max(0.,-v['all_angle_squared_ball_min'])/(.1*v['D'])**2,
         max(0.,1-v['registered_lower_over_sampled_D']/.3),max(0.,v['paired_material_chords']['peak'])])


def proposals(q,R,previous,rows,cfg,w):
    n=len(q);names=['metric','curvature','ball','material','chord']
    A=np.vstack([r[2] for group in rows for r in group]);ell=np.asarray([r[1] for group in rows for r in group])
    which=np.asarray([names.index(r[0]) for group in rows for r in group])
    pots=np.tile(np.r_[0.,np.repeat(np.arange(1,R.cfg['modes']+1),2)],R.nr)
    trust=np.r_[cfg['trust_pose'],np.repeat(cfg['trust_xyz']/(1+.10*pots),3),
                np.repeat([min(cfg['trust_xyz'],wy**2*1.8) for y,p,wy,wp in R.sites],3)]
    mats=A*trust
    P=-np.eye(5)[which];I=np.eye(n)
    constraints=np.block([[mats,P,np.zeros((len(ell),n))],
                [I,np.zeros((n,5)),-I],[-I,np.zeros((n,5)),-I],
                [np.zeros((1,n+5)),np.ones((1,n))]])
    rhs=np.r_[-ell,np.zeros(2*n),cfg['one_norm']]
    bounds=[(-1.,1.) for _ in range(n)]
    for i,(lo,hi) in enumerate(previous['pose_ranges']):
        bounds[i]=(max(-1.,(lo-q[i])/trust[i]),min(1.,(hi-q[i])/trust[i]))
    result=linprog(np.r_[np.zeros(n),w,np.full(n,.0005)],A_ub=constraints,b_ub=rhs,bounds=bounds+[(0.,None)]*(5+n),
                  method='highs',options={'time_limit':15})
    out=[]
    if result.x is not None:out.append(('actual shared 3D, disk and cross-phase chord rows',trust*result.x[:n]))
    # The earlier flat oscillatory seeds have very large second derivatives near their ends.
    # Attempt their actual removal, allowing the rest of the true field to compensate on this one target.
    first=4+3*R.cfg['radial_polynomials']*(2*R.cfg['modes']+1)
    remove=np.zeros(n);remove[first:R.old_count]=-q[first:R.old_count]
    weight=np.sqrt(np.asarray(w)[which]/np.maximum(1,np.bincount(which,minlength=5)[which]))
    free=np.r_[np.arange(4,first),np.arange(R.old_count,n)]
    AA=mats[:,free]*weight[:,None];res=(np.maximum(0.,ell)+A@remove)*weight
    v=np.linalg.solve(AA.T@AA+.15**2*np.eye(len(free)),-AA.T@res)
    comp=remove.copy();v=np.clip(v,-1.,1.);v/=max(1.,np.sum(abs(v))/cfg['one_norm']);comp[free]=trust[free]*v
    out.extend([('remove the two oscillating fields with finite smooth compensation',comp),('remove the two real oscillating fields',remove)])
    return out


def main(args):
    old=json.loads(args.parent.read_text());p=json.loads(args.original.read_text());cfg=json.loads(args.config.read_text())
    fixed=np.asarray([float.fromhex(x) for x in old['descriptor']['coefficients_hex']])
    if old['target']!=cfg['target'] or old['accepted_refinement']!=11:raise ValueError('wrong 25-step ancestor')
    R=ExtendedRotor(p['body'],sites(old['independent'],p['body']))
    initial=np.r_[old['controls'],np.zeros(R.count-R.old_count)];q=initial.copy();book=Ledger()
    grids=[Closed(R,v) for v in cfg['training']];hold=Closed(R,cfg['independent'])
    for grid in grids:
        # Reuse the true independent curvature and metric radial labels for training coverage.
        yy=np.array([u for u,pp,wy,wp in R.sites]+[old['independent']['metric_peak'][0]])
        grid.u=np.unique(np.r_[grid.u,yy])
        selected=R.sites[:6]
        if selected:
            cuts=np.asarray([[u+d*wy,p0+e*wp] for u,p0,wy,wp in selected for d in (-.39,0.,.39) for e in (-.39,0.,.39)
                             if abs(d)+abs(e)>0])
            cuts=np.unique(cuts,axis=0)
            unique=[]
            for y,p0 in cuts:
                old_angle=np.remainder(grid.a-p0+np.pi,2*np.pi)-np.pi
                present=np.any((grid.kind=='bridge')&(abs(grid.x-y)<1e-11)&(abs(old_angle)<1e-11))
                present=present or any(abs(y-a)<1e-11 and abs(np.remainder(p0-b+np.pi,2*np.pi)-np.pi)<1e-11 for a,b in unique)
                if not present:unique.append([y,p0])
            if unique:
                cuts=np.asarray(unique)
                grid.kind=np.r_[grid.kind,np.repeat('bridge',len(cuts))];grid.x=np.r_[grid.x,cuts[:,0]];grid.a=np.r_[grid.a,cuts[:,1]]
                grid.mobile=np.isin(grid.kind,['disk','bridge'])
    phases=np.pi*np.asarray(cfg['phases']);finalp=np.pi*np.asarray(cfg['validation_phases'])
    settings={**p,**cfg}
    def read(q,grid,ph,der=False):
        k=(q.tobytes(),id(grid),tuple(ph),der)
        if k in book.cached:return book.cached[k]
        v,rows=book.call('all three Gram entries, real curvature, ordered balls and material at both rigid signs',
           lambda:measure(grid,q,fixed,ph,settings,der))
        y,add=book.call('same material pair between every tested phase, including both real derivative legs',
           lambda:extremal(grid,q,ph,v['D'],cfg,der))
        v={**v,'paired_material_chords':y}
        if len(book.cached)>25:book.cached.clear()
        book.cached[k]=v,rows+add
        return v,rows+add
    out=args.output;out.mkdir(parents=True,exist_ok=True)
    doc=dict(fixed_material=old['target'],parent_accepted=25,added_clamped_sites=R.sites,iterations=[],accepted=0,
             original_independent=old['independent'],qualified=False,continuous_qualification=False)
    def cp():
        doc.update(controls=q.tolist(),new_calls=book.counts,new_exclusive_ns=book.ns);save(out/'current.json',doc)
    for ep in range(cfg['iterations']):
        if time.monotonic()-book.origin>cfg['seconds']-cfg['reserve']:break
        w=cfg['weights'][ep%len(cfg['weights'])]
        data=[read(q,g,phases,True) for g in grids];costs=[energy(v,w) for v,_ in data]
        props=book.call('five-field physical 3D linear program and smooth correction',lambda:proposals(q,R,p,[a[1] for a in data],cfg,w))
        record=dict(base=[v for v,_ in data],trials=[]);doc['iterations'].append(record);good=False
        for mode,d in props:
            for sc in cfg['steps']:
                x=q+sc*d
                if np.max(abs(x-q))<1e-12:continue
                try:vals=[read(x,g,phases)[0] for g in grids]
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                    record['trials'].append(dict(method=mode,scale=sc,exception=repr(ex)));continue
                score=[energy(v,w) for v in vals]
                ok=bool(all(v<c-1.e-6 for v,c in zip(score,costs)) and all(v['duplicates']==0 for v in vals)
                        and all(v['eta']<=m[0]['eta']+.03 for v,m in zip(vals,data)))
                record['trials'].append(dict(method=mode,scale=sc,score=score,actual=vals,accepted=ok))
                if ok:
                    q=x;good=True;doc['accepted']+=1;record['accepted_controls']=q.tolist();break
            if good:break
        cp();print('SHARED_CHORD_STEP',ep,good,[v[0]['eta'] for v in data],[v[0]['k_tau'] for v in data],
                   [v[0]['paired_material_chords']['peak'] for v in data],flush=True)
        if not good:break
    v=read(q,hold,finalp)[0];doc['independent']=v;doc['seams']=book.call('true welded open planar ports',lambda:weld(R,q))
    for i,ph in enumerate([0.,np.pi/2,np.pi]):
        book.call('write true terminal mesh',lambda i=i,ph=ph:write_mesh(out/('phase-'+str(i)+'.ply'),hold,q,ph))
    cp()
    print('SHARED_CHORD_FINAL',doc['accepted'],sum(len(x['trials']) for x in doc['iterations']),sum(book.counts.values()),
          sum(book.ns.values()),{k:v[k] for k in ['eta','D','k_tau','k_at','registered_lower_over_sampled_D','ball_pair','all_angle_squared_ball_min']},
          v['paired_material_chords']['witnesses'][0],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for arg in ['parent','original','config','output']:ap.add_argument('--'+arg,type=Path,required=True)
    main(ap.parse_args())
