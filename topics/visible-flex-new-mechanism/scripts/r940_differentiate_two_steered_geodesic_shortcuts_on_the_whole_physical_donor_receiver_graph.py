"""Shortest true upper distance bounds, including two independently steered geodesics at each static receiver."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from pathwindow import PathWindow

class SteeredGraph(PathWindow):
    """Loads are positional and normal derivatives on actual free points."""
    def __init__(self,radii,core,core_normal,disk,angle,axis,center,nfree,r=.49):
        super().__init__(radii,core,core[:0],disk,angle,axis,center,nfree,r)
        self.core_normal=core_normal
        self.disk_normal=np.broadcast_to(-axis,disk.shape)
        self.axis=axis
        index=np.arange(np.prod(self.shape[:2])).reshape(self.shape[:2])
        self.subset=index[::2,::2].ravel()
    def chord_cost(self,d):
        scale=2*self.r
        if np.any(d>=scale):raise ValueError('invalid short chords')
        base=scale*np.arcsin(d/scale)
        deriv=1/np.sqrt(1-(d/scale)**2)
        # This extra nonnegative term makes the upper bound diverge continuously
        # before a shortest-path search could profit from an almost lost edge.
        b=.82*scale
        z=np.maximum(0,d-b)/(scale-d)
        return base+.07*z*z,deriv+.14*z*(scale-b)/(scale-d)**2
    def source_edges(self,X,N,orig):
        M=self.axis;r=self.r;count=len(X)
        center=X[orig]
        diff=X-center;z=diff@M;flat=diff-z[:,None]*M
        rho=np.linalg.norm(flat,axis=1)
        V=flat/np.maximum(rho[:,None],1.e-16)
        best=np.full(count,np.inf);beta=np.zeros_like(X);gamma=np.zeros_like(X);which=np.zeros((count,2))
        for l in (0.,.105,.20,.30,.38):
            D=diff-l*V;normal=np.einsum('ij,ij->i',D,N);tan=D-normal[:,None]*N;pn=np.linalg.norm(tan,axis=1)
            for a in (0.,.10,.17,.24):
                dc=np.hypot(pn-a,normal)
                upper=dc+(a*a+l*l)/(2*r)
                ok=(upper<2*r*(1-1.e-5))&((rho>1.e-10)|(l==0))&((pn>1.e-10)|(a==0))&(dc>1.e-10)
                ix=np.flatnonzero(ok)
                if not len(ix):continue
                costs,der=self.chord_cost(upper[ix]);costs+=a+l
                take=costs<best[ix];ix=ix[take];costs=costs[take];der=der[take]
                if not len(ix):continue
                gradD=(D[ix]-(a/np.maximum(pn[ix],1.e-15))[:,None]*tan[ix])/dc[ix,None]
                gradN=((a*normal[ix])/np.maximum(pn[ix]*dc[ix],1.e-20))[:,None]*D[ix]
                adj=gradD-(gradD@M)[:,None]*M-np.einsum('ij,ij->i',gradD,V[ix])[:,None]*V[ix]
                gradY=gradD-(l/np.maximum(rho[ix],1.e-15))[:,None]*adj
                best[ix]=costs;beta[ix]=gradY*der[:,None];gamma[ix]=gradN*der[:,None];which[ix]=[l,a]
        best[orig]=1.e-12;beta[orig]=0;gamma[orig]=0
        return best,beta,gamma,which
    def evaluate(self,field,normal,weight,save=False):
        X=np.concatenate((self.fixed,field,self.lower)).reshape(-1,3)
        N=np.concatenate((self.core_normal,normal,self.disk_normal)).reshape(-1,3)
        n=len(X);nsrc=len(self.sources);sub=self.subset
        pairs=cKDTree(X[sub]).query_pairs(2*self.r*(1-1.e-5),output_type='ndarray')
        E=np.unique(np.sort(np.vstack((self.material,sub[pairs])),axis=1),axis=0)
        i,j=E.T;d=np.linalg.norm(X[i]-X[j],axis=1)
        ok=(i!=j)&(d<2*self.r*(1-1.e-5))
        i,j,d=i[ok],j[ok],d[ok];cost=self.chord_cost(d)[0]+1.e-12
        ix=[i,j];jx=[j,i];values=[cost,cost]
        info=[]
        for h,src in enumerate(self.sources):
            best,gY,gN,which=self.source_edges(X,N,src);info.append((gY,gN,which))
            ids=np.flatnonzero(np.isfinite(best))
            ix.append(np.full(len(ids),n+h));jx.append(ids);values.append(best[ids]+1.e-12)
        graph=coo_matrix((np.concatenate(values),(np.concatenate(ix),np.concatenate(jx))),shape=(n+nsrc,n+nsrc)).tocsr()
        D,P=dijkstra(graph,directed=True,indices=np.arange(n,n+nsrc),return_predecessors=True)
        ncap=self.target.shape[1];lack=self.target-D[:,:ncap];act=np.maximum(lack,0)
        # A fourth power supplies a smooth peak emphasis with no arbitrary tied
        # donor label in the derivative of the physical objective.
        val=weight*np.mean(.5*act*act+3*act**4)
        loading=weight*(act+12*act**3)/act.size
        where=np.unravel_index(np.argmax(lack),lack.shape);gY=np.zeros_like(X);gN=np.zeros_like(X);worst_path=[]
        for h in range(nsrc):
            acc=np.zeros(n+nsrc);acc[:ncap]=-loading[h];parent=P[h]
            for child in np.argsort(D[h])[::-1]:
                if parent[child]>=0:acc[parent[child]]+=acc[child]
            child=np.flatnonzero((parent[:n]>=0)&(parent[:n]<n)&(acc[:n]!=0))
            par=parent[child];delta=X[child]-X[par];bare=np.linalg.norm(delta,axis=1)
            deriv=self.chord_cost(bare)[1]
            g=(acc[child]*deriv/np.maximum(bare,1.e-16))[:,None]*delta
            np.add.at(gY,child,g);np.add.at(gY,par,-g)
            hand=np.flatnonzero((parent[:n]==n+h)&(acc[:n]!=0))
            dy,dn,choice=info[h]
            gY[hand]+=acc[hand,None]*dy[hand];gN[hand]+=acc[hand,None]*dn[hand]
            if h==where[0]:
                worst_path=[int(where[1])]
                while 0<=parent[worst_path[-1]]<n:worst_path.append(int(parent[worst_path[-1]]))
                used=choice[worst_path[-1]].tolist()
        stats={'path_excess':float(lack[where]),'registered_chord':float(self.target[where]),'length':float(D[where]),
               'source_and_upper':list(map(int,where)),'steering_lengths':used,'active':int((act>0).sum()),
               'edge_count':len(i),'all_pairs':int(lack.size),'finite':int(np.isfinite(lack).sum())}
        if save:stats.update(path=worst_path,path_xyz=X[worst_path].tolist())
        gY=gY.reshape(self.shape)[self.start:self.end];gN=gN.reshape(self.shape)[self.start:self.end]
        return float(val),gY,gN,stats
