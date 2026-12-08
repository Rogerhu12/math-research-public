"""Optimize the actual periodic soft surface, retaining a marked chord, both focal signs and full hard jets."""
import json,warnings
from pathlib import Path
import numpy as np
import scipy.sparse as sp
import osqp
from scipy.spatial import cKDTree
import world as F

rho=.29
def weight(q):
    Q=F.Jet(q,0,1);z,z1,z2=F.cutoff((np.abs(q)-.03)/.32)
    gate=F.Jet(1-z,0,-z1*np.sign(q)/.32,0,0,-z2/.32**2)
    return gate*F.sn(Q/2)*F.sn(Q/2)

def fourier(x,der,modes):
    result=[F.jet(1.)]
    for m in range(1,modes+1):
        result.extend([F.cs(x*m),F.sn(x*m)])
    return result

def basis(u,q):
    U=F.Jet(u,1,0);Q=F.Jet(q,0,1)
    mask=weight(q)
    result=[a*b*mask for a in fourier(U,0,3) for b in fourier(Q,1,3)]
    return np.asarray([[np.broadcast_to(w.a[i],u.shape) for w in result] for i in range(6)]).transpose(2,0,1)

def moved(base,u,q,gamma):
    h=weight(q);t=gamma*h.a[0];a=gamma*h.a[2];b=gamma*h.a[5]
    W=F.field(base,u+t,q)
    U=W[:,1].copy();Q=W[:,2].copy();UU=W[:,3].copy();UQ=W[:,4].copy()
    W[:,2]=Q+a[:,None]*U;W[:,4]=UQ+a[:,None]*UU
    W[:,5]+=2*a[:,None]*UQ+a[:,None]**2*UU+b[:,None]*U
    return W

def whiten(T):
    val,V=np.linalg.eigh(T@T.swapaxes(-1,-2));return (V/np.sqrt(val)[:,None,:])@V.swapaxes(-1,-2)

def focal(W,A,need):
    T=W[:,1:3];N=np.cross(T[:,0],T[:,1]);area=F.norm(N);N/=area[:,None]
    B=(W[:,3:]*N[:,None]).sum(-1)[:,[0,1,1,2]].reshape(-1,2,2)
    v,V=np.linalg.eigh(A@B@A)
    if not need:return np.abs(v).max(),N,area.min()
    ids,j=np.where(np.abs(v)>2.45)
    Z=(A[ids]@V[ids,np.arange(2)[:,None],j].T[:,:,None])[:,:,0]
    return v,ids,j,Z,N,area

def metric_rows(W,F0,shape,sc):
    T=W[:,1:3];Q=whiten(F0[:,1:3]);P=Q@T;G=P@P.swapaxes(1,2)
    e,V=np.linalg.eigh(G);log=np.log(e);Z=V.swapaxes(1,2)@Q;ZT=Z@T
    D=np.einsum('nac,nck->nak',Z,shape[:,1:3])*sc
    def row(i,j):
        return (D[:,i,:,None]*ZT[:,j,None,:]+D[:,j,:,None]*ZT[:,i,None,:]).reshape(len(T),-1)
    delta=e[:,1]-e[:,0];dd=np.ones(len(e))/e[:,0]
    np.divide(log[:,1]-log[:,0],delta,where=delta>1e-8*e[:,0],out=dd)
    J=np.stack([row(0,0)/e[:,0,None],np.sqrt(2)*row(0,1)*dd[:,None],row(1,1)/e[:,1,None]],axis=1)
    err=np.stack([log[:,0],np.zeros(len(T)),log[:,1]],axis=1);w=np.sqrt(1+.7*(log**2).sum(1))
    return (J*w[:,None,None]).reshape(-1,J.shape[-1]),(err*w[:,None]).ravel()

