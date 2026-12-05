"""Fit a finite Cartesian annulus to the moving hard pieces, using gradients and covariant Hessians in one physical frame."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree

import r939_eliminate_the_free_cartesian_velocity_of_the_whole_repaired_annulus_before_choosing_each_true_polar_disk_velocity_and_taking_a_finite_step as velocity

spec=velocity.spec
radius=.29628
bound=1/radius
transpose=lambda X:X.swapaxes(-1,-2)
sign=np.array([1.,1.,-1.])


def lin(A,B,a,b):
    return velocity.left(a,A)+velocity.left(b,B)


def physical(Y):
    X=Y.reshape(6,-1,3)
    T=X[1:3].transpose(1,0,2)
    n=np.cross(T[:,1],T[:,0]);area=np.linalg.norm(n,axis=1)
    if area.min()<1.e-13:raise ArithmeticError('A material chart lost immersion')
    n=n/area[:,None];L=np.linalg.cholesky(T@transpose(T));C=np.linalg.inv(L)
    gamma=np.einsum('nij,nkj->nki',transpose(C)@(C@T),X[3:].transpose(1,0,2))
    h=np.einsum('qni,ni->nq',X[3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    k,R=np.linalg.eigh(C@h@transpose(C))
    return T,n,area,L,C,gamma,k,R


def whiten_hessian(C,acc):
    A=acc[:,[0,1,1,2]].reshape(-1,2,2,3)
    out=np.einsum('nai,nijv,nbj->nabv',C,A,C)
    return out[:,[0,0,1],[0,1,1]]


class Layout:
    def __init__(self,x,u,W,B,choice):
        self.x=x;self.u=u;self.shape=W.shape;self.W=W;self.B=B
        ids=np.arange(len(x)*len(u)).reshape(len(x),len(u))
        self.sel=ids[choice].ravel()
        z=self.sel;self.base=tuple(T[z] for T in B)
        W0=W.reshape(6,-1,3)[:,z]
        self.T0,self.n0,area,L,C,self.gamma,k,R=physical(W0)
        self.C=C;self.width=np.sqrt(np.maximum(.15,np.broadcast_to(np.gradient(x)[:,None],ids.shape).ravel()[z]*area/np.mean(np.gradient(x)[:,None]*np.linalg.norm(np.cross(W[1],W[2]),axis=-1))))
        b=self.base
        self.D=[lin(b[1],b[2],C[:,i,0],C[:,i,1]) for i in range(2)]
        H=[b[3+j]-lin(b[1],b[2],self.gamma[:,j,0],self.gamma[:,j,1]) for j in range(3)]
        self.H=[]
        for i,j in ((0,0),(0,1),(1,1)):
            self.H.append(velocity.left(C[:,i,0]*C[:,j,0],H[0])+velocity.left(C[:,i,0]*C[:,j,1]+C[:,i,1]*C[:,j,0],H[1])+velocity.left(C[:,i,1]*C[:,j,1],H[2]))

    def model(self,Y,curvature_weight):
        z=Y.reshape(6,-1,3)[:,self.sel];T,n,area,L,C,_,k,R=physical(z)
        D=self.C@T
        U,s,V=np.linalg.svd(D,full_matrices=False);target=U@V
        normalized=np.maximum(abs(s[:,0]**2-1.),abs(s[:,1]**2-1.))
        near=np.maximum(abs(k[:,0]),abs(k[:,1]))
        w=self.width*np.sqrt(1+np.minimum(4.,normalized/max(.01,np.quantile(normalized,.85))))
        # The clipped form is in the true current tangent basis. Put it back
        # into the initial orthonormal coordinates before comparing accelerations.
        real=L@(R*np.clip(k,-.93*bound,.93*bound)[:,None,:])@transpose(R)@transpose(L)
        hclip=(self.C@real@transpose(self.C))[:,[0,0,1],[0,1,1],None]*n[:,None,:]
        a0=z[3:].transpose(1,0,2)-self.gamma@T
        current=whiten_hessian(self.C,a0)
        wh=self.width*curvature_weight*np.sqrt(1+np.minimum(4.,near/bound))
        size=self.base[0].shape[1];A=sparse.csc_matrix((size,size));b=np.zeros((size,3))
        def add(M,v,right):
            nonlocal A,b
            M=velocity.left(v,M);A=A+M.T@M;b+=M.T@(v[:,None]*right)
        for j in range(2):add(self.D[j],w,target[:,j]-D[:,j])
        for j in range(3):add(self.H[j],wh*(2**.5 if j==1 else 1),hclip[:,j]-current[:,j])
        return A,b

    def ordered_rows(self,Y):
        z=Y.reshape(6,-1,3)[:,self.sel];T,n,ar,L,C,g,k,R=physical(z)
        X=z[0];P=np.r_[X,X*sign];tree=cKDTree(P);dual=transpose(C)@(C@T);total=len(X)
        rows=[];res=[]
        for side in (-1,1):
            centers=X+side*radius*n;d,j=tree.query(centers,k=2)
            pick=(j[:,0]==np.arange(total)).astype(int)
            ids=np.arange(total);ds=d[ids,pick];targets=j[ids,pick]
            top=np.argsort(ds)[:70];top=top[ds[top]<radius]
            if not len(top):continue
            jj=targets[top];reflect=np.where((jj>=total)[:,None],sign,np.ones(3));jloc=jj%total
            v=(centers[top]-P[jj])/np.maximum(ds[top,None],1.e-9)
            # A positive right hand side asks for larger distance from the
            # moving ball center to the concurrently moving target.
            B=self.base;blocks=[]
            for j in range(3):
                p=velocity.left(v[:,j],B[0][top])-velocity.left(v[:,j]*reflect[:,j],B[0][jloc])
                a=np.einsum('nj,nij->ni',v,dual[top])
                p-=side*radius*lin(B[1][top],B[2][top],n[top,j]*a[:,0],n[top,j]*a[:,1])
                blocks.append(p)
            rows.append(sparse.hstack(blocks,format='csr'));res.append(radius-ds[top])
        if not rows:return None,None
        return sparse.vstack(rows,format='csr'),np.concatenate(res)

    def curvature_rows(self,Y):
        z=Y.reshape(6,-1,3)[:,self.sel]
        T,n,a,L,C,g,k,R=physical(z)
        magnitude=np.max(abs(k),axis=1)
        high=np.flatnonzero(magnitude>.97*bound)
        if not len(high):return None,None
        high=high[np.argsort(-magnitude[high])[:160]]
        W=z[:,high,None,:];B=[v[high] for v in self.base]
        K,_,cur=velocity.bend_rows(W,B,[np.zeros_like(W)])
        good=abs(cur)>.97*bound
        return K[good],np.clip(cur[good],-.94*bound,.94*bound)-cur[good]

    def measure(self,Y):
        z=Y.reshape(6,-1,3)[:,self.sel];T,n,a,L,C,g,k,R=physical(z)
        P=self.C@T;mu=np.linalg.eigvalsh(P@transpose(P))
        X=z[0];cloud=np.r_[X,X*sign];tree=cKDTree(cloud)
        losses=[]
        for side in (-1,1):
            d,j=tree.query(X+side*radius*n,k=2);ix=(j[:,0]==np.arange(len(X))).astype(int)
            losses.append(float(np.max(1-d[np.arange(len(X)),ix]/radius)))
        return dict(mu=[float(mu.min()),float(mu.max())],cur=[float(k.min()),float(k.max())],
                    ball=losses,area=float(a.min()),R=float(np.linalg.norm(X,axis=1).max()),
                    chord_radius=float(np.linalg.norm(X,axis=1).min()))


def score(stats):
    if not np.isfinite(np.array([n for s in stats for n in s['mu']+s['cur']+s['ball']])).all():return np.inf
    near_sol=max(max(abs(np.log(np.maximum(s['mu'],1.e-20)))) for s in stats)
    the_bend=max(max(abs(np.asarray(s['cur']))) for s in stats)
    ball=max(0.,max(max(s['ball']) for s in stats))
    return near_sol+1.8*np.log1p(max(0.,the_bend/bound-1.))+8*ball


def equation(layouts,fields,reg,weight):
    A=None;b=None;extra=[];target=[]
    for lay,Y in zip(layouts,fields):
        S,f=lay.model(Y,weight)
        A=S if A is None else A+S;b=f if b is None else b+f
        for (K,v),scale in ((lay.curvature_rows(Y),.10),(lay.ordered_rows(Y),18.)):
            if K is not None:
                extra.append(scale*K);target.append(scale*v)
    A=sparse.block_diag([A+reg*sparse.eye(A.shape[0],format='csc')]*3,format='csc')
    F=b.T.ravel()
    if extra:
        J=sparse.vstack(extra,format='csr');A=(A+J.T@J).tocsc();F+=J.T@np.concatenate(target)
    return splu(A).solve(F)


def read_worlds(a,c):
    cases=[]
    for key in ('work','held'):
        k=0 if key=='work' else 1
        with np.load(a.input/'saved_reference'/f'clean-reference-{k}.npz') as ar:
            x,u,W=ar['x'],ar['u'],spec.warp(ar['W'])
        B=velocity.basis(x,u,*c['finite_fit']['basis'])
        choice=(slice(None),slice(None, None, 2)) if key=='work' else (slice(0,None,2),slice(1,None,4))
        layer=Layout(x,u,W,B,choice)
        isolation=Layout(x,u,W,B,(slice(1,None,2),slice(2,None,4))) if key=='held' else None
        cases.append((key,layer,isolation))
    raw=spec.cv.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=spec.cv.v.yaw.receiver.old.ports.world.Wide(raw,2);ref=spec.Reference(wide)
    curve,_,_=spec.fit_factor(wide,[1,2,3,4,3,2,1])
    fields={}
    for meta in c['shoulder_refinement']['controls']:
        with np.load(a.input/'spectral_parent'/meta['name']) as ar:
            ss,us,control,t=ar['s'],ar['u'],ar['controls'],float(ar['t'])
        fields[t]=(ss,spec.integ.Harmonic(us),control)
    def delta(t,s,theta):
        ss,H,control=fields[t];W=spec.gc.evaluate(ref,curve,t,H,ss,control,np.clip(s,0.,ss[-1]),theta)
        return (W[1]-W[0])*velocity.mult[:,None,None,None]
    return cases,velocity.Boundary(delta,wide.grid[23])


def stage(a,c,t,worlds,bc,guess):
    pairs=[];fit=c['finite_fit'];v=np.asarray(c['shoulder_refinement']['disk_velocity'])
    for key,lay,independent in worlds:
        if t<.10:
            token=fit['start'][str(t)][key]
            with np.load(a.input/'velocity_parent'/token) as z:
                assert np.array_equal(z['x'],lay.x) and np.array_equal(z['u'],lay.u)
                base=z['W']
        else:
            base=lay.W+bc.extension(t,lay.x,lay.u)+bc.extension(t,lay.x,lay.u,v)
        pairs.append((lay,base))
    n=pairs[0][0].B[0].shape[1]
    coefficient=np.zeros(3*n)
    layers=[x[0] for x in pairs];fields=[x[1].copy() for x in pairs]
    def measure(Y):return [b.measure(z) for b,z in zip(layers,Y)]
    stats=measure(fields);val=score(stats);log=[]
    if guess is not None and t>=.25:
        change=[velocity.surface(b.B,guess,b.shape) for b in layers]
        for step in (1.,.5,.125):
            y=[z+step*dy for z,dy in zip(fields,change)]
            test=measure(y);value=score(test)
            if value<val:
                coefficient=step*guess;fields=y;val=value;stats=test
                log.append(dict(transfer=step,score=val));break
    before=[(velocity.two_ball_measure(lay.W,Y,lay.x,lay.u)) for lay,Y in zip(layers,fields)]
    levels=[.07,.15,.04,.25]
    for index in range(fit['iterations']):
        selected=None
        for weight in levels[index%len(levels):]+levels[:index%len(levels)]:
            coef=equation(layers,fields,1.e-8,weight)
            delta=[velocity.surface(l.B,coef,l.shape) for l in layers]
            trial=[]
            for amplitude in (1.,.55,.27,.12,.045):
                y=[f+amplitude*z for f,z in zip(fields,delta)]
                m=measure(y);new=score(m)
                trial.append([amplitude,new])
                if new<val-1.e-7 and (selected is None or new<selected[0]):
                    selected=(new,amplitude,coef,m,y,weight)
            log.append(dict(iteration=index,weight=weight,trials=trial))
            if selected is not None:break
        if selected is None:break
        val,step,dc,stats,fields,weight=selected
        coefficient+=step*dc
        log.append(dict(accepted=step,weight=weight,score=val,sampled=stats))
    rec=dict(t=t,iterations=log,before=before,score=val,fields=[],controls=spec.save_npz(a.out/f'finite-support-controls-{t}.npz',coef=coefficient,cap=v))
    for key,lay,Y,independent in zip(('work','held'),layers,fields,[c[2] for c in worlds]):
        stat=velocity.two_ball_measure(lay.W,Y,lay.x,lay.u)
        if independent is not None:stat['reserved']=independent.measure(Y)
        stat.update(field=spec.save_npz(a.out/f'actual-annulus-{key}-{t}.npz',x=lay.x,u=lay.u,W=Y))
        rec['fields'].append(stat)
    return rec,coefficient


def main(a,c):
    start=time.perf_counter();worlds,bc=read_worlds(a,c);old=None
    out=dict(status='in progress',rows=[])
    def save():out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for t in c['finite_fit']['times']:
        row,coeff=stage(a,c,t,worlds,bc,old if t>.25 else None)
        if t>=.25:old=coeff
        out['rows'].append(row);save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
