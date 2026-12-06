"""Adjust a physical intermediate surface with explicit two-end rolling constraints and seventeen true metric tensors."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy import sparse
import clarabel
import r940_compute_the_two_true_ordered_ball_shape_responses_of_an_interior_spindle_cloud_with_all_reflected_endpoints as active
import r940_move_the_true_intermediate_spindle_at_the_seventeen_time_metric_obstruction_and_recheck_both_rolling_directions as prior
spatial=prior.spatial
tm,rep,fit=spatial.tm,spatial.rep,spatial.fit
cone=spatial.cone


def pencil_cones(catalog,fields,cap,ibend,block,cones):
    # Use actual principal-plane orthonormal tangents. At the base II is diagonal.
    for d,K,V in catalog:
        X=d['W'][0];N=d['N'];n=len(K);data={side:[] for side in (-1,1)}
        for j,f in enumerate(fields):
            ix,_,g,H=f.scalar(X)
            if not len(ix):continue
            A=V[ix];eg=np.einsum('nid,d->ni',A,f.e);gg=np.einsum('nid,nd->ni',A,g)
            Ht=A@H@A.transpose(0,2,1);ng=np.sum(N[ix]*g,axis=1);nu=N[ix]@f.e
            dII=-nu[:,None,None]*Ht
            for k in (0,1):dII[:,k,k]+=nu*ng*K[ix,k]
            dI=eg[:,:,None]*gg[:,None,:]+gg[:,:,None]*eg[:,None,:]
            for side in (-1,1):
                v=-spatial.cone(cap*dI+side*dII)
                data[side].append((3*ix[:,None]+np.arange(3)[None,:],j,v))
        for side in (-1,1):
            B=np.zeros((n,2,2));B[:,0,0]=cap+side*K[:,0];B[:,1,1]=cap+side*K[:,1]
            rows=data[side]+[(3*np.arange(n),ibend,-np.ones(n))]
            block(spatial.cone(B),rows)
            cones.extend(clarabel.SecondOrderConeT(3) for _ in range(n))


def exchange_contacts(C,extras):
    namespace={(int(p),int(s)):i for i,(p,s) in enumerate(zip(C['base'],C['side'],strict=True))}
    keep=set(zip(map(int,C['a']),map(int,C['b']),map(int,C['sgn'])))
    before=len(keep)
    for E in extras:
        for a,b,s in zip(E['a'],E['b'],E['sgn'],strict=True):
            p=(int(E['base'][a]),int(E['side'][a]));q=(int(E['base'][b]),int(E['side'][b]))
            if p in namespace and q in namespace:keep.add((namespace[p],namespace[q],int(s)))
    a,b,s=np.array(sorted(keep)).T;D=C['P'][b]-C['P'][a];N=C['N'][a];r=C['radius']
    C=dict(C,a=a,b=b,sgn=s,inv=2*s*np.sum(N*D,axis=1)/np.sum(D**2,axis=1),
           pen=r-np.linalg.norm(D-s[:,None]*r*N,axis=1))
    return C,len(keep)-before


def retained_field(src,name,amplitude):
    fields,co,_=prior.family.base.previous.coefficients(src,[None,name],False)[8]
    use=abs(amplitude*co)>1.e-10
    return [f for f,z in zip(fields,use,strict=True) if z],amplitude*co[use]


def save_step(out,frames,shared,fs,cc,index):
    np.savez_compressed(out/f'accepted-complete-interior-contact-field-{index}.npz',**fit.field_data(fs,cc))
    for j,g in enumerate(shared):np.savez_compressed(out/f'complete-interior-contact-tensors-{j}.npz',**g)
    for j,d in enumerate(frames):np.savez_compressed(out/f'complete-interior-contact-world-{j}.npz',**d)


def update_metric(frames,shared,cfg):
    ret=[]
    for j,g in enumerate(shared):
        T=g['all_material_tensors'].copy();T[:,7]=frames[j]['G']
        ret.append(dict(x=g['x'],u=g['u'],times=g['times'],all_material_tensors=T,**spatial.reference.common_metric(T,cfg['mu'])))
    return ret

def constrained(rows,layouts,catalog,fields,area_arrays,C,CI,CE,area_offsets):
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
    for col,lo,hi in [(ispec,-.15,.24),(ibend,-.13,.15),(icontact,-.09,.00002)]:
        a=np.zeros((2,N));a[0,col]=1;a[1,col]=-1;linear(a,np.array([hi,-lo]))
    cones.append(clarabel.NonnegativeConeT(len(b)));start=0
    pencil_cones(catalog,fields,hmax-.012,ibend,block,cones)
    current=max(float(shared['actual_error'].max()) for d,shared in layouts)
    target=current-.019;t=(1+target)/(1-target)
    for ids,forms,change in rows:
        for i,A in enumerate(forms):
            pivot=2*n+3*(start+i);base=cone(A)
            for j in range(len(base)):
                for side in (0,1):
                    scale,ysign=(1.,-1.) if side==0 else (-t,1.)
                    data=[(np.arange(3),pivot+np.arange(3),np.full(3,ysign)),(np.array([0]),np.array([ispec]),np.array([-1.]))]
                    if j==7:
                        C=change[i].T
                        data.append((np.arange(3)[:,None],np.arange(n)[None,:],scale*C))
                    block(-scale*base[j],data);cones.append(clarabel.SecondOrderConeT(3))
        start+=len(ids)
    A=sparse.coo_matrix((va,(ri,ci)),shape=(len(b),N)).tocsc();rhs=np.asarray(b)
    objective=np.zeros(N);objective[n:2*n]=3e-5;objective[ispec]=1;objective[ibend]=.041;objective[icontact]=.16
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=120;settings.max_threads=1;settings.time_limit=120
    s=clarabel.DefaultSolver(sparse.csc_matrix((N,N)),objective,A,rhs,cones,settings).solve()
    z=np.asarray(s.x)
    return z[:n],dict(status=str(s.status),variables=N,rows=A.shape[0],nonzeros=A.nnz,metric_sites=m,target_relative_error=target,
        model_metric_slack=float(z[ispec]),model_bend_slack=float(z[ibend]),model_contact_slack=float(z[icontact]),baseline_peak=hmax,
        primal_residual=float(s.r_prim),dual_residual=float(s.r_dual)),(A,rhs,objective,z)



def actual_contacts(d,C,fs,coeff):
    P=C['P'];base=C['base'];N=C['N'];a,b=C['a'],C['b'];s=C['sgn'];r=C['radius']
    values=C['original'];Y=values.copy();J=np.zeros((len(Y),3,3))+np.eye(3)
    for f,c in zip(fs,coeff,strict=True):
        ix,val,gr,*_=f.scalar(values)
        Y[ix]+=c*val[:,None]*f.e
        J[ix]+=c*f.e[None,:,None]*gr[:,None,:]
    mirror=np.ones_like(P);mirror[:,2]=1-2*C['side']
    X=Y[base]*mirror
    new=np.linalg.solve(J[base].transpose(0,2,1),(N*mirror)[...,None])[...,0]*mirror
    new/=np.linalg.norm(new,axis=1)[:,None]
    D=X[b]-X[a];h2=np.sum(D**2,axis=1)
    return 2*s*np.sum(new[a]*D,axis=1)/h2,r-np.linalg.norm(D-s[:,None]*r*new[a],axis=1)


def run(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(event,**kw):
        item=dict(event=event,seconds=time.perf_counter()-tic,**kw);events.append(item)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_JOINT_INTERMEDIATE_CONTACTS',json.dumps(item,allow_nan=False),flush=True)
    read=spatial.read;frames=[read(src/f'latest-intermediate-seventeen-frame-spatial-world-{k}.npz') for k in range(3)]
    shared=[read(src/f'latest-intermediate-seventeen-frame-material-tensors-{k}.npz') for k in range(2)]
    refs=[read(src/f'accepted-joint-reference-{k+2}.npz') for k in range(2)]
    hard=read(src/'intermediate-moving-hard-cap-and-waist.npz')
    near=frames[0]['x']<=frames[0]['x'].min()+1.e-10
    signs=np.sum(frames[0]['W'][0,near,:2]*frames[0]['N'][near,:2],axis=1)
    if signs.min()*signs.max()<=0:raise ValueError('Physical outward orientation is ambiguous')
    s0=np.sign(signs[0]);receipt=cfg['retained_true_trial'];amplitude=float(receipt['alpha'])
    fs,cc=retained_field(src,'proposed-intermediate-contact-field-0.npz',amplitude)
    previous=frames;frames=[fit.moved(d,fs,cc) for d in previous];shared=update_metric(frames,shared,cfg)
    error=np.asarray([g['actual_error'].max() for g in shared]);area=np.asarray(receipt['areas']);area0=area.copy()
    ball=np.asarray(receipt['rolling']);bend=float(receipt['curvature']);actual_k=max(abs(d['K']).max() for d in frames)
    if abs(actual_k-bend)>5.e-10 or np.max(abs(error-receipt['errors']))>5.e-10:raise ArithmeticError('Previously measured finite step did not replay')
    save_step(out,frames,shared,fs,cc,0)
    emit('accepted_prior_trial',alpha=amplitude,curvature=actual_k,errors=error.tolist(),rolling=ball.tolist(),areas=area.tolist())
    extras=[]
    for amplitude in (.13,.4):
        f,c=retained_field(src,'proposed-intermediate-contact-field-0.npz',amplitude)
        probe=[fit.moved(d,f,c) for d in previous]
        extras.append(active.contacts(probe,hard,s0,fit.RAD))
    for iteration in range(cfg['contact_groups']):
        layouts=list(zip(frames[:2],shared,strict=True));C=active.contacts(frames,hard,s0,fit.RAD)
        C,added=exchange_contacts(C,extras);emit('exchanged_endpoints',iteration=iteration,new_pairs=added,total=len(C['a']))
        fields,cat,meta=spatial.prepare(layouts,frames,hard);fields.extend(active.new_directions(C,hard,spatial))
        CI,CE=active.responses(C,fields)
        direction=np.sin(np.arange(len(fields))+3.39);direction/=np.linalg.norm(direction)
        step=6.e-6;plus=actual_contacts(frames,C,fields,step*direction);minus=actual_contacts(frames,C,fields,-step*direction)
        err=[float(np.max(abs((p-m)/(2*step)-matrix@direction))) for p,m,matrix in zip(plus,minus,(CI,CE),strict=True)]
        np.savez_compressed(out/f'contact-derivatives-and-points-{iteration}.npz',**C,inv_derivative=CI,pen_derivative=CE,direction=direction)
        emit('shape_derivatives',iteration=iteration,pairs=len(C['a']),fields=len(fields),maximum_difference=err)
        if err[0]>.00035 or err[1]>2.e-7:raise ArithmeticError(('Physical contact shape derivative inconsistency',err))
        rows=spatial.select(layouts,fields);a0=0;offsets=[]
        for d,r in zip(frames[:2],refs,strict=True):
            k=len(np.atleast_2d(r['weights']));offsets.append((area-area0)[a0:a0+k]);a0+=k
        co,record,(A,b,obj,z)=constrained(rows,layouts,cat,fields,list(zip(frames[:2],refs,strict=True)),C,CI,CE,offsets)
        sparse.save_npz(out/f'contact-and-seventeen-tensor-model-{iteration}.npz',A)
        np.savez_compressed(out/f'proposed-intermediate-contact-field-{iteration}.npz',**fit.field_data(fields,co),b=b,c=obj,primal=z)
        emit('model',iteration=iteration,diagnostics=record)
        extra_next=[]
        for alpha in [1.,.65,.40,.24,.13,.07,.034,.016,.007]:
            ok=abs(alpha*co)>1.e-10;fs=[f for f,b in zip(fields,ok,strict=True) if b];cc=alpha*co[ok]
            norm=float(sum(abs(c)*f.lip for f,c in zip(fs,cc,strict=True)))
            if not fs or norm>=.49:continue
            cand=[fit.moved(d,fs,cc) for d in frames]
            B,a,k=prior.measures(cand,refs,hard,s0)
            revised=[];errg=[]
            for j,g in enumerate(shared):
                T=g['all_material_tensors'].copy();T[:,7]=cand[j]['G'];new=spatial.reference.common_metric(T,cfg['mu'])
                revised.append(dict(x=g['x'],u=g['u'],times=g['times'],all_material_tensors=T,**new));errg.append(float(new['actual_error'].max()))
            bad=[]
            if max(errg)>=error.max()-1.e-11 or np.any(np.array(errg)>error+1.e-11):bad.append('shared_metric')
            if np.any(B>ball+np.array([2.e-9,2.e-11])):bad.append('full_signed_rolling')
            if k>bend+2.e-9:bad.append('both_focal_curvatures')
            if max(abs(a-area0))>1.2e-5:bad.append('area')
            seed=actual_contacts(frames,C,fs,cc)
            for label,values,new,tol in zip(('inv','pen'),(C['inv'],C['pen']),seed,(2.e-9,2.e-11),strict=True):
                if any(new[C['sgn']==s].max()>values[C['sgn']==s].max()+tol for s in (-1,1)):bad.append('retained_'+label)
            emit('actual',iteration=iteration,alpha=alpha,errors=errg,curvature=k,rolling=B.tolist(),areas=a.tolist(),sum_lip=norm,failed=bad)
            if bad:
                if alpha in (.4,.13):extra_next.append(active.contacts(cand,hard,s0,fit.RAD))
                continue
            frames=cand;shared=revised;error=np.asarray(errg);bend=k;ball=B;area=a
            save_step(out,frames,shared,fs,cc,iteration+1);extras=extra_next
            break
        else:break
    emit('complete',errors=error.tolist(),curvature=bend,rolling=ball.tolist(),areas=area.tolist())


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