def constraints(W,shape,sc):
    T=W[:,1:3];A=whiten(T)
    N=np.cross(T[:,0],T[:,1]);N/=F.norm(N)[:,None]
    B=(W[:,3:]*N[:,None]).sum(-1)[:,[0,1,1,2]].reshape(-1,2,2)
    ev,V=np.linalg.eigh(A@B@A);ids,j=np.where(abs(ev)>2.45)
    z=(A[ids]@V[ids,:,j,None])[:,:,0];a,b=z.T;k=ev[ids,j]
    zz=np.stack([a*a,2*a*b,b*b],axis=1)
    t0=np.einsum('ni,nij->nj',z,T[ids]);tt=np.einsum('ni,nij->nj',zz,W[ids,3:])
    contr=(A[ids]@A[ids])@T[ids];C=np.einsum('ni,nji->nj',tt,contr)
    dphi=(np.einsum('ni,nik->nk',zz,shape[ids,3:])-np.einsum('ni,nik->nk',C,shape[ids,1:3]))
    ephi=np.einsum('ni,nik->nk',z,shape[ids,1:3])
    jac=(N[ids,None,:]*dphi[:,:,None]-2*k[:,None,None]*t0[:,None,:]*ephi[:,:,None])*sc
    return jac.reshape(len(ids),-1)*np.sign(k)[:,None],1/rho-abs(k)

def diagnostics(W,W0,ref,ij):
    T=W[:,1:3];T0=W0[:,1:3];A=whiten(T0);dt=A@T;e=np.linalg.eigvalsh(dt@dt.swapaxes(1,2));lg=np.log(e)
    curv,N,area=focal(W,whiten(T),False);x=W[:,0];tr=cKDTree(x)
    ball=min(np.min(tr.query(x+j*rho*N)[0])-rho for j in [-1,1])
    opp=np.min(cKDTree(x+rho*N).query(x-rho*N)[0])-2*rho
    diff=(F.norm(x[ij[0]]-x[ij[1]])-ref)/2
    return dict(log=float(np.abs(lg).max()),metric=float(np.mean((lg**2).sum(1)+.35*(lg**2).sum(1)**2)),k=float(curv),area=float(area),ball=float(ball),opposite=float(opp),marked=float(abs(diff)))

def labels(u,q):
    return u[:,None].repeat(len(q),axis=1).ravel(),np.tile(q,len(u))
def creategrid(nu,nq,extra):
    u=np.arange(nu)*2*np.pi/nu
    q=np.unique(np.r_[np.arange(nq)*2*np.pi/nq-np.pi,extra,-extra])
    return labels(u,q)

