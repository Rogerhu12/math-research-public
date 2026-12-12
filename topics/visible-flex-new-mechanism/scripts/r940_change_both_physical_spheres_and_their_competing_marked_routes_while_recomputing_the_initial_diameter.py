"""Move both physical spheres, recompute their true finite diameter and all marked shortcut constraints."""
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import pdist

import r940_release_a_third_true_material_point_after_the_physical_chord_and_distance_shortcuts_change as released

mover=released.mover
bank=mover.bank
stretch=released.K


def prior_normalization(model,prior,t,d,w):
    S=mover.tangent_sample(model,t,d,w)
    F=mover.WorldFields(S[0],prior['centers'],float(prior['width']))
    target=(S[2].sum(),S[2]@np.trace(S[4],axis1=1,axis2=2)/2)
    return mover.normalize_steiner(F.geometry(t*prior['coeff'],S),target)[:2]


def prior_points(model,prior,t,dirs,sq):
    x,j,n,area=bank.frame(model,t,dirs)
    W=mover.WorldFields(x,prior['centers'],float(prior['width']))
    raw,_,N,_=W.raw(t*prior['coeff'],n)
    return sq[0]*(raw+sq[1]*N),N


def prior_sample(model,prior,t,d,w,sq,return_tangent=False):
    x,n,_,_,S=mover.tangent_sample(model,t,d,w)
    J0=bank.frame(model,t,d)[1]
    initial=J0.transpose(0,2,1)@J0
    L=np.linalg.cholesky(initial)
    b0=L@S@L.transpose(0,2,1)
    W=mover.WorldFields(x,prior['centers'],float(prior['width']))
    c=t*prior['coeff']
    raw,J,N,length=W.raw(c,n)
    T=J@J0
    G=T.transpose(0,2,1)@T
    weight=(N@c.T)*W.value
    xi=W.delta@J0
    Hess=np.einsum('nk,nki,nkj->nij',weight,xi,xi)/W.sigma**4
    Hess-=weight.sum(axis=1)[:,None,None]*initial/W.sigma**2
    b=b0/length[:,None,None]-Hess
    derivative=T@np.linalg.solve(G,b)
    s,q=sq
    pos=s*(raw+q*N)
    tangent=s*(T+q*derivative)
    metric=tangent.transpose(0,2,1)@tangent
    b=tangent.transpose(0,2,1)@derivative
    whit=np.linalg.inv(np.linalg.cholesky(metric))
    II=whit@((b+b.transpose(0,2,1))/2)@whit.transpose(0,2,1)
    out=pos,N,w*np.sqrt(np.linalg.det(metric)),tangent@whit.transpose(0,2,1),II
    return (out,tangent) if return_tangent else out


