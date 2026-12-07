"""Exact active-branch residuals and rectangular derivatives of actual geometry.

All point and normal loads include the moving hard pieces. Nearest partners,
spectral branches and farthest pairs are held only for a linearization; every
actual trial reconstructs all of them. These finite screens are not a reach proof.
"""
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from physical import setup_form,actual_eigenpairs,form_load,diameter


class CompleteGeometryResidual:
    def __init__(self,W,guide,hardX,hardN,*,radius,diameter_limit=None,
                 outward_sign=1,weights=None):
        W=np.asarray(W,float)
        if W.shape[-2:]!=(6,3):raise ValueError("Need actual physical six-jets")
        if outward_sign not in (-1,1) or radius<=0:raise ValueError("Invalid actual orientation or radius")
        self.shape=W.shape;self.sign=int(outward_sign);self.R=float(radius)
        self.H=np.asarray(hardX,float);self.HN=np.asarray(hardN,float)
        if self.H.shape!=self.HN.shape or self.H.ndim!=2 or self.H.shape[-1]!=3:
            raise ValueError("Moving hard positions and normals must match")
        self.n=int(np.prod(W.shape[:-2]))
        b=np.broadcast_to(guide,W.shape[:-2]).reshape(-1)
        if np.any(b<=0):raise ValueError("A fixed positive tangent scale is required")
        self.scale=np.stack((b*0+1,b*0+1,1/b,b*0+1,1/b,1/(b*b)),1)
        self.X=W.reshape(-1,6,3)*self.scale[:,:,None]
        cross=np.cross(self.X[:,1],self.X[:,2]);self.area=np.linalg.norm(cross,axis=1)
        if np.any(self.area<=1e-14):raise ArithmeticError("Actual free geometry has a singular tangent plane")
        self.N=self.sign*cross/self.area[:,None]
        self.G,self.II=setup_form(self.X,self.N)
        self.k,self.V=actual_eigenpairs(self.X,self.N,self.area,self.II)
        self.pos=np.vstack((self.X[:,0],self.H));self.nor=np.vstack((self.N,self.HN))
        self.weights=dict(focal=4.,pencil=2.,rank=1.,ordinary=4.,opposite=3.,diameter=3.)
        if weights:self.weights.update(weights)
        if any(float(v)<0 for v in self.weights.values()):raise ValueError("Negative residual weight")
        self.blocks=[];self.parts=[];self.records={}
        n=self.n;R=self.R

        def form(V,aG,aH,raw,positive,key,extra_derivative=1.):
            active=raw>0 if positive else raw<0
            fac=np.sqrt(float(self.weights[key])/n)
            value=np.where(active,raw,0.)*fac
            jac=fac*active*np.asarray(extra_derivative)
            self.blocks.append(dict(kind="form",V=V,aG=np.asarray(aG),aH=np.asarray(aH),
                                    jac=jac,size=n))
            self.parts.append(value)
        for j in (0,1):
            kval=self.k[:,j]
            form(self.V[:,:,j],-kval,1.,R*abs(kval)-1,True,"focal",R*np.sign(kval))
        for sign in (-1,1):
            vals,V=np.linalg.eigh(self.G+sign*R*self.II)
            form(V[:,:,0],1.,sign*R,vals[:,0],False,"pencil")
        vals,V=np.linalg.eigh(self.G)
        # This fixed coordinate regularizer is not itself a geometric requirement.
        form(V[:,:,0],1.,0.,vals[:,0]-.040,False,"rank")
        self.records.update(max_abs_k=float(np.max(abs(self.k))),
                            minimum_actual_gram_eigenvalue=float(vals[:,0].min()),
                            minimum_area=float(self.area.min()))
        all_ids=np.arange(len(self.pos));tree=cKDTree(self.pos)

        def pairs(i,j,normal_i,normal_j,raw,K,key,label):
            i=np.asarray(i,int);j=np.asarray(j,int)
            fac=np.sqrt(float(self.weights[key])/max(1,len(i)))
            active=raw>0
            self.blocks.append(dict(kind="pair",i=i,j=j,ni=float(normal_i),nj=float(normal_j),
                                    jac=fac*active,K=K,size=len(i)))
            self.parts.append(fac*np.maximum(raw,0.))
            self.records[label]=float(np.max(raw)) if len(raw) else 0.
        for sign in (-1,1):
            centers=self.pos+sign*R*self.nor
            dist,j=tree.query(centers,k=1)
            delta=centers-self.pos[j]
            raw=(R*R-dist*dist)/(2*R)
            pairs(all_ids,j,sign*R,0.,raw,-delta/R,"ordinary","ordinary_"+str(sign))
        for sign in (-1,1):
            centers=self.pos+sign*R*self.nor
            targets=self.pos-sign*R*self.nor
            dist,j=cKDTree(targets).query(centers,k=1)
            delta=centers-targets[j]
            raw=(4*R*R-dist*dist)/(4*R)
            pairs(all_ids,j,sign*R,-sign*R,raw,-delta/(2*R),"opposite","opposite_"+str(sign))
        if diameter_limit is not None:
            limit=float(diameter_limit)
            for label,points,extra,normal in (
                ("point_D",self.pos,0.,0.),
                ("inside_ball_D",self.pos-R*self.nor,2*R,-R)):
                i,j,dist,delta,unused=diameter(points,extra,limit)
                peak=float(np.max(dist));valid=dist>=peak-2e-12
                self.records[label]=peak+extra
                i=i[valid];j=j[valid];dist=dist[valid];delta=delta[valid]
                pairs(i,j,normal,normal,dist+extra-limit,
                      delta/np.maximum(dist[:,None],1e-14),"diameter",label+"_deficit")
        self._residual=np.concatenate(self.parts)
        self.offset=np.r_[0,np.cumsum([z["size"] for z in self.blocks])]

    def residual(self):
        return self._residual

    def value(self):
        return .5*float(self._residual@self._residual)

    def variations(self,dW,dH=None,dHN=None):
        dW=np.asarray(dW,float)
        if dW.shape!=self.shape:raise ValueError("Actual free variation shape differs")
        dX=dW.reshape(-1,6,3)*self.scale[:,:,None]
        dc=np.cross(dX[:,1],self.X[:,2])+np.cross(self.X[:,1],dX[:,2])
        dN=self.sign*dc/self.area[:,None]
        dN-=self.N*np.sum(self.N*dN,axis=1)[:,None]
        if dH is None:dH=np.zeros_like(self.H)
        if dHN is None:dHN=np.zeros_like(self.HN)
        dP=np.vstack((dX[:,0],np.asarray(dH,float)))
        dNN=np.vstack((dN,np.asarray(dHN,float)))
        T=self.X[:,1:3];dT=dX[:,1:3]
        dG=dT@np.swapaxes(T,-1,-2)+T@np.swapaxes(dT,-1,-2)
        h=np.sum(dX[:,3:]*self.N[:,None,:]+self.X[:,3:]*dN[:,None,:],axis=-1)
        dII=np.zeros_like(dG)
        dII[:,0,0]=h[:,0];dII[:,0,1]=dII[:,1,0]=h[:,1];dII[:,1,1]=h[:,2]
        return dG,dII,dP,dNN

    def jvp(self,dW,dH=None,dHN=None):
        dG,dII,dP,dN=self.variations(dW,dH,dHN)
        out=[]
        for z in self.blocks:
            if z["kind"]=="form":
                V=z["V"]
                a=np.einsum("ni,nij,nj->n",V,dG,V)
                h=np.einsum("ni,nij,nj->n",V,dII,V)
                out.append(z["jac"]*(z["aG"]*a+z["aH"]*h))
            else:
                i=z["i"];j=z["j"]
                delta=dP[i]+z["ni"]*dN[i]-dP[j]-z["nj"]*dN[j]
                out.append(z["jac"]*np.sum(z["K"]*delta,axis=1))
        return np.concatenate(out)

    def vjp(self,load):
        load=np.asarray(load,float).ravel()
        if load.shape!=self._residual.shape:raise ValueError("Geometric residual load shape differs")
        L=np.zeros_like(self.X);LN=np.zeros_like(self.N)
        LP=np.zeros_like(self.pos);LG=np.zeros_like(self.nor)
        for k,z in enumerate(self.blocks):
            du=load[self.offset[k]:self.offset[k+1]]*z["jac"]
            if z["kind"]=="form":
                form_load(self.X,self.N,z["V"],du,z["aG"],z["aH"],L,LN)
            else:
                g=du[:,None]*z["K"]
                np.add.at(LP,z["i"],g);np.add.at(LP,z["j"],-g)
                np.add.at(LG,z["i"],z["ni"]*g);np.add.at(LG,z["j"],-z["nj"]*g)
        L[:,0]+=LP[:self.n];LN+=LG[:self.n]
        normal=self.sign*(LN-self.N*np.sum(LN*self.N,axis=1)[:,None])/self.area[:,None]
        L[:,1]+=np.cross(self.X[:,2],normal)
        L[:,2]+=np.cross(normal,self.X[:,1])
        return (L*self.scale[:,:,None]).reshape(self.shape),LP[self.n:].copy(),LG[self.n:].copy()

    def diagnostics(self):
        return dict(objective=self.value(),**self.records,
                    scope="Actual finite full-field constraints with their current active partners; not a global continuous reach certificate.")


