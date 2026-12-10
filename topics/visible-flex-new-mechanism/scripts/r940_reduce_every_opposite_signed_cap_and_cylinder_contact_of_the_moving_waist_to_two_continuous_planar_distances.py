"""Reduce all cross contacts between a spatial cap and its complete convex cylindrical waist to signed planar distance."""
import numpy as np

def planar_tube_bracket(points,vertices,normals,dpoints,dvertices,dnormals):
    """Interior/exterior signed planar distance. Both bounds include every angle of the true convex waist.
    
    Normals support the true region at vertices, given in counterclockwise order.
    Arithmetic in this routine is numerical. The inequalities themselves require exact or enclosed inputs.
    Each derivative follows the selected face and is a one-sided active row at multiple contacts.
    """
    edge=np.roll(vertices,-1,axis=0)-vertices
    length2=np.sum(edge*edge,axis=1)
    if not np.all(length2>0):raise ValueError('repeated planar waist vertex')
    outer=np.stack((edge[:,1],-edge[:,0]),axis=1)/np.sqrt(length2)[:,None]
    if np.any(edge[:,0]*np.roll(edge[:,1],-1)-edge[:,1]*np.roll(edge[:,0],-1)<=0.):
        raise ValueError('the samples are not a strictly convex counterclockwise polygon')
    idx=np.arange(len(points))
    out=[]
    for start in range(0,len(points),256):
        end=min(start+256,len(points));p=points[start:end];dp=dpoints[start:end];i=idx[:len(p)]
        d=p[:,None,:]-vertices[None,:,:]
        planes=np.einsum('nvd,vd->nv',d,normals)
        k=np.argmax(planes,axis=1)
        lo=planes[i,k]
        dlo=np.einsum('nd,ndk->nk',normals[k],dp-dvertices[k])+np.einsum('nd,ndk->nk',d[i,k],dnormals[k])
        ed=np.einsum('nvd,vd->nv',d,edge);a=np.clip(ed/length2,0.,1.)
        resid=d-a[:,:,None]*edge;dist2=np.einsum('nvd,nvd->nv',resid,resid)
        j=np.argmin(dist2,axis=1)
        signed_out=np.max(np.einsum('nvd,vd->nv',d,outer),axis=1)>=0.
        distance=np.sqrt(dist2[i,j]);hi=np.where(signed_out,distance,-distance)
        n=np.where((distance>1e-13)[:,None],resid[i,j]*np.where(signed_out,1.,-1.)[:,None]/np.maximum(distance[:,None],1e-200),outer[j])
        alpha=a[i,j]
        dfoot=dvertices[j]+alpha[:,None,None]*(dvertices[(j+1)%len(vertices)]-dvertices[j])
        dhi=np.einsum('nd,ndk->nk',n,dp-dfoot)
        if np.max(lo-hi,initial=-np.inf)>2e-9:raise ArithmeticError('the proposed planar supports do not enclose their inscribed polygon')
        out.append((lo,hi,dlo,dhi,k,j))
    return tuple(np.concatenate(x,axis=0) for x in zip(*out))

