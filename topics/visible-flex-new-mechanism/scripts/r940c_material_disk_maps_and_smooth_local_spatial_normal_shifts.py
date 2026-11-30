"""A single physical displacement and a positive two-coordinate map of the free C disk."""
import numpy as np
from scipy.spatial import cKDTree
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import dotjets,power,times
from r940c_one_meridian_coordinate_and_two_spherical_mass_maps_on_the_disk import compose
from r940c_real_spherical_Dirichlet_response_and_both_principal_curvature_spatial_controls import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def disk_jet(x,p):
    c=np.cos(p);s=np.sin(p);r=np.column_stack((c,s));t=np.column_stack((-s,c))
    return np.stack((x[:,None]*r,r,x[:,None]*t,0*r,t,-x[:,None]*r),axis=1)


def to_polar(W):
    a=W[:,:,0];b=W[:,:,1];r=power(dotjets(W,W),.5);d=r[:,0]**2
    if np.min(d)<1.e-14:raise ValueError('a material update crossed its protected polar neighborhood')
    angle=np.zeros_like(a);angle[:,0]=np.arctan2(b[:,0],a[:,0])
    for i in (1,2):angle[:,i]=(a[:,0]*b[:,i]-b[:,0]*a[:,i])/d
    for key,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        angle[:,key]=(a[:,0]*b[:,key]-b[:,0]*a[:,key]+a[:,j]*b[:,i]-b[:,j]*a[:,i]
                      -2.*(a[:,0]*a[:,j]+b[:,0]*b[:,j])*angle[:,i])/d
    return r,angle


def physical_chart(Y,dx,dd):
    T=Y[:,1].copy();Y=Y.copy()
    Y[:,1]*=dx[:,None];Y[:,3]=Y[:,3]*dx[:,None]**2+T*dd[:,None];Y[:,4]*=dx[:,None]
    return Y


class Atoms:
    def __init__(self,centers,matrix,normal,degree):
        self.centers=np.asarray(centers);self.matrix=np.asarray(matrix)
        self.normal=np.asarray(normal);self.degree=np.asarray(degree,dtype=int)
        sing=np.linalg.svd(self.matrix,compute_uv=False)
        if np.min(sing)<=0:raise ValueError('the material ellipse is singular')
        self.bound=1./sing[:,-1];self.scale=1./sing[:,0]
        if np.any(np.linalg.norm(self.centers,axis=1)+self.bound>=1):
            raise ValueError('the normal field touches the held disk')
        self.map_indices=np.flatnonzero((self.degree==0)&(np.linalg.norm(self.centers,axis=1)-self.bound>.001))
        self.n=len(self.centers)
    def one(self,Z,j,tree=None):
        c=self.centers[j];A=self.matrix[j]
        possible=np.arange(len(Z)) if tree is None else np.asarray(tree.query_ball_point(c,self.bound[j]*(1+1.e-12)+1.e-14),dtype=int)
        q=Z[possible,0]-c
        ids=possible[np.sum((q@A.T)**2,axis=1)<1.]
        if len(ids)==0:return ids,np.zeros((0,6))
        U=Z[ids].copy();U[:,0]-=c;U=U@A.T
        h=-dotjets(U,U);h[:,0]+=1.;positive=h[:,0]>0
        U=U[positive];ids=ids[positive];h=h[positive]
        if not len(ids):return ids,np.zeros((0,6))
        B=power(h,4.);mode=self.degree[j]
        if mode:
            i,jj=((0,0),(0,1),(1,1))[mode-1]
            V=times(U[:,:,i],U[:,:,jj:jj+1])[:,:,0]
            B=times(B,V[:,:,None])[:,:,0]
        return ids,B
    def lip(self,shift):
        j=self.map_indices
        r=self.bound[j];x=self.centers[j]
        touch=np.linalg.norm(x[:,None]-x[None,:],axis=2)<=r[:,None]+r[None,:]+1.e-13
        return float(np.max(touch@(2*np.linalg.norm(shift,axis=1)/self.scale[j]),initial=0.))


