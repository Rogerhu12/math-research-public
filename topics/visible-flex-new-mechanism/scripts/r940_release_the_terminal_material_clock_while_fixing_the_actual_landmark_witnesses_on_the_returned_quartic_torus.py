"""Release the terminal area-preserving chart away from the signed material landmarks and change the actual quartic world."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,diags,hstack,vstack,kron,eye
from scipy.sparse.linalg import lsmr
from harmonic_world import grid
from density_mob import data
import fit_active_tensor_directions_of_the_returned_trivariate_quartic as prev
import fit_true_interior_volume_preserving_material_and_physical_world_cubic_together as third
from periodic_material_end_masks import traces,CurvedCircles
from bound_preceding_joint_quartic import ID,ZIP

parent=prev.parent;volume=parent.volume
OUT='anchored_free_terminal_registration_and_fourth_physical_field_on_the_quartic_torus.json'
PAR='actual_free_terminal_area_preserving_shears_and_new_physical_quartic_fields.npz'
DEN=volume.DEN
order=4
def restore(p):
    bind=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if (bind['run'],bind['sha256'])!=(ID,ZIP):
        raise ValueError('wrong preceding joint physical and registration run')
    third.ID,third.ZIP=ID,ZIP
    old=third.restore(p)
    report=json.loads((p/third.OUT).read_text())
    if report['source']!=48891921363 or not report['finished']:
        raise ValueError('incomplete preceding physical stage')
    choice=next((i for i in reversed(report['selected']) if i is not None),0)
    k,n=report['choices'][choice]
    with np.load(p/third.PAR,allow_pickle=False) as z:
        if z['source']!=48891921363 or z['denominator']!=DEN:
            raise ValueError('unexpected parent field or spatial units')
        w=np.rint(n*z['world'][max(k,0)]/16).astype(np.int64)
        m=np.rint(n*z['materials'][max(k,0)]/16).astype(np.int64)
        knots=z['knots'].copy()
    return old,report,choice,w,m,knots

class Body:
    def __init__(self,s,b,args,ref,sh):
        old,report,choice,w,m,knots,self.curves=args
        self.previous=third.Body(s,b,old,ref,sh)
        self.base=self.previous.base;self.t=s.t;self.mk=old[-1]
        self.w=parent.mix(s.t,knots,w)/DEN
        self.m=parent.mix(s.t,knots,m)/DEN
        raw=self.previous.raw
        self.raw=volume.Trace(raw).add(raw,self.w) if np.any(self.w) else raw
    def physical(self,q):
        if np.any(self.m):
            q,J=third.matwarp(q,self.m)
        else:
            J=None
        x=self.previous.physical(q)
        if np.any(self.w):
            x=volume.Trace(x).add(x,self.w)
        if J is not None:
            x=x.copy();x[:,1:3]=J@x[:,1:3]
        return x

def simultaneous(A,q,L,t,smooth,pen,which,audit=None):
    n=1+2*order;N=volume.N
    X=A.physical(q);T=np.linalg.solve(L,X[:,1:3]);eig,vec=np.linalg.eigh(T@T.swapaxes(1,2))
    e=np.max(abs(eig-1),axis=1);ww=np.sqrt((.015+(e/max(.001,e.max()))**7)/len(q))
    F=X.copy();F[:,1:3]=T;B=volume.Trace(F).rows[1:3]
    copies=[];slopes=[];dt=2**-17
    for a in range(2):
        off=dt*np.eye(2)[a];slope=(A.physical((q+off)%1)[:,1:3]-A.physical((q-off)%1)[:,1:3])/(2*dt)
        slopes.append(slope)
        V,dV=traces(q[:,1-a],A.mk.q[:,1-a],t);Q=slope[:,:,:,None]*V[:,None,None,:]
        Q[:,1-a]+=X[:,1+a,:,None]*dV[:,None,:]
        copies.append(np.einsum('pij,pjak->piak',np.linalg.inv(L),Q))
    f,fp,fpp=A.curves.curve(q[:,0]);V,dV=traces(q[:,1]+f,A.curves.fixed,t)
    Q=(slopes[0]-fp[:,None,None]*slopes[1])[:,:,:,None]*V[:,None,None,:]
    E=X[:,1]-fp[:,None]*X[:,2]
    Q[:,0]+=E[:,:,None]*(fp[:,None]*dV)[:,None,:]-(X[:,2]*fpp[:,None])[:,:,None]*V[:,None,:]
    Q[:,1]+=E[:,:,None]*dV[:,None,:]
    copies.append(np.einsum('pij,pjak->piak',np.linalg.inv(L),Q))
    Q=np.concatenate(copies,axis=-1)
    ops=[];rhs=[];qmode=which!=0 and t!=0.;xmode=which!=1 and t!=0.
    if audit is not None and qmode:
        z=.003*np.cos(.613*np.arange(3*n)).reshape(3,n)
        ii=np.arange(0,len(q),max(1,len(q)//41));h=2**-15
        pred=np.einsum('piak,k->pia',Q[ii],z.ravel())
        trial=[]
        for sign in (-1,1):
            xy,J=A.curves.warp(q[ii],sign*h*z,t,A.mk.q)
            trial.append(np.linalg.solve(L[ii],J@A.physical(xy)[:,1:3]))
        fd=(trial[1]-trial[0])/(2*h)
        err=float(np.max(np.abs(fd-pred)/(1+np.abs(fd))))
        audit.append([float(t),err])
        if err>2e-4:raise ArithmeticError(('registered material derivative of the second cubic world',err))
    if not (qmode or xmode):return np.zeros((N,N,N,3),np.int64),np.zeros((3,n),np.int64)
    for v in (vec[:,:,0],vec[:,:,1],vec.sum(axis=-1)/np.sqrt(2)):
        u=np.einsum('pi,pia->pa',v,T);chunks=[]
        if xmode:
            K=diags(v[:,0])@B[0]+diags(v[:,1])@B[1]
            chunks.extend([diags(2*u[:,j])@K for j in range(3)])
        if qmode:chunks.append(csr_matrix(2*np.einsum('pi,pa,piak->pk',v,u,Q)))
        ops.append(diags(ww)@hstack(chunks))
        rhs.append(ww*(1-np.sum(u*u,axis=-1)))
    A0=vstack(ops).tocsr();reg=[]
    if xmode:
        K=kron(eye(3),pen,format='csr')*np.sqrt(smooth)
        reg.append(hstack((K,csr_matrix((K.shape[0],3*n)))).tocsr() if qmode else K)
    if qmode:
        freq=np.r_[1.,np.arange(1,order+1)**2,np.arange(1,order+1)**2]
        K=diags(.018*np.tile(freq,3))
        reg.append(hstack((csr_matrix((3*n,3*N**3)),K)).tocsr() if xmode else K)
    allA=vstack([A0,*reg]).tocsr();y=np.r_[np.concatenate(rhs),np.zeros(allA.shape[0]-A0.shape[0])]
    sol=lsmr(allA,y,damp=.0028,atol=2e-7,btol=2e-7,maxiter=190)[0]
    wc=volume.cap(sol[:3*N**3].reshape(3,-1).T,t) if xmode else np.zeros((N,N,N,3),np.int64)
    mc=np.zeros((3,n),np.int64)
    if qmode:
        val=sol[-3*n:].reshape(3,n)
        limit=.055*min(1.,12*t)
        mc=np.rint(DEN*val*min(1.,limit/max(1e-15,abs(val).sum(axis=1).max()))).astype(np.int64)
    return wc,mc

def run():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    raw_args=restore(p);old,report,sel,_,_,last_kn=raw_args;v,_,_,kn,_,ct,_,mk=old
    curves=CurvedCircles(mk.q);args=(*raw_args,curves);ep=report['proof'][sel]
    T,C,controls,fam,*_=v[0];nodes=np.unique(np.r_[T,kn,ct,last_kn]);q=np.vstack((grid(35,39,.207).reshape(-1,2),
        grid(27,31,.779).reshape(-1,2),mk.q))
    dims=(53,59);qv=np.vstack((grid(65,71,.415).reshape(-1,2),grid(33,37,.197).reshape(-1,2),
           grid(27,31,.783).reshape(-1,2),mk.q,grid(31,37,.517).reshape(-1,2)))
    theta=2*np.pi*(np.arange(9)+.133)/9;circ=np.stack((np.cos(theta),np.sin(theta)),axis=-1)
    qv=np.vstack((qv,*((p0+mk.h*w*circ)%1 for p0 in mk.q for w in (.22,.45,.68,.91))))
    fine=np.unique(np.r_[nodes,(nodes[:-1]+nodes[1:])/2,(np.arange(101)+.411)/101,(np.arange(67)+.319)/67])
    # First recover the exact preceding finite price on its original time grid.
    # Remember actual high sites on both fixed tensors before extending the physical time control.
    seed=next(iter(parent.old.frames(fam,controls,T,C,np.array([0.]),(37,43))))
    ref=Body(seed[0],seed[1],args,None,(37,43)).base.refx
    hold=None;hot=np.zeros((len(fine),2,2));hot_ids=np.zeros((len(fine),2,2,6),int)
    def baseline(st,bt,stamp):
        nonlocal hold
        body=Body(st,bt,args,ref,dims)
        W=body.physical(qv)[:,1:3]
        if hold is None:
            if st.t!=0:raise ValueError('initial reference was not initial')
            hold=[np.linalg.inv(np.linalg.cholesky(ref(qv))),np.linalg.inv(np.linalg.cholesky(W@W.swapaxes(1,2)))]
        values=np.zeros((2,2))
        for i,white in enumerate(hold):
            V=white@W;ev=np.linalg.eigvalsh(V@V.swapaxes(1,2))
            for j,row in enumerate((1-ev[:,0],ev[:,1]-1)):
                top=np.argpartition(row,-6)[-6:]
                values[i,j]=row[top].max()
                if stamp is not None:hot_ids[stamp,i,j]=top
        return values
    for j,(st,bt) in enumerate(parent.old.frames(fam,controls,T,C,fine,dims)):
        hot[j]=baseline(st,bt,j)
    inherited=hot.max(axis=0)
    if np.max(abs(inherited-np.asarray(report['spectrum'][sel])))>3e-7:
        raise ValueError(('restoring preceding physical and material fields',inherited.tolist()))
    old_fine=fine.copy();old_nodes=nodes.copy();new=[]
    for i in range(2):
        for kside in range(2):
            scores=hot[:,i,kside]
            # The intervals with the largest attained peaks supply additional physical time freedom.
            for j in np.argsort(-scores):
                tm=fine[j]
                if np.min(abs(tm-old_nodes))<1e-8 or any(abs(tm-u)<.009 for u in new):continue
                new.append(float(tm))
                break
    nodes=np.unique(np.r_[nodes,new])
    fine=np.unique(np.r_[fine,nodes,(nodes[:-1]+nodes[1:])/2])
    added=np.setdiff1d(fine,old_fine);baseprice=inherited.copy()
    if len(added):
        for st,bt in parent.old.frames(fam,controls,T,C,np.unique(np.r_[0.,added]),dims):
            if st.t:baseprice=np.maximum(baseprice,baseline(st,bt,None))
    # Both the original training sites and the true high material sites are available to every program.
    ranked=np.argsort(hot,axis=0)[-5:]
    act=np.unique(np.concatenate([hot_ids[ranked[:,i,j],i,j].ravel() for i in range(2) for j in range(2)]))
    q=np.vstack((q,qv[act]))
    wc=[[] for _ in range(3)];mc=[[] for _ in wc];pen=volume.penalties()
    audit=[]
    for node,(s,b) in enumerate(parent.old.frames(fam,controls,T,C,nodes,(37,43))):
        body=Body(s,b,args,ref,(37,43))
        if not node:
            Z=body.physical(q)[:,1:3];L=np.linalg.cholesky(Z@Z.swapaxes(1,2))
        for k in range(3):
            w,m=simultaneous(body,q,L,s.t,.00024,pen,k,audit if k==2 and node in (1,len(nodes)//2,len(nodes)-2,len(nodes)-1) else None);wc[k].append(w);mc[k].append(m)
    wc=np.asarray(wc);mc=np.asarray(mc)
    if np.any(wc[:,0]) or np.any(mc[:,0]):raise ArithmeticError('initial reference must remain fixed')
    mark_error=0.
    for m in mc[:,-1]:
        anchored,J=curves.warp(mk.q,m/DEN,1.,mk.q)
        err=np.max(abs((anchored-mk.q+.5)%1-.5))
        mark_error=max(mark_error,float(err),float(np.max(abs(J-np.eye(2)))))
    if mark_error>2e-11:raise ArithmeticError(('terminal signed points and their differential',mark_error))
    choices=[(-1,0)]+[(k,n) for k in range(3) for n in (16,8,4,2,1)]
    cp=[np.zeros_like(wc[0]) if k<0 else np.rint(wc[k]*n/16).astype(np.int64) for k,n in choices]
    cm=[np.zeros_like(mc[0]) if k<0 else np.rint(mc[k]*n/16).astype(np.int64) for k,n in choices]
    proof=[volume.bound(c,ep) for c in cp];valid=[i for i,r in enumerate(proof) if r is not None and r['valid']]
    np.savez_compressed(o/PAR,world=wc,materials=mc,knots=nodes,denominator=DEN,source=ID)
    S=dict(finished=False,source=ID,source_zip=ZIP,parent_choice=sel,fixed_initial=True,material_endpoint_marks_fixed=True,terminal_mark_error=mark_error,curved_anchor_width=curves.h,curved_anchor_separation=curves.step,
           added_physical_time_knots=new,active_material_sites=act.tolist(),previous_grid_price=inherited.tolist(),
           programs=['physical','material','joint'],directional_checks=audit,choices=choices,proof=proof,selected=None)
    save=lambda:(o/OUT).write_text(json.dumps(S));save()
    peaks=np.zeros((len(cp),2,2));peaks[0]=baseprice;live=set(valid)-{0}
    def ev(j,t,body,ix):
        wc0=parent.mix(t,nodes,cp[j])/DEN;cc=parent.mix(t,nodes,cm[j])/DEN
        x,J=curves.warp(qv[ix],cc,t,mk.q) if np.any(cc) else (qv[ix],None)
        Z=body.physical(x)
        if np.any(wc0):Z=volume.Trace(Z).add(Z,wc0)
        W=Z[:,1:3] if J is None else J@Z[:,1:3]
        for k in range(2):
            z=hold[k][ix]@W;lam=np.linalg.eigvalsh(z@z.swapaxes(1,2))
            peaks[j,k]=np.maximum(peaks[j,k],[1-lam[:,0].min(),lam[:,1].max()-1])
    ix=np.arange(len(qv))
    cut=peaks[0].max(1);S.update(baseline=peaks[0].tolist(),grid=[len(fine),len(qv)]);save()
    for times,ids in ((fine[::8],ix[::4]),(fine,ix)):
        for s,b in parent.old.frames(fam,controls,T,C,times,dims):
            if not live:break
            body=Body(s,b,args,ref,dims)
            for i in list(live):
                ev(i,s.t,body,ids)
                if np.all(peaks[i].max(1)>=cut-1e-9):live.remove(i)
    full=sorted(live);live.add(0);G=np.zeros((len(cp),3));laws={i:[] for i in live}
    gt=np.unique(np.r_[nodes,(nodes[:-1]+nodes[1:])/2,(np.arange(111)+.653)/111,(np.arange(89)+.193)/89])
    rad=np.nextafter(ep['D_upper']/10,np.inf)
    for s,b in parent.old.frames(fam,controls,T,C,gt,dims):
        body=Body(s,b,args,ref,dims);Z=body.raw;trace=volume.Trace(Z)
        # Registration leaves the image fixed, so identical spatial coefficients
        # have one common geometric and intrinsic price at the current time.
        cache={}
        for i in list(live):
            cc=parent.mix(s.t,nodes,cp[i])/DEN;key=cc.tobytes()
            if key not in cache:
                W=trace.add(Z,cc) if np.any(cc) else Z
                ar,n,g,k,_=data(W);feet=parent.op.extrema(W[:,0],n,k).max(0)
                cache[key]=(rad*np.r_[np.max(abs(k)),feet],np.r_[parent.op.moments_and_loads(W,dims,False)[0],np.log(ar.mean())])
            geom,law=cache[key];G[i]=np.maximum(G[i],geom);laws[i].append(law)
            if i and G[i].max()>=1:live.remove(i)
    picks=[]
    for k in range(2):
        ok=[i for i in live if i and max(peaks[i,k])<cut[k]-1e-9]
        picks.append(min(ok,key=lambda i:max(peaks[i,k]),default=None))
    S.update(finished=True,selected=picks,complete_tensor=full,geometry_passed=sorted(live),
             spectrum=peaks.tolist(),geometry=G.tolist(),geometry_times=len(gt),
             intrinsic={i:np.max(abs(np.array(laws[i])-laws[i][0]),axis=0).tolist() for i in live});save()
    print('terminal material chart fixing both signed witness sets and full spatial cubic on the returned quartic',S['grid'],len(gt),
          peaks[0].tolist(),G[0].tolist(),picks,[(i,choices[i],peaks[i].tolist(),G[i].tolist(),proof[i]) for i in set(picks) if i is not None],flush=True)

if __name__=='__main__':run()
