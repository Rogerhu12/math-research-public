"""Continue the actual accepted spectral sphere at a curvature-screened fixed metric using both area measures."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from joined_material import member
from frozen_shape_step import ScalarFields, rows_for, chunked, collect, evaluate, save_report
from frozen_registered_metric import samples, green_load, report
from curvature_radial_weight import CurvatureMetric, old_curvature
from tilted_height_world import ROT, pack
from ray_graph_world import spectrum, physical, geodesic, ray_six, A


def record_fields(out,levels,body,mat,diam,span,steps,slacks,baseline):
    np.savez_compressed(out/'closed-world-after-the-two-measure-frozen-metric-corrections.npz',
                        P=body,M=mat,d=diam,span=span,all_new_coefficients=np.asarray(steps),
                        degrees=[4,2],ray_matrix=A,minima=slacks,initial_minima=baseline)
    for j,lv in enumerate(levels):
        np.savez_compressed(out/f'closed-sphere-two-measure-Green-fields-and-current-loads-{j}.npz',**lv)


def active_start(mat,base,previous):
    active=set(previous)
    for model,kind in np.unique(mat[:,:2],axis=0):
        ids=np.flatnonzero((mat[:,0]==model)&(mat[:,1]==kind))
        for i in range(6):
            if base[ids,i].min()<.8:
                active.update((int(k),i) for k in ids[np.argsort(base[ids,i])[:9]])
    return active


def step(P,mat,d,levels,radial,fun,model,gradient,previous,out,count):
    base=spectrum(P,d)
    prices=np.array([a['I'] for a in model]).ravel()
    gradient=gradient/(np.tile([2,6],2)*prices)[:,None]
    active=active_start(mat,base,previous)
    hist=[]
    for bound in (.002,.0006,.004):
        for exchange in range(7):
            rows=np.asarray(sorted(active),int);sites=np.unique(rows[:,0])
            i=np.searchsorted(sites,rows[:,0]);j=rows[:,1]
            act=P[sites];g0=base[rows[:,0],j]
            dg=np.zeros((len(g0),fun.n+1))
            for k,e in enumerate(np.eye(fun.n)):
                h=1e-7
                dg[:,k]=(physical(act,fun,e*h,d)[i,j]-physical(act,fun,-e*h,d)[i,j])/(2*h)
            h=2e-6;dg[:,-1]=(spectrum(act,d+h)[i,j]-spectrum(act,d-h)[i,j])/(2*h)
            target=np.minimum(.25*g0,1.e-5)
            bounds=[(-bound,bound)]*fun.bank[0].n+[(-.045*bound,.045*bound)]*fun.bank[1].n
            mat_lp=np.vstack((np.c_[-dg,np.zeros(len(rows))],np.c_[gradient,np.zeros(4),-np.ones(4)]))
            lp=linprog(np.r_[np.zeros(fun.n+1),1.],A_ub=mat_lp,b_ub=np.r_[g0-target,np.zeros(4)],
                       bounds=bounds+[(-.026,.026),(-1.,1.)],method='highs')
            if not lp.success:
                hist.append(dict(bound=bound,exchange=exchange,status=lp.message));break
            coeff=lp.x[:fun.n];dd=float(lp.x[-2]);slope=gradient@coeff
            if max(slope)>=-2e-9:break
            cuts=set()
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                c=alpha*coeff;diam=d+alpha*dd
                z=chunked(P,lambda b:physical(b,fun,c,diam),8000)
                minima=z.min(0)
                item=dict(step=count,bound=bound,exchange=exchange,working=len(active),alpha=alpha,
                          d=diam,slacks=minima.tolist(),worst_registered=mat[np.argmin(z,axis=0)].tolist())
                if min(minima)<=2e-6:
                    if alpha==1:
                        for k in range(6):
                            for t in np.argsort(z[:,k])[:24]:
                                if z[t,k]<3e-6:cuts.add((int(t),k))
                    hist.append(item)
                    # Pay the actual bad pair at the current base before allowing a tiny step.
                    if alpha>=.25 and exchange<4 and len(cuts-active)>=3:break
                    continue
                result=[evaluate(lv,radial,fun,c,True) for lv in levels]
                vals=np.asarray([r['I'] for lv,r in result]).ravel()
                item['real_prices']=[r for lv,r in result]
                hist.append(item)
                if np.all(vals<prices*(1-2e-8)):
                    active.update(cuts)
                    q=chunked(P,lambda b:pack(ray_six(geodesic(b),fun,c)),12000)
                    nr=[lv for lv,r in result]
                    for lv,r in result:
                        lv['frozen_prices']=np.asarray(r['I'])
                    return dict(P=q,levels=nr,d=diam,step=c,model=[r for lv,r in result],
                                active=active,slacks=minima,history=hist)
            new=len(cuts-active);active.update(cuts)
            save_report(out,'most-recent-full-field-exchange.json',hist)
            if not new:break
    return dict(history=hist)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    arc=root/str(cfg['physical_archive'])
    with np.load(member(arc,cfg['parent_member'])) as f:
        P,M,d,span=f['P'],f['M'],float(f['d']),f['span']
    with np.load(member(arc,'one-frozen-smooth-radial-material-metric-common-to-all-levels-and-steps.npz')) as f:
        failed=old_curvature(f)
    save_report(out,'curvature-obstruction-for-the-old-metric-at-one-complete-latitude.json',failed)
    print('STRICT_CURVATURE_OBSTRUCTION_ON_THE_PREVIOUSLY_FROZEN_TARGET',json.dumps(failed),flush=True)
    fun=ScalarFields(span);radial=CurvatureMetric()
    levels=[];tables=[]
    for j in range(2):
        with np.load(member(arc,f'accepted-whole-sphere-registered-Green-pair-and-frozen-radial-loads-{j}.npz')) as f:
            lv={k:f[k] for k in f.files if k not in ('radial_work','radial_adjoints','frozen_prices')}
        rows,n,waist,tail=rows_for(lv,lv['area'],lv['A'])
        levels.append(lv);tables.append(samples(rows,lv['green']))
    fit=radial.fit(tables);proof=radial.prove()
    radial.save(out/'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz')
    save_report(out,'directed-intrinsic-curvature-of-the-entire-new-registered-sphere-metric.json',dict(proof=proof,fit=fit))
    print('DIRECTED_WHOLE_NEW_TARGET_GAUSSIAN_CURVATURE_AND_CYLINDER_AND_ENNEPER_ENDS',json.dumps(dict(proof=proof,fit=fit)),flush=True)
    model=[];grad=[]
    for lv,tab in zip(levels,tables):
        rows,n,waist,tail=rows_for(lv,lv['area'],lv['A'])
        rr,eta,load,err=green_load(rows,n,waist,lv['green'],tab,radial,lv['D'],lv['X'])
        lv.update(radial_work=load,radial_adjoints=eta,frozen_prices=np.asarray(rr['I']))
        rr.update(worst_material=lv['registered'][rr['worst_index']].tolist(),legacy_J=float(lv['J']),adjoint_residual=err)
        model.append(rr);grad.extend(collect(lv,fun,load))
    print('TWO_AREA_MEASURES_AT_ONE_GEOMETRICALLY_SCREENED_TARGET',json.dumps(model),flush=True)
    gradient=np.array(grad);direction=gradient[0]/np.linalg.norm(gradient[0]);fd=[]
    for j,lv in enumerate(levels):
        h=7e-6;pos=evaluate(lv,radial,fun,direction*h);neg=evaluate(lv,radial,fun,-direction*h)
        num=(np.array(pos['I'])-neg['I'])/(2*h);th=gradient[2*j:2*j+2]@direction
        fd.append(dict(numeric=num.tolist(),adjoint=th.tolist(),max_relative=float(max(abs(num-th)/np.maximum(abs(th),1e-7)))))
    print('INDEPENDENT_FOUR_DERIVATIVES_FOR_THE_OPPOSITELY_WEIGHTED_DENSITY',json.dumps(fd),flush=True)
    if max(r['max_relative'] for r in fd)>2e-3:raise ArithmeticError('two-area adjoint verification')
    base=spectrum(P,d).min(0);active=set();steps=[];records=[]
    save_report(out,'base-frozen-geometric-target-and-actual-same-parent-costs.json',dict(fit=fit,proof=proof,base=model,fd=fd))
    for ctr in range(1,1+cfg['max_steps']):
        ans=step(P,M,d,levels,radial,fun,model,gradient,active,out,ctr)
        records.append(dict(step=ctr,history=ans['history']))
        save_report(out,'all-physical-accept-or-reject-decisions-for-this-fixed-curvature-screened-metric.json',records)
        if 'P' not in ans:
            print('NO_FURTHER_FULL_TWO_MEASURE_STEP_AT_THIS_PARENT',ctr,len(ans['history']),flush=True);break
        P,levels,d,model,active=ans['P'],ans['levels'],ans['d'],ans['model'],ans['active']
        steps.append(ans['step'])
        record_fields(out,levels,P,M,d,span,steps,ans['slacks'],base)
        print('ACTUAL_NEW_PHYSICAL_STEP_ON_THE_SAME_CURVATURE_SCREENED_MATERIAL_METRIC',
              ctr,ans['history'][-1]['alpha'],len(active),d,ans['slacks'].tolist(),json.dumps(model),flush=True)
        if ctr<cfg['max_steps']:
            gradient=np.vstack([collect(lv,fun,lv['radial_work']) for lv in levels])


if __name__=='__main__':main()
