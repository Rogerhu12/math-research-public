"""Use one material tangent correction per contact to choose a single real rotation for a complete physical edge."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation


def projected_rows(u0,u1,z0,z1,T0,T1,rho):
    # Each row shares its material coefficient at both endpoints; all rows share their rotation.
    G0=T0@T0.swapaxes(1,2);G1=T1@T1.swapaxes(1,2)
    h0=np.einsum('pij,pj->pi',T0,z0);h1=np.einsum('pij,pj->pi',T1,z1)
    c0=np.einsum('pi,pi->p',u0,u0);c1=np.einsum('pi,pi->p',u1,u1)
    best=np.full(len(c0),-1.)
    for w in (0.,.125,.25,.375,.5,.625,.75,.875,1.):
        a=np.linalg.solve(w*G0+(1.-w)*G1,(w*h0+(1.-w)*h1)[...,None])[...,0]
        m0=c0-rho*np.linalg.norm(z0-np.einsum('pi,pij->pj',a,T0),axis=1)
        m1=c1-rho*np.linalg.norm(z1-np.einsum('pi,pij->pj',a,T1),axis=1)
        ok=(m0>=0)&(m1>=0)
        best[ok]=np.maximum(best[ok],(np.sqrt(m0[ok])+np.sqrt(m1[ok]))**2)
    ok=(best>=0)&((c0+c1)>1e-16)
    norm=(c0[ok]+c1[ok])*.5
    return u0[ok],u1[ok],1.-.5*best[ok]/norm,norm


def contacts(A,B,F,G,r,fun,epsilon,joint_scale=False):
    h0=[];h1=[];rhs=[];scale=[];der=[]
    def add(rows,slope=None):
        a,b,c,d=rows
        h0.append(a);h1.append(b);rhs.append(c);scale.append(d)
        der.append(np.zeros_like(d) if slope is None else slope)
    T0=F[:,1:3];T1=G[:,1:3]
    for t in np.arange(12)*np.pi/12:
        v=np.array([np.cos(t),np.sin(t)])
        a=v@A;b=v@B
        c0=np.einsum('pi,pi->p',a,a);c1=np.einsum('pi,pi->p',b,b)
        m0=c0-1.+epsilon;m1=c1-1.+epsilon
        ok=(m0>=0)&(m1>=0);d=(c0[ok]+c1[ok])*.5
        add((a[ok],b[ok],1.-.5*(np.sqrt(m0[ok])+np.sqrt(m1[ok]))**2/d,d),(.5*(1.-epsilon))/d)
        if joint_scale:
            m0=1.+epsilon-c0;m1=1.+epsilon-c1
            ok=(m0>=0)&(m1>=0);d=(c0[ok]+c1[ok])*.5
            add((-a[ok],b[ok],-1.-.5*(np.sqrt(m0[ok])+np.sqrt(m1[ok]))**2/d,d),(-.5*(1.+epsilon))/d)
        z=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
        add(projected_rows(v@T0,v@T1,z@F[:,3:],z@G[:,3:],T0,T1,r))
    pairs=set()
    for X in (F,G):
        N=np.cross(X[:,1],X[:,2]);N=N/np.linalg.norm(N,axis=1)[:,None]
        ed=np.empty((len(X),2));ix=np.empty((len(X),2),np.int32)
        fun(len(X),np.ascontiguousarray(X[:,0]),np.ascontiguousarray(N),ed,ix)
        for i in range(len(ix)):
            for j in ix[i]:
                if i!=j:
                    pairs.add((i,int(j)));pairs.add((int(j),i))
    if pairs:
        i,j=np.asarray(sorted(pairs)).T;a=F[j,0]-F[i,0];b=G[j,0]-G[i,0]
        add(projected_rows(a,b,a,b,T0[i],T1[i],2*r))
    return tuple(np.concatenate(x,axis=0) for x in ((h0,h1,rhs,scale,der) if joint_scale else (h0,h1,rhs,scale)))


def options(A,B,F,G,r,fun,epsilon,seeds,joint_scale=False):
    a,b,c,norm,h=contacts(A,B,F,G,r,fun,epsilon,True) if joint_scale else (*contacts(A,B,F,G,r,fun,epsilon),None)
    if not joint_scale:h=np.zeros_like(c)
    if len(c)==0:return [],0
    def vals(R,beta):return c-np.einsum('pi,pi->p',a,b@R)/norm+h*beta
    candidates=[]
    for R0 in seeds:
        R=R0.copy()
        beta=0.;start=peak=float(vals(R,beta).max())
        for it in range(12):
            v=vals(R,beta);ind=np.argsort(-v)[:min(84,len(v))]
            grad=-np.cross(a[ind],b[ind]@R)/norm[ind,None]
            LP=linprog([0.,0.,0.,0.,1.],A_ub=np.column_stack((grad,h[ind],-np.ones(len(ind)))),
                b_ub=-v[ind],bounds=[(-.22,.22)]*3+[(max(-.6,-3.75-beta),min(.6,-beta)) if joint_scale else (0.,0.),(None,None)],method='highs')
            if not LP.success:break
            omega=LP.x[:3]
            if max(np.linalg.norm(omega),abs(LP.x[3]))<1e-9:break
            tests=[]
            for g in (1.,.5,.25,.125,.0625,.03125):
                U=R@Rotation.from_rotvec(g*omega).as_matrix()
                trial_beta=beta+g*LP.x[3]
                tests.append((float(vals(U,trial_beta).max()),U,trial_beta))
            after,U,trial_beta=min(tests,key=lambda row:row[0])
            if after>=peak-1e-9:break
            peak,R,beta=after,U,trial_beta
        if peak<start-1e-8:
            q=Rotation.from_matrix(R).as_quat()
            if q[np.argmax(abs(q))]<0:q=-q
            ticks=np.rint(q*2**24).astype(np.int64)
            trial=Rotation.from_quat(ticks).as_matrix()
            bt=int(np.rint(beta*2**20));state=np.r_[ticks,bt] if joint_scale else ticks
            candidates.append((float(vals(trial,bt/2**20).max()),state))
    retained=[]
    for _,q in sorted(candidates,key=lambda z:z[0]):
        if not any(np.array_equal(q,w) for w in retained):retained.append(q)
    return retained[:3],len(c)
