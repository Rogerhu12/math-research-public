"""Restore the same radial metric and two physical/adjoint fields before releasing independent full heights."""
import json
import shutil
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from joined_material import member
from frozen_shape_step import chunked,save_report
from curvature_radial_weight import CurvatureMetric
from whole_latitude_bound import boundary_comparison
from world_height_and_ray import Shape,evaluate,all_columns
from ray_graph_world import spectrum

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
        for exchange in range(8):
            rows=np.asarray(sorted(active),int);sites=np.unique(rows[:,0])
            i=np.searchsorted(sites,rows[:,0]);j=rows[:,1]
            act=P[sites];g0=base[rows[:,0],j]
            dg=np.zeros((len(g0),fun.n+1))
            for k,e in enumerate(np.eye(fun.n)):
                h=1e-7
                dg[:,k]=(fun.physical(act,e*h,d)[i,j]-fun.physical(act,-e*h,d)[i,j])/(2*h)
            h=2e-6;dg[:,-1]=(spectrum(act,d+h)[i,j]-spectrum(act,d-h)[i,j])/(2*h)
            target=np.minimum(.25*g0,1.e-5)
            bounds=[(-bound*s,bound*s) for s in fun.scales]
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
                z=chunked(P,lambda b:fun.physical(b,c,diam),8000)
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
                    q=chunked(P,lambda b:fun.packed(b,c),12000)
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
    archive=root/str(cfg['physical_archive'])
    with np.load(member(archive,cfg['parent_member'])) as a:
        P,M,d,span=a['P'],a['M'],float(a['d']),a['span']
    pathname='one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz'
    metricfile=member(archive,pathname);target=CurvatureMetric()
    with np.load(metricfile) as a:
        if not np.array_equal(target.knots,a['knots']): raise ArithmeticError('frozen knot identity')
        target.coeff[:]=a['coeff']
        directed=boundary_comparison(a,cfg['target_integral_subdivisions'])
    shutil.copyfile(metricfile,out/pathname)
    save_report(out,'full_frozen_metric_area_length_and_waist_path_test.json',directed)
    print('EXACT_SAME_FROZEN_SPHERE_AREA_AND_ALL_HARD_WAIST_ARCS',json.dumps(directed),flush=True)
    model=Shape(span);levels=[]
    for j in range(2):
        with np.load(member(archive,f'closed-sphere-two-measure-Green-fields-and-current-loads-{j}.npz')) as a:
            levels.append({k:a[k] for k in a.files})
    sample=P[np.linspace(0,len(P)-1,191,dtype=int)]
    origin=float(np.max(abs(model.physical(sample,np.zeros(model.n),d)-spectrum(sample,d))))
    if origin>2e-10:raise ArithmeticError(('world six-jet identity',origin))
    summaries=[];grads=[]
    for lv in levels:
        rr,gradient=all_columns(lv,target,model);grads.append(gradient);summaries.append(rr)
        if np.max(abs(np.array(rr['I'])-lv['frozen_prices']))>5e-13:
            raise ArithmeticError('the restored actual frozen target price changed')
    combined=np.vstack(grads)
    # Test the new physical direction independently. The old ray-only audit is reusable.
    vec=np.zeros(model.n);vec[model.scalar.n:]=grads[-1][0,model.scalar.n:]
    vec/=np.linalg.norm(vec);fd=[]
    for j,lv in enumerate(levels):
        h=3e-6
        fp=evaluate(lv,target,model,h*vec);fm=evaluate(lv,target,model,-h*vec)
        dv=(np.array(fp['I'])-fm['I'])/(2*h);exact=grads[j]@vec
        fd.append(dict(numeric=dv.tolist(),analytic=exact.tolist(),error=float(max(abs(dv-exact)/np.maximum(abs(exact),1e-7)))))
    save_report(out,'independent_vertical_field_on_both_real_frozen_sphere_charts.json',dict(fd=fd,parent=summaries,identity=origin))
    print('NEW_INDEPENDENT_VERTICAL_FIELD_AND_STORED_GLOBAL_ADJOINTS',json.dumps(dict(fd=fd,parent=summaries,identity=origin)),flush=True)
    if max(v['error'] for v in fd)>1e-3:raise ArithmeticError('new true vertical pressure derivative')
    active=set();steps=[];history=[];idx=0
    for idx in range(1,1+cfg['max_steps']):
        ans=step(P,M,d,levels,target,model,summaries,combined,active,out,idx)
        history.append(dict(index=idx,trials=ans['history']))
        save_report(out,'all_actual_coupled_height_and_radial_acceptances.json',history)
        if 'P' not in ans:
            print('FROZEN_TARGET_COUPLED_WORLD_STOP',idx,len(ans['history']),flush=True);break
        P,levels,d,summaries,active=ans['P'],ans['levels'],ans['d'],ans['model'],ans['active']
        steps.append(ans['step'])
        np.savez_compressed(out/'complete-physical-polar-sphere-after-coupled-height-and-ray-changes.npz',
                            P=P,M=M,d=d,span=span,controls=np.array(steps),slacks=ans['slacks'])
        for k,lv in enumerate(levels):
            np.savez_compressed(out/f'closed-sphere-two-measure-Green-fields-and-current-loads-{k}.npz',**lv)
        print('ACCEPTED_WORLD_HEIGHT_PLUS_SPD_ON_ONE_RADIAL_SPHERE',idx,ans['history'][-1]['alpha'],d,
              float(max(abs(ans['step'][model.scalar.n:]))),ans['slacks'].tolist(),json.dumps(summaries),flush=True)
        if idx<cfg['max_steps']:
            combined=np.vstack([all_columns(lv,target,model)[1] for lv in levels])

if __name__=='__main__':main()
