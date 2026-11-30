#!/usr/bin/env python3
"""Improve the actual pairs-torus metric with clamped Cartesian responses to peak strains."""
from pathlib import Path
from types import SimpleNamespace
import argparse
import importlib.util
import json
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent

def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj

stress=module("3f95_short_toroidal_stress_solve")
green=module("3f95_strong_99958_sobolev_exchange")
wall,X,D,A=stress.wall,stress.X,stress.D,stress.A
spec=X.Z.S.spectral.spectral

def emit(stage,**items):
    print(json.dumps(dict(stage=stage,**items),separators=(",",":")),flush=True)

def physical_rows(grids,c,maxrows):
    # One maximum in every material cell for each signed eigenvalue branch.
    # Peaks read from the real six-grid ancestor form a separate, finer site set.
    best={}
    tabs=[]
    for z,g in enumerate(grids):
        j=g.vals(c,[(1,0),(0,1)])
        tab=spec(j[1,0],j[0,1],g.g)
        tabs.append((j,tab))
        for branch,(val,_,_) in enumerate(tab):
            ib=np.searchsorted([0.,.015,.03,.045,.06,.075,.09,.105,.12,.14,.165,.19,.22,.26,.31,.39,.49,.63,.8],g.t,side="right")
            jb=np.floor(getattr(g,"folded_angles",g.u)/(np.pi/3)*32).astype(int).clip(0,31)
            it,iu=np.nonzero(val>=.65*np.max(val))
            if not len(it):continue
            for l in np.argsort(val[it,iu])[::-1]:
                a,b=int(it[l]),int(iu[l])
                key=(ib[a],jb[b],branch)
                v=float(val[a,b])
                if key not in best or v>best[key][0]:
                    best[key]=(v,z,a,b,branch)
    found=sorted(best.values(),reverse=True)
    if not found:raise ArithmeticError("No real active physical strain sites")
    chosen=found[:maxrows]
    score,G,records=[],[],[]
    for v,z,i,j,b in chosen:
        g=grids[z]
        p,q=tabs[z][1][b][1:]
        r0,ang0=g.fac[1,0];r1,ang1=g.fac[0,1]
        row=np.outer(r0[i],p[i,j]@ang0[j])+np.outer(r1[i],q[i,j]@ang1[j])
        if np.max(abs(row))<1e-12:continue
        records.append((z,i,j,b));score.append(v);G.append(row)
    return np.asarray(score),np.asarray(G),records,tabs

def peak_directions(grids,c,H,integral_columns,limit,ell):
    values,J,sites,tabs=physical_rows(grids,c,limit)
    if len(J)<3:raise ArithmeticError("Insufficient independent physical sites")
    Z=H.inverse_rows(J)
    jflat=J.reshape(len(J),-1);zflat=Z.reshape(len(Z),-1)
    gram=jflat@zflat.T
    d=np.diag(gram)
    if d.min()<=0 or np.max(abs(gram-gram.T))>1e-9*d.max():
        raise ArithmeticError("Invalid true peak Riesz Gram")
    gram=(gram+gram.T)*.5
    scale=float(np.median(d));peak=float(values.max())
    # Each adjoint contraction is tested against the recorded physical V and U,
    # then against a direct two-sided evaluation of the same absolute branch.
    errors=[]
    for j in np.unique(np.linspace(0,len(J)-1,min(9,len(J)),dtype=int)):
        n,it,iu,b=sites[j];g=grids[n];old,tab=tabs[n]
        h=Z[j]*(peak/d[j])
        dv,du=[ang[iu]@(r[it]@h) for r,ang in (g.fac[1,0],g.fac[0,1])]
        pv,pu=tab[b][1][it,iu],tab[b][2][it,iu]
        direct=float(pv@dv+pu@du);adj=float(jflat[j]@h.ravel())
        if abs(direct-adj)>max(1e-13,1e-9*peak):
            raise ArithmeticError(("Wrong physical adjoint",direct,adj))
        v=old[1,0][it:it+1,iu:iu+1];u=old[0,1][it:it+1,iu:iu+1]
        eps=.0001
        yy=[spec(v+a*dv,u+a*du,g.g[it:it+1])[b][0].item() for a in (-eps,eps)]
        err=abs((yy[1]-yy[0])/(2*eps)-adj)
        if err>max(4e-10,1e-5*peak):raise ArithmeticError(("Wrong true strain derivative",j,b,err))
        errors.append([float(g.t[it]),float(g.u[iu]),b,adj,err])
    cols=[]
    # The simplex directions coordinate all selected peaks, including correlated
    # remote sites. Individual representers let the constrained next step pay
    # the three independently evaluated integral walls and direct curvature.
    diagnostics=[]
    for trust in (.4,1.5,6.,22.):
        lam,info=green.pairwise_simplex(gram/scale,values/peak,trust)
        h=-(trust*peak/scale)*np.tensordot(lam,Z,axes=1)
        mag=np.max(abs(h))
        if mag>2e-4:h*=2e-4/mag
        if mag>1e-14:cols.append(h)
        diagnostics.append(dict(trust=trust,**info))
    chosen=[]
    for i in range(len(J)):
        if any(abs(gram[i,k])>.91*np.sqrt(d[i]*d[k]) for k in chosen):continue
        h=Z[i]*(peak/d[i]);mag=np.max(abs(h))
        if mag>2e-4:h*=2e-4/mag
        cols.append(h);chosen.append(i)
        if len(chosen)>=32:break
    cols.extend(integral_columns)
    emit("actual_signed_peak_position_responses",site_count=len(J),independently_selected_rows=len(chosen),
         peak=peak,smoothing=ell,band_residual=H.norm_fixture,jacobian_checks=errors,simplex=diagnostics,
         support_locations=[[int(k),float(grids[z].t[i]),float(grids[z].u[j]),int(b),float(values[k])]
                            for k in chosen for z,i,j,b in [sites[k]]])
    return np.stack(cols,axis=-1)