class ActualTemporalChordResidual:
    def __init__(self,X,*,radius,weight=1.,metric_tolerance=1e-6):
        X=np.asarray(X,float)
        if X.ndim!=3 or X.shape[-1]!=3:raise ValueError("Need actual times and identical material positions")
        self.X=X;self.r=float(radius);nt,n,_=X.shape
        if self.r<=0 or nt<2 or n<2 or weight<0 or not 0<=metric_tolerance<1:
            raise ValueError("Invalid material chord residual parameters")
        rho=np.sqrt((1-metric_tolerance)/(1+metric_tolerance))
        lo=np.full((n,n),np.inf);hi=np.full((n,n),-np.inf)
        tlo=np.zeros((n,n),int);thi=np.zeros((n,n),int)
        for t in range(nt):
            ds=cdist(X[t],X[t]);lower=ds<lo;upper=ds>hi
            lo[lower]=ds[lower];tlo[lower]=t;hi[upper]=ds[upper];thi[upper]=t
        phase=np.minimum(rho*hi,np.pi*self.r)/(2*self.r)
        required=2*self.r*np.sin(phase)
        gap=required-lo;np.fill_diagonal(gap,0.)
        i=np.arange(n);j=np.argmax(np.maximum(gap,0.),axis=1)
        self.i=i;self.j=j;self.low=tlo[i,j];self.high=thi[i,j]
        raw=gap[i,j];self.active=raw>0;self.factor=np.sqrt(float(weight)/n)
        self._residual=self.factor*np.maximum(raw,0.)
        d0=X[self.low,i]-X[self.low,j];d1=X[self.high,i]-X[self.high,j]
        self.low_direction=-d0/np.maximum(lo[i,j,None],1e-15)
        slope=np.where(rho*hi[i,j]<np.pi*self.r,rho*np.cos(phase[i,j]),0.)
        self.high_direction=slope[:,None]*d1/np.maximum(hi[i,j,None],1e-15)
        k=int(np.argmax(raw))
        self.records=dict(maximum_deficit=float(max(0.,raw[k])),active_rows=int(self.active.sum()),
             worst_pair=[int(i[k]),int(j[k])],short_time=int(self.low[k]),long_time=int(self.high[k]),
             short_chord=float(lo[i[k],j[k]]),long_chord=float(hi[i[k],j[k]]),
             scope="A necessary finite same-material reach screen across actual times; no global circle-action assumption.")

    def residual(self):
        return self._residual

    def value(self):
        return .5*float(self._residual@self._residual)

    def jvp(self,dX):
        dX=np.asarray(dX,float)
        if dX.shape!=self.X.shape:raise ValueError("Actual material variation shape differs")
        a=dX[self.low,self.i]-dX[self.low,self.j]
        b=dX[self.high,self.i]-dX[self.high,self.j]
        return self.factor*self.active*np.sum(a*self.low_direction+b*self.high_direction,axis=1)

    def vjp(self,load):
        load=np.asarray(load,float).ravel()
        if load.shape!=self._residual.shape:raise ValueError("Material chord load shape differs")
        mult=load*self.factor*self.active
        out=np.zeros_like(self.X)
        g0=mult[:,None]*self.low_direction;g1=mult[:,None]*self.high_direction
        np.add.at(out,(self.low,self.i),g0);np.add.at(out,(self.low,self.j),-g0)
        np.add.at(out,(self.high,self.i),g1);np.add.at(out,(self.high,self.j),-g1)
        return out

    def diagnostics(self):
        return dict(objective=self.value(),**self.records)
