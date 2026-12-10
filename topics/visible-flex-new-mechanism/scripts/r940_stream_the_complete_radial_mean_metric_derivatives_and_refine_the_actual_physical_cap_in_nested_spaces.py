"""Selected complete metric derivatives and nested physical fields for cap refinement.

Only the derivative storage is reduced. Each radial comparison matrix remains
the mean of the complete angular Gram matrix, and its full directional variation
is included. Numerical knot insertion preserves the prior spline algebraically
before rounding; every transferred physical field still needs its own repricing.
"""
import numpy as np
import r940_recover_the_whole_spectral_chiral_cap_by_pole_regular_cartesian_minimax as parent

PI=np.pi


class ChannelRows:
    def __init__(self,jacobian,channel):
        self.jacobian=jacobian;self.channel=channel

    def __getitem__(self,indices):
        return self.jacobian.selected(self.channel,np.asarray(indices,dtype=int))


class CompleteMetricRows:
    def __init__(self,prepared,U,V,lam,W,Q):
        self.prepared=prepared;self.U=U;self.V=V;self.lam=lam
        self.eigenvectors=W.swapaxes(1,2)@Q
        self.means={}

    def __iter__(self):
        return iter((ChannelRows(self,0),ChannelRows(self,1)))

    def mean_derivatives(self,ring):
        if ring not in self.means:
            obj=self.prepared
            nu=obj.shape[1];ids=np.arange(ring*nu,(ring+1)*nu)
            q=obj.q[ids];B=obj.directions.basis(q[:,0],q[:,1])
            t0=B[1]/obj.sc[ids,0,None];t1=B[2]/obj.sc[ids,1,None]
            u=self.U[ids][:,obj.axes];v=self.V[ids][:,obj.axes]
            a=2*u*t0;b=u*t1+v*t0;c=2*v*t1
            self.means[ring]=(a.mean(axis=0),b.mean(axis=0),c.mean(axis=0))
        return self.means[ring]

    def selected(self,channel,indices):
        obj=self.prepared;nu=obj.shape[1]
        indices=np.asarray(indices,dtype=int).ravel()
        result=np.empty((len(indices),len(obj.axes)))
        sign=-1. if channel==0 else 1.
        for ring in np.unique(indices//nu):
            positions=np.flatnonzero(indices//nu==ring)
            ids=indices[positions];q=obj.q[ids]
            B=obj.directions.basis(q[:,0],q[:,1])
            t0=B[1]/obj.sc[ids,0,None];t1=B[2]/obj.sc[ids,1,None]
            u=self.U[ids][:,obj.axes];v=self.V[ids][:,obj.axes]
            a=2*u*t0;b=u*t1+v*t0;c=2*v*t1
            am,bm,cm=self.mean_derivatives(int(ring))
            p=self.eigenvectors[ids,0,channel,None]
            qv=self.eigenvectors[ids,1,channel,None]
            lam=self.lam[ids,channel,None]
            result[positions]=sign*(p*p*(a-lam*am)+2*p*qv*(b-lam*bm)+qv*qv*(c-lam*cm))
        return result

    def __matmul__(self,direction):
        obj=self.prepared
        change=obj.change(np.asarray(direction))
        du=change[1]/obj.sc[:,0,None];dv=change[2]/obj.sc[:,1,None]
        a=2*np.sum(self.U*du,axis=1)
        b=np.sum(self.U*dv+self.V*du,axis=1)
        c=2*np.sum(self.V*dv,axis=1)
        nr,nu=obj.shape
        mean=lambda v:np.repeat(v.reshape(nr,nu).mean(axis=1),nu)
        am,bm,cm=mean(a),mean(b),mean(c)
        result=[]
        for channel,sign in ((0,-1.),(1,1.)):
            p=self.eigenvectors[:,0,channel];q=self.eigenvectors[:,1,channel]
            lam=self.lam[:,channel]
            result.append(sign*(p*p*(a-lam*am)+2*p*q*(b-lam*bm)+q*q*(c-lam*cm)))
        return np.stack(result)


class Prepared:
    """Stream physical basis batches; material-gradient requests select true rows."""
    def __init__(self,seed,directions,shape,offset):
        self.seed=seed;self.directions=directions;self.shape=tuple(shape)
        self.axes=directions.axes
        nr,nu=shape
        t=(np.arange(nr)+offset[0])*PI/(2*nr)
        u=(np.arange(nu)+offset[1])*2*PI/nu
        self.q=np.column_stack((np.repeat(t,nu),np.tile(u,nr)))
        self.base=seed.jets(self.q[:,0],self.q[:,1])
        self.ids=[np.flatnonzero(self.axes==i) for i in range(3)]
        E=np.sum(self.base[1]**2,axis=1).reshape(nr,nu).mean(axis=1)
        G=np.sum(self.base[2]**2,axis=1).reshape(nr,nu).mean(axis=1)
        self.sc=np.repeat(np.sqrt(np.column_stack((E,G))),nu,axis=0)
        self.factor=np.stack((np.ones(len(self.q)),self.sc[:,0],self.sc[:,1],
                             self.sc[:,0]**2,self.sc.prod(axis=1),self.sc[:,1]**2))

    def change(self,z,indices=None):
        ids=np.arange(len(self.q)) if indices is None else np.asarray(indices,dtype=int)
        F=np.zeros((6,len(ids),3))
        for begin in range(0,len(ids),400):
            ix=ids[begin:begin+400];q=self.q[ix]
            B=self.directions.basis(q[:,0],q[:,1])
            for axis,columns in enumerate(self.ids):
                F[:,begin:begin+len(ix),axis]=B[:,:,columns]@z[columns]
        return F

    def state(self,z,indices=None):
        if indices is None:return self.base+self.change(z)
        return self.base[:,indices]+self.change(z,indices)

    def metric(self,z,deriv=False):
        F=self.state(z);U=F[1]/self.sc[:,0,None];V=F[2]/self.sc[:,1,None]
        frame=np.stack((U,V),axis=2)
        G=np.einsum("nhi,nhj->nij",frame,frame)
        nr,nu=self.shape;H=G.reshape(nr,nu,2,2).mean(axis=1)
        W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),nu,axis=0)
        lam,Q=np.linalg.eigh(W@G@W.swapaxes(1,2))
        values=np.stack((1-lam[:,0],lam[:,1]-1))
        summary={"peak":float(values.max()),"rms":float(np.sqrt(np.mean((lam-1)**2))),
                 "spectrum":[float(lam.min()),float(lam.max())],
                 "comparison_positive":float(np.linalg.eigvalsh(H).min())}
        jac=CompleteMetricRows(self,U,V,lam,W,Q) if deriv else None
        return values,jac,summary

    def geo(self,z,cfg,indices=None):
        if indices is None:
            F=self.state(z)/self.factor[:,:,None]
            return parent.constraints(F,None,cfg)[0]
        indices=np.asarray(indices,dtype=int);q=self.q[indices]
        B=self.directions.basis(q[:,0],q[:,1])
        F=self.base[:,indices].copy();C=np.zeros((6,len(indices),3,len(z)))
        fac=self.factor[:,indices]
        for axis,columns in enumerate(self.ids):
            F[:,:,axis]+=B[:,:,columns]@z[columns]
            part=C[:,:,axis,:];part[:,:,columns]=B[:,:,columns]/fac[:,:,None]
        F/=fac[:,:,None]
        return parent.constraints(F,C,cfg)

    def summary(self,z,cfg):
        metric=self.metric(z)[2];v=self.geo(z,cfg)
        q=self.q[int(v[:2].max(axis=0).argmax())]
        return {"metric":metric,"focal":float(v[:2].max()+cfg["focal_goal"]),
                "support":float(cfg["support_floor"]-v[2].max()/6),
                "D":float(cfg["diameter_ceiling"]+v[3].max()/3),
                "scaled_area":float(cfg["area_floor"]-v[4].max()/2),
                "physical_violation":float(v.max()),"worst_focal_y_u":[float(np.cos(q[0])),float(q[1])]}