def grids_for(p,shape):
    ps=np.array([v["peak"] for k in ("before","after") for v in p.result[k]])
    theta=np.remainder(ps[:,1],2*np.pi/3);theta=np.minimum(theta,2*np.pi/3-theta)
    t1=np.unique(np.r_[0.,1.,(np.arange(169)+.31)/169,np.linspace(0.,.25,61)])
    u1=(np.arange(109)+.381)*np.pi/(3*109)
    t2=np.unique(np.r_[0.,1.,(np.arange(231)+.714)/231,np.linspace(.015,.214,88)])
    u2=np.unique(np.r_[0.,np.pi/3,(np.arange(139)+.651)*np.pi/(3*139)])
    t3=np.unique(np.r_[.045906474820143886,.16101438848920863,ps[:,0]])
    u3=np.unique(np.r_[0.,np.pi/3,theta,(np.arange(421)+.29)*np.pi/(3*421)])
    return [wall.Mesh(p,t,u,shape,k) for t,u,k in ((t1,u1,"training"),(t2,u2,"staggered"),(t3,u3,"ancestor_peaks"))]

def inward_planes(value, jacobian, bounds, weight=.2):
    # At t=1 this is the original hard wall. At t<1 a nearly saturated
    # integral gains positive first-order room for the true nonlinear step.
    active=np.abs(value)>=.95*bounds
    if not np.any(active):
        return np.empty((0,jacobian.shape[1]+1)),np.empty(0)
    planes=[];rhs=[]
    for sign in (1.,-1.):
        v=sign*value[active]/bounds[active]
        d=sign*jacobian[active]/bounds[active,None]
        planes.append(np.column_stack((d,np.full(len(v),-weight))))
        rhs.append(1.-weight-v)
    return np.vstack(planes),np.concatenate(rhs)


