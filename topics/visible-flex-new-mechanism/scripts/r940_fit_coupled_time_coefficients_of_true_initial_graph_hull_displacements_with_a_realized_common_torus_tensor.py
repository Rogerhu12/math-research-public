"""Two coupled finite Gram cones against the induced tensor of the changed initial section."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

from full_normal_chord_prices import chords


class Slice:
    def __init__(self,field,H,r):
        X,T,n,N=field.raw
        self.r=r;self.nparam=field.m;B=field.tangent_inputs().transpose(1,2,3,0)
        lower=np.linalg.cholesky(H)
        self.U=np.linalg.solve(lower,T);self.W=np.linalg.solve(lower,B.reshape(len(T),2,-1)).reshape(B.shape)
        self.old=self.U@self.U.swapaxes(1,2)
        self.lin=np.einsum('nia,njam->nijm',self.U,self.W);self.lin+=self.lin.swapaxes(1,2).copy()
        G=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G))
        b=-(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))/2
        _,eig=np.linalg.eigh(L@b@L.swapaxes(1,2))
        v=L.swapaxes(1,2)@eig
        self.geo=[]
        for theta in np.arange(8)*np.pi/8:
            vv=np.cos(theta)*v[:,:,0]+np.sin(theta)*v[:,:,1]
            u=np.einsum('ni,nia->na',vv,T)
            bb=np.einsum('ni,nij,nj->n',vv,b,vv)
            # Keep the strongest original focal samples. The independent grid uses the full shape operator.
            q=np.argsort(abs(bb))[-min(36,len(bb)):]
            u=u[q];uu=np.einsum('na,knab->nkb',u,field.dV[:,q])
            a=bb[q,None]*n[q]
            J=np.einsum('na,knabc,nb->nck',u,field.ddV[:,q],u)+bb[q,None,None]*np.einsum('na,knab->nbk',n[q],field.dV[:,q])
            dc=2*np.einsum('na,nka->nk',u,uu)
            self.geo.append((r,a,J,np.sum(u*u,axis=1),dc))
        _,pairs=chords(X,n,r)
        i,j=np.vstack((pairs,pairs[:,::-1])).T
        d=X[j]-X[i];nn=(d*n[i]).sum(1)[:,None]*n[i];tangent=d-nn
        D=field.V[:,j]-field.V[:,i]
        J=(D-np.einsum('na,knab->knb',tangent,field.dV[:,i])).transpose(1,2,0)
        self.geo.append((2*r,nn,J,(d*d).sum(1),2*np.einsum('na,kna->nk',d,D)))

    def matrices(self,a):
        U=self.U+np.einsum('niam,m->nia',self.W,a)
        G=U@U.swapaxes(1,2)
        L=self.old+np.einsum('nijm,m->nij',self.lin,a)
        return U,G,L

    def contact(self,a):
        cuts=[]
        for rad,v,J,c,dc in self.geo:
            delta=v+np.einsum('nam,m->na',J,a);z=np.linalg.norm(delta,axis=1)
            vals=(rad*z-c-dc@a)/c
            ids=np.argsort(vals)[-min(3,len(vals)):]
            for i in ids:
                grad=(rad*(delta[i]/max(z[i],1.e-20))@J[i]-dc[i])/c[i]
                cuts.append((float(vals[i]-grad@a),grad))
        return cuts


def fit(times,clock,objects,epsilon,limit=.095):
    n=len(clock);m=objects[0].nparam;dim=n*m+1;X=np.zeros((n,m));c=np.r_[np.zeros(n*m),1.]
    rows=[];rhs=[];where=[]
    def add(offset,terms,last):
        i=len(rhs)
        for ix,w in terms:
            for ind in np.flatnonzero(w):
                rows.append((i,ix*m+ind,float(w[ind])))
        if last:rows.append((i,dim-1,-1.))
        rhs.append(-float(offset))
    for k in range(n):add(-limit,[(k,np.ones(m))],False)
    for t in times:
        k=int(np.clip(np.searchsorted(clock,t,'right')-1,0,n-2));a=(t-clock[k])/(clock[k+1]-clock[k])
        where.append((k,np.array([1.-a,a])))
    itstats=[];model=-1e9
    for step in range(28):
        init=objects[0];V0,G0,L0=init.matrices(X[0]);worst=-1.e9;geom=-1.e9
        for obj,(k,f) in zip(objects,where):
            a=f@X[k:k+2];U,G,L=obj.matrices(a)
            if obj is not init:
                for up,ff,mat in ((True,1+epsilon,G-(1+epsilon)*L0),(False,1-epsilon,(1-epsilon)*G0-L)):
                    ev,V=np.linalg.eigh(mat);res=ev[:,1];which=np.argsort(res)[-min(4,len(res)):]
                    for i in which:
                        z=V[i,:,1];worst=max(worst,res[i])
                        if up:
                            gt=2*(z@U[i])@np.einsum('a,abk->bk',z,obj.W[i])
                            gi=-ff*np.einsum('a,abk,b->k',z,init.lin[i],z)
                        else:
                            gi=2*ff*(z@V0[i])@np.einsum('a,abk->bk',z,init.W[i])
                            gt=-np.einsum('a,abk,b->k',z,obj.lin[i],z)
                        add(res[i]-gt@a-gi@X[0],[(k,f[0]*gt),(k+1,f[1]*gt),(0,gi)],True)
            for off,g in obj.contact(a):
                geom=max(geom,off+g@a)
                add(off,[(k,f[0]*g),(k+1,f[1]*g)],False)
        if step and worst-model<2e-7 and geom<2e-7:break
        r=np.array(rows)
        M=coo_matrix((r[:,2],(r[:,0].astype(int),r[:,1].astype(int))),shape=(len(rhs),dim)).tocsr()
        z=linprog(c,A_ub=M,b_ub=rhs,bounds=[(0.,limit)]*(dim-1)+[(-2.,5.)],method='highs')
        if not z.success:return None,dict(status=int(z.status),steps=step+1)
        model=float(z.fun);X=z.x[:-1].reshape(n,m)
        itstats.append([step+1,model,float(worst),float(geom)])
    return X,dict(status=0,history=itstats)
