"""Two-sided extremal principal curvatures, ordered ball chords, and initial physical diameter."""
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist


def select_by_site(value,site,limit):
    if len(value)<=limit:return np.arange(len(value))
    count=min(len(value),max(limit,12*limit))
    pool=np.argpartition(value,-count)[-count:]
    order=pool[np.argsort(value[pool])[::-1]];_,at=np.unique(site[order],return_index=True)
    distinct=order[np.sort(at)[:limit//2]]
    return np.unique(np.r_[distinct,order[:limit-len(distinct)]])


class GeometryConstraints:
    def __init__(self,W,radius,initial_cap=None,limit=120):
        self.W=W;self.r=radius;self.cap=initial_cap
        x=W[:,0];T=W[:,1:3];self.T=T
        H=W[:,[3,4,4,5]].reshape(len(x),2,2,3);self.H=H
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None];self.N=N
        G=T@T.swapaxes(1,2);self.iG=np.linalg.inv(G)
        B=np.einsum('pd,pabd->pab',N,H)
        Q=np.linalg.inv(np.linalg.cholesky(G));k,U=np.linalg.eigh(Q@B@Q.swapaxes(1,2))
        self.max_curvature=float(radius*abs(k).max())
        row,col=np.unravel_index(select_by_site(radius*abs(k).ravel(),np.repeat(np.arange(len(k)),2),limit),k.shape)
        self.ix=row;self.curvature=k[row,col]
        self.v=np.einsum('pji,pj->pi',Q[row],U[row,:,col])
        close=np.unique(row[(radius*abs(k[row,1]-k[row,0])<.035)&(radius*abs(self.curvature)>.92)])
        if len(close):
            ang=np.arange(1,8)*np.pi/8
            ang=ang[ang!=np.pi/2]
            rotation=np.stack([np.cos(ang),np.sin(ang)],axis=1)
            direction=np.einsum('pab,kb->pka',U[close],rotation)
            tangent=np.einsum('pji,pkj->pki',Q[close],direction)
            extra=np.einsum('pka,pab,pkb->pk',tangent,B[close],tangent)
            self.ix=np.r_[self.ix,np.repeat(close,len(ang))]
            self.curvature=np.r_[self.curvature,extra.ravel()]
            self.v=np.vstack([self.v,tangent.reshape(-1,2)])
        # All sampled pairs capable of reaching .94 satisfy this Euclidean cutoff.
        pairs=cKDTree(x).query_pairs(2*radius/.94,output_type='ndarray')
        best=[];bestvalues=[]
        for pair in np.array_split(pairs,max(1,len(pairs)//100000)):
            if not len(pair):continue
            for i,j in (pair.T,pair[:,::-1].T):
                y=x[j]-x[i];l2=np.einsum('pi,pi->p',y,y)
                if np.any(l2<=1e-22):raise ArithmeticError('coincident sampled world positions for distinct sites')
                v=2*radius*np.einsum('pi,pi->p',N[i],y)/l2
                take=select_by_site(abs(v),i,2*limit)
                best.append(np.stack([i[take],j[take]],1));bestvalues.append(v[take])
        if best:
            pairs=np.vstack(best);values=np.concatenate(bestvalues)
            use=select_by_site(abs(values),pairs[:,0],limit)
            self.i,self.j=pairs[use].T;self.signed_chord=values[use]
            self.max_chord=float(abs(values).max())
        else:
            self.i=np.empty(0,int);self.j=np.empty(0,int);self.signed_chord=np.empty(0)
            self.max_chord=0.
        self.full_sampled_chord_upper=max(.94,self.max_chord)
        self.far=np.empty((0,2),int);self.diameter=np.empty(0)
        if initial_cap is not None:
            hull=ConvexHull(x).vertices;candidates=[]
            for ix in np.array_split(np.arange(len(hull)),max(1,len(hull)//120)):
                mat=cdist(x[hull[ix]],x[hull],'sqeuclidean')
                pick=np.argsort(mat.ravel())[-limit:];i,j=np.unravel_index(pick,mat.shape)
                candidates.extend(zip(mat.ravel()[pick],hull[ix[i]],hull[j]))
            candidates.sort(reverse=True)
            self.far=np.array([v[1:] for v in candidates[:limit]],int)
            self.diameter=np.sqrt([v[0] for v in candidates[:limit]])/initial_cap
        self.values=np.r_[radius*abs(self.curvature),abs(self.signed_chord),self.diameter]

    def column(self,V):
        dV=V[:,1:3]
        dN=-np.einsum('pa,pab,pbd->pd',np.einsum('pad,pd->pa',dV,self.N),self.iG,self.T)
        ii=self.ix
        A=self.T[ii]@dV[ii].swapaxes(1,2);dG=A+A.swapaxes(1,2)
        hp=V[ii][:,[3,4,4,5]].reshape(len(ii),2,2,3)
        dB=np.einsum('pabd,pd->pab',hp,self.N[ii])+np.einsum('pabd,pd->pab',self.H[ii],dN[ii])
        dk=np.einsum('pa,pab,pb->p',self.v,dB-self.curvature[:,None,None]*dG,self.v)
        i,j=self.i,self.j;y=self.W[j,0]-self.W[i,0];dv=V[j,0]-V[i,0]
        l2=np.einsum('pi,pi->p',y,y)
        dn=np.einsum('pi,pi->p',dN[i],y)+np.einsum('pi,pi->p',self.N[i],dv)
        dc=(2*self.r*dn-2*self.signed_chord*np.einsum('pi,pi->p',y,dv))/l2
        dm=np.empty(0)
        if len(self.far):
            i,j=self.far.T;dm=np.einsum('pi,pi->p',self.W[j,0]-self.W[i,0],V[j,0]-V[i,0])
            dm/=self.cap**2*self.diameter
        return np.r_[self.r*np.sign(self.curvature)*dk,np.sign(self.signed_chord)*dc,dm]

    def price_selected(self,W):
        X=W[:,0];T=W[:,1:3]
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        G=T@T.swapaxes(1,2)
        H=W[:,[3,4,4,5]].reshape(len(W),2,2,3)
        B=np.einsum('pabd,pd->pab',H,N)
        g=np.einsum('pa,pab,pb->p',self.v,G[self.ix],self.v)
        curv=np.einsum('pa,pab,pb->p',self.v,B[self.ix],self.v)/g
        y=X[self.j]-X[self.i]
        b=2*self.r*np.einsum('pi,pi->p',N[self.i],y)/np.einsum('pi,pi->p',y,y)
        diam=np.empty(0)
        if len(self.far):
            i,j=self.far.T;diam=np.linalg.norm(X[j]-X[i],axis=1)/self.cap
        return np.r_[self.r*np.sign(self.curvature)*curv,np.sign(self.signed_chord)*b,diam]

    def check(self,V):
        analytic=self.column(V);worst=[]
        for h in (1e-5,2e-6,5e-7):
            fd=(self.price_selected(self.W+h*V)-self.price_selected(self.W-h*V))/(2*h)
            worst.append(float(np.max(abs(fd-analytic))/max(1.,np.max(abs(analytic)))))
        return min(worst)
