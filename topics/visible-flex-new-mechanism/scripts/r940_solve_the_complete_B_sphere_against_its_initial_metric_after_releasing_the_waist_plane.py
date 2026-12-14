"""Nonlinear all-cap continuation on one original B tensor with a free space waist."""
import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor,cho_solve
import bend
from bend import Space,coordinate,positions,source,report


def sample(nr,nq,material,time):
    data=bend.physical(nr,nq,time,material[int(time)])
    if time:
        initial=bend.physical(nr,nq,0.,material[0])
        u=initial["X"]/data['nx'][:,:,None]
        v=(initial['Y']-data['k'][:,:,None]*initial['X'])/data['ny'][:,:,None]
        g=np.stack([np.sum(u*u,axis=2),np.sqrt(2)*np.sum(u*v,axis=2),np.sum(v*v,axis=2)],axis=2)
    else:
        g=np.zeros((*data['nx'].shape,3));g[:,:,[0,2]]=1.
    data['goal']=g
    return data


def basis(S,D):
    npoints=D['nx'].size
    result=np.zeros((2,3,npoints,S.size))
    for h,sg,u,v in S.fields(D):
        result[0,h,:,sg]=u.reshape(npoints,-1)
        result[1,h,:,sg]=v.reshape(npoints,-1)
    return result


def jets(D,A,B,w):
    k=A.shape[-1]
    a=(A.reshape(-1,k)@w[:k]).reshape(A.shape[:-1])
    m=B.shape[-1]
    b=(B.reshape(-1,m)@w[k:]).reshape(B.shape[:-1])
    frame=np.stack([D['e'].reshape(-1,3).T,D['f'].reshape(-1,3).T])
    return (frame+a+b,frame+a-b)


def score(D,frames):
    residual=[]
    for u,v in frames:
        res=np.stack([np.sum(u*u,axis=0),np.sqrt(2)*np.sum(u*v,axis=0),np.sum(v*v,axis=0)],axis=1)
        residual.append(res-D['goal'].reshape(-1,3))
    return residual


def objective(D,eg):
    return sum(np.sum(np.sum(z*z,axis=1)*D['area'].ravel()) for z in eg)/2


def jacobian(basis2,ff):
    p,q=basis2
    u,v=ff
    dot=lambda a,b: np.einsum('hi,hij->ij',a,b,optimize=True)
    return np.stack([2*dot(u,p),np.sqrt(2)*(dot(v,p)+dot(u,q)),2*dot(v,q)],axis=1)


def run(nrad,nmode,seed,sequence):
    material=(source.load_inputs(),source.raw_layers())
    material=[(material[0],rows) for rows in material[1]]
    D=sample(35+nrad,3*nmode+3,material,1.)
    T=sample(81+3*nrad,8*nmode+3,material,1.)
    even=Space(nrad,nmode,False);odd=Space(nrad,nmode,True)
    S=[even,odd]
    train=[basis(s,D) for s in S]
    # Avoid expensive full dense evaluation on the validation sheets.
    w=np.zeros(even.size+odd.size)
    xmark=even.clock(0,None,0.,0.)
    hmark=odd.clock(2,None,0.,0.)-odd.clock(2,None,0.,np.pi/2)
    hmean=odd.clock(2,0,0.,0.)
    L=np.zeros((3,len(w)));L[0,:even.size]=xmark
    L[1,even.size:]=hmark;L[2,even.size:]=hmean
    initial_axis=positions(0,np.array([0.]),3,*material[1],1.)[0][0,0,0]
    def validation(w):
        fields=[s.apply(T,x) for s,x in zip(S,(w[:even.size],w[even.size:]))]
        frame=lambda sign:[T[k]+fields[0][i]+sign*fields[1][i] for i,k in enumerate(('e','f'))]
        data=[]
        for sign in [-1,1]:
            u,v=frame(sign)
            g=np.stack([np.sum(u*u,axis=2),np.sqrt(2)*np.sum(u*v,axis=2),np.sum(v*v,axis=2)],axis=2)-T['goal']
            s=report(g,T)
            data.append(s)
        return np.max(data,axis=0).tolist()
    base_score=validation(w)
    print('INITIAL_TARGET',initial_axis,base_score,flush=True)
    records=[]
    for stage,(shorten,alt) in enumerate(sequence):
        target=np.array([-shorten,alt*seed,0.])
        # Exact enforcement at each iteration and during line search.
        w+=L.T@np.linalg.solve(L@L.T,target-L@w)
        damping=1e-6
        for it in range(24):
            frames=jets(D,*train,w)
            residual=score(D,frames)
            val=objective(D,residual)
            mass=D['area'].ravel()
            # Mild emphasis on high physical residuals after the RMS stages.
            local=np.maximum(np.sum(residual[0]**2,axis=1),np.sum(residual[1]**2,axis=1))
            gain=1. if it<12 else 1+np.minimum(12.,np.sqrt(local/max(val,1e-30)))
            wt=np.sqrt(mass*gain)
            M=np.zeros((len(w),len(w)));rhs=np.zeros(len(w))
            for f,rr,sign in zip(frames,residual,[1.,-1.]):
                l=np.concatenate([jacobian(train[0],f),sign*jacobian(train[1],f)],axis=2)
                AA=(l*wt[:,None,None]).reshape(-1,len(w))
                bb=(rr*wt[:,None]).ravel()
                M+=AA.T@AA;rhs-=AA.T@bb
            diag=np.maximum(1e-5,np.diag(M))
            C=cho_factor(M+np.diag(damping*diag))
            step=cho_solve(C,rhs)
            Cinv=cho_solve(C,L.T)
            step-=Cinv@np.linalg.solve(L@Cinv,L@step)
            measure=lambda res:sum(np.sum(np.sum(rr*rr,axis=1)*mass*gain) for rr in res)
            old=measure(residual)
            for scale in [1.,.5,.25,.125,.0625,.03125]:
                new=w+scale*step
                if measure(score(D,jets(D,*train,new)))<old*(1-1e-10):
                    w=new
                    damping=max(2e-10,damping*.38) if scale>.4 else min(.1,damping*2)
                    break
            else:
                damping=min(.1,damping*8)
                if damping>=.1:break
        assert np.max(abs(L@w-target))<1e-6
        val=validation(w); trainr=score(D,jets(D,*train,w))
        rec=dict(stage=stage,shortening=shorten,amplitude=alt*seed,half_chord=initial_axis-shorten,
                 sampled=val,rms=np.sqrt(objective(D,trainr)),iterations=it+1)
        records.append(rec)
        print('NONLINEAR_WHOLE_B',json.dumps(rec),flush=True)
        np.savez_compressed('B-whole-space-poses.npz',w=w,records=np.array([[r[k] for k in ('shortening','amplitude','half_chord','rms')] for r in records]),base=np.array(base_score),
                            orders=np.array([nrad,nmode]),axes=np.array([initial_axis]))
    Path('B-whole-space-solve.json').write_text(json.dumps(dict(base=base_score,records=records),indent=2))

if __name__=='__main__':
    steps=[(.0002,.0005),(.001,.002),(.004,.008),(.012,.024),(.035,.070),(.08,.13),(.17,.22),(.33,.32)]
    run(int(os.environ['NR']),int(os.environ['M']),float(os.environ['SEED']),steps)