def failed_geometry(mesh, trial, curvature_limit):
    """Locate each actual excess on the same frozen material grid."""
    jets = mesh.vals(trial, A.K)

    def inspect(row, col):
        cut = {key: values[row, col] for key, values in jets.items()}
        view = A.JetView(mesh.t[row], mesh.u[col], cut)
        return wall.B.torus.observe_field(mesh.p.port, view, None, mesh.g[row], .115)

    row, col = slice(0, len(mesh.t)), slice(0, len(mesh.u))
    original = inspect(row, col)
    found = {}
    if original["k"] > curvature_limit:
        point = original["curvature_peak"]
        found["curvature_limit"] = dict(excess=original["k"]-curvature_limit, at=[point["t"],point["u"]])
    for name, excess in original["geometry_violations"].items():
        if excess <= 0:
            continue
        if name == "curvature":
            point = original["curvature_peak"]
            found[name] = dict(excess=excess, at=[point["t"],point["u"]])
            continue
        # The named gate is a maximum of a pointwise violation. Bisect on the
        # identical physical jets and target, then check the single-site value.
        spans = [row, col]
        for axis in (0, 1):
            while spans[axis].stop-spans[axis].start > 1:
                old = spans[axis]
                mid = (old.start+old.stop)//2
                spans[axis] = slice(old.start,mid)
                val = inspect(*spans)["geometry_violations"][name]
                if val < excess-2e-13*max(1.,abs(excess)):
                    spans[axis] = slice(mid,old.stop)
        witnessed = inspect(*spans)["geometry_violations"][name]
        if abs(witnessed-excess)>2e-13*max(1.,abs(excess)):
            raise ArithmeticError(("Could not localize the observed geometry gate",name,excess,witnessed))
        found[name] = dict(excess=excess, at=[float(mesh.t[spans[0].start]),float(mesh.u[spans[1].start])],
                           site_excess=witnessed)
    return found


