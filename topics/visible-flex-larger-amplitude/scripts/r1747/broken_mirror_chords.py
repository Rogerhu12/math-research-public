"""Break both vertical material mirrors and solve for actual three-dimensional positions."""
import json
import os
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from deformed_two_eight_geometry import radial, posjet


FROZEN = {"gentle":[[[0.12,0.6773437499999999,0.69234375,-0.62734375,2.5965625],0.78,0.323,0.000035],0.28],"quadrature":[[[0.12,0.6773437499999999,0.69234375,-0.62734375,2.5965625],0.78,0.323,0.000035],1],"middle":[[[0.32,0.6773437499999999,0.69234375,-0.62734375,2.5965625],0.78,0.33,0.000035],0.72]}


def cardinal(x):
    t=x[:,None]
    val=np.concatenate([(1-t)**3,3*t**3-6*t*t+4,-3*t**3+3*t*t+3*t+1,t**3],axis=1)/6
    der=np.concatenate([-3*(1-t)**2,9*t*t-12*t,-9*t*t+6*t+3,3*t*t],axis=1)/6
    return val,der


class Space:
    def __init__(self,y,q,r,rp,nr,nf):
        self.nr,self.nf=nr,nf
        yy=np.tanh(y/2.1)
        t=nr*(1+yy)/2
        i=np.minimum(np.floor(t).astype(int),nr-1)
        V,Vp=cardinal(t-i)
        Vp*=((1-yy*yy)*nr/4.2)[:,None]
        a=q*nf/(2*np.pi)
        j=np.floor(a+1e-14).astype(int)
        U,Up=cardinal(a-j)
        Up*=nf/(2*np.pi)
        idx=((i[:,None,None,None]+np.arange(4)[None,None,:,None])*nf+
              (j[None,:,None,None]+np.arange(4)[None,None,None,:]-1)%nf)
        row=np.arange(len(y)*len(q)).reshape(len(y),len(q),1,1)+np.zeros((1,1,4,4),dtype=int)
        npar=(nr+3)*nf
        self.n=npar
        env=r*r/np.sqrt(1+y*y)
        ep=env*(2*rp/r-y/(1+y*y))
        def mat(v,h):
            dat=v[:,None,:,None]*h[None,:,None,:]
            return sp.coo_matrix((dat.ravel(),(row.ravel(),idx.ravel())),
                         shape=(len(y)*len(q),npar)).tocsr()
        self.P=mat(env[:,None]*V,U)
        self.S=mat((ep[:,None]*V+env[:,None]*Vp)/r[:,None],U)
        self.Q=mat((env/r)[:,None]*V,Up)
        self.A=mat((env/r)[:,None]*V,U)

    def evaluate(self,c):
        P=self.P@c.T
        S=self.S@c.T
        Q=self.Q@c.T
        A=self.A@c.T
        Q[:,0]-=A[:,1]
        Q[:,1]+=A[:,0]
        return P,S,Q


def norm(a):
    return np.linalg.norm(a,axis=-1)


def geom(settings,ny,nq,t,seed):
    word,L,e,z=settings
    y,raw=radial(word,ny,signed=True)
    q,X,Y=posjet(raw,nq,L,e,z)
    ang=np.pi*t
    XX=X[:3].copy()
    YY=Y[:3].copy()
    ZS=np.zeros_like(XX)
    for j,eps,stuff in [(2,e,raw[1]),(8,z,raw[2])]:
        A,Ap,_,J,Jp,_=stuff
        J,Jp=J/L,Jp/L
        co,si=np.cos(j*q),np.sin(j*q)
        for dst,aa,bb in [(ZS[0],A,J),(ZS[1],Ap,Jp)]:
            dst[:,:,0]+=eps*aa[:,None]*si
            dst[:,:,1]+=eps*aa[:,None]*co/j
            dst[:,:,2]+=eps*bb[:,None]*si
        ZS[2,:,:,0]+=eps*(j-1/j)*A[:,None]*co
        ZS[2,:,:,2]+=eps*j*J[:,None]*co
    ZS*=seed
    r,rp=raw[0][:2]
    # A transverse cubic mode has neither vertical material mirror.
    az=3*q+.71
    envelope=.015*r**3*np.exp(-(.7*y-.34)**2)
    ZS[0,:,:,2]+=envelope[:,None]*np.sin(az)
    ZS[1,:,:,2]+=(envelope*(3*rp/r-1.4*(.7*y-.34)))[:,None]*np.sin(az)
    ZS[2,:,:,2]+=3*envelope[:,None]*np.cos(az)
    base=XX+np.cos(ang)*YY+np.sin(ang)*ZS
    S0,Q0=(X[1:3]+Y[1:3])/r[None,:,None,None]
    G=metric(S0.reshape(-1,3),Q0.reshape(-1,3))
    den=G.copy()
    den[1]=np.sqrt(G[0]*G[2])
    base[1:]/=r[None,:,None,None]
    return y,q,r,rp,base.reshape(3,-1,3),G,den


def metric(S,Q):
    return np.asarray([(S*S).sum(axis=-1),(S*Q).sum(axis=-1),(Q*Q).sum(axis=-1)])