class WaistContacts:
    def __init__(self,V,t,columns,sigma,grid,tensor,r):
        self.r=r;self.tensor=tensor
        u=np.arange(grid)/grid;y=np.zeros_like(u)
        z=V.any(t,np.c_[y,u]).z
        if columns:
            D=np.stack([f.delta(t,y,u,sigma) for f in columns],axis=-1)
        else:D=np.zeros((*z.shape,0))
        self.vertices=z[:,0,:2];H=z[:,0,2]
        if np.ptp(H)>2e-9 or min(H)<-2e-9:raise ValueError('the required symmetric cylindrical seam is absent')
        self.H=float(np.mean(H))
        if np.max(abs(D[:,0,2,:]),initial=0.)>2e-10:raise ValueError('this derivative changes the cylinder height')
        vel=z[:,2,:2];dvel=D[:,2,:2]
        speed=np.linalg.norm(vel,axis=1);unit=vel/speed[:,None]
        dunit=(dvel-unit[:,:,None]*np.einsum('ni,nik->nk',unit,dvel)[:,None,:])/speed[:,None,None]
        self.normals=unit[:,::-1]*np.array([1.,-1.])
        self.dnormals=dunit[:,::-1,:]*np.array([1.,-1.])[None,:,None]
        self.dvertices=D[:,0,:2]
        # Determine orientation relative to the actual normal convention of the cap's six jets.
        n=tensor(z)[2];side=np.einsum('ni,ni->n',n[:,:2],self.normals)
        if max(abs(n[:,2]))>2e-8 or min(abs(side))<1.-2e-8 or min(side)*max(side)<=0.:raise ValueError('changed seam normal or cap orientation')
        self.sign=1. if side[0]>0 else -1.

    def price(self,z,D):
        G,_,n,_,_=self.tensor(z);n=self.sign*n;T=z[:,1:3];nt=np.einsum('nj,nijk->nik',n,D[:,1:3])
        dn=-np.einsum('nji,nik->njk',T.swapaxes(-1,-2)@np.linalg.inv(G),nt)
        records=[];r=self.r
        for sign in (-1.,1.):
            Y=z[:,0]+sign*r*n;dY=D[:,0]+sign*r*dn
            lo,hi,dlo,dhi,si,pj=planar_tube_bracket(Y[:,:2],self.vertices,self.normals,
                                                       dY[:,:2],self.dvertices,self.dnormals)
            lo=lo+sign*r;hi=hi+sign*r
            # A tolerance only protects the numerical ordering. It never enlarges a reported lower clearance.
            gap=np.where(lo>0.,lo,np.where(hi<0.,hi,0.))
            dgap=np.where((lo>0.)[:,None],dlo,np.where((hi<0.)[:,None],dhi,0.))
            vert=np.maximum(abs(Y[:,2])-self.H,0.)
            dvert=np.where((vert>0.)[:,None],np.sign(Y[:,2,None])*dY[:,2],0.)
            lower=np.hypot(gap,vert);upper=np.hypot(np.maximum(abs(lo),abs(hi)),vert)
            grad=-(gap[:,None]*dgap+vert[:,None]*dvert)/np.maximum(lower[:,None],1e-15)/(2*r)
            records.append((1.-lower/(2*r),1.-upper/(2*r),grad,si,pj))
        return tuple(np.stack(x,axis=0) for x in zip(*records))

def arb_distance(X,points,normals,directions=64):
    """Certified support-distance bracket for one planar point box and arbitrary true rim point/normal boxes.
    
    points[i] and normals[i] enclose a matching supporting pair. Every row is a true point of K.
    The upper test uses any one such point per angular arc; its choice by midpoint has no bearing on validity.
    """
    from flint import arb
    if not len(points) or len(points)!=len(normals) or directions<4:raise ValueError('empty or inconsistent support cover')
    h=arb.pi()/directions;co=1-h.cos();sn=h.sin()
    lowers=[sum((X[k]-v[k])*n[k] for k in (0,1)).lower() for v,n in zip(points,normals)]
    centers=np.array([[float(j.mid()) for j in point] for point in points]);upper=[]
    for k in range(directions):
        ang=2*k*h;nx=ang.cos();ny=ang.sin()
        scores=centers@np.array([float(nx.mid()),float(ny.mid())])
        bounds=[]
        for j in np.argsort(scores)[-min(3,len(scores)):]:
            dx=X[0]-points[j][0];dy=X[1]-points[j][1]
            A=dx*nx+dy*ny;B=dy*nx-dx*ny
            bounds.append((A+max(arb(0),(-A).upper())*co+abs(B)*sn).upper())
        upper.append(min(bounds))
    lo,hi=max(lowers),max(upper)
    if lo>hi:raise ArithmeticError('incompatible support enclosures')
    return lo,hi
