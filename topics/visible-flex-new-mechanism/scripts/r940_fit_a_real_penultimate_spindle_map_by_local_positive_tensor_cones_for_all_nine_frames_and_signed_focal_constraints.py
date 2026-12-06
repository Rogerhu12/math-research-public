"""Fit a real seventh-time spatial map to nine positive tensors and both signed focal curvatures."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy import sparse
from scipy.spatial import cKDTree
import clarabel
import r940_move_the_actual_second_and_penultimate_spindle_frames_against_all_nine_common_metric_constraints_and_their_repaired_dual_loads as prior
import r940_define_one_smooth_material_metric_from_the_complete_positive_gram_tensors_at_fixed_spindle_times as reference

fit,rep,tm,read=prior.fit,prior.rep,prior.tm,prior.read


def cone(A):
    return np.stack(((A[...,0,0]+A[...,1,1])/2,(A[...,0,0]-A[...,1,1])/2,A[...,0,1]),axis=-1)


def prepare(layouts,geoms,hard):
    cap=cKDTree(hard['cover']);waist=cKDTree(hard['X']);fill=float(hard['fill'])
    fields=[];nom=[];foci=[];catalog=[]
    def radii(X):
        room=min(cap.query(X)[0]-fill,waist.query(X)[0],X[2]-.052)-.001
        return [r for r in np.unique(np.minimum([.065,.16,.28],.93*room)) if r>.015]
    for k,(d,shared) in enumerate(layouts):
        li=np.linalg.inv(np.linalg.cholesky(shared['metric']));B=li@d['G']@li.transpose(0,2,1)
        ev,V=np.linalg.eigh(B);E=abs(ev-1).max(axis=1);tangent=fit.tangent(d['W'])
        count=0
        for i in np.argsort(E)[::-1]:
            if E[i]<.32 or count==13:break
            X=d['W'][0,i]
            if any(np.linalg.norm(X-Y)<.075 for Y in nom):continue
            rr=radii(X)
            if not rr:continue
            nom.append(X);count+=1
            for h in (0,1):
                v=tm.normalized(V[i,:,h]@li[i]@tangent[i])
                for r in rr:fields.append(tm.Field(X,v,v,r,1))
    for j,d in enumerate(geoms):
        K,V,_,_=tm.field_rows(d['W'],d['N']);catalog.append((d,K,V))
        peak=abs(K).max(axis=1);count=0
        for i in np.argsort(peak)[::-1]:
            if peak[i]<2.74 or count==16:break
            X=d['W'][0,i]
            if any(np.linalg.norm(X-Y)<.045 for Y in foci):continue
            rr=radii(X)
            if not rr:continue
            foci.append(X);count+=1
            for h in (0,1):
                for r in rr:fields.append(tm.Field(X,d['N'][i],V[i,h],r,2))
    return fields,catalog,dict(metric_sites=len(nom),focal_sites=len(foci),spatial_fields=len(fields))


def select(layouts,fields):
    out=[]
    for d,shared in layouts:
        A=shared['all_material_tensors'];L=np.linalg.inv(np.linalg.cholesky(shared['metric']))
        G=L[:,None]@A@L.transpose(0,2,1)[:,None]
        E=shared['actual_error'];ids=list(np.argsort(E)[-190:]);ids.extend(np.arange(0,len(E),max(1,len(E)//65)))
        for f in fields:
            inside=f.scalar(d['W'][0])[0]
            if len(inside):ids.extend(inside[np.argsort(E[inside])[-4:]])
        ids=np.unique(ids);sub=rep.subset(d,ids);eig=G[ids]
        slope=rep.gradG(sub,[(False,f) for f in fields]).transpose(0,3,1,2)
        dG=L[ids,None]@slope@L[ids,None].transpose(0,1,3,2)
        out.append((ids,eig,cone(dG)))
    return out


def model(rows,layouts,catalog,fields,area_arrays,area_offsets=None,peak_drop=.024,target_drop=.012,bend_weight=.065,active_slot=7):
    n=len(fields);m=sum(len(z[0]) for z in rows);N=2*n+3*m+2;ispec=N-2;ibend=N-1
    ri=[];ci=[];va=[];b=[];cones=[]
    def block(value,columns):
        first=len(b);b.extend(np.asarray(value).ravel())
        for ids,idx,vals in columns:
            vals=np.asarray(vals);keep=vals!=0
            ri.extend((first+np.broadcast_to(ids,vals.shape)[keep]).ravel())
            ci.extend(np.broadcast_to(idx,vals.shape)[keep].ravel());va.extend(vals[keep].ravel())
    def linear(A,B): 
        A=sparse.coo_matrix(A);block(B,[(A.row,A.col,A.data)])
    I=sparse.eye(n,format='csr');Z=sparse.csr_matrix((n,N-2*n))
    linear(sparse.vstack((sparse.hstack((I,-I,Z)),sparse.hstack((-I,-I,Z)),sparse.hstack((0*I,I,Z)))),np.r_[np.zeros(2*n),np.full(n,.095)])
    row=np.zeros(N);row[n:2*n]=[f.lip for f in fields];linear(row[None,:],np.array([.18]))
    hmax=max(float(abs(K).max()) for d,K,V in catalog)
    for d,K,V in catalog:
        ab=abs(K).max(axis=1);ids=list(np.argsort(ab)[-150:])
        for f in fields:
            inside=f.scalar(d['W'][0])[0]
            if len(inside):ids.extend(inside[np.argsort(ab[inside])[-3:]])
        ids=np.unique(ids);dz=np.stack([tm.derivatives(f,d['W'][0,ids],d['N'][ids],K[ids],V[ids],None,None)[0] for f in fields],axis=-1)
        for sign in (-1,1):
            a=np.zeros((len(ids)*2,N));a[:,:n]=sign*dz.reshape(-1,n);a[:,ibend]=-1
            linear(a,(hmax-peak_drop-sign*K[ids]).ravel())
    for area_index,(d,r) in enumerate(area_arrays):
        den=np.sqrt(np.linalg.det(d['G']));q=den[:,None,None]*np.linalg.inv(d['G'])/2
        dG=rep.gradG(d,[(False,f) for f in fields])
        v=np.einsum('pij,pijl->pl',q,dG);weight=np.atleast_2d(r['weights'])
        w=weight@v/(weight@np.sqrt(np.linalg.det(r['G']))+fit.core.HARD)[:,None]
        for sign in (-1,1):
            a=np.zeros((len(w),N));a[:,:n]=sign*w;linear(a,np.full(len(w),3.5e-6)-sign*(0. if area_offsets is None else area_offsets[area_index]))
    # Two epigraph quantities have finite lower and upper bounds even if every spatial basis coefficient vanishes.
    for col,lo,hi in [(ispec,-.15,.24),(ibend,-.13,.15)]:
        a=np.zeros((2,N));a[0,col]=1;a[1,col]=-1;linear(a,np.array([hi,-lo]))
    cones.append(clarabel.NonnegativeConeT(len(b)));start=0
    current=max(float(shared['actual_error'].max()) for d,shared in layouts)
    target=current-target_drop;t=(1+target)/(1-target)
    for ids,forms,change in rows:
        for i,A in enumerate(forms):
            pivot=2*n+3*(start+i);base=cone(A)
            for j in range(len(A)):
                for side in (0,1):
                    scale,ysign=(1.,-1.) if side==0 else (-t,1.)
                    data=[(np.arange(3),pivot+np.arange(3),np.full(3,ysign)),(np.array([0]),np.array([ispec]),np.array([-1.]))]
                    if j==active_slot:
                        C=change[i].T
                        data.append((np.arange(3)[:,None],np.arange(n)[None,:],scale*C))
                    block(-scale*base[j],data);cones.append(clarabel.SecondOrderConeT(3))
        start+=len(ids)
    A=sparse.coo_matrix((va,(ri,ci)),shape=(len(b),N)).tocsc();rhs=np.asarray(b)
    objective=np.zeros(N);objective[n:2*n]=3e-5;objective[ispec]=1;objective[ibend]=bend_weight
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=120;settings.max_threads=1;settings.time_limit=120
    s=clarabel.DefaultSolver(sparse.csc_matrix((N,N)),objective,A,rhs,cones,settings).solve()
    z=np.asarray(s.x)
    return z[:n],dict(status=str(s.status),variables=N,rows=A.shape[0],nonzeros=A.nnz,metric_sites=m,target_relative_error=target,
        model_metric_slack=float(z[ispec]),model_bend_slack=float(z[ibend]),baseline_peak=hmax,
        primal_residual=float(s.r_prim),dual_residual=float(s.r_dual)),(A,rhs,objective,z)

def main(cfg,src,out):
    start=time.perf_counter();events=[]
    def emit(event,**kw):
        data=dict(event=event,seconds=time.perf_counter()-start,**kw);events.append(data)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_FREE_NINE_FORM_SPATIAL_MOVE',json.dumps(data,allow_nan=False),flush=True)
    field0,co0,_=prior.live.coefficients(src,[None,'full-nine-time-spatial-7.npz'],False)[8]
    layouts=[];physical=[];refs=[]
    for k in (0,1):
        D=read(src/f'full-nine-time-actual-surface-7-{k}.npz');g=read(src/f'common-metric-full-{k}.npz')
        if not np.array_equal(D['x'],g['x']) or not np.array_equal(D['G'],g['all_material_tensors'][:,7]):raise ArithmeticError('Layout mismatch')
        layouts.append((D,g));r=read(src/f'accepted-joint-reference-{k+2}.npz');refs.append(r)
        physical.append(fit.moved(read(src/f'accepted-true-positive-time-world-7-{k}.npz'),field0,co0))
    local=fit.moved(read(src/'accepted-true-positive-time-world-7-2.npz'),field0,co0)
    S=read(src/'full-nine-time-penultimate-physical-shell.npz');hard=read(src/'actual-positive-pair-hard-clearance-7.npz')
    geoms=[S,local]+[d for d,_ in layouts]+physical
    area_arrays=[(dict(d,weights=r['weights']),r) for d,r in zip([d for d,_ in layouts]+physical,refs+refs,strict=True)]
    fields,catalog,info=prepare(layouts,geoms,hard);rows=select(layouts,fields)
    baseline=[float(g['actual_error'].max()) for _,g in layouts]
    roller=tm.combined.measured.rolling.RollingPairs()
    def roll(groups):
        ss,near,*ds=groups;P,N=rep.world_cloud(ds,near,ss,hard);r=roller.read(P,N,fit.RAD)
        return np.array([[a['maximum_inverse_radius'],a['maximum_penetration']] for a in r['signs']])
    balls=roll(geoms);basek=max(float(abs(K).max()) for d,K,V in catalog)
    emit('original',**info,measured_curve=[float(abs(K).max()) for d,K,V in catalog],rolling=balls.tolist(),common=baseline,
         material_nodes=[len(z[0]) for z in rows])
    c,report,arrays=model(rows,layouts,catalog,fields,area_arrays)
    A,rhs,obj,z=arrays;sparse.save_npz(out/'signed-local-and-nine-tensor-model.npz',A)
    np.savez_compressed(out/'measured-conic-proposal.npz',b=rhs,objective=obj,solution=z,**fit.field_data(fields,c))
    emit('finite_model',**report)
    if not np.isfinite(c).all():return
    # The exact physical maps are selected by their actual material, curvature, area and rolling results.
    for alpha in (1.,.68,.40,.23,.13,.065):
        coeff=alpha*c;keep=np.abs(coeff)>1.e-10;fs=[f for f,b in zip(fields,keep,strict=True) if b];coef=coeff[keep]
        derivative_bound=float(sum(abs(a)*f.lip for f,a in zip(fs,coef,strict=True)))
        if derivative_bound>=.49:continue
        result=[fit.moved(d,fs,coef) for d in geoms];newk=max(float(abs(d['K']).max()) for d in result)
        outballs=roll(result);area=[];metrics=[];shared=[]
        for d,(a,r) in zip(result[2:],area_arrays,strict=True):area.extend((fit.area(dict(d,weights=r['weights']),r)-fit.area(a,r)).tolist())
        for i,(d,g) in enumerate(layouts):
            allG=g['all_material_tensors'].copy();allG[:,7]=result[2+i]['G'];ref=reference.common_metric(allG,cfg['mu'])
            metrics.append(float(ref['actual_error'].max()));shared.append(dict(x=d['x'],u=d['u'],all_material_tensors=allG,**ref))
        fail=[]
        if max(metrics)>=max(baseline)-.0001 or max(np.asarray(metrics)-baseline)>.0002:fail.append('common_metric')
        if newk>=basek-.0005:fail.append('curvature')
        if np.max(np.abs(area))>.000008:fail.append('area')
        if np.any(outballs>balls+np.array([.0003,.0000007])):fail.append('ordered_balls')
        emit('trial',alpha=alpha,common=metrics,peak=newk,rolling=outballs.tolist(),area_changes=area,
             relative_to_current_max=float(max(metrics)-max(baseline)),derivative_bound=derivative_bound,failed=fail)
        if fail:continue
        np.savez_compressed(out/'accepted-seventh-time-free-nine-metric-spatial-controls.npz',**fit.field_data(fs,coef))
        for i,d in enumerate(result):np.savez_compressed(out/f'accepted-free-nine-metric-physical-surface-{i}.npz',**d)
        for i,d in enumerate(shared):np.savez_compressed(out/f'accepted-common-nine-metric-spatial-field-{i}.npz',**d)
        emit('accepted',alpha=alpha,active=len(coef));return
    emit('no_accepted_actual_step')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
