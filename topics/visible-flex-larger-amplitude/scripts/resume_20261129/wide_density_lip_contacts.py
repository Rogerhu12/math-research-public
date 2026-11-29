"""Full second-form margins and all geometrically relevant sampled contacts inside the R854 radius."""
import numpy as np
from scipy.spatial import cKDTree
import ruled_closed_lip_system as geometry


class Shape:
    def __init__(self,j,cut,weight):
        u,v=j[...,1,:],j[...,2,:]
        f=geometry.dot(u,v);area=np.linalg.norm(np.cross(u,v),axis=-1)
        if np.min(area)<1e-10:raise ArithmeticError("degenerate fitted area in full second form")
        n=np.cross(u,v)/area[...,None];w=area
        x=j[...,3,:];y=j[...,4,:]-f[...,None]*x
        z=j[...,5,:]-2*f[...,None]*j[...,4,:]+f[...,None]**2*x
        a=geometry.dot(n,x);b=geometry.dot(n,y)/w;c=geometry.dot(n,z)/w**2
        U=a/cut;V=b/cut;W=c/cut
        vals=[];coefs=[]
        for sign in (-1.,1.):
            raw=V**2-(1+sign*U)*(1+sign*W)
            plus=np.maximum(raw,0.);factor=weight*(raw>0)/(2*cut*np.sqrt(1+plus))
            vals.append(weight*plus/(1+np.sqrt(1+plus)))
            coefs.append(np.stack((-sign*(1+sign*W),2*V,-sign*(1+sign*U)),axis=-1)*factor[...,None])
        for value,index in ((U,0),(W,2)):
            vals.append(weight*np.maximum(abs(value)-1.,0.))
            cc=np.zeros(value.shape+(3,));cc[...,index]=weight*np.sign(value)*(abs(value)>1)/cut;coefs.append(cc)
        self.r=np.stack(vals,axis=-1)
        self.v=[]
        for i in range(3):
            aa,bb,cc=np.eye(3)[i]
            hn=aa*x+bb*y/w[...,None]+cc*z/w[...,None]**2
            hn=(hn-n*geometry.dot(hn,n)[...,None])/area[...,None]
            fw=-bb*b/w-2*cc*c/w
            ff=-bb*a/w-2*cc*b/w-f*fw/w
            g=np.zeros_like(j)
            g[...,1,:]=np.cross(v,hn)+ff[...,None]*v
            g[...,2,:]=np.cross(hn,u)+ff[...,None]*u+(fw/w)[...,None]*v
            g[...,3,:]=(aa-bb*f/w+cc*f*f/w**2)[...,None]*n
            g[...,4,:]=(bb/w-2*cc*f/w**2)[...,None]*n
            g[...,5,:]=(cc/w**2)[...,None]*n
            self.v.append(g)
        self.C=np.stack(coefs,axis=-2)
        self.facts=dict(maximum_transverse_normal_curvature=float(np.max(abs(a))),
            maximum_orthonormal_mixed_normal_curvature=float(np.max(abs(b))),
            maximum_longitudinal_normal_curvature=float(np.max(abs(c))),
            largest_positive_and_negative_determinant_deficits=[float(np.max(np.maximum(V**2-(1+sg*U)*(1+sg*W),0))) for sg in (-1.,1.)])

    def mat(self,j):
        h=np.stack([np.sum(g*j,axis=(-2,-1)) for g in self.v],axis=-1)
        return np.einsum("...ki,...i->...k",self.C,h,optimize=True)

    def adj(self,y):
        h=np.einsum("...ki,...k->...i",self.C,y,optimize=True)
        return sum(h[...,i,None,None]*g for i,g in enumerate(self.v))


class Local:
    def __init__(self,j,b,sp,scale,guide,old,late,extra):
        self.local=geometry.Local(j,b,sp,scale,guide,old,late)
        self.shape=Shape(j,sp["inverse_radius"],scale*extra)
        self.r=np.concatenate((self.local.r,self.shape.r),axis=-1)

    def jvp(self,j,b):
        return np.concatenate((self.local.jvp(j,b),self.shape.mat(j)),axis=-1)

    def vjp(self,y):
        k=self.local.r.shape[-1];j,b=self.local.vjp(y[...,:k])
        return j+self.shape.adj(y[...,k:]),b


