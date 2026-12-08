"""Exchange complete material fibers and check every accepted physical shape."""
import json
import os
import time

import numpy as np

import r940_solve_the_full_marked_torus_relative_matrix_inequalities_in_phasewise_world_affinities_with_a_physical_reach_and_procrustes_certificate as affine
import r940_repair_the_fourteenth_torus_at_its_true_focal_extrema_and_initial_diameter_before_advancing_the_full_metric as repair
import r940_release_both_rigid_material_origins_on_a_closed_torus_and_reprice_the_true_world_markers as origin
import r940_advance_the_eleventh_periodic_torus_in_conformal_and_independent_material_directions_with_moving_macroscopic_witnesses as source


old,chart,END,MARK=source.old,source.chart,source.END,source.MARK


def read_parent():
    scene,H,bg,replay=source.restore()
    key=os.environ.get('RETURNED_PHYSICAL_PARENT','eleven')
    if key=='eleven':return scene,H,replay,None,None,None
    if key!='advanced':raise ValueError('unrecognized physical parent')
    from pathlib import Path
    loc=list(Path('saved-registered-inputs').rglob('actual-torus-after-dirac-and-material-fields-with-free-endpoint-witnesses.npz'))
    if len(loc)!=1:raise ArithmeticError('missing or duplicated actual fourteen-step parent')
    d=np.load(loc[0])
    bw,bq=source.cf.Basis(7,4),source.cf.Basis(3,2)
    ancestor=scene
    for v,q in zip(d['world_steps'],d['material_steps']):
        scene=source.joint.Total(scene,bw,bq,d['clock'],v,q)
    def HH(u):
        h=H(u);phi=bg(u)
        for db in d['metric_steps']:h=source.joint.common(h,phi,db)
        return h
    x=chart.grid(96,32);ii=np.arange(21,len(x),137)
    audit=[]
    for j in (0,18,31,47):
        w=scene.six(float(d['phase'][j]),x[ii])
        audit.append(abs(w-d['six'][j].reshape(-1,6,3)[ii]).max(axis=(0,2)).tolist())
    if np.max(audit)>2e-7:raise ArithmeticError('advanced input physical replay')
    return scene,HH,dict(advanced=audit,previous=replay),ancestor,d['witness'],d['weights']


def field_tables(scene,H,x,t):
    rows=[]
    for start in range(0,len(x),180):
        u=x[start:start+180]
        W=old.sample(scene,u,t)
        rows.append(np.linalg.solve(np.linalg.cholesky(H(u))[None],W[:,:,1:3]))
    return np.concatenate(rows,axis=1)


def transformed(E,control_time,C,t):
    wt=affine.time_basis(control_time,t)
    P=np.einsum('tj,jab->tab',wt,C)
    return np.einsum('tpia,tab,tpjb->tpij',E,P,E,optimize=True)


def local_center(E,knots,control,t,fine):
    G=transformed(E,knots,control,t)
    stages=old.base.FINE if fine else ((32.,.009),(190.,.0008),(980.,.00015))
    H,info=old.base.fit(G.swapaxes(0,1),stages=stages)
    H*=np.cosh(info['soft_value'])[:,None,None]
    z=np.linalg.inv(np.linalg.cholesky(H))
    e=np.linalg.eigvalsh(z[None]@G@z.swapaxes(1,2)[None])
    score=np.max(abs(e-1),axis=(0,2))
    return H,score,float(info['unrestricted_log_lower'].max())


def spread(x,score,chosen,count):
    selected=list(chosen)
    threshold=.037
    for p in np.argsort(-score):
        if p in selected:continue
        if selected:
            diff=abs(x[selected]-x[p])
            if np.linalg.norm(np.minimum(diff,1-diff),axis=1).min()<threshold:continue
        selected.append(int(p))
        if len(selected)==len(chosen)+count:break
    return selected


def finite_metric(scene,H,control,knots,t):
    n,m=99,49;x=chart.grid(n,m);targets=[];worst=0.;lower=0.
    for j in range(0,len(x),144):
        u=x[j:j+144];E=field_tables(scene,H,u,t)
        at,score,lo=local_center(E,knots,control,t,True)
        L=np.linalg.cholesky(H(u))
        targets.append(L@at@L.swapaxes(1,2))
        worst=max(worst,float(score.max()));lower=max(lower,lo)
    chartH=source.prior.spinjob.spin.FrozenChart(np.concatenate(targets),n,m)
    return chartH,worst,lower


def evaluate(scene,metric,control,knots,x,t):
    P=affine.time_basis(knots,t)@control.reshape(len(control),9);P=P.reshape(-1,3,3)
    e_all=[];qworst=None
    for j in range(0,len(x),180):
        u=x[j:j+180];T=old.sample(scene,u,t)[:,:,1:3]
        S=np.linalg.solve(metric.eval(u)[0][None],T)
        G=np.einsum('tpia,tab,tpjb->tpij',S,P,S,optimize=True)
        e_all.append(np.linalg.eigvalsh(G))
    e=np.concatenate(e_all,axis=1)
    a,b,k=np.unravel_index(abs(e-1).argmax(),e.shape)
    return dict(relative=float(abs(e[a,b,k]-1)),log=float(abs(np.log(e)).max()),
        rms=float(np.sqrt(np.mean(np.log(e)**2))),worst=[float(t[a]),*x[b].tolist(),int(k)])


