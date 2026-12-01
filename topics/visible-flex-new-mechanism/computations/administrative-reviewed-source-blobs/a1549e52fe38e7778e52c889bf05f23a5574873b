"""Use the shared 8/6-degree physical amplitude on the five returned positive-stretch centerline paths."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
from r935_centerline_and_full_cartesian_columns_after_every_true_compact_physical_shear import derivatives
from r935_the_whole_loaded_diameter_of_the_positive_stretch_bend import GuardedEndpoint
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import true_diameter

import numpy as np
from numpy.polynomial import Polynomial,Chebyshev

from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_restore_one_frozen_projective_material_and_its_actual_cartesian_polynomials import ProjectiveWorld
from r935_the_two_parities_of_the_forced_projective_meridian import constants
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r935_compact_physical_shear_with_curvature_and_ordered_partner_step_polynomials import (
    at_curvature,move_patch,frame_at,spectrum_rows,ordered_ball)
from r935_two_independently_sheared_centerline_legs_and_their_exact_endpoint_labels import (
    Scene,restore_named,targeted,observe,labeled_bounds)


def finite_points(polys):
    ends=[0.,1.,-.5,1.5]
    for p in polys:
        if not np.all(np.isfinite(p.coef)):continue
        ch=p.convert(kind=Chebyshev,domain=[-.5,1.5])
        M=max(abs(ch.coef))
        if not M:continue
        ch=ch.trim(2.e-13*M)
        if ch.degree()>0:
            try:r=ch.roots()
            except (np.linalg.LinAlgError,ValueError):r=[]
            ends.extend(float(z.real) for z in r if abs(z.imag)<1.e-7 and -.5<z.real<1.5)
    a=np.unique(ends);vals=np.unique(np.r_[a,(a[:-1]+a[1:])/2,.15,.42,.75])
    norm=np.array([max(1.e-29,*[abs(p(v)) for v in (-.5,0.,.5,1.,1.5)]) for p in polys])
    def score(t):
        debt=np.maximum(0.,-np.array([p(t) for p in polys])/norm)
        return max(debt),float(np.sum(debt)),abs(t-1)
    return sorted((float(t) for t in vals if abs(t)>1.e-9),key=score)[:4],a.tolist()


def sites(scene,obs,named_scene,marked):
    all_sites=[]
    for v in obs['phases']:
        leg,t=v['leg'],v['load'];c=scene.grid[leg];ids=scene.indices[leg]
        kc=ids[tuple(v['curvature_label'])];gr=[ids[tuple(s['label'])] for s in v['worst_grams']]
        sign,za,zb=v['ball_pair']
        all_sites.append((scene,leg,t,kc,gr,ids[tuple(za)],ids[tuple(zb)],int(sign),v['eta'],v['curvature_ratio'],v['ball_gap']))
    for v in marked:
        sign=(-1,1,-1,1)[int(np.argmin(v['ball_gaps']))]
        i,j=v['material_source'],v['material_target']
        if np.argmin(v['ball_gaps'])>=2:i,j=j,i
        all_sites.append((named_scene,v['leg'],v['load'],v['curvature_material'],v['gram_materials'],
                          i,j,sign,v['eta'],v['curvature_ratio'],v['ball_gap']))
    return all_sites


def proposals(scene,obs,named,marked,layers,allow_initial,iteration,cfg):
    all_sites=sites(scene,obs,named,marked);D=obs['anchor']['D'];tau=obs['tau']
    movable=[z for z in all_sites if z[2]>0 and (z[1] or z[2]<1 or allow_initial)]
    if not movable:return []
    ordered=[]
    for key in (lambda z:-z[9],lambda z:z[10],lambda z:-z[8]):
        found=next(z for z in sorted(movable,key=key))
        ordered.append(found)
    chosen=[];rads=cfg['spatial_radii']
    for j,source in enumerate(ordered[:2]):
        scene0,leg,t,kc,gr,i,jj,sign,eta,k,gap=source
        y=scene0.at(leg,t,layers)
        fixed=bool(not leg and not allow_initial)
        for rad in (rads[iteration%len(rads)],rads[(iteration+1)%len(rads)]):
            if j==0:
                s=at_curvature(y[kc],tau,leg,t,D*rad,cfg['window'],fixed)
            else:
                _,_,n,_=frame_at(y[i])
                s=move_patch(y[jj],-sign*n,leg,t,D*rad,cfg['window'],D*.08,fixed)
            chosen.append((s,'curvature' if j==0 else 'ordered partner',source))
    # Genuine terminal material pair. Freeze the first leg or move it independently in the second branch.
    ax=obs['anchor']['explicit_pair'];a,b=ax['material_labels'];i,j=(scene.indices[0][tuple(u)] for u in (a,b))
    for leg in ([1,0] if allow_initial else [1]):
        y=scene.at(leg,1.,layers);d=y[j,0]-y[i,0];length=np.linalg.norm(d)
        if length<1.e-9:continue
        sg=1 if ax['lengths'][1]>=ax['lengths'][0] else -1
        n=d/length*(sg if leg else -sg)
        s=move_patch(y[j],n,leg,1.,D*rads[-1],cfg['window'],D*.14)
        chosen.append((s,'two-end material chord',ordered[0]))
    best=[]
    for proposal,tag,src in chosen:
        leg=proposal['leg'];t=proposal['time'];same=[v for v in movable if v[1]==leg]
        near=sorted(same,key=lambda r:abs(r[2]-t))[:20]
        rows=[]
        for rec in [src,*[min(near,key=lambda x:x[10]),max(near,key=lambda x:x[9]),max(near,key=lambda x:x[8])]]:
            where,side,when,k,gr,i,j,sign,eta,cur,gap=rec
            Y=where.at(side,when,layers);c=where.grid[side];idxs=list(dict.fromkeys([k,*gr[:1]]))
            for node in idxs:
                A=np.linalg.inv(c.L[node])
                rows.extend(spectrum_rows(Y[node],proposal,side,when,tau,A@A.T,max(.002,.96*eta),max(1.,.94*cur)))
            rows.extend([ordered_ball(Y[i],Y[j],proposal,side,when,tau),ordered_ball(Y[j],Y[i],proposal,side,when,tau)])
        values,ends=finite_points(rows)
        best.append((tag,proposal,values,dict(cuts=ends,degrees=[p.degree() for p in rows])))
    return best


def run(cfg,source,prior,middle,out):
    start=time.monotonic_ns();io=0;cost={};out.mkdir(parents=True,exist_ok=True)
    doc=dict(identity=cfg['identity'],inputs=cfg['inputs'],status='reading received complete shapes',branches=[],qualified=False)
    def pay(k,fn):
        st=time.monotonic_ns()
        try:return fn()
        finally:
            v=cost.setdefault(k,[0,0]);v[0]+=1;v[1]+=time.monotonic_ns()-st
    def save():
        nonlocal io
        tot=time.monotonic_ns()-start-io;doc.update(exclusive_science_ns=tot,costs={**cost,'other real decisions':[1,tot-sum(x[1] for x in cost.values())]})
        st=time.monotonic_ns()
        try:
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        finally:io+=time.monotonic_ns()-st
    def load(p):
        nonlocal io
        st=time.monotonic_ns()
        try:return json.loads(p.read_text())
        finally:io+=time.monotonic_ns()-st
    save()
    try:
        src,prev,ref=[load(p) for p in (source,prior,middle)]
        e=cfg['inputs']
        if ([v['accepted'] for v in src['branches']]!=e['source']['updates'] or
            [v['exclusive_science_ns'] for v in (src,prev,ref)]!=[e[k]['fee'] for k in ('source','prior','middle')] or
            src['source_fee_ns']!=prev['exclusive_science_ns'] or src['fixed_metric_sha256']!=ref['fixed_metric_sha256']):
            raise ValueError('the positive stretch parent or its two ancestors differs')
        w=pay('old metric and all six-jet basis functions',lambda:ProjectiveWorld(ref))
        if w.digest!=e['middle']['metric']:raise ValueError('different static material')
        model=(w.axis,float(w.model['b']),float(constants(w.model['projective_half_parameter'])[0]))
        grids=[pay('full free and conjugate projective material grids',lambda g=g:w.chart(g)) for g in cfg['grids']]
        cg,cl,req=pay('all saved H90 and H94 site coordinates, both directions of each real contact and phase',lambda:restore_named(w,src,prev))
        doc.update(fixed_metric_sha256=w.digest,original_fee=src['exclusive_science_ns'],historical_requests=req,
                   historical_native_labels=cg[0].labels);save()
        for ix in cfg['parents']:
            b=src['branches'][ix];power=np.array(b['power']);pose=np.array(b['parameters'])
            Dold=Q(b['directed']['diameter_upper'])
            sc=[Scene(w,g,model,power,pose) for g in grids];hs=Scene(w,cg,model,power,pose)
            allow=ix==cfg['move_initial_parent'];layers=[]
            stats=b['historical_material_rows']
            worst=sorted(stats,key=lambda u:-u['old_curvature_ratio'])[:4]
            print('ARCHIVED_ORIGINAL_PEAKS_AND_ACTUAL_H94_REREAD',ix,[
              (x['old_branch'],x['leg'],x['load'],x['old_curvature_ratio'],x['current_curvature_ratio'],
               x['original_material_label']) for x in worst],flush=True)
            def measure(v,scene,tt,cap=None):return pay('actual positions and all ordinary metric, curvature, ordered ball and registration reads',
                                                       lambda:observe(scene,v,tt,cfg,cap))
            def history(v,tau):return pay('all named historic contacts, spectra and curvature at their true loads',
                                          lambda:targeted(hs,v,req,tau))
            def merit(obs,named,D):
                vals=[(x['metrics'],x['anchor']['material']/float(D)) for x in obs]
                return (max(np.log1p(a[0])+cfg['curvature_weight']*np.log1p(max(0.,a[1]-1))+
                    cfg['ball_weight']*max(0.,-a[2])+cfg['amplitude_weight']*max(0.,.3-b) for a,b in vals)
                    +.35*np.log1p(max(x['eta'] for x in named))+
                    .8*np.log1p(max(x['curvature_ratio'] for x in named))+
                    cfg['ball_weight']*.3*max(0.,-min(x['ball_gap'] for x in named)))
            def budget(v):
                # Algebraic supremum bound at the first end, evaluated again with exact rationals in labelled_bounds.
                from r935_compact_physical_shear_with_curvature_and_ordered_partner_step_polynomials import clock
                return float(Dold)+sum(abs(s['step']*clock(s,0,1.))*s['radius']**2*
                        np.max(np.sum(abs(np.asarray(s['matrix'])),axis=1))*27/256 for s in v)
            def seen(v):
                D=budget(v);views=[measure(v,sc[k],cfg['loads'],Q.from_float(D)) for k in (0,1)]
                named=history(v,.1*D);return merit(views,named,D),views,named
            score,obs,named=seen(layers)
            state=dict(parent=ix,prior_updates=b['accepted'],allow_initial_endpoint_shear=allow,power=power.tolist(),pose=pose.tolist(),
                       layers=[],steps=[],accepted=0,initial_metrics=[x['metrics'] for x in obs])
            doc['branches'].append(state);save()
            for k in range(cfg['steps']):
                offers=pay('common finite entire 8/6-degree polynomial cells on true old and current bad sites',
                           lambda:proposals(sc[0],obs[0],hs,named,layers,allow,k,cfg))
                best=None;trials=[]
                for tag,s,alphas,meta in offers:
                    record=dict(kind=tag,shear=s,partition=meta,trials=[]);trials.append(record)
                    for amp in alphas:
                        trial=[*layers,dict(s,step=amp)]
                        try:
                            D=budget(trial);small=measure(trial,sc[0],cfg['loads'],Q.from_float(D))
                            nm=history(trial,.1*D);value=merit([small],nm,D)
                            record['trials'].append(dict(step=amp,finite_score=value,metrics=small['metrics']))
                            if best is None or value<best[0]:best=value,trial
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                            record['trials'].append(dict(step=amp,error=repr(ex)))
                if best:
                    final,o,h=seen(best[1])
                    if final<score-1.e-8:
                        score,obs,named=final,o,h;layers=best[1]
                        state.update(layers=layers,accepted=state['accepted']+1)
                state['steps'].append(dict(iteration=k,actual_score=score,offers=trials));save()
            retained_moment=bool(b['inherited_middle_image_witness'])
            changed=False
            for j,order in enumerate(cfg['free_orders']):
                if retained_moment and order==1:continue
                count=grids[0][0].P.shape[2];ids=np.roll(np.arange(count),-j*cfg['free_columns'])[:cfg['free_columns']]
                nodes=1+3*ids[:,None]+np.arange(3);active=np.r_[0,nodes.ravel()]
                design=dict(cfg,working_D=budget(layers),working_radius=.1*budget(layers))
                hh,bb=pay('true all-center and whole Cartesian columns through the current composed shear including compact third derivatives',
                          lambda:derivatives(sc[0],layers,order,ids,cfg['loads'],design))
                scale=np.maximum(np.sqrt(np.maximum(hh.diagonal(),0)),.025)
                inc=np.linalg.solve(hh/scale[:,None]/scale[None,:]+cfg['ridge']**2*np.eye(len(scale)),bb/scale)/scale
                inc*=min(1.,cfg['trust']/max(1.e-15,np.max(abs(inc))))
                best=None;trials=[]
                for a in cfg['free_scales']:
                    z=power.copy();z[order,active]+=a*inc[:-13];v=pose+a*inc[-13:]
                    if not 0<=v[-1]<=1:continue
                    alt=[Scene(w,g,model,z,v) for g in grids];hhist=Scene(w,cg,model,z,v)
                    # This moving-base proposal uses the inherited diameter as a working scale.
                    # A fresh whole enclosure below binds the actual accepted initial shape.
                    try:
                        D=budget(layers);views=[measure(layers,g,cfg['loads'],Q.from_float(D)) for g in alt[:2]]
                        nval=pay('historical support for the moving-base proposal',lambda:targeted(hhist,layers,req,.1*D))
                        val=merit(views,nval,D);trials.append(dict(scale=a,score=val,metrics=[x['metrics'] for x in views]))
                        if val<score-1.e-8 and (best is None or val<best[0]):best=val,z,v,alt,hhist,views,nval
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:trials.append(dict(scale=a,error=repr(e)))
                if best is not None:
                    score,power,pose,sc,hs,obs,named=best;changed=True
                    state.update(power=power.tolist(),pose=pose.tolist(),accepted=state['accepted']+1)
                state['steps'].append(dict(free_power=order,all_center_columns=True,cartesian_modes=ids.tolist(),trials=trials));save()
            base_D=Dold
            if changed:
                base_D,_=pay('new whole initial centerline base diameter after the fully moving controls',
                             lambda:true_diameter(GuardedEndpoint(w,power,pose),*cfg['diameter_cells']))
            end=[sc[-1].at(i,1.,layers)[:,0] for i in (0,1)]
            reg=pay('both labelled terminal handednesses',lambda:registration(*end,rounds=cfg['rounds']))
            cert=pay('whole true initial diameter and independent directed labels after all composed shear layers',
                     lambda:labeled_bounds(w,power,pose,layers,grids[-1][0],reg,base_D))
            D=Q(cert['diameter_upper'])
            held=measure(layers,sc[-1],cfg['held_loads'])
            full=measure(layers,sc[-1],cfg['held_loads'],D);named=history(layers,np.nextafter(float(D/10),np.inf))
            state.update(status='returned',held=held,directed=cert,whole=full,named_at_whole=named,
                         inherited_image_witness=bool(retained_moment and np.array_equal(power[1],np.array(b['power'])[1])))
            save();print('RETURNED_PROJECTIVE_SHEAR',ix,state['accepted'],held['metrics'],full['metrics'],
                cert['lower_ratio'],max(x['curvature_ratio'] for x in named),min(x['ball_gap'] for x in named),
                state['inherited_image_witness'],flush=True)
        doc.update(status='complete');save()
    except Exception as ex:doc.update(status='interrupted with all preceding physical states retained',error=repr(ex));save();raise
    finally:save();print('PROJECTIVE_SHEAR_FINAL_FEE',doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','prior','middle','output'):p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.source,a.prior,a.middle,a.output)
