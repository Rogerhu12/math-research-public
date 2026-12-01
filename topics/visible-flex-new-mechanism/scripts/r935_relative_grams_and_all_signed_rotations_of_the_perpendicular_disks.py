"""Three relative Gram rows, full-angle ordered balls and actual curvature on a retained physical mesh."""
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
from r935_a_rounded_convex_sphere_with_two_perpendicular_flat_material_ports import FREE,PORT,R,MARKS,SIGNED_LABEL_BOUND,FREQUENCY


def gram_rows(world,q,reference,nr,np_,off,phases,need):
    u=FREE+(np.pi-2*FREE)*(np.arange(nr)+off)/nr
    extra=np.r_[.701,.722,.741,.751,.758,.768,.779,.795]
    u=np.unique(np.r_[u,extra,np.pi-extra]);pa=2*np.pi*(np.arange(np_)+off)/np_
    ref=q if reference is None else reference
    M=world.new_metric(u,ref);C=np.linalg.cholesky(M);iC=np.linalg.inv(C)
    N=world.cfg['metric_angles'];pg=2*np.pi*np.arange(N)/N
    if need and reference is None:
        a,b=world.raw(*np.meshgrid(u,pg,indexing='ij'))
        targetT=(a+b@q.reshape(world.rank,3)).reshape(len(u),N,6,3)[:,:,1:3]
        targetB=b.reshape(len(u),N,6,world.rank)[:,:,1:3]
    sig=[];rows=[];rms=[];peaks=[];bads=[]
    for phase in phases:
        U,P=np.meshgrid(u,pa+phase,indexing='ij')
        base,phi=world.raw(U,P)
        Y=(base+phi@q.reshape(world.rank,3)).reshape(len(u),np_,6,3)
        T=Y[:,:,1:3];T0=np.einsum('aij,abjc->abic',iC,T)
        vals,W=np.linalg.eigh(T0@T0.swapaxes(-1,-2));err=vals-1
        axis=np.unravel_index(np.argmax(abs(err)),err.shape)
        peaks.append([float(u[axis[0]]),float(pa[axis[1]]),float(phase),float(vals[axis])])
        sig.append(float(np.max(abs(err))));rms.append(np.mean(err**2))
        if not need:continue
        phi=phi.reshape(len(u),np_,6,world.rank)[:,:,1:3]
        selected=[]
        for j in (0,1):
            for sign in (-1,1):
                d=sign*err[:,:,j]
                # Preserve different latitude neighborhoods as well as the global extremes.
                indices=np.arange(len(u));angular=np.argmax(d,axis=1)
                order=np.argsort(d[indices,angular])[::-1][:world.cfg['cut_rows']]
                selected.extend((int(i),int(angular[i]),j,sign) for i in order)
        for i,k,j,sign in selected:
            v=np.linalg.solve(C[i].T,W[i,k,:,j])
            TX=v@T[i,k];dX=v@phi[i,k]
            jac=2*dX[:,None]*TX
            if reference is None:
                Wp=np.einsum('i,bic->bc',v,targetT[i])
                dp=np.einsum('i,bik->bk',v,targetB[i])
                jac-=2*vals[i,k,j]*(dp.T@Wp)/N
            rows.append(('gram',float(sign*err[i,k,j]),sign*jac.ravel()))
    return dict(eta=max(sig),rms=float(np.sqrt(np.mean(rms))),phase_eta=sig,peak_labels=peaks,
                material_gram_sampling='physical raw angle equals label+phase; full angular supremum invariant on this rotational target'),rows


class Mesh:
    def __init__(self,world,nr,np_,off):
        self.world=world
        u=np.pi*(np.arange(nr)+off)/nr
        extra=np.r_[.701,.717,.729,.739,.746,.752,.758,.769,.779,.795]
        u=np.unique(np.r_[u,extra,np.pi-extra,FREE,np.pi-FREE,np.pi/2,np.arcsin(PORT),np.pi-np.arcsin(PORT)])
        p=2*np.pi*(np.arange(np_)+off)/np_
        U,P=np.meshgrid(u,p,indexing='ij')
        # Explicit material poles and actual patch extrema supplement the grid.
        eu=[0.,np.pi,np.pi/2,np.pi/2,np.arcsin(PORT),np.pi-np.arcsin(PORT)]
        ep=[0.,0.,np.pi/2,3*np.pi/2,np.pi,np.pi]
        for x,y,rad,h,ex in MARKS:
            eu.append(np.pi-np.arcsin(np.hypot(x,y)));ep.append(np.arctan2(y,x))
        self.u=np.r_[U.ravel(),eu];self.p=np.r_[P.ravel(),ep]
        ids=np.unique(np.round(np.stack((self.u,np.mod(self.p,2*np.pi)),axis=1),13),axis=0,return_index=True)[1]
        self.u=self.u[np.sort(ids)];self.p=self.p[np.sort(ids)]
        self.moving=self.u<np.pi-FREE
        self.base,self.phi=world.raw(self.u,self.p)
        from r935_a_rounded_convex_sphere_with_two_perpendicular_flat_material_ports import marked_six
        self.base=marked_six(self.base,self.u)
        self.K=world.rank


def rot(v,angle):
    c,s=np.cos(angle),np.sin(angle);x,y,z=np.moveaxis(v,-1,0)
    return np.stack((c*x-s*y,s*x+c*y,z),axis=-1)