def main():
    tic=time.monotonic();scene,H,replay,ancestor,support,weights=read_parent()
    repair_data=None;registration=None;coeff=np.empty(0)
    if ancestor is not None:
        scene,repair_data,ok=repair.run(scene,ancestor,H,old,chart,END,MARK,support,weights,source.response.pose_price)
        with open('physical-repair-register-for-the-fourteenth-torus.json','w') as f:
            json.dump(repair_data,f)
        if not ok:
            result=dict(parent='fourteen',full_repair=False,original=repair_data['original'],
                actual_attempts=len(repair_data['attempts']),elapsed=time.monotonic()-tic)
            with open('whole-affine-torus-physical-constraints-and-spatial-metric-exchange.json','w') as f:json.dump(result,f)
            print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
            return
        coeff=np.array([scene.restore_amount,scene.growth,scene.width,scene.growth_width])
        dinit=repair_data['accepted']['initial_diameter']
        scene,registration=origin.run(scene,H,old,chart,END,support,weights,source.response.pose_price,dinit,affine.time_basis)
        with open('entire-physical-movie-material-origin-price.json','w') as f:json.dump(registration,f)
    x=chart.grid(65,31)
    x=np.vstack([x,[[.195480620155,.3621016949],[.5075785124,.5512352941],[.1847099237,.753338983]]])
    t=np.unique(np.r_[np.linspace(0,END,33),.025,.075,.10,.1125])
    knots=np.linspace(0,END,13)
    E=field_tables(scene,H,x,t)
    w=old.sample(scene,MARK,[0,END])
    mx=np.vstack([chart.grid(79,33),MARK]);ww=old.sample(scene,mx,[0,END])[:,:,0]
    ids,weights,m0=source.response.witness(ww[0],ww[1],np.array([len(mx)-2,len(mx)-1]))
    mark=(ww[0,ids],ww[1,ids],weights)
    control=np.broadcast_to(np.eye(3),(len(knots),3,3)).copy()
    _,score,lo=local_center(E,knots,control,t,True)
    start_relative=float(score.max());best_relative=start_relative
    best=control.copy();chosen=[];runs=[]
    for level in range(5):
        chosen=spread(x,score,chosen,12 if level else 22)
        active=np.array([[i,p] for p in chosen for i in range(len(t))])
        target=max(.012,min(start_relative-.0005,.93*best_relative))
        proposal,info=affine.optimize(E,t,knots,active,target,mark,m0-.012)
        info.update(exchange=level,absolute_target=target)
        runs.append(info)
        if proposal is None:break
        cert=affine.certify_unshrinking(proposal)
        hc,ps,pl=local_center(E,knots,proposal,t,True)
        info.update(whole_mesh_relative=float(ps.max()),whole_mesh_free_log_lower=pl,
                    exact_positive_controls=cert)
        score=ps
        print('EXCHANGE',level,info['whole_mesh_relative'],info['raw_slack'],flush=True)
        if ps.max()<best_relative:
            best_relative=float(ps.max());best=proposal.copy()
    cert=affine.certify_unshrinking(best)
    dt=np.unique(np.r_[np.linspace(0,END,51),old.DEFINITION[::2]])
    metric,centerprice,centerlower=finite_metric(scene,H,best,knots,dt)
    ih=np.linspace(0,END,119);ix=(chart.grid(133,61)+[.293/133,.475/61])%1
    held=evaluate(scene,metric,best,knots,ix,ih)
    gt=np.unique(np.r_[np.linspace(0,END,93),knots])
    def stretch(times):
        return affine.roots(np.einsum('tj,jik->tik',affine.time_basis(knots,np.asarray(times)),best))
    g=old.sample(scene,chart.grid(157,65),gt)@stretch(gt)[:,None]
    gm=old.sample(scene,MARK,[0,END])@stretch([0,END])[:,None]
    geom=old.true_geo(g,gm)
    refs=old.sample(scene,chart.grid(96,32),old.DEFINITION)@stretch(old.DEFINITION)[:,None]
    actual_macro=source.response.pose_price(mark[0],mark[1]@stretch([END])[0],weights,True)[0]
    result=dict(parent=os.environ.get('RETURNED_PHYSICAL_PARENT','eleven'),starting_relative=start_relative,
        start_free_log_lower=lo,best_work_free_relative=best_relative,definition_relative=centerprice,
        definition_free_log_lower=centerlower,held119=held,geometry=geom,
        origin_max=registration and registration['max_abs'],full_repair=repair_data is not None,repair_coefficients=coeff.tolist(),repair_margin=repair_data and repair_data['accepted']['margin'],
        continuous_nonshrinking_affine_maps=len(cert),initial_witness=float(m0),final_witness=float(actual_macro),
        exchanges=runs,seconds=time.monotonic()-tic)
    np.savez_compressed('complete-torus-world-affinities-and-one-free-analytic-two-dimensional-metric.npz',
        six=refs.reshape(48,96,32,6,3),phase=old.DEFINITION,knot_time=knots,P=best,
        repair_coefficients=coeff,origin_knots=np.asarray(registration['knots'] if registration else []),
        origin_controls=np.asarray(registration['directions'] if registration else []),common_log_cholesky=metric.c,witness=mx[ids],weights=weights)
    with open('whole-affine-torus-physical-constraints-and-spatial-metric-exchange.json','w') as f:
        json.dump(dict(summary=result,replay=replay),f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
