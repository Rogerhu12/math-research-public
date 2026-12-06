"""Fit true positive-time ambient and material fields to the relative tensor of two moving worlds."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r940_localize_the_true_penultimate_and_terminal_metric_discrepancy_and_measure_both_world_neighborhoods_on_the_changed_reference_spindle as pair

endpoint,fit,read=pair.endpoint,pair.fit,pair.read
tm=endpoint.tm
twopi=2*np.pi


class Label:
    def __init__(self,C,e,v,r):
        self.center=np.array(C);self.e=np.array(e);self.v=np.array(v);self.r=float(r)
        if not .001<self.center[0]-r<self.center[0]+r<.999 or not 0<r<.24:raise ValueError('Material support meets a hard rim')
        self.lip=np.linalg.norm(e)*np.linalg.norm(v)
    def scalar(self,x,u):
        dy=(u/twopi-self.center[1]+.5)%1-.5
        y=np.column_stack((x-self.center[0],dy))/self.r
        ids=np.flatnonzero((y*y).sum(axis=1)<1)
        d=y[ids];q=1-(d*d).sum(axis=1);v=d@self.v
        g=q[:,None]**5*self.v-10*(v*q**4)[:,None]*d
        h=(-10*q[:,None,None]**4*(self.v[:,None]*d[:,None,:]+d[:,:,None]*self.v[None,:])
           +80*(v*q**3)[:,None,None]*(d[:,:,None]*d[:,None,:])-10*(v*q**4)[:,None,None]*np.eye(2))/self.r
        unit=np.array([1.,twopi]);return ids,self.r*q**5*v,g/unit,h/(unit[:,None]*unit[None,:])


def label_jets(x,u,fields,c):
    n=len(x);Q=np.column_stack((x,u));J=np.broadcast_to(np.eye(2),(n,2,2)).copy()
    H=np.zeros((n,2,2,2))
    for f,a in zip(fields,c,strict=True):
        if a==0:continue
        ids,v,g,h=f.scalar(x,u);e=f.e*np.array([1.,twopi])
        Q[ids]+=a*v[:,None]*e;J[ids]+=a*g[:,:,None]*e
        H[ids]+=a*h[:,:,:,None]*e
    return Q,J,H


def pull(d,M,t,fields,co,sink=None):
    x,u=d['x'],d['u'];Q,J,H=label_jets(x,u,fields,co)
    use=np.any(Q!=np.column_stack((x,u)),axis=1)
    ids=np.flatnonzero(use);W=d['W'].copy();N=d['N'].copy()
    if len(ids):
        F=pair.pa.evaluated(M,t,Q[ids,0],Q[ids,1]%(twopi),-1.)
        W[:,ids]=F['W'];N[ids]=F['N']
        if sink is not None:np.savez_compressed(sink,ids=ids,source=Q[ids],W=F['W'],N=F['N'])
    T=fit.tangent(W);A=np.stack([W[3:5],W[4:6]],axis=1).transpose(2,1,0,3)
    tangent=J@T
    acc=np.einsum('nia,njb,nabd->nijd',J,J,A)+np.einsum('nija,nad->nijd',H,T)
    w=np.stack([W[0],tangent[:,0],tangent[:,1],acc[:,0,0],acc[:,0,1],acc[:,1,1]])
    form,_,_=endpoint.core.area.forms(w,N)
    return dict(d,W=w,N=form['N'],G=form['G'],II=form['II'],K=form['K'],mapped=Q,J=J,H=H),len(ids)


def label_derivative(d,f):
    X=d['W'][0];A=np.stack([d['W'][3:5],d['W'][4:6]],axis=1).transpose(2,1,0,3)
    T=fit.tangent(d['W']);z=np.zeros((len(X),2,2))
    ids,v,g,_=f.scalar(d['x'],d['u']);e=f.e*np.array([1.,twopi])
    a=np.einsum('niad,a,n->nid',A[ids],e,v)+g[:,:,None]*np.einsum('nad,a->nd',T[ids],e)[:,None,:]
    dG=a@T[ids].transpose(0,2,1)
    z[ids]=dG+dG.transpose(0,2,1)
    return z


def geom_derivative(d,f):
    T=fit.tangent(d['W']);z=np.zeros((len(T),2,2))
    ids,_,g,_=f.scalar(d['W'][0])
    a=(T[ids]@f.e)[:,:,None]*np.einsum('nid,nd->ni',T[ids],g)[:,None,:]
    z[ids]=a+a.transpose(0,2,1)
    return z


def columns(table,H):
    physical=[];labels=[];used=[]
    for d,e,r in table:
        val,lam,V=pair.compare(d['G'],e['G'])
        order=np.argsort(val)[::-1];count=0
        for i in order[:min(len(order),1100)]:
            x=d['x'][i];a=d['u'][i]/twopi;center=np.array([x,a])
            if any(np.hypot(x-v[0],(a-v[1]+.5)%1-.5)<.045 for v in used):continue
            mr=min(.063,.82*(x-.012),.82*(.988-x))
            if mr<.019:continue
            used.append(center.copy());count+=1
            for rr in (mr,min(1.65*mr,.90*(x-.012),.90*(.988-x))):
                if rr<.014:continue
                for outaxis in np.eye(2):
                    for axis in np.eye(2):
                        labels.append(Label(center,outaxis,axis,rr))
            for j,(q,h) in enumerate(zip((d,e),H,strict=True)):
                X=q['W'][0,i];N=q['N'][i];T=fit.tangent(q['W'])[i]
                row=V[i,0 if 1/lam[i,0]>lam[i,1] else 1]
                v=tm.normalized(row@T)
                room=min(X[2]-.0525,h[2].query(X)[0]-h[0],h[1].query(X)[0])-.001
                for rad in (.055,.13):
                    rr=min(rad,.92*room)
                    if rr<.017:continue
                    for degree,outdir in [(1,tm.normalized(v+.08*N)),(2,N)]:
                        l=(j,tm.Field(X,outdir,v,rr,degree))
                        if not any(j==jj and f.degree==degree and np.linalg.norm(f.center-X)<.018 and abs(f.r-rr)<.005 for jj,f in physical):
                            physical.append(l)
            if count==3:break
        if len(used)>=9:break
    return [[(False,f) for k,f in physical if k==j]+[(True,f) for f in labels] for j in (0,1)]


def gradG(d,fs):
    return np.stack([label_derivative(d,f) if label else geom_derivative(d,f) for label,f in fs],axis=-1)


def subset(d,ids):
    return dict(x=d['x'][ids],u=d['u'][ids],W=d['W'][:,ids],N=d['N'][ids],G=d['G'][ids],K=d['K'][ids])


def risk(d,r):
    err=fit.spectrum(d,r)[0]
    return float(abs(err).max())


def model(table,others,H,shell):
    # Order the newly measured neighborhood first to give each physical side access to its real worst point.
    fields=columns([table[-1],*table[:2]],H)
    size=[len(f) for f in fields];n=sum(size);A=[];b=[]
    def rows(J,val,bound,goal=False):
        a=np.asarray(val).ravel();J=J.reshape(len(a),n)
        h=-np.ones(len(a)) if goal else np.zeros(len(a))
        for sign in (1,-1):
            A.append(np.c_[sign*J,h]);b.append(bound-sign*a)
    for index,(D,E,R) in enumerate(table):
        eps,lam,V=pair.compare(D['G'],E['G']);ids=np.unique(np.r_[np.argsort(eps)[-200:],
            np.arange(0,len(eps),max(1,len(eps)//90)),np.argsort(abs(fit.spectrum(D,R)[0]).max(axis=1))[-45:],
            np.argsort(abs(fit.spectrum(E,R)[0]).max(axis=1))[-45:]])
        d,e,r=[subset(m,ids) for m in (D,E,R)]
        J=[gradG(q,fs) for q,fs in zip((d,e),fields,strict=True)]
        v=V[ids];lam=lam[ids]
        ray=[np.einsum('nhi,nijk,nhj->nhk',v,jac,v) for jac in J]
        L=np.log(lam);Dlog=np.concatenate((-ray[0],ray[1]/lam[:,:,None]),axis=2)
        lines=np.max(abs(Dlog),axis=(1,2))>.004
        if lines.any():rows(Dlog[lines],L[lines],float(abs(L[lines]).max()),True)
        rows(Dlog,L,float(abs(L).max())+.0001)
        for side,q in enumerate((d,e)):
            _,w,p=pair.compare(r['G'],q['G'])
            jac=np.einsum('nhi,nijk,nhj->nhk',p,J[side],p)
            other=np.zeros((len(ids),2,size[1-side]))
            joint=np.concatenate((jac,other) if side==0 else (other,jac),axis=2)
            rows(joint,w-1,risk((D,E)[side],R)+.00012)
    for E,R in others:
        err=fit.spectrum(E,R)[0];ids=np.unique(np.r_[np.argsort(abs(err).max(axis=1))[-140:],np.arange(0,len(err),max(1,len(err)//90))])
        e,r=subset(E,ids),subset(R,ids);_,lam,v=pair.compare(r['G'],e['G'])
        B=np.einsum('nhi,nijk,nhj->nhk',v,gradG(e,fields[1]),v)
        rows(np.concatenate([np.zeros((len(ids),2,size[0])),B],axis=2),lam-1,float(abs(err).max())+.00012)
    for side,sh in enumerate(shell):
        k,V,_,_=tm.field_rows(sh['W'],sh['N']);ab=abs(k).max(axis=1)
        ids=np.argsort(ab)[-160:]
        for label,f in fields[side]:
            if label:continue
            inside=np.flatnonzero(np.sum((sh['W'][0]-f.center)**2,axis=1)<f.r**2)
            if len(inside):ids=np.union1d(ids,inside[np.argsort(ab[inside])[-18:]])
        curve=[]
        for label,f in fields[side]:
            if label:curve.append(np.zeros((len(ids),2)));continue
            curve.append(tm.derivatives(f,sh['W'][0,ids],sh['N'][ids],k[ids],V[ids],None,None)[0])
        A0=np.stack(curve,axis=2);other=np.zeros((len(ids),2,size[1-side]))
        rows(np.concatenate((A0,other) if side==0 else (other,A0),axis=2),k[ids],float(ab.max())+.0002)
    mat=np.vstack(A);rhs=np.concatenate(b);full=np.c_[mat[:,:n],-mat[:,:n],mat[:,-1]]
    physical_indices=[]
    for side in (0,1):
        offset=0 if side==0 else size[0]
        for is_label,budget in [(False,.18),(True,.32)]:
            weight=np.zeros(n)
            for i,(label,field) in enumerate(fields[side]):
                if label==is_label:weight[offset+i]=field.lip
                if not label and not is_label:physical_indices.append(offset+i)
            full=np.vstack((full,np.r_[weight,weight,0.]))
            rhs=np.r_[rhs,budget]
    penalty=np.full(n,1e-4);penalty[physical_indices]=.00004
    res=linprog(np.r_[penalty,penalty,1.],A_ub=full,b_ub=rhs,bounds=[(0.,.090)]*(2*n)+[(-.22,0.)],method='highs')
    if not res.success:return fields,None,dict(success=False,message=res.message)
    c=res.x[:n]-res.x[n:2*n]
    return fields,np.split(c,[size[0]]),dict(success=True,columns=size,rows=len(rhs),linear_log_spectral_improvement=-float(res.x[-1]))



def split_fields(fields,c):
    result=[]
    for label in (False,True):
        keep=[(f,v) for (flag,f),v in zip(fields,c,strict=True) if label==flag and v!=0]
        result.append(([f for f,v in keep],np.array([v for f,v in keep])))
    return result


def describe(d,e,r):
    eps,lam,_=pair.compare(d['G'],e['G']);idx=int(np.argmax(eps))
    return dict(epsilon=float(eps[idx]),index=idx,log_spectral_rms=float(np.sqrt(np.mean(np.log(lam)**2))),
                initial_metric_peaks=[risk(d,r),risk(e,r)],new_material_curvature=[float(abs(q['K']).max()) for q in (d,e)])


def world_cloud(D,local,S,H):
    hard=(H['X'],H['N']);P,N=tm.fit.oriented_data(D,S,hard)
    a=D[0];low=a['x']<=a['x'].min()+1.e-10
    signs=(a['W'][0,low,:2]*a['N'][low,:2]).sum(axis=1)
    if signs.min()*signs.max()<=0:raise ArithmeticError('Ambiguous physical orientation')
    s=np.sign(signs[0]);p=np.vstack([P,local['W'][0]]);n=np.vstack([N,s*local['N']]);mirror=np.array([1.,1.,-1.])
    return np.vstack([p,p*mirror]),np.vstack([n,n*mirror])


def serialized(out,side,parts,tag='accepted'):
    (space,c),(mat,a)=parts
    if space:np.savez_compressed(out/f'{tag}-positive-time-spatial-{side}.npz',**fit.field_data(space,c))
    if mat:
        np.savez_compressed(out/f'{tag}-positive-time-material-{side}.npz',center=[q.center for q in mat],
                    axis=[q.e for q in mat],direction=[q.v for q in mat],radius=[q.r for q in mat],co=a)


def audit(table,fs,co,M,times,out):
    d,e,_=table[-1];eps,lam,v=pair.compare(d['G'],e['G'])
    inds=np.argsort(eps)[-11:]; ds=[subset(q,inds) for q in (d,e)]
    predictions=[]
    for q,side,weights in zip(ds,fs,co,strict=True):
        dg=gradG(q,side)@weights
        predictions.append(np.einsum('nki,nij,nkj->nk',v[inds],dg,v[inds]))
    pred=predictions[1]/lam[inds]-predictions[0];step=3.e-6;results=[]
    for sign in (-1,1):
        worlds=[]
        for i in (0,1):
            (sp,a),(ls,b)=split_fields(fs[i],co[i])
            w,_=pull(ds[i],M,times[i],ls,sign*step*b,out/f'derivative-audit-{i}-{sign}.npz')
            if len(a):w=fit.moved(w,sp,sign*step*a)
            worlds.append(w)
        results.append(np.log(pair.compare(worlds[0]['G'],worlds[1]['G'])[1]))
    actual=(results[1]-results[0])/(2*step)
    err=float(np.abs(actual-pred).max())
    np.savez_compressed(out/'two-positive-time-spectral-derivative-check.npz',ids=inds,model=pred,actual=actual)
    return err


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(event,**kw):
        row=dict(event=event,seconds=time.perf_counter()-tic,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
        print('REGISTERED_POSITIVE_TIME_PAIRWISE_REPAIR',json.dumps(row,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=endpoint.registered(pc,src);bare=M.parent.parent
    table=[]
    for i in (0,1):
        r=read(src/f'accepted-joint-reference-{i+2}.npz')
        d=read(src/f'paired-nine-time-world-7-{i}.npz')
        e=read(src/f'accepted-joint-actual-new_8_{i}.npz')
        table.append((d,e,r))
    x={j:read(src/f'new-pairwise-extremal-neighborhood-{j}.npz') for j in (0,7,8)}
    table.append((x[7],x[8],x[0]))
    others=[(read(src/f'accepted-joint-actual-original_terminal_{i}.npz'),read(src/f'accepted-joint-reference-{i}.npz')) for i in (0,1)]
    H=[read(src/f'actual-positive-pair-hard-clearance-{j}.npz') for j in (7,8)]
    trees=[(float(h['fill']),cKDTree(h['X']),cKDTree(h['cover'])) for h in H]
    S=[read(src/'new-penultimate-physical-shell-for-pairwise-surgery.npz'),read(src/'accepted-joint-physical-shell-8.npz')]
    # Old registrations are used as independent geometric sample points only.
    old_endpoints=[read(src/f'audited-terminal-actual-material-layout-8-{k}.npz') for k in range(6)]
    old_f,old_c,_=bare.ends[1]
    old_endpoints=[fit.moved(q,old_f,old_c) for q in old_endpoints]
    roller=tm.combined.measured.rolling.RollingPairs()
    original=[]
    for side in (0,1):
        arrays=[q[side] for q in table[:2]]
        if side:arrays=arrays+[y for y,r in others]+old_endpoints
        original.append(arrays)
    def rolls(side,arrays,local,sh):
        P,N=world_cloud(arrays,local,sh,H[side])
        return roller.read(P,N,fit.RAD)
    def vec(rr):return np.array([[r['maximum_inverse_radius'],r['maximum_penetration']] for r in rr['signs']])
    baseline=[describe(*q) for q in table]
    baseR=[rolls(i,original[i],table[-1][i],S[i]) for i in (0,1)]
    base_others=[risk(e,r) for e,r in others]
    info=dict(tables=baseline,other_endpoint_peaks=base_others,shell_k=[float(abs(q['K']).max()) for q in S],
              rolling=[vec(v).tolist() for v in baseR])
    emit('baseline',**info)
    fs,co,rep=model(table,others,trees,S);emit('model',**rep)
    if co is None:return
    # Material and physical directions are distinct components of this one proposal.
    for i in (0,1):
        np.savez_compressed(out/f'proposed-two-positive-time-directions-{i}.npz',
            labels=[label for label,f in fs[i]],coeff=co[i])
    for side in (0,1):serialized(out,side+7,split_fields(fs[side],co[side]),'proposed')
    error=audit(table,fs,co,M,bare.ts[7:9],out)
    emit('pair_log_spectrum_directional_derivative',max_absolute_error=error)
    if error>2.e-5:raise ArithmeticError('Two moving surface derivatives disagree')
    combinations=[(1.,1.),(.60,.60),(.32,.32),(.15,.15),(.06,.06)]
    if any(any(not flag and a!=0 for (flag,f),a in zip(ff,yy,strict=True)) for ff,yy in zip(fs,co,strict=True)):
        combinations += [(0.,.8),(0.,.36),(.20,0.)]
    for trial,(sigma,alpha) in enumerate(combinations):
        parts=[]
        for side in (0,1):
            both=split_fields(fs[side],co[side])
            parts.append([(f,a*(alpha if ii else sigma)) for ii,(f,a) in enumerate(both)])
        if not any(np.any(a) for item in parts for f,a in item):continue
        evaluated={};fresh=0
        def apply(d,side):
            nonlocal fresh
            key=(id(d),side)
            if key in evaluated:return evaluated[key]
            (s,c),(labels,a)=parts[side]
            if len(a) and np.any(a):q,count=pull(d,M,bare.ts[side+7],labels,a,out/f'visited-physical-source-{trial}-{side}-{len(evaluated)}.npz')
            else:q,count=d,0
            fresh+=count
            result=fit.moved(q,s,c) if len(c) and np.any(c) else q
            evaluated[key]=result
            return result
        measured=[describe(apply(d,0),apply(e,1),r) for d,e,r in table]
        extra=[risk(apply(e,1),r) for e,r in others]
        failed=[]
        for q,b in zip(measured,baseline,strict=True):
            if q['epsilon']>b['epsilon']+.00025:failed.append('pair_layout')
            if np.any(np.array(q['initial_metric_peaks'])>np.array(b['initial_metric_peaks'])+.00030):
                failed.append('fixed_initial_metric')
        if max(q['epsilon'] for q in baseline)-max(q['epsilon'] for q in measured)<.00015:failed.append('whole_pair_descent')
        if np.any(np.array(extra)>np.array(base_others)+.0002):failed.append('terminal_large_materials')
        physical=[];rdata=[];areas=[];shells=[]
        if not failed:
            for i in (0,1):
                sf,cc=parts[i][0]
                move=(lambda d:fit.moved(d,sf,cc)) if len(cc) and np.any(cc) else (lambda d:d)
                sh=move(S[i]);shells.append(sh)
                ab=float(abs(sh['K']).max());physical.append(ab)
                if ab>info['shell_k'][i]+.00045:failed.append('physical_shell_curvature')
                da=[]
                for trip in table[:2]:
                    d=trip[i];new=move(d);r=trip[2]
                    if 'weights' not in d:d['weights']=r['weights']
                    if 'weights' not in new:new['weights']=r['weights']
                    da+=list(fit.area(new,r)-fit.area(d,r))
                areas.append(da)
                if np.max(abs(np.asarray(da)))>6.e-6:failed.append('fixed_coordinate_physical_area')
                if failed:continue
                arrays=[move(d) for d in original[i]]
                loc=move(table[-1][i]);rr=rolls(i,arrays,loc,sh)
                rdata.append(rr)
                if np.any(vec(rr)>vec(baseR[i])+[.00075,1.7e-6]):failed.append('physical_ordered_balls')
        emit('actual',physical_rate=sigma,material_rate=alpha,true_new_points=fresh,tables=measured,large_terminal=extra,
             physical_k=physical,area_change=areas,ordered_balls=[vec(q).tolist() for q in rdata],rejected=failed)
        if failed:continue
        for i in (0,1):
            serialized(out,i+7,parts[i])
            np.savez_compressed(out/f'accepted-positive-pair-physical-shell-{i+7}.npz',**shells[i])
            (out/f'accepted-positive-pair-physical-rolling-{i+7}.json').write_text(json.dumps(rdata[i],allow_nan=False))
        for k,(d,e,r) in enumerate(table):
            for side,y in enumerate((d,e)):
                np.savez_compressed(out/f'accepted-true-positive-time-world-{side+7}-{k}.npz',**dict(evaluated[id(y),side],reference_G=r['G']))
        for k,(d,r) in enumerate(others):
            np.savez_compressed(out/f'accepted-true-positive-time-large-terminal-{k}.npz',**dict(evaluated[id(d),1],reference_G=r['G']))
        emit('accepted',active=[[int(np.count_nonzero(c)) for f,c in p] for p in parts],continuous_reach_and_common_metric_certified=False)
        return
    emit('complete_without_acceptance')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