def positive_ball_pairs(X,normal,tau,mask,limit):
    trees={};groups={i:np.flatnonzero(mask==i) for i in (False,True)}
    for key,part in groups.items():
        Z=X[part]
        trees[key,False]=cKDTree(Z)
        trees[key,True]=cKDTree(np.c_[np.hypot(Z[:,0],Z[:,1]),Z[:,2]])
    out=[]
    for src,ii in groups.items():
        for target,jj in groups.items():
            cross=src!=target
            for sign in (-1,1):
                C=X[ii]+sign*tau*normal[ii]
                query=np.c_[np.hypot(C[:,0],C[:,1]),C[:,2]] if cross else C
                dist,ids=trees[target,cross].query(query,k=1 if cross else 2)
                if not cross:
                    take=(jj[ids[:,0]]==ii).astype(int)
                    ids=ids[np.arange(len(ii)),take]
                ids=jj[ids];phi=(np.arctan2(C[:,1],C[:,0])-np.arctan2(X[ids,1],X[ids,0])) if cross else np.zeros(len(ii))
                diff=rot(X[ids],phi)-X[ii]
                val=2*sign*tau*np.einsum('ic,ic->i',normal[ii],diff)-np.sum(diff**2,axis=1)
                for k in np.argsort(val)[::-1][:limit]:
                    out.append((float(val[k]),int(ii[k]),int(ids[k]),int(sign),float(phi[k]),bool(cross)))
    return sorted(out,reverse=True)


def readings(mesh,q,need=False):
    Y=mesh.base+mesh.phi@q.reshape(mesh.K,3);X=Y[:,0];T=Y[:,1:3]
    poles=(mesh.u<1e-12)|(mesh.u>np.pi-1e-12);live=~poles
    area=np.cross(T[:,0],T[:,1]);weight=np.linalg.norm(area,axis=1)
    if np.min(weight[live])<1e-9:raise ValueError('degenerate sampled surface')
    N=area/np.maximum(weight,1e-100)[:,None];N[mesh.u<1e-12]=[1,0,0];N[mesh.u>np.pi-1e-12]=[0,0,-1]
    tri=ConvexHull(X).vertices;ds=cdist(X[tri],X[tri],'sqeuclidean')
    m,n=np.unravel_index(np.argmax(ds),ds.shape);i,j=tri[m],tri[n]
    D=float(np.sqrt(ds[m,n]));tau=.1*D
    dD=((mesh.phi[i,0]-mesh.phi[j,0])[:,None]*(X[i]-X[j])/D).ravel()
    h=T@T.swapaxes(-1,-2);h[poles]=np.eye(2);C=np.linalg.cholesky(h);inv=np.linalg.inv(C)
    H=np.einsum('nic,nc->ni',Y[:,3:],N);II=np.empty_like(h)
    II[:,0,0]=H[:,0];II[:,1,0]=II[:,0,1]=H[:,1];II[:,1,1]=H[:,2];II[poles]=0.
    vals,vec=np.linalg.eigh(inv@II@inv.swapaxes(-1,-2));order=np.argsort(np.max(abs(vals),axis=1))[::-1]
    pairs=positive_ball_pairs(X,N,tau,mesh.moving,need and 10 or 1)
    dups=cKDTree(X).query(X,k=2)[0][:,1]
    upper=2*(R+2/FREQUENCY**2+max(z[3] for z in MARKS)+mesh.world.shifts(q))
    def lab(j):return [float(mesh.u[j]),float(mesh.p[j])]
    worst=pairs[0];bad=order[0]
    out=dict(D=D,D_upper=float(upper),diameter_labels=[lab(i),lab(j)],k_tau=float(np.max(abs(vals))*tau),
             curvature_label=lab(bad),signed_curvatures=vals[bad].tolist(),ball_squared_min=-worst[0],
             ball_pair=[lab(worst[1]),lab(worst[2]),worst[3],worst[4],worst[5]],
             signed_curvature_minimum=float(np.min(vals.prod(axis=1))),
             rigid_material_lower=SIGNED_LABEL_BOUND,
             material_over_D_interval=[float(SIGNED_LABEL_BOUND/upper),float(SIGNED_LABEL_BOUND/D)],
             sampled_duplicate_labels=int(np.count_nonzero(dups<1e-12)),
             open_ports_unchanged=True,whole_reach_certified_for_this_control=bool(np.max(abs(q))==0))
    rows=[]
    if not need:return out,rows
    for k in order[:mesh.world.cfg['cut_rows']]:
        j0=int(np.argmax(abs(vals[k])));kap=vals[k,j0]
        v=np.linalg.solve(C[k].T,vec[k,:,j0]);coef=np.array((v[0]**2,2*v[0]*v[1],v[1]**2))
        Hv=coef@Y[k,3:];tv=v@T[k];l=np.linalg.solve(h[k],T[k]@Hv)
        hcol=coef@mesh.phi[k,3:]-l@mesh.phi[k,1:3]
        dkap=hcol[:,None]*N[k]-2*kap*(v@mesh.phi[k,1:3])[:,None]*tv
        rows.append(('curvature',abs(kap)*tau-1,tau*np.sign(kap)*dkap.ravel()+.1*abs(kap)*dD))
    for val,i,j,sign,a,cross in pairs[:2*mesh.world.cfg['cut_rows']]:
        d=rot(X[j:j+1],np.array([a]))[0]-X[i]
        hW=np.linalg.solve(h[i],T[i]@d)
        dN=-(hW@mesh.phi[i,1:3])[:,None]*N[i]
        vec=2*sign*tau*N[i]-2*d
        # Pull the derivative of the rotated target into its physical frame.
        pos=mesh.phi[j,0,:,None]*rot(vec,-a)-mesh.phi[i,0,:,None]*vec
        raw=(pos+2*sign*tau*dN).ravel()+.2*sign*(N[i]@d)*dD
        rows.append(('ball',val/tau**2,raw/tau**2-2*val*.1*dD/tau**3))
    return out,rows
