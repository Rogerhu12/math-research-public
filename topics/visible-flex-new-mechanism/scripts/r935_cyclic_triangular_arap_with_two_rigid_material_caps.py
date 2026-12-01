"""Three-dimensional cyclic local/global ARAP on the actual fixed stadium metric and moving full flat cap boundaries."""
import numpy as np
from scipy.fft import dst,idst
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree


def rotation(A):
    U,s,V=np.linalg.svd(A,full_matrices=False)
    return U@V


class CyclicAnnulus:
    def __init__(self,world,q,cfg):
        self.w=world;self.cfg=cfg
        Ny,Np,Nt=cfg['arap_mesh']
        self.y=np.unique(np.r_[np.linspace(1.,2.,Ny+1),2+np.linspace(0.,1.,Ny+1),np.linspace(3.,4.,Ny+1),
                               2.018,2.049,2.098,2.178,2.822,2.902,2.951,2.982])
        self.p=2*np.pi*np.arange(Np)/Np
        self.beta=2*np.pi*np.arange(Nt)/Nt
        self.u,self.a=(x.ravel() for x in np.meshgrid(self.y,self.p,indexing='ij'))
        self.n=len(self.u);self.free=np.flatnonzero((self.u>1)&(self.u<4))
        face=[]
        for i in range(len(self.y)-1):
            for j in range(Np):
                a=i*Np+j;b=i*Np+(j+1)%Np;c=a+Np;d=b+Np
                if (i+j)%2:face.extend(((a,c,b),(c,d,b)))
                else:face.extend(((a,c,d),(a,d,b)))
        self.face=np.array(face);a,b,c=self.face.T
        self.base=np.array([world.six(self.u,self.a,t,q)[:,0] for t in self.beta]);X=self.base[0]
        T=np.stack((X[b]-X[a],X[c]-X[a]),axis=-1)
        g=T.swapaxes(1,2)@T;self.area=np.sqrt(np.linalg.det(g))/2
        if self.area.min()<=0:raise ValueError('degenerate reference triangle')
        self.M=np.linalg.inv(np.linalg.cholesky(g)).swapaxes(1,2)
        # D has two rows per face; D X gives the transpose of its physical normalized tangent.
        grad=np.concatenate((-self.M.sum(axis=1)[:,None],self.M),axis=1)
        rows=(2*np.arange(len(face))[:,None,None]+np.arange(2)[None,None,:])
        self.D=coo_matrix((grad.ravel(),(np.broadcast_to(rows,grad.shape).ravel(),
                              np.broadcast_to(self.face[:,:,None],grad.shape).ravel())),shape=(2*len(face),self.n)).tocsr()
        self.weights=np.repeat(self.area,2);self.WD=self.D.T@diags(self.weights)
        self.K=(self.WD@self.D).tocsc()
        mass=np.bincount(self.face.ravel(),weights=np.repeat(self.area/3,3),minlength=self.n)
        self.mass=mass
        S=world.six(self.u,self.a,0.,q);tan=S[:,1:3];normal=np.cross(tan[:,0],tan[:,1])
        normal/=np.linalg.norm(normal,axis=1)[:,None]
        II=np.einsum('nd,nid->ni',normal,S[:,3:])
        self.Kg=(II[:,0]*II[:,2]-II[:,1]**2)/np.linalg.det(tan@tan.swapaxes(1,2))
        self.refside=len(self.face)

    def fit(self,rho,temporal,iterations,tau):
        X=self.base.copy();K=self.K;free=self.free
        # Ignore boundary rows of the discrete Laplacian; the open triangulated annulus has a boundary conormal there.
        im=np.zeros(self.n);im[free]=1/self.mass[free]
        H=(K+rho*K.T@diags(im)@K).tocsc()
        upper=np.flatnonzero(self.u==1.);lower=np.flatnonzero(self.u==4.)
        rid=np.r_[free,upper];cid=np.r_[np.arange(len(free)),np.full(len(upper),len(free),int)]
        P=coo_matrix((np.ones(len(rid)),(rid,cid)),shape=(self.n,len(free)+1)).tocsc()
        freeH=(P.T@H@P).tocsc();reduced_mass=np.r_[self.mass[free],sum(self.mass[upper])+np.pi]
        Mf=diags(reduced_mass).tocsc()
        nt=len(self.beta);dt=2*np.pi/nt
        solvers=[splu(freeH+(4*temporal*np.sin(np.pi*j/(2*nt))**2/dt**2+2e-8)*Mf)
                 for j in range(1,nt)]
        if nt%2:raise ValueError('the exact half turn requires an even number of times')
        mid=nt//2-1
        point=np.zeros((nt-1,len(free)+1));point[mid,-1]=1.
        rhs_point=dst(point,type=1,axis=0,norm='ortho')
        response=idst(np.array([lu.solve(v) for lu,v in zip(solvers,rhs_point)]),type=1,axis=0,norm='ortho')
        if response[mid,-1]<=0:raise ValueError('nonpositive hard half-turn Schur pivot')
        mass=self.mass[:,None]
        limits=np.maximum(0.,1/tau+tau*self.Kg)
        report=[]
        for step in range(iterations):
            rhs=[];maxstrain=0.;maxlap=0.;maxball=0.
            for j,beta in enumerate(self.beta[1:],start=1):
                Y=X[j];G=(self.D@Y).reshape(-1,2,3).swapaxes(1,2)
                sig=np.linalg.svd(G,compute_uv=False)
                maxstrain=max(maxstrain,float(np.max(abs(sig*sig-1))))
                T=rotation(G).swapaxes(1,2).reshape(-1,3)
                curvature=(K@Y)*im[:,None]
                norm=np.linalg.norm(curvature,axis=1);maxlap=max(maxlap,float(np.max(norm[free]/np.maximum(limits[free],1e-9))))
                target=curvature*np.minimum(1.,limits/np.maximum(norm,1e-15))[:,None]
                forcing=self.WD@T+rho*(K.T@target)-H@self.base[j]
                if self.cfg['contact_weight']>0:
                    # Repel endangered vertex pairs with their actual oriented normals, in both orders and signs.
                    va,vb,vc=self.face.T
                    cross=np.cross(Y[vb]-Y[va],Y[vc]-Y[va])
                    no=np.zeros_like(Y)
                    for ids in (va,vb,vc):np.add.at(no,ids,cross)
                    no/=np.maximum(np.linalg.norm(no,axis=1),1e-15)[:,None]
                    tree=cKDTree(Y);idx=np.arange(self.n)
                    delta=np.zeros_like(Y);num=np.zeros(self.n)
                    for sign in (-1.,1.):
                        offset=Y+sign*tau*no
                        distances,neigh=tree.query(offset,k=2);other=np.where(neigh[:,0]==idx,neigh[:,1],neigh[:,0])
                        v=Y[other]-offset;ell=np.linalg.norm(v,axis=1);debt=np.maximum(0.,tau-ell)
                        maxball=max(maxball,float(max(debt)))
                        use=np.flatnonzero((debt>5e-5)&(ell>1e-10))
                        push=.5*(debt[use]/ell[use])[:,None]*v[use]
                        np.add.at(delta,other[use],push);np.add.at(delta,use,-push)
                        np.add.at(num,other[use],1);np.add.at(num,use,1)
                    forcing+=self.cfg['contact_weight']*mass*delta/np.maximum(1.,num)[:,None]
                rhs.append(P.T@forcing)
            spectral=dst(np.asarray(rhs),type=1,axis=0,norm='ortho')
            answer=np.stack([lu.solve(b) for lu,b in zip(solvers,spectral)])
            update=idst(answer,type=1,axis=0,norm='ortho')
            update-=response[:,:,None]*(update[mid,-1]/response[mid,-1])[None,None,:]
            update[mid,-1]=0.
            proposed=self.base[1:]+np.asarray([P@v for v in update])
            X[1:]=(1-self.cfg['arap_mix'])*X[1:]+self.cfg['arap_mix']*proposed
            report.append(dict(round=step,triangle_gram=maxstrain,relative_mean_vector=maxlap,largest_frozen_normal_penetration=maxball))
        residual=X-self.base
        if (np.max(abs(residual[:,lower]))>1e-12 or np.max(abs(residual[0]))>1e-12 or
            np.max(abs(residual[nt//2,upper]))>1e-12 or np.max(abs(residual[:,upper]-residual[:,upper[:1]]))>1e-12):
            raise ValueError('the hard disks, fixed initial state or prescribed half-turn moved inconsistently')
        return residual.reshape(nt,len(self.y),len(self.p),3),report