class Nearby:
    def __init__(self,js,cut,weight,tau,q,v,phase,coordinates=None):
        pts=np.concatenate([j.reshape(-1,6,3) for j in js])
        x=pts[:,0,:];N=len(x)
        ns=[j.shape[0] for j in js]
        self.piece=piece=np.repeat([1,3,0,2],[len(q)*n for n in ns])
        self.psi=psi=np.tile(q,sum(ns));lng=np.tile(tau,sum(ns))
        rc=np.linspace(.02,.98,ns[2])
        self.coord=coord=np.repeat(np.r_[v,v,1+rc,2-rc] if coordinates is None else np.concatenate(coordinates),len(q))
        core=(piece%2==0);tree=cKDTree(x)
        _,area,n,*_=geometry.quantities(pts)
        self.n=N;self.cats=4
        self.i=np.repeat(np.arange(N),self.cats)
        self.j=self.i.copy();inv=np.zeros(len(self.i));counts=np.zeros(self.cats,dtype=np.int64)
        for off in range(0,N,128):
            stop=min(N,off+128);near=tree.query_ball_point(x[off:stop],2/cut+1e-10)
            a=np.repeat(np.arange(off,stop),[len(k) for k in near])
            b=np.concatenate(near).astype(int,copy=False)
            al=piece[a];bl=piece[b];ca=core[a];cb=core[b]
            same=(al==bl)&(~ca)
            lip=np.where(ca,bl,al);core_s=np.where(ca,coord[a],coord[b])
            cross=(ca!=cb)&(((lip==1)&(core_s>1.43))|((lip==3)&(core_s<1.60)))
            angle=abs((lng[a]-lng[b]+np.pi)%(2*np.pi)-np.pi)
            limit=np.where(same,np.where(lip==1,.51,.90),np.where(lip==1,.42,.61))
            ok=(a!=b)&(same|cross)&(angle<limit)
            a=a[ok];b=b[ok];angle=angle[ok];same=same[ok]
            d=x[b]-x[a];d2=np.einsum("ij,ij->i",d,d)
            good=d2>1e-14
            a=a[good];b=b[good];angle=angle[good];same=same[good];d=d[good];d2=d2[good]
            if not len(a):continue
            # Four candidates per actual source point, split near and
            # intermediate angle, so adjacent local samples cannot replace a
            # different real contact with a core or a more distant meridian.
            cat=2*(~same).astype(int)+(angle>.12).astype(int)
            counts+=np.bincount(cat,minlength=4)
            ids=self.cats*a+cat;value=2*abs(geometry.dot(n[a],d))/d2
            order=np.lexsort((-value,ids));unique=np.r_[True,np.diff(ids[order])!=0]
            take=order[unique];target=ids[take]
            self.j[target]=b[take];inv[target]=value[take]
        i=self.i;j=self.j;dd=x[j]-x[i];rr=np.maximum(geometry.dot(dd,dd),1e-17)
        signed=geometry.dot(n[i],dd);fac=(weight*np.sign(signed)*(inv>cut)/cut)[:,None]
        self.dp=fac*(2*n[i]/rr[:,None]-4*(signed/rr**2)[:,None]*dd)
        ng=2*fac*dd/rr[:,None];nu=(ng-n[i]*geometry.dot(n[i],ng)[:,None])/area[i,None]
        self.dx=np.cross(pts[i,2],nu);self.dq=np.cross(nu,pts[i,1])
        self.r=weight*np.maximum(inv/cut-1,0)
        self.maximum=float(inv.max());self.facts=[]
        for k,name in enumerate(("same_lip_near","same_lip_intermediate","incident_core_lip_near","incident_core_lip_intermediate")):
            row=int(np.argmax(inv[k::4]))*4+k;i0=i[row];j0=j[row]
            self.facts.append(dict(group=name,evaluated_ordered_pairs=int(counts[k]),
                maximum_inverse_normal_chord=float(inv[row]),alpha=float(phase),
                anchor=[int(piece[i0]),float(coord[i0]),float(psi[i0])],
                other=[int(piece[j0]),float(coord[j0]),float(psi[j0])] if counts[k] and inv[row]>0 else None))

    def forward(self,j):
        return geometry.dot(self.dp,j[self.j,0]-j[self.i,0])+geometry.dot(self.dx,j[self.i,1])+geometry.dot(self.dq,j[self.i,2])

    def transpose(self,a):
        out=np.zeros((self.n,6,3));p=a[:,None]*self.dp
        np.add.at(out[:,0],self.j,p);np.add.at(out[:,0],self.i,-p)
        np.add.at(out[:,1],self.i,a[:,None]*self.dx);np.add.at(out[:,2],self.i,a[:,None]*self.dq)
        return out


class Chords:
    def __init__(self,js,cut,scale,extra,tau,q,v,t):
        self.original=geometry.Chords(js,cut,scale)
        self.extra=Nearby(js,cut,extra,tau,q,v,t)
        self.r=np.r_[self.original.r,self.extra.r]
        self.size=len(self.r);self.maximum=max(self.original.maximum,self.extra.maximum)

    def forward(self,j):
        return np.r_[self.original.forward(j),self.extra.forward(j)]

    def transpose(self,y):
        n=self.original.size
        return self.original.transpose(y[:n])+self.extra.transpose(y[n:])
