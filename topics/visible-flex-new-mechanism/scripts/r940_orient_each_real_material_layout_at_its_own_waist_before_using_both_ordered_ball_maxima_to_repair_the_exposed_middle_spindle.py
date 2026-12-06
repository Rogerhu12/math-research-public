"""Repair the physical surface at an existing time where the independent material registration revealed new curvature."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy import sparse
from scipy.spatial import cKDTree
import clarabel
import r940_preserve_the_true_pareto_contact_step_and_fit_the_complete_signed_curvature_pencils_and_exchanged_endpoint_constraints_of_the_interior_spindle as pencil
spatial,active,prior=pencil.spatial,pencil.active,pencil.prior
fit,rep,tm=spatial.fit,spatial.rep,spatial.tm
pencil_cones=pencil.pencil_cones
cone=spatial.cone


def model(rows,layouts,catalog,fields,area_arrays,C,CI,CE,area_offsets,slot):
    n=len(fields);m=sum(len(z[0]) for z in rows);N=2*n+3*m+3;ispec=N-3;ibend=N-2;icontact=N-1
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
    linear(sparse.vstack((sparse.hstack((I,-I,Z)),sparse.hstack((-I,-I,Z)),sparse.hstack((0*I,I,Z)))),np.r_[np.zeros(2*n),np.full(n,.034)])
    row=np.zeros(N);row[n:2*n]=[f.lip for f in fields];linear(row[None,:],np.array([.09]))
    hmax=max(float(abs(K).max()) for d,K,V in catalog)
    for (d,r),offset in zip(area_arrays,area_offsets,strict=True):
        den=np.sqrt(np.linalg.det(d['G']));q=den[:,None,None]*np.linalg.inv(d['G'])/2
        dG=rep.gradG(d,[(False,f) for f in fields])
        v=np.einsum('pij,pijl->pl',q,dG);weight=np.atleast_2d(r['weights'])
        w=weight@v/(weight@np.sqrt(np.linalg.det(r['G']))+fit.core.HARD)[:,None]
        for sign in (-1,1):
            a=np.zeros((len(w),N));a[:,:n]=sign*w;linear(a,np.full(len(w),8.e-6)-sign*offset)
    # Two epigraph quantities have finite lower and upper bounds even if every spatial basis coefficient vanishes.
    for k,kprime,scale,tol in [('inv',CI,1.,.00004),('pen',CE,200.,.00000012)]:
        for sign in (-1,1):
            ix=np.flatnonzero(C['sgn']==sign);v=C[k][ix];mat=np.zeros((len(ix),N))
            mat[:,:n]=scale*kprime[ix];mat[:,icontact]=-1
            linear(mat,scale*(max(v)-v+tol))
    for col,lo,hi in [(ispec,-.15,.24),(ibend,-.65,.35),(icontact,-.09,.00002)]:
        a=np.zeros((2,N));a[0,col]=1;a[1,col]=-1;linear(a,np.array([hi,-lo]))
    cones.append(clarabel.NonnegativeConeT(len(b)));start=0
    pencil_cones(catalog,fields,hmax-.036,ibend,block,cones)
    current=max(float(shared['actual_error'].max()) for d,shared in layouts)
    target=current;t=(1+target)/(1-target)
    for ids,forms,change in rows:
        for i,A in enumerate(forms):
            pivot=2*n+3*(start+i);base=cone(A)
            for j in range(len(base)):
                for side in (0,1):
                    scale,ysign=(1.,-1.) if side==0 else (-t,1.)
                    data=[(np.arange(3),pivot+np.arange(3),np.full(3,ysign)),(np.array([0]),np.array([ispec]),np.array([-1.]))]
                    if j==slot:
                        C=change[i].T
                        data.append((np.arange(3)[:,None],np.arange(n)[None,:],scale*C))
                    block(-scale*base[j],data);cones.append(clarabel.SecondOrderConeT(3))
        start+=len(ids)
    A=sparse.coo_matrix((va,(ri,ci)),shape=(len(b),N)).tocsc();rhs=np.asarray(b)
    objective=np.zeros(N);objective[n:2*n]=3e-5;objective[ispec]=1;objective[ibend]=.25;objective[icontact]=.22
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=120;settings.max_threads=1;settings.time_limit=120
    s=clarabel.DefaultSolver(sparse.csc_matrix((N,N)),objective,A,rhs,cones,settings).solve()
    z=np.asarray(s.x)
    return z[:n],dict(status=str(s.status),variables=N,rows=A.shape[0],nonzeros=A.nnz,metric_sites=m,target_relative_error=target,
        model_metric_slack=float(z[ispec]),model_bend_slack=float(z[ibend]),model_contact_slack=float(z[icontact]),baseline_peak=hmax,
        primal_residual=float(s.r_prim),dual_residual=float(s.r_dual)),(A,rhs,objective,z)






def targeted(fields,catalog,hard):
    polar=cKDTree(hard['cover']);waist=cKDTree(hard['X']);fill=float(hard['fill'])
    sites=[]
    for d,K,V in catalog:
        score=abs(K).max(axis=1);count=0
        for k in np.argsort(score)[::-1]:
            if score[k]<2.83 or count==12:break
            X=d['W'][0,k]
            if any(np.linalg.norm(X-Y)<.017 for Y in sites):continue
            room=min(polar.query(X)[0]-fill,waist.query(X)[0],X[2]-.052)-.001
            radii=np.unique(np.minimum([.019,.044,.093],.91*room));radii=radii[radii>.007]
            if not len(radii):continue
            sites.append(X);count+=1
            for r in radii:
                for a in (0,1):
                    fields.append(tm.Field(X,d['N'][k],V[k,a],float(r),2))
    return len(sites)


def outward(data):
    W=data['W'];cross=np.cross(W[1],W[2]);cross/=np.linalg.norm(cross,axis=1)[:,None]
    near=data['x']<=data['x'].min()+1.e-10
    radial=np.sum(W[0,near,:2]*cross[near,:2],axis=1)
    if not (radial.min()>.02 or radial.max()<-.02):
        raise ArithmeticError(('The genuine waist ray does not fix the orientation',radial.min(),radial.max()))
    unit=np.sign(radial[0])*cross;dots=np.sum(data['N']*unit,axis=1)
    if np.max(abs(abs(dots)-1))>2.e-8:raise ArithmeticError('A stored normal is incompatible with its own material tangent plane')
    a,_,_=fit.core.area.forms(W,unit)
    return dict(data,N=unit,G=a['G'],II=a['II'],K=a['K']),dict(waist_minimum=float(radial.min()),waist_maximum=float(radial.max()),
        original_positive=int(np.count_nonzero(dots>0)),original_negative=int(np.count_nonzero(dots<0)),points=len(dots))


def run(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(ev,**kwargs):
        item=dict(event=ev,seconds=time.perf_counter()-tic,**kwargs);events.append(item)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_ACTUAL_EXPOSED_MIDDLE_SPINDLE',json.dumps(item,allow_nan=False),flush=True)
    read=spatial.read;slot=6
    shared=[read(src/f'joined-seventeen-time-spindle-common-reference-{k}.npz') for k in range(2)]
    frames=[read(src/f'joint-seventeen-material-trial-0-{slot}-{k}.npz') for k in range(2)]
    frames.append(read(src/'new-spindle-surface-around-the-source-of-the-materially-exposed-middle-curvature.npz'))
    refs=[read(src/f'accepted-joint-reference-{k+2}.npz') for k in range(2)]
    hard=read(src/'new-registered-hard-cap-and-waist-at-the-exposed-middle-curvature.npz')
    for k,g in enumerate(shared):
        if not np.array_equal(frames[k]['G'],g['all_material_tensors'][:,slot]):raise ArithmeticError('Different actual material input')
    real=[];records=[]
    for d in frames:
        g,row=outward(d);real.append(g);records.append(row)
    frames=real;orient=1.
    top=hard['X'][:,2]>hard['X'][:,2].max()-1.e-7
    if np.min(hard['N'][top,2])<.4:raise ArithmeticError('The hard polar cloud is not outward')
    old=cfg['retained_joint_middle_measurement'];ball,area,bend=prior.measures(frames,refs,hard,orient);area0=area.copy()
    error=np.array([g['actual_error'].max() for g in shared]);extras=[];count=0
    emit('external_orientation',layouts=records,old_ball_sign_table=old['rolling'],actual_two_ball_signs=ball.tolist(),
         hard_pole_normal_z_minimum=float(np.min(hard['N'][top,2])),curvature=bend,area=area.tolist())
    C=active.contacts(frames,hard,orient,fit.RAD)
    # Recover the proposed vector from the actual previous fit. Its columns carry their own world axes.
    for model_id,alpha in ((1,1.),(0,.70),(1,.46),(0,.026)):
        fs,cc=pencil.retained_field(src,f'exposed-middle-proposed-physical-field-{model_id}.npz',alpha)
        trial=[fit.moved(d,fs,cc) for d in frames];B,after,k=prior.measures(trial,refs,hard,orient)
        newg=[]
        for i,g in enumerate(shared):
            T=g['all_material_tensors'].copy();T[:,slot]=trial[i]['G']
            newg.append(dict(x=g['x'],u=g['u'],times=g['times'],all_material_tensors=T,**spatial.reference.common_metric(T,cfg['mu'])))
        err=np.array([g['actual_error'].max() for g in newg]);norm=float(sum(abs(c)*f.lip for f,c in zip(fs,cc,strict=True)))
        good=bool(norm<.49 and k<bend-1.e-6 and np.all(B<=ball+np.array([4.e-9,4.e-11]))
                  and err.max()<=error.max()+1.e-9 and max(abs(area0-after))<1.2e-5)
        emit('saved_physical_proposal',source_model=model_id,alpha=alpha,curvature=k,rolling=B.tolist(),areas=after.tolist(),errors=err.tolist(),global_D=norm,accepted=good)
        if not good:
            extras.append(active.contacts(trial,hard,orient,fit.RAD));continue
        frames=trial;shared=newg;bend=k;ball=B;area=after;error=err;extras=[]
        np.savez_compressed(out/f'accepted-middle-exposed-spindle-field-{count}.npz',**fit.field_data(fs,cc))
        for i,g in enumerate(shared):np.savez_compressed(out/f'current-exposed-middle-common-metric-{i}.npz',**g)
        for i,d in enumerate(frames):np.savez_compressed(out/f'current-exposed-middle-world-{i}.npz',**d)
        count+=1;break
    for iteration in range(cfg['groups']):
        layouts=list(zip(frames[:2],shared,strict=True))
        current=active.contacts(frames,hard,orient,fit.RAD);C,extra=pencil.exchange_contacts(current,extras)
        fields,cat,old=spatial.prepare(layouts,frames,hard);new=targeted(fields,cat,hard)
        fields.extend(active.new_directions(C,hard,spatial))
        CI,CE=active.responses(C,fields)
        rows=spatial.select(layouts,fields);ofs=[];i=0
        for d,r in zip(frames[:2],refs,strict=True):
            z=len(np.atleast_2d(r['weights']));ofs.append((area-area0)[i:i+z]);i+=z
        co,record,(A,b,q,v)=model(rows,layouts,cat,fields,list(zip(frames[:2],refs,strict=True)),C,CI,CE,ofs,slot)
        sparse.save_npz(out/f'exposed-middle-complete-curvature-and-metric-model-{iteration}.npz',A)
        np.savez_compressed(out/f'exposed-middle-proposed-physical-field-{iteration}.npz',**fit.field_data(fields,co),b=b,c=q,primal=v)
        np.savez_compressed(out/f'exposed-middle-directed-contact-pairs-{iteration}.npz',**C,inv_response=CI,penetration_response=CE)
        emit('model',iteration=iteration,extra_pairs=extra,total_pairs=len(C['a']),new_focal_sites=new,fields=len(fields),diagnostics=record)
        future=[];took=False
        for alpha in (1.,.7,.46,.30,.18,.10,.055,.026,.013,.006):
            mask=abs(alpha*co)>1.e-10;fs=[f for f,z in zip(fields,mask,strict=True) if z];cc=alpha*co[mask]
            norm=float(sum(abs(c)*f.lip for f,c in zip(fs,cc,strict=True)))
            if not fs or norm>=.49:continue
            trial=[fit.moved(d,fs,cc) for d in frames];B,a,k=prior.measures(trial,refs,hard,orient)
            newg=[]
            for i,g in enumerate(shared):
                T=g['all_material_tensors'].copy();T[:,slot]=trial[i]['G']
                newg.append(dict(x=g['x'],u=g['u'],times=g['times'],all_material_tensors=T,**spatial.reference.common_metric(T,cfg['mu'])))
            err=np.array([g['actual_error'].max() for g in newg]);failed=[]
            if err.max()>error.max()+1.e-9:failed.append('one_common_metric')
            if k>bend+2.e-9:failed.append('complete_curvature')
            if np.any(B>ball+np.array([4.e-9,4.e-11])):failed.append('full_both_ball_signs')
            if max(abs(a-area0))>1.2e-5:failed.append('two_area_rules')
            seed=pencil.actual_contacts(frames,C,fs,cc)
            for key,val,tol in zip(('inv','pen'),seed,(4.e-9,4.e-11),strict=True):
                if any(val[C['sgn']==s].max()>C[key][C['sgn']==s].max()+tol for s in (-1,1)):failed.append('retained_'+key)
            if not (k<bend-1.e-8 or B[:,0].max()<ball[:,0].max()-1.e-8 or err.max()<error.max()-1.e-10):failed.append('no_resolved_improvement')
            emit('actual',iteration=iteration,alpha=alpha,errors=err.tolist(),curvature=k,rolling=B.tolist(),areas=a.tolist(),global_D=norm,failed=failed)
            if failed:
                if alpha in (.46,.18):future.append(active.contacts(trial,hard,orient,fit.RAD))
                continue
            frames=trial;shared=newg;bend=k;ball=B;area=a;error=err
            np.savez_compressed(out/f'accepted-middle-exposed-spindle-field-{count}.npz',**fit.field_data(fs,cc))
            for i,g in enumerate(shared):np.savez_compressed(out/f'current-exposed-middle-common-metric-{i}.npz',**g)
            for i,d in enumerate(frames):np.savez_compressed(out/f'current-exposed-middle-world-{i}.npz',**d)
            count+=1;took=True;break
        if not took and (not future or extra):break
        extras=future
    emit('complete',accepted=count,curvature=bend,rolling=ball.tolist(),areas=area.tolist(),errors=error.tolist())


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
