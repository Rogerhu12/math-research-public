"""A complete positive spatial target in the true initial metric frame, with fixed-radius linear spectral constraints."""
from fractions import Fraction
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
from scipy.sparse import hstack,csr_matrix
import geometry as E
from complete_primal import price_all


def matrix(q):
    return q[..., [0,1,1,2]].reshape(*q.shape[:-1],2,2)


def pack(G):
    return G[..., [0,0,1],[0,1,1]]


def frame(B,controls):
    values=B@controls
    L=np.zeros((len(values),2,2))
    L[:,0,0]=np.exp(values[:,0]);L[:,1,0]=values[:,1];L[:,1,1]=np.exp(values[:,2])
    return L


def whiten(G,L):
    Q=np.linalg.inv(L)
    return Q@G@Q.swapaxes(-1,-2)


def radius(A,T):
    Q=np.linalg.inv(np.linalg.cholesky(T))
    w=np.linalg.eigvalsh(Q@A@Q.swapaxes(-1,-2))
    size=np.maximum(1.-w[...,0],w[...,1]-1)
    index=np.unravel_index(np.argmax(size),size.shape)
    return float(size[index]),list(map(int,index))


def clip_positive(C,floor):
    w,V=np.linalg.eigh(matrix(C));P=(V*np.clip(w,floor,1/floor)[...,None,:])@V.swapaxes(-1,-2)
    return pack(P)


def exact_positive(C):
    low=None
    for row in C:
        a,b,d=map(Fraction.from_float,map(float,row));det=a*d-b*b
        if a<=0 or det<=0:raise ArithmeticError('a retained dyadic control matrix is not positive definite')
        bound=det/(a+d);low=bound if low is None else min(low,bound)
    return str(low),float(low)


class SpatialTarget:
    def __init__(self,points,physical,shape=(15,17)):
        self.shape=shape;self.z=points
        self.B=E.Basis(points,*shape,0).b[0];self.n=self.B.shape[1]
        factor=cho_factor((self.B.T@self.B).toarray()+1e-5*np.eye(self.n))
        L0=np.linalg.cholesky(physical[0])
        data=np.stack([np.log(L0[:,0,0]),L0[:,1,0],np.log(L0[:,1,1])],axis=1)
        self.frame_controls=cho_solve(factor,self.B.T@data)
        # Both represented diagonals are positive everywhere, independently of the
        # as-yet-unproved immersion margin of a physically changed initial surface.
        self.A=whiten(physical,frame(self.B,self.frame_controls))
        if abs(self.B.sum(1).A.ravel()-1).max()>2e-14 or self.B.data.min()<-2e-15:
            raise ArithmeticError('periodic partition of unity')
        self.pointwise,h=price_all(self.A,19)
        normal=(self.B.T@self.B).toarray()
        raw=cho_solve(cho_factor(normal+1e-5*np.eye(self.n)),self.B.T@pack(h))
        candidates=[clip_positive(raw,m) for m in (.05,.15,.35,.6,.85)]
        candidates.append(np.tile([1.,0.,1.],(self.n,1)))
        self.C=min(candidates,key=lambda c:radius(self.A,matrix(self.B@c))[0])
        self.history=[]

    def worst_rays(self,C,limit=380):
        T=matrix(self.B@C);Q=np.linalg.inv(np.linalg.cholesky(T))
        w,V=np.linalg.eigh(Q@self.A@Q.swapaxes(-1,-2))
        rows=[]
        for i,sign in ((0,-1),(1,1)):
            score=sign*(w[...,i]-1)
            best_material=np.max(score,axis=0);best_phase=np.max(score,axis=1)
            best=float(score.max());dense=np.argwhere(score>=best-.015)
            if len(dense)>limit:
                ordered=np.argsort(-score[dense[:,0],dense[:,1]]);dense=dense[ordered[:limit]]
            ids=np.argsort(-best_material)[:limit//3];times=np.argsort(-best_phase)[:min(len(best_phase),limit//3)]
            t0=np.argmax(score[:,ids],axis=0);p0=np.argmax(score[times],axis=1)
            ia=np.unique(np.vstack([dense,np.c_[t0,ids],np.c_[times,p0]]),axis=0)
            ti,pi=ia.T;vec=np.einsum('pji,pj->pi',Q[pi],V[ti,pi,:,i])
            rows.append((ti,pi,vec,sign))
        return rows

    def cone(self,base,goal,parts):
        mats=[];rhs=[]
        for ti,pi,v,sign in parts:
            v0,v1=v.T;weights=np.stack([v0*v0,2*v0*v1,v1*v1],axis=1)
            rays=hstack([self.B[pi].multiply(weights[:,j,None]) for j in range(3)],format='csr')
            vT=rays@base.T.ravel()
            vA=np.einsum('pa,pab,pb->p',v,self.A[ti,pi],v)
            coefficient=-(sign+goal)
            mats.append(hstack([coefficient*rays,-vT[:,None]],format='csr'))
            rhs.append((sign+goal)*vT-sign*vA)
        from scipy.sparse import vstack
        return vstack(mats,format='csr'),np.concatenate(rhs)

    def step(self,goal,trust):
        original=self.C.copy();old=radius(self.A,matrix(self.B@original))[0]
        floor=np.linalg.eigvalsh(matrix(original))[:,0]
        bound=np.tile(np.minimum(trust,.35*floor),3)
        parts=self.worst_rays(original)
        winning=old;retained=original;status=[];active=original
        for k in range(7):
            M,rhs=self.cone(original,goal,parts)
            opt=linprog(np.r_[np.zeros(3*self.n),1.],A_ub=M,b_ub=rhs,
                        bounds=[(-b,b) for b in bound]+[(-.15,.6)],method='highs')
            if not opt.success:status.append([k,opt.message]);break
            delta=opt.x[:-1].reshape(3,self.n).T.copy()
            active=original+delta
            for alpha in (1.,.5,.25):
                candidate=original+alpha*delta
                value=radius(self.A,matrix(self.B@candidate))[0]
                if value<winning:
                    winning=value;retained=candidate
            status.append([k,int(M.shape[0]),float(opt.fun),winning])
            if winning<=goal:break
            parts.extend(self.worst_rays(active,190))
        self.C=retained
        rec=dict(start=old,goal=float(goal),end=winning,cuts=status)
        self.history.append(rec);return rec

    def fit(self):
        for gap,trust in ((.035,.22),(.018,.18),(.009,.14),(.004,.10)):
            old=radius(self.A,matrix(self.B@self.C))[0]
            goal=max(self.pointwise['pairwise_or_crossing_lower_epsilon'],old-gap)
            self.step(goal,trust)
        cert=exact_positive(self.C)
        return dict(pointwise=self.pointwise,sample=radius(self.A,matrix(self.B@self.C)),shape=list(self.shape),
                    dyadic_control_eigen_lower_fraction=cert[0],dyadic_control_eigen_lower=cert[1],history=self.history)

    def evaluate(self,sites,G):
        B=E.Basis(sites,*self.shape,0).b[0]
        return radius(whiten(G,frame(B,self.frame_controls)),matrix(B@self.C))
