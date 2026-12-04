"""Fit the actual latitude length together with its angle density and both material tangent columns."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
import r938_change_the_full_latitude_lengths_and_original_angular_labels_of_the_same_registered_spindle as cal
import r938_bound_the_gaussian_curvature_and_tilted_geodesic_gates_of_a_new_exact_spindle_clock as gates

sp=cal.sp


def peaks(reports,B,H):
    return np.max([[g['gram'],max(g['curvature']/B-1,0),B*g['penetration'][0],B*g['penetration'][1],
                    *g['column_errors'],max(0,g['radius']/H-1)] for g in reports],axis=0)


def smooth(basis,freq,opt):
    t=np.linspace(basis.spline.t[0],basis.spline.t[-1],181)
    n=basis.nr;m=len(freq);D=n*(2+m);parts=[]
    for i,weights in enumerate(opt['regularizer']):
        R=basis.spline(t,nu=i)/np.sqrt(len(t))
        for component in range(2+m):
            # Each spline coefficient acts on the full circle.
            C=np.zeros((len(t),D));k=component-2
            if k<0:C[:,component*n:(component+1)*n]=R*weights[component]
            else:C[:,2*n+k::m]=R*(weights[2]*freq[k])
            parts.append(C)
    return np.vstack(parts)


def directions(D,r,fam,S,nr,nm,opt):
    n=D.shape[1];design=[]
    for name,mask,fw in [('angle_only_G',np.arange(n)>=2*nr,[0,0,1,0,0,0]),
                         ('length_and_angle_G',np.r_[np.ones(nr),np.zeros(nr),np.ones(nr*nm)].astype(bool),[0,0,1,0,0,0]),
                         ('two_metric_columns_and_shape',np.ones(n,bool),opt['family_weights'])]:
        weight=np.zeros(len(r))
        for k,f in enumerate(fw):
            use=fam==k
            if f and np.any(use):
                q=r[use];den=max(float(np.max(abs(q))),1e-12)
                weight[use]=f*(.25+2.5*(abs(q)/den)**2)/np.sqrt(len(q))
        active=weight!=0
        U=D[active][:,mask]*weight[active,None];y=r[active]*weight[active]
        T=S[:,mask];mat=U.T@U+T.T@T+opt['ridge']*np.eye(mask.sum())
        d=np.zeros(n);d[mask]=cho_solve(cho_factor(mat,check_finite=False),-U.T@y,check_finite=False)
        design.append((name,d))
    # A separate minimax step works with the largest signed residuals in every active family.
    ids=[]
    for k in range(6):
        ii=np.flatnonzero(fam==k)
        if len(ii):ids.extend(ii[np.argsort(-abs(r[ii]))[:opt['active_rows']]])
    ids=np.asarray(ids,int);sgn=np.where(r[ids]<0,-1.,1.);Fk=np.eye(6)[fam[ids]]
    core=D[ids]*sgn[:,None]
    # Interior metric signs can reverse, so enforce both sides on their actual rows.
    metric=fam[ids]<3
    mat=np.vstack((np.c_[core,-Fk],np.c_[-core[metric],-Fk[metric]],np.c_[S,np.zeros((len(S),6))],np.c_[-S,np.zeros((len(S),6))]))
    rhs=np.r_[-abs(r[ids]),abs(r[ids][metric]),np.full(2*len(S),opt['lp_smooth_box'])]
    upper=np.r_[np.full(nr,opt['a_step']),np.full(nr,opt['height_step']),np.tile(opt['angle_step']/np.arange(1,nm+1),nr)]
    res=linprog(np.r_[np.zeros(n),opt['epigraph_weights']],A_ub=mat,b_ub=rhs,
                bounds=[(-v,v) for v in upper]+[(0,None)]*6,method='highs',options={'time_limit':30})
    if res.success:design.append(('physical_minimax',res.x[:n]))
    return design,dict(success=bool(res.success),message=str(res.message),rows=len(rhs),objective=float(res.fun) if res.success else None)


def metric_differential(g,z,D,r,typ):
    d=np.sin(1+np.arange(len(z))*.731)
    d=d/(1+np.max(abs(d)));eps=1e-7
    def direct(x):
        y,t,_=g.evaluate(x);p,lam=g.p,g.lam
        return np.r_[(cal.dot(y[1],y[1])-lam**2-p**2*t[1]**2)/lam**2,
            (cal.dot(y[1],y[2])-p**2*t[1]*t[2])/(lam*p),np.linalg.norm(y[2],axis=1)/p-t[2]]
    analytic=D[typ<3]@d
    return float(np.max(abs((direct(z+eps*d)-direct(z-eps*d))/(2*eps)-analytic)))


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','out','parent'):ap.add_argument('--'+key,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());opt=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    ctx.prec=160;start=time.perf_counter_ns()
    doc=dict(status='restore',steps=[],held=[],old_optimizations=0,old_pde=0,new_metric_choices=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        files=[];save()
        for pin in cfg['files']:
            p=a.parent/pin.get('as_name',pin['name']);files.append(p)
            with p.open('rb') as fd:
                if p.stat().st_size!=pin['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=pin['sha256']:raise ValueError('Paid shape or metric identity changed')
        definition=json.loads(files[0].read_bytes());paid=json.loads(files[3].read_bytes());prev=json.loads(files[9].read_bytes())
        fixed_id=cfg['files'][0]['sha256']
        if prev['status']!='complete_spindle_area_gauss_hull_sobolev_directions' or prev['fixed_metric']!=fixed_id or fixed_id!='62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77':
            raise ValueError('Wrong full world or metric')
        sel=gates.sel;ref=definition['original_radius'];clk=definition['metric'];knobs=paid['selected']['knobs']
        left=list(map(arb,paid['true_initial_metric_jets']));right=sel.ar(F(ref['v1']))+arb(paid['endpoint_corrections'][1][1])
        M=sel.Material(ref,left,right,dict(clock_knots=clk['clock_knots'],endpoint_fraction=clk['collar_fraction']))
        M.delta=[[arb(v) for v in w] for w in paid['endpoint_corrections']]
        M.center=np.array([[float(v.mid()) for v in row] for row in M.delta])
        H=float(F(definition['H']));P=float(F(definition['P']));B=5/H
        basis=sp.Basis(M.L,opt['knots'],1);freq=2*np.arange(1,opt['angular_modes']+1);S=smooth(basis,freq,opt)
        hard=[sp.hard_samples(files[4],files[5],files[6],P,H,*stride) for stride in (opt['work_hard'],opt['full_hard'])]
        work=[];full=[];reserve=[];orig=[];history=[];dims=[];diff=[]
        for i in range(2):
            with np.load(files[1+i],allow_pickle=False) as g,np.load(files[7+i],allow_pickle=False) as f:
                t=f['material_t'];v=f['material_u'];W=f['material_six']
                if not np.array_equal(t,g['material_s']) or not np.array_equal(v,g['material_u']):raise ValueError('Source material labels differ')
                active={k:f[k] for k in f.files if 'controls' in k};history.append(active)
                if i==1 and (active.keys()!=history[0].keys() or any(not np.array_equal(active[k],history[0][k]) for k in active)):raise ValueError('Source coefficients differ by resolution')
                pp=g['evaluation_target_radius'];ll=g['evaluation_target_speed'];ut,iv=np.unique(t,return_inverse=True)
                iv=iv.reshape(t.shape);pv=M.values(ut)[0][iv];la,pr=M.speed(ut,knobs);la=la[iv];pr=pr[iv]
                err=float(abs(pv-pp).max());diff.append(err)
                if err>5e-7 or abs(la-ll).max()>5e-14:raise ValueError('Frozen speed or radius changed')
                # Use the frozen definition directly on both meshes.
                dims.append(t.shape);orig.append((t,v,W,pr,la))
                row,col=np.indices(t.shape);sr,su,ar,au=opt['sample'][i];mask=((row%sr)==ar)&((col%su)==au)
                resv=((row*7+col*13)%17<3)&~mask
                def grid(j,h):
                    return cal.Surface(t[j],v[j],W[:,j],pv[j],la[j],pr[j],basis,freq,h)
                work.append(grid(mask,hard[0]));full.append(grid(np.ones_like(mask),hard[1]));reserve.append(grid(resv,hard[1]))
        n=work[0].size();z=np.zeros(n);weights=np.asarray(opt['score_weights'])
        def read(gs,x):
            val=[g.read(x,B,H) for g in gs];q=peaks(val,B,H);return float(weights@np.log1p(q)),q,val
        score,pk,base=read(work,z);initial=pk.copy()
        doc.update(fixed_metric=fixed_id,H=H,B=B,controls=n,work_sizes=[len(g.t) for g in work],baseline=base,
            radius_evaluation_difference=diff,initial_score=score);save()
        for it in range(opt['iterations']):
            row=dict(iteration=it,trials=[],accepted=0);doc['steps'].append(row)
            parts=[g.rows(z,B,opt) for g in work]
            if it==0:row['metric_differential_errors']=[metric_differential(g,z,*p) for g,p in zip(work,parts,strict=True)]
            D,r,fam=[np.concatenate([p[k] for p in parts]) for k in range(3)]
            dirs,lp=directions(D,r,fam,S,basis.nr,len(freq),opt);row['lp']=lp;best=None
            row['proposals']={k:d.tolist() for k,d in dirs};save()
            for name,d in dirs:
                for factor in opt['fractions']:
                    x=z+factor*d;ga,gt=cal.guard(x,basis.nr,freq)
                    if min(ga,gt)<=F(str(opt['chart_floor'])):
                        row['trials'].append(dict(name=name,factor=factor,chart=False));continue
                    try:sc,nk,reports=read(work,x)
                    except (ValueError,np.linalg.LinAlgError) as err:
                        row['trials'].append(dict(name=name,factor=factor,error=str(err)));continue
                    # The two working grids evaluate the identical candidate on the entire angular range.
                    allowed=np.minimum(initial,pk)+np.asarray(opt['allow_growth'])
                    ok=bool(np.all(nk<=allowed))
                    row['trials'].append(dict(name=name,factor=factor,score=sc,peaks=nk.tolist(),accepted_budget=ok,
                        global_scale_lower=float(ga),global_angle_density_lower=float(gt)))
                    if ok and sc<score-opt['min_gain'] and (best is None or sc<best[0]):best=(sc,nk,x,name,factor)
                save()
            if best is None:break
            score,pk,z,name,factor=best;row.update(accepted=factor,name=name,score=score,peaks=pk.tolist(),controls=z.tolist())
            np.savez(out/'selected-ring-controls.npz',scale_height_angle=z,radial_knots=opt['knots'],frequencies=freq);save()
        ga,gt=cal.guard(z,basis.nr,freq);doc['global_map_bounds']=[str(ga),str(gt)]
        np.savez(out/'selected-ring-controls.npz',scale_height_angle=z,radial_knots=opt['knots'],frequencies=freq)
        for i,g in enumerate(full):
            t,v,old,pr,la=orig[i];Y,th,m=g.evaluate(z);W=m.reshape(old.shape)
            arcs=W.copy();arcs[1]=W[1]/la[...,None];arcs[3]=W[3]/la[...,None]**2-W[1]*pr[...,None]/la[...,None]**3
            arcs[4]=W[4]/la[...,None]
            seam=np.linalg.norm((W-old)[:,[0,-1]],axis=-1).max(axis=2);new_u=th[0].reshape(t.shape)
            if seam.max()>3e-10 or np.max(abs((new_u-v)[[0,-1]]))>1e-12:raise ValueError('A hard rim trace moved')
            path=out/('whole-spindle-after-ring-scaling-and-angle-register-%d.npz'%i)
            np.savez_compressed(path,material_t=t,material_u=new_u,preliminary_u=v,material_six=W,arc_six=arcs,
                scale_height_angle=z,radial_knots=opt['knots'],frequencies=freq,**history[i])
            doc['held'].append(dict(raw_shape=list(t.shape),seams=seam.tolist(),baseline=g.read(np.zeros(n),B,H),
                full=g.read(z,B,H),held_back=reserve[i].read(z,B,H),material_shift=float(np.max(abs(new_u-v))),
                object=dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())));save()
        doc.update(status='complete_homothetic_latitude_and_angular_register',scope='One fixed target metric, the same physical candidate on both full grids, and both entire unchanged hard donors. The strictly positive angular chart is global. Changing a or height changes the world. The angle alone reparametrizes that world. All reported metric, curvature, normal contacts and interior sites are finite readings.');save()
    except Exception as err:
        doc.update(status='failed',error=str(err),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