def pose(B,base,ny,nq,dist):
    p=(ny//2)*nq
    v=p+nq//2
    # q=pi has both horizontal cylindrical axes reversed.
    h=(B.P[p]+B.P[v]).toarray().ravel()
    z=(B.P[p]-B.P[v]).toarray().ravel()
    old=base[0,p]+base[0,v]*np.array([1,1,-1])
    req=np.array([dist,0,0])-old
    rows=[]; c0=np.zeros((3,B.n))
    for k,w in enumerate((h,h,z)):
        i=int(np.argmax(abs(w)))
        c0[k,i]=req[k]/w[i]
        free=np.delete(np.arange(B.n),i)
        H=sp.coo_matrix((np.ones(B.n-1),(free,np.arange(B.n-1))),shape=(B.n,B.n-1)).tocsr()
        d=sp.coo_matrix((-w[free]/w[i],(np.full(B.n-1,i),np.arange(B.n-1))),shape=H.shape)
        rows.append(H+d)
    return c0,sp.block_diag(rows,format='csr')


def add(base,B,c):
    return base+np.asarray(B.evaluate(c))


def fit(settings,seed,t,prior,grid,iterations):
    ny,nq,nr,nf=grid
    y,q,r,rp,base,G,den=geom(settings,ny,nq,t,seed)
    for k,l,c in prior:
        base=add(base,Space(y,q,r,rp,k,l),c)
    B=Space(y,q,r,rp,nr,nf)
    target=2*(1+(settings[2]+settings[3])*np.cos(np.pi*t))
    c0,T=pose(B,base,ny,nq,target)
    cur=c0.copy()
    history=[]
    lam=.003
    s=B.S; qd=B.Q; ang=B.A
    def evalc(c):
        _,S,Q=add(base,B,c)
        val=(metric(S,Q)-G)/den
        return S,Q,val
    def score(val):
        a=abs(val)
        return np.mean(a*a)+.04*np.mean(a**4)**.5
    for k in range(iterations):
        S,Q,E=evalc(cur)
        score0=score(E)
        rows=[[],[],[]]
        # Local IRLS emphasizes high errors while retaining all honest rows.
        weights=(1+np.minimum(5,np.abs(E)/(np.sqrt(score0)+1e-9))**.6)/den
        for i,nextcomp,sgn in [(0,1,1),(1,0,-1),(2,2,0)]:
            def sq(v):
                return qd.multiply(v[:,i,None])+ang.multiply((sgn*v[:,nextcomp])[:,None])
            rows[0].append(s.multiply((2*S[:,i]*weights[0])[:,None]))
            rows[1].append((s.multiply(Q[:,i,None])+sq(S)).multiply(weights[1,:,None]))
            rows[2].append(sq(Q).multiply((2*weights[2])[:,None]))
        J=sp.bmat(rows,format='csr')@T
        rhs=-(weights*den*E).ravel()
        scale=1/np.maximum(np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel()),.006)
        Js=(J@sp.diags(scale)).tocsr()
        ans=lsmr(Js,rhs,damp=lam,atol=3e-6,btol=3e-6,maxiter=180+12*k)
        dx=np.asarray(T@(scale*ans[0])).reshape(3,-1)
        best=score0
        step=0.
        for factor in (1.,.5,.25,.125,.0625,.03125,.015625):
            val=evalc(cur+factor*dx)[2]
            val_score=score(val)
            if val_score<best:
                best=val_score
                step=factor
        if step: cur+=step*dx
        lam=max(.00001,lam*.65) if step>=.25 else min(.25,lam*2.7)
        history.append([k,score0,float(np.max(abs(E))),step,lam,int(ans[2])])
    return cur,history


def main():
    tag=os.environ['BROKEN_MIRROR']
    settings,seed=FROZEN[tag]
    times=[.25,.5,.75]
    paths=[[] for _ in times]
    results=[]; arrays={}
    for i,(ny,nq,nr,nf,iterations) in enumerate([(35,48,8,16,14),(55,80,14,28,17),(75,112,22,44,21)]):
        fits=[]
        for k,t in enumerate(times):
            c,hist=fit(settings,seed,t,paths[k],(ny,nq,nr,nf),iterations)
            paths[k].append((nr,nf,c))
            arrays['coeff_%d_%d'%(i,k)]=c
            fits.append(hist)
        rec=dict(stage=i,settings=settings,seed=seed,train=[ny,nq,nr,nf],history=fits,phases=[])
        for t in np.linspace(0,1,17):
            y,q,r,rp,base,g,den=geom(settings,2*ny-1,2*nq,t,seed)
            for h in range(i+1):
                nrh,nfh=paths[0][h][:2]
                coeff=0
                for k,node in enumerate(times):
                    lag=np.prod([(t-b)/(node-b) for b in times if b!=node])
                    coeff+=np.sin(np.pi*t)/np.sin(np.pi*node)*lag*paths[k][h][2]
                base=add(base,Space(y,q,r,rp,nrh,nfh),coeff)
            P,S,Q=base
            E=abs((metric(S,Q)-g)/den).max(axis=1)
            ar=norm(np.cross(S,Q))/np.sqrt(g[0]*g[2]-g[1]**2)
            p=(len(y)//2)*len(q); v=p+len(q)//2
            chord=norm(P[p]+P[v]*np.array([1,1,-1]))
            goal=2*(1+(settings[2]+settings[3])*np.cos(np.pi*t))
            rec['phases'].append(dict(t=t,err=E.tolist(),area=float(ar.min()),chord=float(chord),
                                      goal=float(goal),defect=float(abs(chord-goal))))
        results.append(rec)
        print('BROKEN_RETURN',json.dumps(dict(tag=tag,stage=i,phases=rec['phases'],
                  last_hist=[a[-1] for a in fits]),allow_nan=False),flush=True)
        np.savez('broken_mirror.npz',**arrays)
        Path('broken_mirror.json').write_text(json.dumps(results,allow_nan=False)+'\n')

if __name__=='__main__':main()