def insert_knot(knots,coefficients,degree,x):
    """Boehm insertion for all vector columns at once."""
    knots=np.asarray(knots);coefficients=np.asarray(coefficients)
    p=degree;k=int(np.searchsorted(knots,x,side="right")-1)
    multiplicity=int(np.count_nonzero(knots==x))
    if multiplicity>p:raise ValueError("the requested knot is already fully repeated")
    Q=np.empty((len(coefficients)+1,)+coefficients.shape[1:],dtype=coefficients.dtype)
    Q[:k-p+1]=coefficients[:k-p+1]
    Q[k-multiplicity+1:]=coefficients[k-multiplicity:]
    for i in range(k-p+1,k-multiplicity+1):
        alpha=(x-knots[i])/(knots[i+p]-knots[i])
        Q[i]=alpha*coefficients[i]+(1-alpha)*coefficients[i-1]
    return np.insert(knots,k+1,x),Q


def nested_refinement(old,z,new_radial_count,new_frequency):
    if new_frequency<old.frequency:raise ValueError("this is an extension, not a projection")
    new=parent.Directions(old.b,new_radial_count,new_frequency,old.degree)
    oldknots=old.spline.t.copy();target=new.spline.t
    if not all(x in target for x in oldknots):raise ValueError("radial knots must be nested")
    co=np.zeros((old.n,len(old.keys)))
    co[:old.free]=np.asarray(z).reshape(len(old.keys),old.free).T
    for x in np.unique(target):
        missing=int(np.count_nonzero(target==x)-np.count_nonzero(oldknots==x))
        if missing<0:raise ValueError("knot multiplicity decreased")
        for repeat in range(missing):oldknots,co=insert_knot(oldknots,co,old.degree,x)
    if not np.array_equal(oldknots,target):raise ArithmeticError("nested knot identity failed")
    if np.max(abs(co[-3:]))!=0:raise ArithmeticError("the protected complete two-jet was lost")
    out=np.zeros((len(new.keys),new.free));where={key:i for i,key in enumerate(new.keys)}
    for i,key in enumerate(old.keys):out[where[key]]=co[:new.free,i]
    return new,out.ravel()