def farthest(x):
    k=ConvexHull(x).vertices
    rows=pdist(x[k],'sqeuclidean');h=int(rows.argmax())
    n=len(k)
    a=int(n-2-np.floor(np.sqrt(-8*h+4*n*(n-1)-7)/2-.5))
    b=int(h+a+1-n*(n-1)//2+(n-a)*(n-a-1)//2)
    return int(k[a]),int(k[b])


def path_graph(x,inds,r):
    q=cKDTree(x).query_pairs(1.9*r,output_type='ndarray')
    a,b=q.T
    w=2*r*np.arcsin(np.linalg.norm(x[a]-x[b],axis=1)/(2*r))
    A=csr_matrix((np.r_[w,w],(np.r_[a,b],np.r_[b,a])),shape=(len(x),len(x)))
    D,P=dijkstra(A,indices=inds,return_predecessors=True)
    paths=[]
    for i,j in combinations(range(len(inds)),2):
        a=int(inds[i]);z=int(inds[j])
        if not np.isfinite(D[i,z]):raise ValueError('unconnected actual shortcut')
        p=[z]
        while p[-1]!=a:p.append(int(P[i,p[-1]]))
        paths.append(np.array(p[::-1]))
    return paths


def lower_upper(x,n,ids,r,paths):
    lo=[];hi=[]
    for (i,j),p in zip(combinations(ids,2),paths):
        v=x[j]-x[i];c=np.linalg.norm(v);v=v/c
        a,b=np.arcsin(np.clip([abs(v@n[i]),abs(v@n[j])],0,1))
        lo.append(c+(r*(a+b-np.sin(a)-np.sin(b)) if r*(a+b)<=c else 0.))
        z=np.linalg.norm(np.diff(x[p],axis=0),axis=1)/(2*r)
        if np.max(z)>=1:raise ValueError('shortcut edge exceeds the two-reach gate')
        hi.append((2*r*np.arcsin(z)).sum())
    return np.array(lo),np.array(hi)


def procrustes(x,y,w):
    X=x-w@x;Y=y-w@y
    u,s,vh=np.linalg.svd((X*w[:,None]).T@Y)
    E=w@(np.sum(X*X,axis=1)+np.sum(Y*Y,axis=1))
    return np.sqrt(np.maximum(0,E-2*(s[:2].sum()+np.array([-1,1])*np.linalg.det(u@vh)*s[2])))


class State:
    def __init__(self,model,prior,t,d,w,fine,centers,width,sq):
        self.sample=prior_sample(model,prior,t,d,w,sq)
        self.x,self.n=prior_points(model,prior,t,fine,sq)
        self.work=mover.WorldFields(self.sample[0],centers,width)
        self.full=mover.WorldFields(self.x,centers,width)
        a=self.sample[2]
        self.target=(a.sum(),a@np.trace(self.sample[4],axis1=1,axis2=2)/2)

    def apply(self,c):
        yy,nn,area,k=self.work.geometry(c,self.sample)
        s,q,*_=mover.normalize_steiner((yy,nn,area,k),self.target)
        if np.min(1+q*k)<=0:raise ValueError('singular second parallel')
        curvature=np.max(abs(k/(s*(1+q*k))),axis=1)
        support=np.sum(s*(yy+q*nn)*nn,axis=1)
        y,_,N,_=self.full.raw(c,self.n)
        return s*(y+q*N),N,curvature,support,s,q



def hermitian(d, derivative=False):
    """Hermitian form for a point of the material unit sphere or its tangent."""
    d=np.asarray(d);R=np.empty(d.shape[:-1]+(2,2),complex)
    s=0. if derivative else 1.
    R[...,0,0]=(s+d[...,2])/2
    R[...,1,1]=(s-d[...,2])/2
    R[...,1,0]=(d[...,0]+1j*d[...,1])/2
    R[...,0,1]=R[...,1,0].conj()
    return R


def direction(R):
    return np.stack([2*R[...,1,0].real,2*R[...,1,0].imag,(R[...,0,0]-R[...,1,1]).real],axis=-1)


def three_spinors(d):
    ew,e=np.linalg.eigh(hermitian(d))
    return e[:,:,-1]


def third_if_needed(d):
    if len(d)==3:return d
    mid=d[0]+d[1]
    if np.linalg.norm(mid)<1e-8:
        mid=np.cross(d[0],np.eye(3)[np.argmin(abs(d[0]))])
    return np.vstack([d,mid/np.linalg.norm(mid)])


def marked_matrix(a,b):
    p=three_spinors(third_if_needed(a));q=three_spinors(third_if_needed(b))
    rows=np.column_stack([p[:,0]*q[:,1],p[:,1]*q[:,1],-p[:,0]*q[:,0],-p[:,1]*q[:,0]])
    _,_,vh=np.linalg.svd(rows,full_matrices=True)
    A=vh[-1].conj().reshape(2,2)
    A=A/np.sqrt(np.linalg.det(A))
    return A


def map_at(A,t,d,T=None):
    from scipy.linalg import polar
    U,H=polar(A)
    if np.trace(U).real<0:U=-U
    v,V=np.linalg.eigh(H)
    theta=np.arccos(np.clip(np.trace(U).real/2,-1,1))
    if theta<1e-8:
        W=(1-t)*np.eye(2)+t*U
    else:
        W=np.cos(t*theta)*np.eye(2)+np.sin(t*theta)/np.sin(theta)*(U-np.cos(theta)*np.eye(2))
    A=W@((V*v**t)@V.conj().T)
    ht=A@hermitian(d)@A.conj().T
    tr=np.trace(ht,axis1=-2,axis2=-1).real
    reduced=ht/tr[...,None,None]
    out=direction(reduced)
    if T is None:return out
    cols=[]
    for j in range(2):
        D=A@hermitian(T[:,:,j],True)@A.conj().T
        D=(D-reduced*np.trace(D,axis1=-2,axis2=-1)[...,None,None])/tr[...,None,None]
        cols.append(direction(D))
    return out,np.stack(cols,axis=2)


def registered_metric(model,prior,t,sq,c,centers,width,new_sq,d,weights,A):
    frame=bank.old.lat.loop.core.frames(d)
    e,dm=map_at(A,t,d,frame)
    at=bank.old.lat.loop.core.frames(e)
    Bmap=at.transpose(0,2,1)@dm
    # All subsequent changes are physical, including both computed parallel surfaces.
    sample,T0=prior_sample(model,prior,t,e,weights,sq,return_tangent=True)
    field=mover.WorldFields(sample[0],centers,width)
    _,J,N,norm=field.raw(c,sample[1])
    G0=T0.transpose(0,2,1)@T0
    L=np.linalg.cholesky(G0)
    oldb=L@sample[4]@L.transpose(0,2,1)
    weights2=(N@c.T)*field.value
    xi=field.delta@T0
    hess=np.einsum('nk,nki,nkj->nij',weights2,xi,xi)/width**4
    hess-=weights2.sum(axis=1)[:,None,None]*G0/width**2
    b=oldb/norm[:,None,None]-hess
    tangent=J@T0;g=tangent.transpose(0,2,1)@tangent
    s,q=new_sq
    metric=s*s*(g+2*q*b+q*q*(b@np.linalg.solve(g,b)))
    return Bmap.transpose(0,2,1)@metric@Bmap




def triangle_upper(x,y,w):
    """A realizable rigid placement; at an edge optimize the unused axial rotation."""
    if min(w)>2e-6:
        X=x-w@x;Y=y-w@y
        U,s,Vh=np.linalg.svd((X*w[:,None]).T@Y)
        return np.max(np.linalg.norm(X@(U@Vh)-Y,axis=1))
    ids=np.argsort(w)[::-1];i,j,k=ids
    dx=x[j]-x[i];dy=y[j]-y[i]
    a=np.linalg.norm(dx);b=np.linalg.norm(dy)
    xk=x[k]-(x[i]+x[j])/2;yk=y[k]-(y[i]+y[j])/2
    u,v=xk@dx/a,yk@dy/b
    rx=np.linalg.norm(xk-u*dx/a);ry=np.linalg.norm(yk-v*dy/b)
    return max(abs(a-b)/2,np.hypot(u-v,rx-ry))


def frozen_wavelengths(root,cfg):
    tensors=np.load(next(root.rglob('actual-slow-normal-and-two-wave-gains-on-the-changed-spatial-movie.npz')))
    G=tensors['grams'];B=tensors['forms'];coef=tensors['solutions'];w=tensors['weights']
    radius=.70997645
    logs=[]
    for hidx in cfg['wavelength_fit_rows']:
        entries=[]
        for p in range(len(w)):
            z=coef[p,hidx,4:].reshape(len(G),3)
            for i in range(len(G)):
                val,e=np.linalg.eigh(B[i,p]);g=G[i,p]
                if min(-val[0],val[1])<=.01:continue
                qup=g/radius-B[i,p];qdn=g/radius+B[i,p]
                if min(np.linalg.eigvalsh(qup)[0],np.linalg.eigvalsh(qdn)[0])<=0:continue
                for j,sg in enumerate([-1,1]):
                    c=z[i,j]
                    if c<=1e-6:continue
                    xi=e[:,1]*np.sqrt(val[1])+sg*e[:,0]*np.sqrt(-val[0])
                    xi/=np.linalg.norm(xi)
                    norm=np.sqrt(xi@np.linalg.solve(g,xi));unit=xi/norm
                    invup=unit@np.linalg.solve(qup,unit);invdn=unit@np.linalg.solve(qdn,unit)
                    mean=c*norm**2
                    entries.append([p,i,j,w[p],mean,1/invdn,1/invup,np.sqrt(12*mean)*(invup+invdn)])
        E=np.asarray(entries);logs.append(E)
        if len(E):
            print('TRUE FROZEN ASYMMETRIC FOCAL WAVELENGTHS',hidx,len(E),
                  'active minimum/median/90%/maximum period',np.quantile(E[:,-1],[0,.5,.9,1]),
                  'weighted active share longer than 1 and 7',np.average(E[:,-1]>1,weights=E[:,3]),
                  np.average(E[:,-1]>7,weights=E[:,3]),'extremal row',E[np.argmax(E[:,-1])],flush=True)
    return logs


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    budget=frozen_wavelengths(root,cfg)
    np.savez_compressed(out/'actual-asymmetric-focal-periods-on-the-previous-changed-sphere.npz',**{'fit_'+str(i):v for i,v in zip(cfg['wavelength_fit_rows'],budget)})
    prior=np.load(next(root.rglob('physical-shortcut-and-chord-correction.npz')))
    from fractions import Fraction
    coeffdata=prior['coeff'];sigma=Fraction.from_float(float(prior['width']))
    # Each Euclidean row norm is bounded above by exact integer square-root arithmetic.
    from math import isqrt
    units=1<<48
    def upper_norm(row):
        sq=sum(Fraction.from_float(float(x))**2 for x in row)*units**2
        return Fraction(isqrt(sq.numerator//sq.denominator)+1,units)
    mass=sum(upper_norm(row) for row in coeffdata)
    lip=Fraction(607,1000)*mass/sigma
    second=mass/sigma**2
    oldreach=Fraction(70997645,100000000)
    if lip>=1:raise ValueError('the simple global Lipschitz audit requires a sharper vector norm')
    rawreach=(1-lip)**2/((1+lip)/oldreach+second)
    print('EXACT GLOBAL SUFFICIENT RADIUS AFTER RAW GAUSSIAN POSITIONS',float(mass),float(lip),float(second),float(rawreach),str(rawreach),flush=True)
    from itertools import product
    cfrac=[[Fraction.from_float(float(v)) for v in row] for row in coeffdata]
    def upper_frac_norm(v):
        q=sum(x*x for x in v)*units**2
        return Fraction(isqrt(q.numerator//q.denominator)+1,units)
    centered=max(upper_frac_norm([sum(s*row[j] for s,row in zip(bits,cfrac)) for j in range(3)]) for bits in product([-1,1],repeat=len(cfrac)))/2
    sc,qq=[Fraction.from_float(float(v)) for v in prior['audit'][:2]]
    gap=sc*Fraction(21568750,100000000)-abs(sc-1)*Fraction(709976457,100000000)/2-sc*(centered+abs(qq))
    bridge=min(1,sc)*(rawreach-abs(qq))
    print('EXACT STORED-ENDPOINT LINEAR-PARALLEL BRIDGE',float(centered),float(sc),float(qq),float(gap),float(bridge),'exact gap and tube',str(gap),str(bridge),flush=True)
    cloud=np.load(next(root.rglob('exhaustive-newly-matched-physical-sphere-chords.npz')))
    third=list(root.rglob('actual-three-independent-physical-labels-after-the-rerouted-chord.npz'))
    fine=cloud['fine']
    model=bank.old.Actual(root,cfg)
    quad=bank.old.lat.loop.joint.quad
    ad,aw=quad(cfg['normalization_order']);d,w=quad(cfg['work_order'])
    sq=[prior_normalization(model,prior,t,ad,aw) for t in [0.,1.]]
    base=[prior_points(model,prior,t,fine,sq[int(t)]) for t in [0.,1.]]
    if third:
        from scipy.optimize import minimize
        rows=np.load(third[0])['results']
        number=np.unique(rows[:,1:7].astype(int))
        dense=bank.old.lat.loop.joint.sphere(cfg['level'])[0]
        merged=np.vstack([fine[number],dense[cKDTree(fine[number]).query(dense)[0]>1e-7]])
        surfaces=[prior_points(model,prior,t,merged,sq[int(t)]) for t in [0.,1.]]
        aa,bb=farthest(surfaces[0][0]);refD=np.linalg.norm(surfaces[0][0][aa]-surfaces[0][0][bb])
        fixed=[]
        for row in rows:
            labels0=row[1:7].astype(int).reshape(2,3);w0=row[7:10]
            ids=np.searchsorted(number,labels0)
            pts=[z[0][j] for z,j in zip(surfaces,ids)]
            def objective(v):
                ww=np.r_[v,1-np.sum(v)]
                return -np.min(procrustes(*pts,ww))**2
            fit=minimize(objective,w0[:2],method='SLSQP',bounds=[(0,1),(0,1)],
                         constraints=[dict(type='ineq',fun=lambda v:1-v.sum())],
                         options={'ftol':2e-14,'maxiter':100})
            best=w0.copy()
            if fit.success and objective(fit.x)<objective(w0[:2]):
                best=np.r_[fit.x,1-fit.x.sum()];best=np.maximum(0,best);best/=best.sum()
            amp=np.min(procrustes(*pts,best))
            upper=triangle_upper(*pts,best)
            if upper+1e-6<amp:raise ValueError('impossible triangle primal/dual bounds')
            windows=[]
            for (x,n),j in zip(surfaces,ids):
                pp=path_graph(x,j,refD/10);windows.append(lower_upper(x,n,j,refD/10,pp))
            g=min(np.min(stretch*windows[1][1]-windows[0][0]),np.min(stretch*windows[0][1]-windows[1][0]))
            score=min(amp-.3*refD,.5*(g-cfg['path_reserve']))
            print('INDEPENDENT PRE-STEP CONTINUOUS TRIANGLE WEIGHTS AND ALL SIX DISTANCE WINDOWS',row[0],labels0,best,amp,'actual rigid upper',upper,'gap',upper-amp,'distance slack and score',g,score,flush=True)
            fixed.append((score,labels0,best))
        _,labels,weights=max(fixed,key=lambda z:z[0])
    else:
        labels=cKDTree(fine).query(prior['marks'])[1].reshape(2,2)
        weights=np.ones(2)/2
    cent=[]
    for k,(x,n) in enumerate(base):
        chosen=list(labels[k])
        if k==0:chosen.extend(farthest(x))
        paths=path_graph(x,labels[k],.70537)
        for path in paths:chosen.extend(path[np.arange(1,4)*(len(path)-1)//4])
        pts=[]
        for i in chosen:
            if not pts or min(np.linalg.norm(z-x[i]) for z in pts)>.45:pts.append(x[i])
        cent.append(np.asarray(pts[:cfg['max_centers']]))
    split=len(cent[0])
    centers=np.vstack(cent);width=cfg['width']
    states=[State(model,prior,float(i),d,w,fine,cent[i],width,sq[i]) for i in range(2)]
    def evaluate(c,active=None):
        ends=[states[0].apply(c[:split]),states[1].apply(c[split:])]
        x0,n0,k0,h0,*_=ends[0];x1,n1,k1,h1,*_=ends[1]
        a,b=farthest(x0) if active is None else active[0]
        diam=np.linalg.norm(x0[a]-x0[b]);r=diam/10
        paths=[path_graph(ends[i][0],labels[i],r) for i in range(2)] if active is None else active[1]
        l0,u0=lower_upper(x0,n0,labels[0],r,paths[0]);l1,u1=lower_upper(x1,n1,labels[1],r,paths[1])
        amp=procrustes(x0[labels[0]],x1[labels[1]],weights)
        core=np.r_[np.min(amp)-.3*diam,
                   .5*(stretch*u1-l0-cfg['path_reserve']),.5*(stretch*u0-l1-cfg['path_reserve'])]
        return core,((a,b),paths),np.r_[k0,k1]*r,np.r_[h0,h1]-r,diam,amp,[l0,u0,l1,u1]
    c=np.zeros_like(centers);cur=evaluate(c);history=[];trust=cfg['trust']
    print('PHYSICAL INITIAL AND TERMINAL RELEASE',labels,weights,'initial',cur[0],cur[4:7],flush=True)
    for it in range(cfg['steps']):
        hi=np.argsort(-cur[2])[:cfg['contacts']];lo=np.argsort(cur[3])[:12]
        def obs(q):return np.r_[q[0],1-q[2][hi],q[3][lo]]
        b0=obs(cur);nobj=len(cur[0]);columns=[]
        for j in range(c.size):
            h=np.zeros_like(c);h.ravel()[j]=1e-5
            columns.append((obs(evaluate(c+h,cur[1]))-obs(evaluate(c-h,cur[1])))/2e-5)
        M=np.column_stack([-np.array(columns).T,np.r_[np.ones(nobj),np.zeros(len(b0)-nobj)]])
        target=b0.copy();target[nobj:nobj+len(hi)]-=cfg['focal_margin'];target[nobj+len(hi):]-=.025
        lp=linprog(np.r_[np.zeros(c.size),-1],A_ub=M,b_ub=target,bounds=[(-trust,trust)]*c.size+[(None,None)],method='highs')
        if not lp.success:print('TWO-WORLD CONTACT INFEASIBILITY',lp.message,flush=True);break
        best=None
        for scale in (1,.5,.25,.125,.0625,.03125):
            v=c+scale*lp.x[:-1].reshape(c.shape)
            if max(np.linalg.norm(z,axis=1).sum() for z in [v[:split],v[split:]])*np.exp(-.5)/width>.87:continue
            try:q=evaluate(v)
            except (ValueError,np.linalg.LinAlgError):continue
            score=q[0].min()
            if q[2].max()<=1 and q[3].min()>.015 and score>cur[0].min()+1e-7:
                if best is None or score>best[0]:best=(score,v,q,scale)
        if best is None:
            trust*=.55
            if trust<.00045:break
            continue
        _,c,cur,scale=best
        history.append(np.r_[it,scale,cur[0].min(),cur[4],cur[5],cur[2].max(),cur[3].min()])
        print('ACCEPTED BOTH PHYSICAL SPHERES',history[-1],'full marked windows',cur[0],flush=True)
    finer=bank.old.lat.loop.joint.sphere(cfg['level'])[0]
    labdirections=fine[labels.ravel()]
    shared,inv=np.unique(labdirections,axis=0,return_inverse=True)
    merged=np.vstack([shared,finer[cKDTree(shared).query(finer)[0]>1e-7]])
    trueids=inv.reshape(labels.shape)
    final=[];profile=[];registered=[]
    mob=marked_matrix(fine[labels[0]],fine[labels[1]])
    if np.max(abs(map_at(mob,1.,fine[labels[0]])-fine[labels[1]]))>1e-7:raise ValueError('material mark mismatch')
    md,mw=quad(cfg['material_order'])
    allc=np.vstack([c[:split],np.zeros_like(c[split:])]),np.vstack([np.zeros_like(c[:split]),c[split:]])
    for t in np.linspace(0,1,cfg['audit_times']):
        pol=prior_normalization(model,prior,float(t),ad,aw)
        D=State(model,prior,float(t),ad,aw,merged,centers,width,pol)
        coef=(1-t)*allc[0]+t*allc[1]
        actual=D.apply(coef)
        registered.append(registered_metric(model,prior,float(t),pol,coef,centers,width,actual[4:6],md,mw,mob))
        if t==0:
            aa,bb=farthest(actual[0]);D0=np.linalg.norm(actual[0][aa]-actual[0][bb])
        rr=D0/10
        profile.append([t,D0,rr*actual[2].max(),actual[3].min()-rr,actual[4],actual[5]])
        if t==0 or t==1:
            idx=trueids[int(t)]
            pp=path_graph(actual[0],idx,rr);ll,uu=lower_upper(actual[0],actual[1],idx,rr,pp)
            final.append((actual[0][idx],ll,uu))
    inv=np.linalg.inv(np.linalg.cholesky(registered[0]))
    spectrum=np.linalg.eigvalsh(inv[None]@np.asarray(registered)@inv.transpose(0,2,1)[None])
    print('ONE EXPLICIT REGULAR MATERIAL SPHERE MOVIE THROUGH EVERY SELECTED LABEL',np.min(spectrum),np.max(spectrum),np.linalg.cond(mob),flush=True)
    amp=procrustes(final[0][0],final[1][0],weights)
    margins=np.r_[amp.min()-.3*D0,stretch*final[1][2]-final[0][1],stretch*final[0][2]-final[1][1]]
    print('INDEPENDENT CHANGED INITIAL DIAMETER AND WHOLE ENDPOINT NETWORK',D0,rr,amp,margins,final,'temporal focal/support',np.max(np.array(profile)[:,2]),np.min(np.array(profile)[:,3]),flush=True)
    np.savez_compressed(out/'physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz',
                        coeff=c,centers=centers,split=split,width=width,labels=labels,weights=weights,marks=labdirections,
                        curve=profile,history=history,mobius=mob,material_directions=md,registered_grams=np.asarray(registered),spectrum=spectrum,final_margins=margins,initial_diameter=D0,amplitudes=amp)
if __name__=='__main__':main()
