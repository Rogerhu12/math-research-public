"""Finite unrestricted relative center, then an explicit positive representation using at most three genuine time sections."""
import numpy as np
from scipy.optimize import linprog,minimize_scalar
from scipy.spatial import ConvexHull,QhullError

def form(v):
    return np.column_stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2))
def shape(A):
    return A/np.sqrt(np.linalg.det(A))
def point(A):
    a=A/np.trace(A)
    return np.array((a[0,0],a[0,1]))
def matrix(v):
    return np.array(((v[0],v[1]),(v[1],1.-v[0])))

def unrestricted(G):
    # Q=(1-epsilon)H; eta=(1-epsilon)/(1+epsilon). Spectral cuts along a
    # material direction need only its exact minimum and maximum over times.
    m=len(G);theta=np.pi*np.arange(19)/19;vectors=np.stack((np.cos(theta),np.sin(theta)),axis=1)
    steps=[]
    for it in range(36):
        d=form(vectors);e=np.einsum('ki,tij,kj->kt',vectors,G,vectors)
        mn=e.min(1);mx=e.max(1);A=np.vstack((np.c_[d,np.zeros(len(d))],np.c_[-d,mx]))
        sol=linprog([0,0,0,-1],A_ub=A,b_ub=np.r_[mn,np.zeros(len(d))],bounds=[(None,None)]*3+[(0,1)],method='highs',
                    options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        if not sol.success:raise ArithmeticError(sol.message)
        a,b,c,eta=sol.x;Q=np.array(((a,b),(b,c)));vadd=[]
        for M in (G-Q,Q-eta*G):
            lam,V=np.linalg.eigh(M);j=lam[:,0].argmin()
            if lam[j,0]<-2e-8*max(1.,np.max(abs(G))):vadd.append(V[j,:,0])
        steps.append((eta,len(vadd)))
        if not vadd:break
        vectors=np.vstack((vectors,vadd))
    if eta<=0 or np.linalg.eigvalsh(Q)[0]<=0:raise ArithmeticError('singular common tensor')
    # Independently evaluate a feasible upper radius for this returned shape.
    B=shape(Q);L=np.linalg.inv(np.linalg.cholesky(B));ev=np.linalg.eigvalsh(L@G@L.T)
    low=ev[:,0].min();high=ev[:,1].max();H=.5*(high+low)*B
    return H,(1-eta)/(1+eta),(high-low)/(high+low),steps

def combination(G,H):
    V=np.array([point(g) for g in G]);q=point(H);tr=np.trace(G,axis1=1,axis2=2)
    scalar=np.linalg.norm(V-V[0],axis=1)
    if scalar.max()<1e-14:ids=[0];b=np.array([1.])
    else:
        try:hull=ConvexHull(V);vertices=hull.vertices
        except QhullError:
            x=V[scalar.argmax()]-V[0];y=V@x;vertices=np.array([y.argmin(),y.argmax()])
        if len(vertices)==2:
            a,b0=vertices;d=V[b0]-V[a]
            def dist(u):
                trial=shape(matrix(V[a]+u*d))
                return .5*np.trace(np.linalg.solve(shape(H),trial))
            optimum=minimize_scalar(dist,bounds=(0,1),method='bounded',options={'xatol':1e-14})
            u=min([0.,1.,optimum.x],key=dist);ids=[a,b0];b=np.array([1-u,u])
        else:
            ids=None
            for i in range(1,len(vertices)-1):
                ix=vertices[[0,i,i+1]];M=np.c_[V[ix],np.ones(3)].T
                try:b=np.linalg.solve(M,np.r_[q,1])
                except np.linalg.LinAlgError:continue
                if b.min()>=-2e-12:
                    ids=ix;b=np.maximum(0,b);b/=b.sum();break
            if ids is None:
                candidates=[]
                for a,b0 in zip(vertices,np.roll(vertices,-1)):
                    d=V[b0]-V[a]
                    def dist(u):
                        return .5*np.trace(np.linalg.solve(shape(H),shape(matrix(V[a]+u*d))))
                    opt=minimize_scalar(dist,bounds=(0,1),method='bounded',options={'xatol':1e-12})
                    u=min([0.,1.,opt.x],key=dist);candidates.append((dist(u),a,b0,u))
                _,a,b0,u=min(candidates);ids=[a,b0];b=np.array([1-u,u])
    ids=np.asarray(ids,int);ray=shape(np.einsum('i,ijk->jk',b/tr[ids],G[ids]))
    U=np.linalg.inv(np.linalg.cholesky(ray));ev=np.linalg.eigvalsh(U@G@U.T)
    low=ev[:,0].min();high=ev[:,1].max();target=.5*(high+low)*ray
    coeff=b*np.trace(target)/tr[ids];error=np.max(np.abs(np.einsum('i,ijk->jk',coeff,G[ids])-target))
    if np.min(coeff)<0 or error>2e-10*(1+np.max(abs(target))):raise ArithmeticError('section cone representation')
    return ids,coeff,target,(high-low)/(high+low)
