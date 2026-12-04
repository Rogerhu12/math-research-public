"""Continue the posed, registered body by spectral metric and curvature steps on its two full layouts."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
from flint import arb,ctx

import r938_use_the_full_relative_metric_eigenvectors_and_both_moving_normal_balls_of_the_registered_spindle as fit

parent=fit.parent
joint=parent.joint


def read_pins(root,pins):
    out={}
    for ref in pins:
        key=ref.get('as_name',ref['name']);p=root/key
        with p.open('rb') as stream:
            if p.stat().st_size!=ref['bytes'] or hashlib.file_digest(stream,'sha256').hexdigest()!=ref['sha256']:
                raise ValueError('Changed paid input '+key)
        out[key]=p
    return out


def setup_metric(definition,paid):
    sel=parent.gates.sel;ref=definition['original_radius'];clk=definition['metric']
    left=list(map(arb,paid['true_initial_metric_jets']));right=sel.ar(F(ref['v1']))+arb(paid['endpoint_corrections'][1][1])
    M=sel.Material(ref,left,right,dict(clock_knots=clk['clock_knots'],endpoint_fraction=clk['collar_fraction']))
    M.delta=[[arb(v) for v in row] for row in paid['endpoint_corrections']]
    M.center=np.array([[float(v.mid()) for v in row] for row in M.delta])
    return M,paid['selected']['knobs']


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','parent','out'):ap.add_argument('--'+key,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];out=args.out;out.mkdir(exist_ok=True)
    ctx.prec=160;start=time.perf_counter_ns()
    doc=dict(status='restore',steps=[],final=[],old_shape_steps=0,old_pose_trials=0,new_poses=0,metric_changes=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;tmp=out/'summary.tmp'
        tmp.write_text(json.dumps(doc,allow_nan=False,default=lambda v:v.item() if isinstance(v,np.generic) else str(v))+'\n')
        tmp.replace(out/'summary.json')
    try:
        save();files=read_pins(args.parent,cfg['files'])
        definition=json.loads(files['fixed-new-meridian-metric.json'].read_bytes())
        paid=json.loads(files['meridian-summary.json'].read_bytes());prev=json.loads(files['posed-world-summary.json'].read_bytes())
        if prev['fixed_metric']!=cfg['fixed_metric'] or prev['status']!='full_spindle_with_seven_receiver_pose_and_two_angular_material_labels':
            raise RuntimeError('Wrong retained posed surface')
        M,knobs=setup_metric(definition,paid);oldH=float(F(definition['H']));P=float(F(definition['P']))
        with np.load(files['selected-free-pose-and-chart.npz'],allow_pickle=False) as f:
            old=f['controls'];freq=f['frequencies'];knots=f['radial_knots']
        if not np.array_equal(old[:7],prev['pose_and_phase']):raise RuntimeError('Changed retained pose')
        old_model=joint.Model(M,knobs,joint.sp.Basis(M.L,knots,1),freq,oldH)
        model=joint.Model(M,knobs,joint.sp.Basis(M.L,op['knots'],1),op['frequencies'],oldH+old[5])
        S=parent.regularizer(model,op);x=np.zeros(model.n)
        hardfiles=[None]*4+[files[name] for name in ('shoulder-32768-restorable-field.npz','wide-physical-spindle-256.npz','new-full-receiving-rim-in-true-material-labels.npz')]
        hard0=parent.hard_pieces(hardfiles,P,oldH,op['full_hard'])
        nc=len(hard0[0][0]);hx,hn=old_model.hard(hard0,old)
        hard=((hx[:nc],hn[:nc]),(hx[nc:],hn[nc:]))
        gg=[];data=[];init=[]
        for i in range(2):
            name='complete-free-pose-spindle-on-two-material-labels-%d.npz'%i
            with np.load(files[name],allow_pickle=False) as f:
                t,u,W=(f[key] for key in ('material_t','material_u','material_six'))
                keep={k:f[k] for k in f.files if ('controls' in k or k in ('scale_height_angle','proper_rotation','pole','phase','radial_knots','frequencies'))}
                if not np.array_equal(old,keep['pose_world_label_controls']) or not np.array_equal(keep['proper_rotation'],prev['proper_rotation']):
                    raise RuntimeError('The full shape was sampled with different controls')
            if t.shape!=u.shape or W.shape!=(6,*t.shape,3):raise RuntimeError('Wrong two-label layout')
            g=joint.Layout(model,t.ravel(),u.ravel(),W.reshape(6,-1,3),hard)
            rep=fit.summarize(g,x);before=prev['held'][i]['full']
            for key in ('gram','curvature','min_area','maximum_center_radius','pole_height','penetration'):
                if np.max(np.abs(np.array(rep[key])-before[key]))>2e-9:raise ArithmeticError('Failed physical restoration '+key)
            gg.append(g);data.append((t,u,W,keep));init.append(rep)
        center=fit.measures(init);first=center.copy();doc.update(initial=init,fixed_metric=prev['fixed_metric'],fixed_original_pose=old[:7].tolist(),
            controls=model.n-7,source_samples=[list(v[0].shape) for v in data],status='physical_descent');save()
        stalls=0
        for it in range(op['iterations']):
            work=[];active=[];der=[]
            for i,g in enumerate(gg):
                ids,wit=fit.extremal_subset(g,x,data[i][0].shape,op,stalls)
                w=joint.Layout(model,g.t[ids],g.u[ids],g.X[:,ids],hard);work.append(w)
                active.append(dict(points=len(ids),witnesses=wit))
                der.append(fit.spectral_rows(w,x,op))
            D,r,fam=[np.concatenate([v[k] for v in der]) for k in range(3)]
            dirs,lp=fit.directions(model,D,r,fam,S,op,op['trust_levels'][stalls])
            rec=dict(iteration=it,active=active,lp=lp,proposals={n:z.tolist() for n,z in dirs},trials=[],accepted=False)
            if it==0:
                rec['matched_spectral_differential']=[fit.differential_check(g,x,d[0],d[2]) for g,d in zip(work,der,strict=True)]
                if np.max(rec['matched_spectral_differential'])>1e-4:raise ArithmeticError('Relative spectral differential failed')
            doc['steps'].append(rec);save()
            best=None;limit=np.minimum(first,center)+op['numerical_margin']
            for name,d in dirs:
                shrink=1.
                while shrink>2**-17 and not model.guard(x+shrink*d)[0]:shrink*=.5
                if shrink<=2**-17:continue
                for fraction in op['fractions']:
                    y=x+fraction*shrink*d
                    if not model.guard(y)[0]:continue
                    reports=[fit.summarize(g,y) for g in gg];new=fit.measures(reports)
                    change=(center-new)/np.maximum(center,.002)
                    achieved=float(np.mean(np.asarray(op['score_weights'])*change))
                    ok=bool(np.all(new<=limit) and min(z['min_area'] for z in reports)>.50 and achieved>op['gain'])
                    rec['trials'].append(dict(direction=name,scale=float(fraction*shrink),full_values=new.tolist(),
                        full_sites=[q['sites'] for q in reports],contacts=[q['ball_pairs'] for q in reports],
                        area=[q['min_area'] for q in reports],score=achieved,eligible=ok))
                    if ok and (best is None or achieved>best[0]):
                        best=(achieved,new,y,name,fraction*shrink)
                save()
            if best is None:stalls+=1
            else:
                score,center,x,name,factor=best;stalls=0
                rec.update(accepted=True,chosen=name,scale=float(factor),accepted_score=score,selected=x.tolist(),full_values=center.tolist())
            np.savez(out/'selected-fixed-pose-spindle-spectral-step.npz',controls=x,radial_knots=op['knots'],frequencies=model.freq,
                inherited_pose=old[:7],fixed_metric=cfg['fixed_metric'])
            save()
            if stalls>=len(op['trust_levels']):break
        for i,g in enumerate(gg):
            st=g.state(x);t,u,W0,metadata=data[i];W=st['W'].reshape(W0.shape);lam=st['lam'].reshape(t.shape);lp=st['lp'].reshape(t.shape)
            newt=st['t'][0].reshape(t.shape);newu=st['u'][0].reshape(u.shape)
            seam=np.max(np.linalg.norm(W[:,[0,-1]]-W0[:,[0,-1]],axis=-1),axis=2)
            if np.max(seam)>2e-10 or np.max(abs(newt[[0,-1]]-t[[0,-1]]))>1e-12 or np.max(abs(newu[[0,-1]]-u[[0,-1]]))>1e-12:
                raise ArithmeticError('Hard original material labels or jets moved')
            arc=W.copy();arc[1]=W[1]/lam[...,None];arc[3]=W[3]/lam[...,None]**2-W[1]*lp[...,None]/lam[...,None]**3;arc[4]=W[4]/lam[...,None]
            path=out/('complete-fixed-pose-spindle-after-spectral-descent-%d.npz'%i)
            np.savez_compressed(path,material_t=newt,material_u=newu,preliminary_t=t,preliminary_u=u,material_six=W,arc_six=arc,
                spectral_controls=x,spectral_knots=op['knots'],spectral_frequencies=model.freq,**metadata)
            with path.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
            doc['final'].append(dict(full=g.read(x),hard_seams=seam.tolist(),field=dict(name=path.name,bytes=path.stat().st_size,sha256=digest)));save()
        doc.update(status='complete_fixed_pose_full_spectral_descent',global_chart=model.guard(x)[1],scope=
            'The previously posed cap and meridian metric remain fixed. Every accepted update passes all four sampled geometric extrema on both complete selection grids. A smaller moving subset is used only for shape and chart derivatives. The two final grids record the agreed hard labels and all six derivatives. They are selection grids, not fresh independent verification or a continuous tube proof.');save()
    except Exception as err:
        doc.update(status='failed',error=str(err),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
