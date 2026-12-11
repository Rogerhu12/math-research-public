"""An exactly area-preserving material registration and a complete Cartesian displacement on the two-cubic quartic torus."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,diags,hstack,vstack,kron,eye
from scipy.sparse.linalg import lsmr
from harmonic_world import grid
from density_mob import data
import fit_active_tensor_directions_of_the_returned_trivariate_quartic as prev
from attained_two_cubic_world_and_harmonic_clock_before_free_interior_registration import ID,ZIP

parent=prev.parent;volume=parent.volume
OUT='true_world_and_two_unrestricted_area_preserving_interior_material_shears_on_the_two_cubic_quartic.json'
PAR='actual_joint_spatial_and_periodic_material_shear_fields_on_the_twice_changed_quartic.npz'
DEN=volume.DEN
order=4
def basis(z):
    w=2*np.pi*np.arange(1,order+1);a=z[:,None]*w
    return np.column_stack((np.ones(len(z)),np.cos(a),np.sin(a))),np.column_stack((np.zeros(len(z)),-np.sin(a)*w,np.cos(a)*w))

def matwarp(q,c):
    b,db=basis(q[:,1]);x=q[:,0]+b@c[0];vx= db@c[0]
    b,db=basis(x);y=q[:,1]+b@c[1];vy=db@c[1]
    J=np.empty((len(q),2,2));J[:,0,0]=1;J[:,0,1]=vy;J[:,1,0]=vx;J[:,1,1]=1+vx*vy
    return np.stack((x%1,y%1),axis=-1),J

def restore(p):
    bind=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if (bind['run'],bind['sha256'])!=(ID,ZIP):raise ValueError('wrong accepted second world')
    parent.ID,parent.ZIP=ID,ZIP;prev.PARENT,prev.ZIP=ID,ZIP;v=prev.restored(p)
    rec=json.loads((p/prev.REPORT).read_text());sel=rec['selected'][1]
    if rec['selected']!=[16,16] or not rec['finished']:raise ValueError('second cubic selection does not match')
    with np.load(p/prev.FIELDS,allow_pickle=False) as z:
        if z['source']!=48886532622 or z['den']!=DEN:raise ValueError('wrong spatial coefficients')
        j,a,m=rec['choices'][sel];C=np.rint(a*z['fields'][j]/16).astype(np.int64);kn=z['knots'].copy()
        ck=z['clock'].copy();cm=z['material'].copy()
    mk=parent.mat.FixedMarks(v[9],tuple(map(int,v[8])))
    return v,rec['proof'][sel],C,kn,bool(m),ck,cm,mk

class Body:
    def __init__(self,s,b,args,ref,sh):
        v,ep,C,kn,m,ct,cm,mk=args;T,cc,control,fam,clock,W,M,ci,mk0,*_=v[0]
        self.old=prev.Body(s,b,ci,ref,clock,mk0,M,W,sh,v[1],v[2],v[3])
        self.base=self.old.base;self.t=s.t;self.mk=mk
        self.c=parent.mix(self.t,kn,C)/DEN
        self.chart=(4*self.t*(1-self.t)*parent.mix(self.t,ct,cm)/parent.mat.DEN) if m and self.t not in (0.,1.) else None
        self.raw=volume.Trace(self.old.raw).add(self.old.raw,self.c)
    def physical(self,q):
        if self.chart is None:J0=None
        else:q,J0=self.mk.warp(q,self.chart)
        F,J,_=self.old.registered(q);J=J if J0 is None else J0@J
        f=volume.Trace(F).add(F,self.c);return np.concatenate((f[:,:1],J@f[:,1:3]),axis=1)

def simultaneous(A,q,L,t,smooth,pen,which,audit=None):
    n=1+2*order;N=volume.N
    X=A.physical(q);T=np.linalg.solve(L,X[:,1:3]);eig,vec=np.linalg.eigh(T@T.swapaxes(1,2))
    e=np.max(abs(eig-1),axis=1);ww=np.sqrt((.015+(e/max(.001,e.max()))**7)/len(q))
    F=X.copy();F[:,1:3]=T;B=volume.Trace(F).rows[1:3]
    copies=[];dt=2**-17
    for a in range(2):
        off=dt*np.eye(2)[a];slope=(A.physical((q+off)%1)[:,1:3]-A.physical((q-off)%1)[:,1:3])/(2*dt)
        V,dV=basis(q[:,1-a]);Q=slope[:,:,:,None]*V[:,None,None,:]
        Q[:,1-a]+=X[:,1+a,:,None]*dV[:,None,:]
        copies.append(np.einsum('pij,pjak->piak',np.linalg.inv(L),Q))
    Q=np.concatenate(copies,axis=-1)
    ops=[];rhs=[];qmode=which!=0 and t not in (0.,1.);xmode=which!=1 and t!=0.
    if audit is not None and qmode:
        z=.003*np.cos(.613*np.arange(2*n)).reshape(2,n)
        ii=np.arange(0,len(q),max(1,len(q)//41));h=2**-15
        pred=np.einsum('piak,k->pia',Q[ii],z.ravel())
        trial=[]
        for sign in (-1,1):
            xy,J=matwarp(q[ii],sign*h*z)
            trial.append(np.linalg.solve(L[ii],J@A.physical(xy)[:,1:3]))
        fd=(trial[1]-trial[0])/(2*h)
        err=float(np.max(np.abs(fd-pred)/(1+np.abs(fd))))
        audit.append([float(t),err])
        if err>2e-4:raise ArithmeticError(('registered material derivative of the second cubic world',err))
    if not (qmode or xmode):return np.zeros((N,N,N,3),np.int64),np.zeros((2,n),np.int64)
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
        reg.append(hstack((K,csr_matrix((K.shape[0],2*n)))).tocsr() if qmode else K)
    if qmode:
        freq=np.r_[1.,np.arange(1,order+1)**2,np.arange(1,order+1)**2]
        K=diags(.018*np.tile(freq,2))
        reg.append(hstack((csr_matrix((2*n,3*N**3)),K)).tocsr() if xmode else K)
    allA=vstack([A0,*reg]).tocsr();y=np.r_[np.concatenate(rhs),np.zeros(allA.shape[0]-A0.shape[0])]
    sol=lsmr(allA,y,damp=.0028,atol=2e-7,btol=2e-7,maxiter=190)[0]
    wc=volume.cap(sol[:3*N**3].reshape(3,-1).T,t) if xmode else np.zeros((N,N,N,3),np.int64)
    mc=np.zeros((2,n),np.int64)
    if qmode:
        val=sol[-2*n:].reshape(2,n)
        limit=.060*min(1.,12*t,12*(1-t))
        mc=np.rint(DEN*val*min(1.,limit/max(1e-15,abs(val).sum(axis=1).max()))).astype(np.int64)
    return wc,mc

def run():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    args=restore(p);v,ep,_,kn,_,ct,_,mk=args
    T,C,controls,fam,*_=v[0];nodes=np.unique(np.r_[T,kn,ct]);q=np.vstack((grid(35,39,.207).reshape(-1,2),
        grid(27,31,.779).reshape(-1,2),mk.q))
    wc=[[] for _ in range(3)];mc=[[] for _ in wc];ref=None;pen=volume.penalties()
    audit=[]
    for node,(s,b) in enumerate(parent.old.frames(fam,controls,T,C,nodes,(37,43))):
        body=Body(s,b,args,ref,(37,43))
        if ref is None:
            ref=body.base.refx;Z=body.physical(q)[:,1:3];L=np.linalg.cholesky(Z@Z.swapaxes(1,2))
        for k in range(3):
            w,m=simultaneous(body,q,L,s.t,.00024,pen,k,audit if k==2 and node in (1,len(nodes)//2,len(nodes)-2) else None);wc[k].append(w);mc[k].append(m)
    wc=np.asarray(wc);mc=np.asarray(mc)
    if np.any(wc[:,0]) or np.any(mc[:,[0,-1]]):raise ArithmeticError('initial reference or endpoint material identities lost')
    choices=[(-1,0)]+[(k,n) for k in range(3) for n in (16,8,4,2,1)]
    cp=[np.zeros_like(wc[0]) if k<0 else np.rint(wc[k]*n/16).astype(np.int64) for k,n in choices]
    cm=[np.zeros_like(mc[0]) if k<0 else np.rint(mc[k]*n/16).astype(np.int64) for k,n in choices]
    proof=[volume.bound(c,ep) for c in cp];valid=[i for i,r in enumerate(proof) if r is not None and r['valid']]
    np.savez_compressed(o/PAR,world=wc,materials=mc,knots=nodes,denominator=DEN,source=ID)
    S=dict(finished=False,source=ID,source_zip=ZIP,parent_choice=16,fixed_initial=True,material_endpoint_identity=True,
           programs=['physical','material','joint'],directional_checks=audit,choices=choices,proof=proof,selected=None)
    save=lambda:(o/OUT).write_text(json.dumps(S));save()
    dims=(53,59);qv=np.vstack((grid(65,71,.415).reshape(-1,2),grid(33,37,.197).reshape(-1,2),
           grid(27,31,.783).reshape(-1,2),mk.q,grid(31,37,.517).reshape(-1,2)))
    theta=2*np.pi*(np.arange(9)+.133)/9;circ=np.stack((np.cos(theta),np.sin(theta)),axis=-1)
    qv=np.vstack((qv,*((p0+mk.h*w*circ)%1 for p0 in mk.q for w in (.22,.45,.68,.91))))
    fine=np.unique(np.r_[nodes,(nodes[:-1]+nodes[1:])/2,(np.arange(101)+.411)/101,(np.arange(67)+.319)/67])
    peaks=np.zeros((len(cp),2,2));live=set(valid)-{0};hold=None
    def ev(j,t,body,ix):
        wc0=parent.mix(t,nodes,cp[j])/DEN;cc=parent.mix(t,nodes,cm[j])/DEN
        x,J=matwarp(qv[ix],cc) if np.any(cc) else (qv[ix],None)
        Z=body.physical(x)
        if np.any(wc0):Z=volume.Trace(Z).add(Z,wc0)
        W=Z[:,1:3] if J is None else J@Z[:,1:3]
        for k in range(2):
            z=hold[k][ix]@W;lam=np.linalg.eigvalsh(z@z.swapaxes(1,2))
            peaks[j,k]=np.maximum(peaks[j,k],[1-lam[:,0].min(),lam[:,1].max()-1])
    ix=np.arange(len(qv))
    for s,b in parent.old.frames(fam,controls,T,C,fine,dims):
        body=Body(s,b,args,ref,dims)
        if hold is None:
            if s.t!=0:raise ValueError('initial reference was not initial')
            X=body.physical(qv)[:,1:3];hold=[np.linalg.inv(np.linalg.cholesky(ref(qv))),np.linalg.inv(np.linalg.cholesky(X@X.swapaxes(1,2)))]
        ev(0,s.t,body,ix)
    if np.max(np.abs(peaks[0]-np.array([[.6566483557627314,1.9064719032001238],[.6585213732758977,1.884074694546336]])))>3e-7:
        raise ValueError(('physical second-layer restoration mismatch',peaks[0].tolist()))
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
    print('curved material clock and complete physical cubic on the actual twice changed quartic',S['grid'],len(gt),
          peaks[0].tolist(),G[0].tolist(),picks,[(i,choices[i],peaks[i].tolist(),G[i].tolist(),proof[i]) for i in set(picks) if i is not None],flush=True)

if __name__=='__main__':run()
