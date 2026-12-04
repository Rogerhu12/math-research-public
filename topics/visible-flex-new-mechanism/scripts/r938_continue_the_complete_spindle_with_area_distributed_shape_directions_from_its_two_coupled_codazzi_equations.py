"""Refine the full fixed-metric spindle from the recorded two-Codazzi position and its Gauss hull."""
import argparse
import copy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
from scipy.spatial import cKDTree
import r938_integrate_the_gaussian_and_signed_shape_exchange_on_the_current_complete_spindle_without_redeveloping_the_cauchy_prefix as parent
import r938_differentiate_the_angular_codazzi_moments_of_one_complete_spindle_position_in_its_fixed_material_chart as coupled
import r938_integrate_the_physical_gauss_hull_over_the_full_spindle_and_solve_a_sobolev_regularized_shape_step as integral
import r938_propagate_the_true_two_ended_mean_shape_of_the_spindle_through_each_material_gauss_hull as guard
ex=parent.ex
sp=ex.sp
prior=parent.pred


def restrict(g,ids):
    h=copy.copy(g);ids=np.asarray(ids,dtype=int)
    h.s=g.s[ids];h.u=g.u[ids];h.base=g.base[:,ids];h.param=tuple(q[ids] for q in g.param)
    h.f=([q[ids] for q in g.f[0]],[[z[ids] for z in q] for q in g.f[1]])
    return h


def witnesses(g,W,B,op):
    f,ga,df=ex.geometry_and_errors(W,g.param,B,op['positive_sign']);p,v,acc,lam,lp=g.param
    gram,k,n,area,rad=sp.geometry(W,lam,p);flags=np.isfinite(df)
    picked=[]
    for val,valid in ((gram,None),(k,None),(abs(f[9]-f[10]),None),(df,flags),(rad,None)):
        ids=np.arange(len(k)) if valid is None else np.flatnonzero(valid)
        chosen=ex.old.worst(val[ids],g.s[ids],g.u[ids],op,op['probe_family_sites'])
        picked.extend(ids[chosen].tolist())
    # Retain both moving ends of the actual most intrusive full-probe ball pairs.
    X,N=sp.half_cloud(W[0],n,g.fixed);half=len(X)//2;free=len(k)
    tree=cKDTree(X);i=np.arange(len(X))
    for sg in (-1,1):
        dist,j=tree.query(X+sg*N/B,k=10)
        ok=(np.sum((X[j]-X[:,None])**2,axis=2)>1e-19)&(((i%half<free)[:,None])|(j%half<free))
        dd=np.where(ok,dist,np.inf);jj=np.argmin(dd,axis=1);v=dd[i,jj]
        for a in np.argsort(v,kind='stable')[:op['probe_ball_pairs']]:
            if not np.isfinite(v[a]):continue
            x=a%half;y=j[a,jj[a]]%half
            if x<free:picked.append(int(x))
            if y<free:picked.append(int(y))
    return np.unique(picked)


def quadrature(bank,stride,shifts):
    nr,nc=bank['s'].shape
    ri=np.unique(np.r_[0,np.arange(shifts[0],nr,stride[0]),nr-1]).astype(int)
    ui=np.arange(shifts[1],nc,stride[1],dtype=int)
    ix=(ri[:,None]*nc+ui[None,:]).ravel()
    return ix,(len(ri),len(ui))


