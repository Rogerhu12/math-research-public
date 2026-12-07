"""One shortest-path tree for every fixed receiver label on a complete actual shoulder mesh."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from rods import hard,rot

class PathWindow:
    def __init__(self,core_r,core,collar,disk,angle,axis,center,free_count,r=.49):
        self.r=r
        self.fixed=np.vstack((core,collar))
        self.lower=disk
        self.na=len(angle)
        self.nf=free_count
        self.start=len(self.fixed)
        self.end=self.start+free_count
        self.shape=(self.end+len(disk),len(angle),3)
        ntheta=len(angle)
        # The final ring is the flat center. Four other sources are on its true boundary.
        self.sources=np.array([(self.end-1)*ntheta+j*ntheta//4 for j in range(4)]+[(self.shape[0]-1)*ntheta])
        targets=np.tile(center,(5,1))
        # disk[0] is the first interior ring, so use the corresponding directions at the actual boundary.
        targets[:4]=center+.12*(disk[0,::ntheta//4][:4]-center)/np.linalg.norm(disk[0,0]-center)
        maximum=np.zeros((len(self.sources),len(core)*ntheta))
        p,theta=np.meshgrid(core_r,angle,indexing='ij')
        for tau in np.linspace(0,np.pi/4,49):
            P=hard(theta.ravel()+tau,p.ravel())[0]
            F=center+rot(P-center,axis,-tau)
            for j,receiver in enumerate(targets):
                maximum[j]=np.maximum(maximum[j],np.linalg.norm(F-receiver,axis=1))
        self.target=np.sqrt((1-1.e-6)/(1+1.e-6))*maximum
        I=np.arange(self.shape[0]*ntheta).reshape(self.shape[:2])
        a=[];b=[]
        for x,y in [(I,np.roll(I,1,axis=1)),(I[1:],I[:-1]),(I[1:],np.roll(I[:-1],1,axis=1)),(I[1:],np.roll(I[:-1],-1,axis=1))]:
            a.extend(x.ravel());b.extend(y.ravel())
        self.material=np.stack((a,b),axis=1)
    def evaluate(self,field,weight=1.,save=False):
        X=np.concatenate((self.fixed,field,self.lower)).reshape(-1,3);n=len(X)
        _,nbr=cKDTree(X).query(X,k=13)
        a=np.repeat(np.arange(n),nbr.shape[1]-1)
        E=np.vstack((self.material,np.stack((a,nbr[:,1:].ravel()),axis=1)))
        E=np.unique(np.sort(E,axis=1),axis=0)
        i,j=E.T
        delta=X[i]-X[j];bare=np.linalg.norm(delta,axis=1)
        keep=(i!=j)&(bare<1.8*self.r)
        i,j,d=i[keep],j[keep],bare[keep]
        cost=2*self.r*np.arcsin(d/(2*self.r))+1.e-12
        graph=coo_matrix((np.r_[cost,cost],(np.r_[i,j],np.r_[j,i])),shape=(n,n)).tocsr()
        D,P=dijkstra(graph,directed=False,indices=self.sources,return_predecessors=True)
        count=self.target.shape[1];lack=self.target-D[:,:count]
        gap=np.maximum(0,lack)
        at=np.unravel_index(np.argmax(lack),lack.shape)
        peak=float(gap[at]);loading=weight*gap/gap.size
        loading[at]+=weight*peak
        val=.5*weight*(float(np.mean(gap**2))+peak**2)
        grad=np.zeros_like(X)
        for h in range(len(self.sources)):
            acc=np.zeros(n);acc[:count]=-loading[h]
            order=np.argsort(D[h])[::-1]
            parent=P[h]
            for v in order:
                if parent[v]>=0:
                    acc[parent[v]]+=acc[v]
            child=np.flatnonzero((parent>=0)&(acc!=0))
            par=parent[child];delt=X[child]-X[par];dist=np.linalg.norm(delt,axis=1)
            deriv=acc[child]/(np.maximum(dist,1.e-20)*np.sqrt(np.maximum(1.e-10,1-(dist/(2*self.r))**2)))
            g=deriv[:,None]*delt;np.add.at(grad,child,g);np.add.at(grad,par,-g)
        stats={'path_excess':float(lack[at]),'source_and_upper':list(map(int,at)),'length':float(D[at[0],at[1]]),
               'registered_chord':float(self.target[at]),'finite':int(np.isfinite(D[:,:count]).sum()),
               'edges':int(len(i)),'active':int((lack>0).sum()),'sites':int(n)}
        if save:
            seq=[int(at[1])]
            while P[at[0],seq[-1]]>=0:seq.append(int(P[at[0],seq[-1]]))
            stats['path']=seq;stats['path_xyz']=X[seq].tolist()
        return val,grad.reshape(self.shape)[self.start:self.end],stats
