"""Couple all shape variables to one free material metric, sampled on both whole caps."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from scipy.linalg import cho_factor,cho_solve
import bend
import full
import richer
from bend import Space,coordinate,positions,source


def middle_world(side,grid,nq,material):
    # The center pose uses the true R2118 midpoint and transports the two
    # endpoint spectral corrections by their average. It is a starting shape.
    b0=positions(side,grid,nq,*material[0],0.)
    b1=positions(side,grid,nq,*material[1],1.)
    k=source.yk if side else source.xk
    A=(source.V0 if side else source.U0).copy()
    if not side:
        a,b=source.seam
        tail=source.V0[:,:,-1]
        A[:,:,-1,0]=tail[:,:,0]
        A[:,:,-1,1]=a*tail[:,:,1]
        A[:,:,-1,2]=a*a*tail[:,:,2]+b*tail[:,:,1]
    from math import comb
    w=np.array([comb(25,i) for i in range(26)])*source.wt[1]
    poly=BPoly.from_derivatives(k,np.einsum('i,irjmh->rjmh',w/w.sum(),A[1])-(A[0,0]+A[2,-1])/2)
    pp,rr=poly(grid),poly(grid,nu=1)
    q=np.linspace(0,np.pi/2,nq);m=np.arange(26)
    n=m[:,None]*q
    def evaluate(arr,derivative):
        return np.stack([arr[:,:,h]@((m[:,None]*(np.cos(n) if h==1 else -np.sin(n))) if derivative else (np.sin(n) if h==1 else np.cos(n))) for h in range(3)],axis=2)
    return [a+(b+c)/2 for a,b,c in zip((evaluate(pp,0),evaluate(rr,0),evaluate(pp,1)),b0,b1)]


def datasets(nr,nq,material,clock):
    initial=bend.physical(nr,nq,0.,material[0]);out=[]
    for t in clock:
        if t in (0.,1.):
            a=bend.physical(nr,nq,t,material[int(t)])
            X,Y=a['X'],a['Y']
        else:
            parts=[]
            for side,K in enumerate([source.xk,source.yk]):
                raw=(np.arange(nr)+.5)*K[-1]/nr
                if side:raw=raw[::-1]
                d,dd=coordinate(side,raw)
                P,D,Q=middle_world(side,raw,nq,material)
                parts.append((D/dd[:,None,None],Q))
            X,Y=[np.concatenate(a) for a in zip(*parts)]
        out.append(dict(initial,e=X/initial['nx'][:,:,None],f=(Y-initial['k'][:,:,None]*X)/initial['ny'][:,:,None]))
    return out


def grams(frame):
    result=[]
    for u,v in frame:
        result.append(np.stack([np.sum(u*u,axis=0),np.sqrt(2)*np.sum(u*v,axis=0),np.sum(v*v,axis=0)],axis=1))
    return result


def relative(a,b):
    x,y,z=a.T
    f,g,h=(b-a).T
    det=x*z-y*y/2
    tr=(z*f+x*h-y*g)/det
    return (abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(f*h-g*g/2)/det)))/2


def metrics(D,S,ww):
    shapes=[];curves=[]
    for mat,w in zip(D,ww):
        ue,ve=S[0].apply(mat,w[:S[0].size])
        uo,vo=S[1].apply(mat,w[S[0].size:])
        both=[];focs=[]
        for sign in [1,-1]:
            u=mat['e']+ue+sign*uo;v=mat['f']+ve+sign*vo
            both.append(grams([(u.reshape(-1,3).T,v.reshape(-1,3).T)])[0])
            focs.append(richer.focal(mat,u,v))
        shapes.append(both);curves.append(max(focs))
    errs=[max(float(relative(a,b).max()) for a,b in zip(shapes[0],z)) for z in shapes[1:]]
    root=np.zeros_like(shapes[0][0]);root[:,[0,2]]=1.
    base=max(float(relative(root,b).max()) for b in shapes[0])
    return errs,base,curves


def flow(nr,nm,seed,count):
    materials=(source.load_inputs(),source.raw_layers())
    materials=[(materials[0],rows) for rows in materials[1]]
    clock=[0.,1.] if count==2 else [0.,.5,1.]
    D=datasets(31+nr,3*nm+3,materials,clock)
    val=datasets(75+2*nr,7*nm+5,materials,clock)
    S=[richer.EnrichedSpace(nr,nm,False,materials[0][0]),Space(nr,nm,True)]
    B=[full.basis(s,D[0]) for s in S]
    n=sum(s.size for s in S)
    masses=D[0]['area'].ravel()
    w=np.zeros((count,n))
    ref=[grams(full.jets(mat,*B,u)) for mat,u in zip(D,w)]
    constraints=[]
    def add(j,row):
        v=np.zeros_like(w);v[j]=row;constraints.append(v.ravel())
    x=np.r_[S[0].clock(0,None,0.,0.),np.zeros(S[1].size)]
    z=np.r_[np.zeros(S[0].size),S[1].clock(2,None,0.,0.)-S[1].clock(2,None,0.,np.pi/2)]
    mean=np.r_[np.zeros(S[0].size),S[1].clock(2,0,0.,0.)]
    for j in range(count):add(j,x);add(j,mean);add(j,z)
    L=np.stack(constraints)
    right=L.T@np.linalg.inv(L@L.T)
    first=metrics(val,S,w)
    records=[]
    print('FREE_B_INITIAL',json.dumps(first),flush=True)
    for stage,shorten in enumerate([.0002,.001,.004,.012,.035,.08,.17,.33]):
        target=np.array([z0 for t in clock for z0 in [-shorten*t,0.,seed*shorten*t]])
        w+=(right@(target-L@w.ravel())).reshape(w.shape)
        damping=2e-6
        def state(w):
            F=[full.jets(q,*B,u) for q,u in zip(D,w)]
            G=[grams(ff) for ff in F]
            return F,G
        def pairs(G,mu):
            return [(G[j][i]-G[0][i],j,i,1.) for j in range(1,count) for i in range(2)]+[(G[0][i]-ref[0][i],0,i,mu) for i in range(2)]
        for it in range(28):
            mu=1e-3 if it<8 else 2e-5 if it<17 else 1e-6
            frames,G=state(w);eq=pairs(G,mu)
            obj=lambda eq:sum(mult*np.sum(masses*np.sum(v*v,axis=1)) for v,_,_,mult in eq)
            old=obj(eq)
            M=np.zeros((count*n,count*n));rhs=np.zeros(count*n)
            jac=[]
            wt=np.sqrt(masses)[:,None,None]
            for j in range(count):
                row=[]
                for i,f in enumerate(frames[j]):
                    jj=np.concatenate([full.jacobian(B[0],f),(-1)**i*full.jacobian(B[1],f)],axis=2)
                    row.append((jj*wt).reshape(-1,n))
                jac.append(row)
            sl=slice(0,n)
            for rr,j,i,mult in eq:
                b=(rr*wt[:,:,0]).ravel()
                a0=jac[0][i];M[sl,sl]+=mult*(a0.T@a0)
                if j:
                    sj=slice(j*n,(j+1)*n);aa=jac[j][i]
                    cross=a0.T@aa
                    M[sl,sj]-=cross;M[sj,sl]-=cross.T
                    M[sj,sj]+=aa.T@aa
                    rhs[sl]+=a0.T@b;rhs[sj]-=aa.T@b
                else:rhs[sl]-=mult*(a0.T@b)
            c=cho_factor(M+np.diag(damping*np.maximum(1e-5,np.diag(M))))
            step=cho_solve(c,rhs);C=cho_solve(c,L.T)
            step-=C@np.linalg.solve(L@C,L@step)
            step=step.reshape(w.shape)
            for scale in (1.,.5,.25,.125,.0625,.03125,.015625):
                if obj(pairs(state(w+scale*step)[1],mu))<old*(1-1e-11):
                    w+=scale*step
                    damping=max(2e-10,damping*.4) if scale>.4 else min(.1,damping*2)
                    break
            else:
                damping=min(.1,8*damping)
                if damping>=.1:break
        assert np.max(abs(L@w.ravel()-target))<1e-6
        residual,drift,curvature=metrics(val,S,w)
        rec=dict(shortening=shorten,phases=clock,sampled_residual=residual,initial_metric_drift=drift,curvature=curvature)
        print('FREE_B_COUPLED',json.dumps(rec),flush=True);records.append(rec)
        np.savez_compressed('B-released-full-poses.npz',w=w,nr=nr,nm=nm,clock=clock)
        Path('B-released-full-poses.json').write_text(json.dumps(dict(initial=first,records=records),indent=2))


if __name__=='__main__':
    flow(int(os.environ['NR']),int(os.environ['M']),float(os.environ['SEED']),int(os.environ['COUNT']))