def plan(bank,grid,op,i,wids):
    rows,cols=np.indices(bank['s'].shape)
    rows=rows.ravel();cols=cols.ravel();t=grid.s
    reserve=((31*rows+37*cols+17*rows*cols+9*i)%103<op['reserved_percent'])&(rows>0)&(rows+1<bank['s'].shape[0])
    reserve[wids]=False
    h=np.flatnonzero(~reserve)
    coarse=(rows%op['coarse_stride'][0]==i)&(cols%op['coarse_stride'][1]==(2+i)%op['coarse_stride'][1])
    thin=np.zeros(len(t),dtype=bool)
    for a,b in op['physical_windows']:thin|=(t>=a)&(t<=b)
    anchors=(coarse|((rows==0)|(rows+1==bank['s'].shape[0]))|(thin&((rows+cols)%op['band_stride']==0)))[h]
    return h,np.flatnonzero(anchors),reserve


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];ctx.prec=160
    start=time.perf_counter_ns();out=args.out;out.mkdir(parents=True,exist_ok=True)
    doc=dict(status='restore',old_optimizations=0,old_Cauchy=0,steps=[],refreshes=[],held=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;temp=out/'summary.tmp'
        temp.write_text(json.dumps(doc,allow_nan=False)+'\n');temp.replace(out/'summary.json')
    try:
        save();files=[]
        for pin in cfg['files']:
            path=args.parent/pin.get('as_name',pin['name']);files.append(path)
            with path.open('rb') as fd:
                if path.stat().st_size!=pin['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=pin['sha256']:raise ValueError('Source file mismatch')
        exact=json.loads(files[0].read_bytes());receipt=json.loads(files[3].read_bytes());last=json.loads(files[9].read_bytes())
        if (last['status']!='complete_cartesian_physical_codazzi_exchange' or last['fixed_metric']!=cfg['files'][0]['sha256'] or
            last['fixed_metric']!='62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77'):
            raise ValueError('The certified positive-annulus normal sign belongs to a different metric')
        sel=prior.cc.gate.sel;ref=exact['original_radius'];knobs=receipt['selected']['knobs'];clock=exact['metric']
        left=list(map(arb,receipt['true_initial_metric_jets']));right=sel.ar(F(ref['v1']))+arb(receipt['endpoint_corrections'][1][1])
        M=sel.Material(ref,left,right,dict(clock_knots=clock['clock_knots'],endpoint_fraction=clock['collar_fraction']))
        M.delta=[[arb(v) for v in row] for row in receipt['endpoint_corrections']]
        M.center=np.array([[float(v.mid()) for v in row] for row in M.delta]);H=float(F(exact['H']));P=float(F(exact['P']));B=5/H
        doc['radial_gauss_hull']=[]
        for parts in op['radial_gate_parts']:
            doc['radial_gauss_hull'].append(guard.screen(M,knobs,F(exact['H']),parts,op['radial_sweeps']));save()
        if any(q['excluded'] for q in doc['radial_gauss_hull']):
            doc.update(status='excluded_by_true_hard_end_mean_gauss_hull',fixed_metric=cfg['files'][0]['sha256'],columns=0,
                scope='A directed whole-cell necessary condition excluded this fixed metric with its true two ends. No new world direction or original shape solve was executed.');save();return
        names=('codazzi_controls','adaptive_controls','gauss_controls','signed_projection_controls','extremum_controls','projection_controls','original_world_label_controls')
        saved={};banks=[]
        for i in range(2):
            with np.load(files[1+i],allow_pickle=False) as g,np.load(files[7+i],allow_pickle=False) as f:
                if not np.array_equal(g['material_s'],f['material_t']) or not np.array_equal(g['material_u'],f['material_u']) or not np.array_equal(g['control'],f[names[-1]]):raise ValueError('Original material mismatch')
                if any(k in saved and not np.array_equal(saved[k],f[k]) for k in names):raise ValueError('Shape coefficient history differs')
                saved={k:f[k] for k in names}
                banks.append(dict(H=H,s=f['material_t'],u=f['material_u'],six=f['material_six'],p=g['evaluation_target_radius'],lam=g['evaluation_target_speed']))
        basis=sp.Basis(M.L,op['radial_knots'],op['modes'])
        fixed=sp.hard_samples(files[4],files[5],files[6],P,H,*op['hard_strides'])
        dense=sp.hard_samples(files[4],files[5],files[6],P,H,*op['held_hard_strides'])
        full=[prior.last.Grid(b,basis,M,knobs,op['selection'][i],dense,op,True) for i,b in enumerate(banks)]
        wspec=[quadrature(banks[i],op['weak_stride'][i],op['weak_shift'][i]) for i in range(2)]
        plans=[plan(b,g,op,i,wspec[i][0]) for i,(b,g) in enumerate(zip(banks,full,strict=True))]
        probes=[restrict(g,h) for g,(h,_,_) in zip(full,plans,strict=True)]
        for q in probes:q.fixed=fixed
        weak=[coupled.WeakRows(restrict(g,wids),shape,op) for g,(wids,shape) in zip(full,wspec,strict=True)]
        energy=[integral.MaterialEnergy(q,B,op) for q in weak]
        wi=[np.searchsorted(h,wids) for (h,_,_),(wids,_) in zip(plans,wspec,strict=True)]
        z=np.zeros(3*basis.n);world=[q.base.copy() for q in probes];weights=np.asarray(op['merit_weights'])
        def measure(grids,W,weak_jet):
            reports=[ex.readings(g,u,B,H,op) for g,u in zip(grids,W,strict=True)]
            extra=[w.report(j) for w,j in zip(weak,weak_jet,strict=True)]
            bulk=[q.report(j) for q,j in zip(energy,weak_jet,strict=True)]
            peaks=np.r_[np.max([r[0] for r in reports],axis=0),np.max([r[0] for r in extra],axis=0),max(r[0] for r in bulk)]
            return float(weights@np.log1p(peaks)),peaks,[dict(physical=a[1],weak=b[1],energy=c[1]) for a,b,c in zip(reports,extra,bulk,strict=True)]
        score,peak,initial=measure(probes,world,[w[:,j] for w,j in zip(world,wi,strict=True)])
        doc.update(columns=len(z),fixed_metric=cfg['files'][0]['sha256'],initial_score=score,initial=initial,weak_shapes=[list(w.shape) for w in weak],
            probe_sizes=[len(q.s) for q in probes],reserve_sizes=[int(x[2].sum()) for x in plans]);save()
        stalls=0
        for it in range(op['iterations']):
            if it%op['refresh_interval']==0 or stalls:
                ids=[np.union1d(x[1],witnesses(q,w,B,op)) for q,w,x in zip(probes,world,plans,strict=True)]
                grids=[restrict(q,j) for q,j in zip(probes,ids,strict=True)]
                doc['refreshes'].append(dict(iteration=it,working=[len(j) for j in ids]));save()
            states=[w[:,j] for w,j in zip(world,ids,strict=True)]
            weak_current=[w[:,j] for w,j in zip(world,wi,strict=True)]
            dy,sol,der=integral.exchange(grids,states,weak,weak_current,energy,peak,B,H,op,it)
            row=dict(iteration=it,center=z.tolist(),linear_solves=sol,weak_derivative_checks=der,trials=[],probes=[],accepted=0.)
            doc['steps'].append(row);save()
            if dy is None:row['reason']='No new working direction';save();break
            allD=[q.change(dy) for q in probes]
            mag=np.max([np.linalg.norm(d,axis=2).max(axis=1) for d in allD],axis=0)
            scale=float(min(1.,np.min(np.array(op['jet_trust'])/mag.clip(1e-15))))
            dy*=scale;allD=[d*scale for d in allD]
            D=[d[:,j] for d,j in zip(allD,ids,strict=True)];working=[]
            row.update(direction=dy.tolist(),probe_trust_scale=scale,probe_displacements=(mag*scale).tolist());save()
            weak_D=[d[:,j] for d,j in zip(allD,wi,strict=True)]
            for f in op['fractions']:
                trial=[w+f*d for w,d in zip(states,D,strict=True)]
                try:val,pk,_=measure(grids,trial,[w+f*d for w,d in zip(weak_current,weak_D,strict=True)])
                except (ValueError,np.linalg.LinAlgError) as error:
                    row['trials'].append(dict(factor=f,error=str(error)));continue
                row['trials'].append(dict(factor=f,merit=val,peaks=pk.tolist()))
                working.append((val,f))
            # The final decision and every physical budget use the full probe sets themselves.
            # Include the smallest tested step when the best few working estimates overpredict.
            factors=[f for val,f in sorted(working)[:op['probe_trials']]]
            if working and min(f for _,f in working) not in factors:factors.append(min(f for _,f in working))
            winner=None
            for f in factors:
                trial=[w+f*d for w,d in zip(world,allD,strict=True)]
                try:val,pk,_=measure(probes,trial,[w[:,j] for w,j in zip(trial,wi,strict=True)])
                except (ValueError,np.linalg.LinAlgError) as error:
                    row['probes'].append(dict(factor=f,error=str(error)));save();continue
                ok=bool(np.all(pk<=peak+op['true_slack']));row['probes'].append(dict(factor=f,merit=val,peaks=pk.tolist(),guard=ok));save()
                if ok and val<score-op['step_floor'] and (winner is None or val<winner[0]):winner=val,f,pk,trial
            if winner is not None:
                score,f,peak,world=winner;z+=f*dy;row['accepted']=f;stalls=0
            else:stalls+=1
            row.update(merit=score,actual_peaks=peak.tolist(),selected=z.tolist(),stalls=stalls)
            np.savez_compressed(out/'area-gauss-hull-sobolev-controls.npz',bulk_controls=z,**saved);save()
            if stalls>=op['stop_after_stalls']:break
        for i,(g,plan0) in enumerate(zip(full,plans,strict=True)):
            b=banks[i]
            reserve=plan0[2];g.unseen=reserve.reshape(g.full_shape);W=g.base+g.change(z)
            _,actual=ex.readings(g,W,B,H,op);aud=restrict(g,np.flatnonzero(reserve));_,test=ex.readings(aud,W[:,reserve],B,H,op)
            checks=[]
            for stride,shift in zip(op['held_weak_stride'],op['held_weak_shift'],strict=True):
                ix,rows=quadrature(b,stride,shift);ws=coupled.WeakRows(restrict(g,ix),rows,op)
                _,rep=ws.report(W[:,ix]);_,value=integral.MaterialEnergy(ws,B,op).report(W[:,ix])
                checks.append(dict(shape=list(rows),mass=ws.mass,weak=rep,energy=value))
            item=g.full_return(out,i,z,saved[names[0]],saved[names[-1]],op);src=out/item['object']['name']
            with np.load(src,allow_pickle=False) as f:contents={k:f[k] for k in ('material_t','material_u','material_six','arc_six','local_refinement_breaks','modes')}
            path=out/('whole-spindle-after-area-gauss-hull-refinement-%d.npz'%i)
            np.savez_compressed(path,**contents,bulk_controls=z,**saved);src.unlink()
            item['object']=dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
            doc['held'].append(dict(world=item,reserved=test,complete=actual,independent_weak=checks));save()
        doc.update(status='complete_spindle_area_gauss_hull_sobolev_directions',scope='Both complete old shape grids are retained. Reserved checkerboard sites were omitted from this run during working witness selection, trial selection and probe checks. At the final stage they and both entire grids are evaluated. Both Codazzi equations and the new area-weighted Gauss-hull energy are measured using two independent structured quadratures at the final stage. The bulk energy uses the target area and the physical normal of the candidate. All principal curvatures, contact distances and metric extrema are measured on the same physical candidate after each proposal. Sampled pairs are numerical diagnostics.');save()
    except Exception as e:
        doc.update(status='failed',error=str(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