class NormalWorld:
    def __init__(self,w,mer,atoms,q):
        self.w=w;self.mer=mer;self.atoms=atoms;self.q=np.asarray(q);self.preview=None
    def six(self,k,t,p):
        Y=self.w.six(k,t,p);out=Y.copy()
        if k=='upper-flat' and np.all(t<=1.13):return out
        x,dx,dd=self.mer.chart(k,t);Z=disk_jet(x,p)
        V=np.zeros_like(Y);tree=cKDTree(Z[:,0])
        for j in np.flatnonzero(self.q):
            ids,b=self.atoms.one(Z,j,tree)
            if len(ids):V[ids]+=b[:,:,None]*(self.q[j]*self.atoms.normal[j])
        return out+physical_chart(V,dx,dd)


class MaterialWorld:
    def __init__(self,w,mer,atoms,shift):
        self.w=w;self.mer=mer;self.atoms=atoms;self.shift=np.asarray(shift)
        lip=atoms.lip(self.shift);self.steps=max(1,int(np.ceil(lip/.77)));self.preview=None
        if not np.isfinite(lip) or self.steps>36:raise ValueError('material chart requires a smaller step')
        self.lip=lip/self.steps
    def six(self,k,t,p):
        if k=='upper-flat' and np.all(t<=1.13):return self.w.six(k,t,p)
        x,dx,dd=self.mer.chart(k,t);ids=np.flatnonzero((x>.00099)&(x<1.))
        out=self.w.six(k,t,p).copy()
        if not len(ids):return out
        W=disk_jet(x[ids],p[ids]);moved=np.zeros(len(ids),dtype=bool)
        for step in range(self.steps):
            V=np.zeros_like(W);tree=cKDTree(W[:,0])
            for j,s in zip(self.atoms.map_indices,self.shift,strict=True):
                if not np.any(s):continue
                mask,b=self.atoms.one(W,j,tree)
                if len(mask):V[mask]+=b[:,:,None]*(s/self.steps);moved[mask]=True
            W+=V
        if not np.any(moved):return out
        ix=ids[moved];X,P=to_polar(W[moved]);Y,_=self.mer.read(self.w,X[:,0],P[:,0])
        out[ix]=physical_chart(compose(Y,X,P),dx[ix],dd[ix])
        return out


@measured('C_normal_and_registration_disk_supports_at_actual_metric_and_principal_curvature_sites')
def make_atoms(w,mer,rows,tau,level):
    centers=[];matrices=[];normals=[];degrees=[];sources=[]
    radial=np.asarray([.045,.13,.23,.34,.46,.58,.69,.79,.88,.95])
    radial=np.unique(np.r_[radial,mer.ends[:-1],(.035+radial)/1.04 if level>0 else []])
    bin_count=np.maximum(5,np.minimum(22,(6+17*radial).astype(int)))
    base=[(x,2*np.pi*(i+.277*(j%3))/n,False) for j,(x,n) in enumerate(zip(radial,bin_count,strict=True)) for i in range(n)]
    peak=[]
    for r in rows:
        for label in ('curvature_site','eta_site'):
            k,t,p=r[label];x=float(mer.chart(k,np.array([t]))[0][0]);peak.append((x,p,label=='curvature_site'))
    # Keep high-curvature labels first. Each later support is anchored in this same physical state.
    order=sorted(peak,key=lambda z:not z[2])+base
    order=[(x,p,k) for x,p,k in order if .002<x<.998]
    all_six,metrics=mer.read(w,np.array([t[0] for t in order]),np.array([t[1] for t in order]))
    for (x,p,is_curvature),y,g in zip(order,all_six,metrics,strict=True):
        u=np.array([np.cos(p),np.sin(p)]);v=np.array([-u[1],u[0]]);ctr=x*u
        if any(np.linalg.norm(ctr-c)<(.009 if is_curvature else .036) for c in centers):continue
        N=np.cross(y[1],y[2]);N/=np.linalg.norm(N)
        width=(.55 if level else .89) if is_curvature else (1.50 if level else 2.35)
        rx=width/np.sqrt(g[0]);rp=width*x/np.sqrt(g[1]);s=min(1.,.94*(1-x)/max(rx,rp))
        rx*=s;rp*=s
        if min(rx,rp)<.001:continue
        matrix=np.stack((u/rx,v/rp))
        for degree in (range(4) if is_curvature else (0,)):
            centers.append(ctr);normals.append(N);matrices.append(matrix);degrees.append(degree)
        sources.append((x,p,is_curvature,rx,rp))
    return Atoms(centers,matrices,normals,degrees),sources