def main():
    out=Path('world');out.mkdir(exist_ok=True)
    n=4096;times=[0.,.15,.35,.55,.8,1.];models=[F.raw(-.18*t,n) for t in times]
    u0=np.arange(48)*2*np.pi/48;q0=np.linspace(-np.pi,np.pi,18,endpoint=False)
    u,q=labels(u0,q0);W0=moved(models[0],u,q,0);x0=W0[:,0]
    d0=F.norm(x0[:,None]-x0[None]);mseed=[]
    for g in np.arange(.45,4.51,.225):
        x=moved(models[-1],u,q,g)[:,0];ch=abs(F.norm(x[:,None]-x[None])-d0);ij=np.unravel_index(ch.argmax(),ch.shape)
        mseed.append((float(ch[ij]/2),float(g),ij))
    above=[q for q in mseed if q[0]>.891]
    chosen=min(above,key=lambda v:v[1]) if above else max(mseed,key=lambda v:v[0]);macro,gamma,ij=chosen
    ends=([float(u[i]) for i in ij],[float(q[i]) for i in ij])
    extra=np.array([.00008,.00012,.00016,.001,.008,.03,.15,.3,.42])
    ug,qg=creategrid(48,36,extra);ug=np.r_[ug,ends[0]];qg=np.r_[qg,ends[1]]
    bh=basis(ug,qg);ids=(len(ug)-2,len(ug)-1)
    bases=[moved(m,ug,qg,t*gamma) for m,t in zip(models,times)];ref=F.norm(bases[0][ids[0],0]-bases[0][ids[1],0])
    coeff=np.zeros((bh.shape[-1],3));initial_chord=F.norm(bases[-1][ids[0],0]-bases[-1][ids[1],0])
    orient=np.sign(initial_chord-ref); floor=min(.875,macro-.002)
    def fields(c):return [w+t*np.einsum('nlk,kj->nlj',bh,c) for t,w in zip(times,bases)]
    def measure(ys):return [diagnostics(w,bases[0],ref,ids) for w in ys]
    def valid(a,first):
        return max(x['k'] for x in a)<=max(1/rho,first[0])+1e-7 and min(x['opposite'] for x in a)>=min(-1e-6,first[1])-1e-7 and min(x['ball'] for x in a)>=min(-1e-6,first[2])-1e-7 and a[-1]['marked']>=floor
    hist=[];ys=fields(coeff);d=measure(ys);first=[max(x['k'] for x in d),min(x['opposite'] for x in d),min(x['ball'] for x in d)]
    print('joint-start',json.dumps(dict(terminal_phase=-.18,gamma=gamma,macro=macro,chosen_labels=ends,rows=d)),flush=True)
    for step in range(10):
        J=[];r=[];cs=[];ub=[]
        for i in [2,4,5]:
            j,b=metric_rows(ys[i],bases[0],bh,times[i]);J.append(j);r.append(b)
            j,b=constraints(ys[i],bh,times[i]);cs.append(j);ub.append(b)
        J=np.concatenate(J);r=np.concatenate(r);h=J.T@J/len(r);gr=J.T@r/len(r);a0,a1=ids
        dx=ys[-1][a0,0]-ys[-1][a1,0];lens=F.norm(dx);direction=orient*dx/lens
        mr=((bh[a0,0]-bh[a1,0])[:,None]*direction).reshape(1,-1)
        cs.append(-mr);ub.append(np.array([orient*(lens-ref)-2*floor]))
        dim=len(gr);C=sp.vstack([sp.csc_matrix(np.concatenate(cs)),sp.eye(dim)],format='csc')
        high=np.r_[np.concatenate(ub),np.full(dim,.035)];lo=np.r_[np.full(len(high)-dim,-np.inf),np.full(dim,-.035)]
        solver=osqp.OSQP();solver.setup(P=sp.csc_matrix((h+h.T)/2+.001*np.eye(dim)),q=gr,A=C,l=lo,u=high,verbose=False,eps_abs=8e-6,eps_rel=8e-6,max_iter=4500)
        sol=solver.solve();hist.append(dict(iteration=step,status=sol.info.status))
        if sol.x is None or not sol.info.status.lower().startswith('solved'):break
        accepted=False
        for a in [1,.5,.25,.125,.0625,.03125,.015625]:
            trial=coeff+a*sol.x.reshape(coeff.shape);yw=fields(trial);dd=measure(yw)
            if valid(dd,first) and sum(x['metric'] for x in dd)<sum(x['metric'] for x in d):
                coeff=trial;ys=yw;d=dd;accepted=True
                hist[-1].update(alpha=a,peak=max(k['log'] for k in dd),k=max(k['k'] for k in dd),marked=dd[-1]['marked']);break
        print('joint-step',json.dumps(hist[-1]),flush=True)
        if not accepted:break
    uh,qh=creategrid(112,84,extra);uh=np.r_[uh,ends[0]];qh=np.r_[qh,ends[1]];newid=(len(uh)-2,len(uh)-1);base0=moved(models[0],uh,qh,0);sh=basis(uh,qh)
    outrows=[];before=[]
    for i,(m,t) in enumerate(zip(models,times)):
        base=moved(m,uh,qh,t*gamma);w=base+t*np.einsum('nlk,kj->nlj',sh,coeff)
        before.append(diagnostics(base,base0,ref,newid));outrows.append(diagnostics(w,base0,ref,newid))
        np.savez_compressed(out/f'joint-actual-{i}.npz',u=uh,q=qh,W=w.astype(np.float32),t=t)
    result=dict(gamma=gamma,macro_bound=macro,marks=ends,steps=hist,coarse=d,held_before=before,held_after=outrows)
    np.save(out/'joint-physical-coefficients.npy',coeff);(out/'actual-complete-joint.json').write_text(json.dumps(result,indent=1))
    print('joint-held',json.dumps(result),flush=True)
if __name__=='__main__':main()