def actual_refinement_gate(old,z,new,extended):
    # Independent interior, both endpoints and explicit old/new radial knots.
    samples=np.arange(701)
    t=(samples+.371)*np.arccos(old.b)/len(samples)
    u=np.mod(samples*.731+.129,2*PI)
    breaks=np.unique(np.r_[old.spline.t,new.spline.t])
    angles=np.arcsin(np.sqrt(old.sb*np.clip(breaks,0,1)))
    t=np.r_[t,angles,np.maximum(0,angles-1.e-7),np.minimum(PI/2,angles+1.e-7)]
    u=np.r_[u,np.mod(np.arange(len(t)-len(u))*.291+.71,2*PI)]
    out=[]
    for directions,coefficients in ((old,z),(new,extended)):
        B=directions.basis(t,u);F=np.zeros((6,len(t),3))
        for axis in range(3):
            ids=np.flatnonzero(directions.axes==axis)
            F[:,:,axis]=B[:,:,ids]@coefficients[ids]
        out.append(F)
    errors=np.max(abs(out[0]-out[1]),axis=(1,2))
    if max(errors)>2.e-8:raise ArithmeticError(("actual nested position two-jet mismatch",errors.tolist()))
    return {"old_directions":len(z),"new_directions":len(extended),
            "six_jet_maximum_differences":errors.tolist(),
            "scope":"literal finite-field rounding check; no transfer of metric or tube certificates"}