def constraints(grids,c,dirs,obs,base,inv,bounds):
    matrices=[];rhs=[]
    for mesh,old,b in zip(grids,obs,base):
        g,val=mesh.constraints(c,dirs,.81*old[0])
        scale=old[0] if getattr(inv,"common_inward",False) else b
        matrices.append(np.column_stack((g/scale,-np.ones(len(g)))))
        rhs.append(-val/scale)
        a,w=mesh.curvature_planes(c,dirs,max(8.56,old[2]+1e-7))
        if len(a):
            matrices.append(np.column_stack((a,np.zeros(len(a)))))
            rhs.append(w)
    if os.environ.get("ASTRA_TORUS_MEASURE_POLICY")=="observe":
        return np.vstack(matrices),np.concatenate(rhs)
    val,jac=inv.values(c,dirs)
    for sign in (1.,-1.):
        matrices.append(np.column_stack((sign*jac/bounds[:,None],np.zeros(3))))
        rhs.append((bounds-sign*val)/bounds)
    if getattr(inv,"common_inward",False):
        gate,offset=inward_planes(val,jac,bounds)
        matrices.append(gate);rhs.append(offset)
    return np.vstack(matrices),np.concatenate(rhs)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("archive","chain","manifest","data","out"):
        ap.add_argument("--"+key,type=Path,required=True)
    ap.add_argument("--steps",type=int,default=12)
    ap.add_argument("--sites",type=int,default=112)
    ap.add_argument("--common-inward",action="store_true")
    o=ap.parse_args()
    if not 30<=o.sites<=260 or not 1<=o.steps<=40:ap.error("Use 30..260 actual sites and 1..40 steps")
    o.kind="pairs";o.out.mkdir(exist_ok=False)
    stress.chain.install(X,o.chain,"chain")
    p=X.init(o);shape=p.extras[-1].shape
    if shape!=(175,278):raise ValueError(("Expected the genuine 176-span 92-mode physical family",shape))
    c=np.zeros(shape);inv=wall.Invariants(p,shape)
    inv.common_inward=o.common_inward
    origin=inv.values(c);bounds=np.maximum(1e-6,abs(origin))
    integrals=stress.integral_directions(p,shape,inv)
    meshes=grids_for(p,shape)
    desc=meshes[0].ch
    F=SimpleNamespace(nw=shape[0]+1,cap=1.,L=p.port.length,desc=desc,br=D.base)
    obs=[g.observe(c) for g in meshes];base=np.array([v[0] for v in obs])
    trust=.70;history=[];refresh=True;rebuild=0;miss=0
    for step in range(1,o.steps+1):
        if refresh:
            ell=(.018,.043,.011)[rebuild%3];H=green.RadialRiesz(F,ell)
            dirs=peak_directions(meshes,c,H,integrals,o.sites,ell)
            refresh=False;rebuild+=1
        mat,rhs=constraints(meshes,c,dirs,obs,base,inv,bounds)
        n=dirs.shape[-1]
        if os.environ.get("ASTRA_TORUS_QUADRATIC_EXCHANGE")=="1":
            if not o.common_inward or os.environ.get("ASTRA_TORUS_MEASURE_POLICY")!="observe":
                raise ValueError("The common normalized physical exchange needs the seven-grid diagnostic branch")
            exchange=module("3f95_short_toroidal_quadratic_exchange")
            result=exchange.solve(meshes,c,dirs,obs,mat,rhs,trust,emit)
        else:
            result=linprog(np.r_[np.zeros(n),1.],A_ub=mat,b_ub=rhs,
                           bounds=[(-trust,trust)]*n+[(0.,None)],method="highs")
        if not result.success:raise ArithmeticError(("Zero-position feasible LP failed",result.message))
        delta=np.einsum("rcd,d->rc",dirs,result.x[:n],optimize=True)
        chosen=None
        rejected=[]
        scales=(1.,.5,.25,.125,.0625,.03125,.015625,.0078125)
        if o.common_inward:scales+=(.00390625,.001953125,.0009765625)
        for alpha in scales:
            trial=c+alpha*delta
            measures=inv.values(trial)
            if not np.all(np.isfinite(measures)):raise ArithmeticError("Nonfinite integral diagnostic")
            if os.environ.get("ASTRA_TORUS_MEASURE_POLICY")!="observe" and not np.all(abs(measures)<bounds):
                if o.common_inward:
                    rejected.append(dict(alpha=alpha,integral_indices=np.flatnonzero(np.abs(measures)>=bounds).tolist(),
                                         true_integrals=measures.tolist(),integral_excess=(abs(measures)-bounds).tolist()))
                continue
            after=[g.observe(trial) for g in meshes]
            if all(v[0]<b[0] and v[1]==0 and v[2]<=max(8.615,b[2]-.000015) for v,b in zip(after,obs)):
                chosen=(trial,measures,after,alpha);break
            if o.common_inward:
                failures=[]
                for mesh,v,b in zip(meshes,after,obs):
                    cap=max(8.615,b[2]-.000015)
                    if v[0]>=b[0] or v[1]!=0 or v[2]>cap:
                        geo = failed_geometry(mesh,trial,cap) if v[1]!=0 or v[2]>cap else {}
                        failures.append(dict(mesh=mesh.name,peak=v[0],previous=b[0],at=v[4],
                                             peak_excess=v[0]-b[0],kappa=v[2],kappa_limit=cap,
                                             curvature_excess=v[2]-cap,geometry_violation=v[1],geometry_gates=geo))
                rejected.append(dict(alpha=alpha,true_integrals=measures.tolist(),failed_grids=failures))
        if o.common_inward:
            emit("true_common_inward_trial_gates",step=step,parent=p.result["selected_field"],target=p.frozen.identity,
                 predicted_common_epigraph=float(result.fun),position_norm=float(np.max(abs(delta))),
                 integral_bounds=bounds.tolist(),accepted_alpha=None if chosen is None else chosen[3],rejected=rejected)
        if chosen is None:
            trust*=.45;miss+=1;refresh=True
            emit("true_peak_step_declined",step=step,trust=trust,baseline=[v[0] for v in obs])
            if miss>=4:break
            continue
        c,measures,obs,alpha=chosen
        miss=0;trust=min(1.,trust*(1.2 if alpha>=.5 else .8))
        history.append(dict(step=step,alpha=alpha,trust=trust,grids=obs,true_integrals=measures.tolist()))
        emit("nonlinear_physical_peak_step",**history[-1])
        np.savez(o.out/"accepted.npz",c=c,base=p.result["selected_field"],target=p.frozen.identity)
        if len(history)%3==0:refresh=True
    answer=dict(parent=p.result["selected_field"],target=p.frozen.identity,source=A.sha(Path(__file__)),
                shared_riesz_source=A.sha(HERE/"3f95_strong_99958_sobolev_exchange.py"),history=history,
                baseline_integrals=origin.tolist(),frozen_integral_bounds=bounds.tolist(),before=base.tolist(),after=obs)
    if os.environ.get("ASTRA_TORUS_MEASURE_POLICY")=="observe":answer["measure_policy"]="observe"
    (o.out/"result.json").write_text(json.dumps(answer,separators=(",",":"))+"\n")
if __name__=="__main__":main()
