"""Physical, invertible spherical-coordinate corrections with full hard-cap protection throughout the phase family."""
import numpy as np
from r940c_complete_free_disk_Dirichlet_angles_and_their_physical_radius_response import axes,from_world,to_world
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import times,power,dotjets
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def limit(center):
    d=np.linalg.norm(np.array([0.,0.,1.24])-center)
    if d<=1.14:raise ValueError('the complete held cap enclosure does not separate from the stereographic center')
    return .985*(d+np.sqrt(d*d-1.14**2))/1.14


def kernel(W,centers,radii):
    A=W[:,None,:]-centers[None,:];z=np.maximum(0.,1-np.sum(A*A,axis=2)/radii[None,:]**2)
    return z**4


def exp_jet(f):
    a=np.exp(f[:,0]);val=f*a[:,None];val[:,0]=a
    val[:,3]+=a*f[:,1]**2;val[:,4]+=a*f[:,1]*f[:,2];val[:,5]+=a*f[:,2]**2
    return val


class Ambient:
    def __init__(self,w,c,centers,radii,co,preview=None):
        self.w=w;self.c=np.array(c);self.E=axes(c);self.centers=centers;self.radii=radii;self.co=co;self.preview=preview
        self.L=limit(c)
        if np.any(np.linalg.norm(centers,axis=1)+radii>self.L+2e-12) or np.any(radii<=0):raise ValueError('unprotected support disk')
        d=np.linalg.norm(centers[:,None,:]-centers[None,:,:],axis=2)
        neighbors=d<=radii[:,None]+radii[None,:]+1e-12
        lip=2*np.linalg.norm(co[:,1:],axis=1)/radii
        self.lip=float(np.max(neighbors@lip))
        if self.lip>=.985:raise ValueError('positive plane inverse bound not earned')
    def six(self,k,t,p):
        Y=self.w.six(k,t,p).copy();R0=Y[:,0]-self.c;n=np.linalg.norm(R0,axis=1)
        if np.min(n)<=1e-9:raise ValueError('the spherical origin is on the sampled surface')
        cos=R0@self.E[2]/n;active=cos<(self.L**2-1)/(self.L**2+1)
        if not np.any(active):return Y
        ids=np.flatnonzero(active);key=(k,id(t),id(p))
        if self.preview is not None and key in self.preview:
            cached=self.preview[key]
            if cached is None:
                R,U=from_world(Y[ids],self.c,self.E);weights=np.zeros((len(ids),6,len(self.radii)))
                for i,(center,rad) in enumerate(zip(self.centers,self.radii,strict=True)):
                    V=U.copy();V[:,0]-=center;s=-dotjets(V,V)/rad**2;s[:,0]+=1.
                    keep=s[:,0]>0.
                    if np.any(keep):weights[keep,:,i]=power(s[keep],4.)
                self.preview[key]=(R,U,weights)
            else:R,U,weights=cached
            correction=weights@self.co;rr=times(exp_jet(correction[:,:,0]),R[:,:,None])[:,:,0]
            Y[ids]=to_world(rr,U+correction[:,:,1:],self.c,self.E)
            return Y
        for low in range(0,len(ids),2200):
            ind=ids[low:low+2200];R,U=from_world(Y[ind],self.c,self.E);correction=np.zeros((len(ind),6,3))
            for center,rad,coef in zip(self.centers,self.radii,self.co,strict=True):
                if not np.any(coef):continue
                V=U.copy();V[:,0]-=center;s=-dotjets(V,V)/rad**2;s[:,0]+=1.
                keep=s[:,0]>0.
                if np.any(keep):correction[keep]+=power(s[keep],4.)[:,:,None]*coef[None,None,:]
            rr=times(exp_jet(correction[:,:,0]),R[:,:,None])[:,:,0]
            Y[ind]=to_world(rr,U+correction[:,:,1:],self.c,self.E)
        return Y


@measured('C_spherical_world_disks_and_harmonic_conformal_coordinates_fitted_with_global_angular_inverse')
def world_offers(w,mer,disk,opts,points,preview=None):
    L=limit(disk.c);W=disk.raw;length=np.linalg.norm(W,axis=1)
    eligible=np.flatnonzero(length<.97*L)
    if not len(eligible):return []
    src=[]
    for k,t,p in points[:150]:
        Y=w.six(k,np.array([t]),np.array([p]))
        R=Y[0,0]-disk.c;R=R/np.linalg.norm(R)
        if R@disk.E[2]>(L**2-1)/(L**2+1):continue
        _,u=from_world(Y,disk.c,disk.E);src.append(u[0,0])
    src.extend(W[eligible[np.linspace(0,len(eligible)-1,min(1900,len(eligible)),dtype=int)]])
    src=np.asarray(src);src=src[np.linalg.norm(src,axis=1)<.975*L]
    if not len(src):return []
    chosen=[0];dist2=np.sum((src-src[0])**2,axis=1)
    for j in range(1,min(65,len(src))):
        i=int(np.argmax(dist2))
        if dist2[i]<(.017*L)**2:break
        chosen.append(i);dist2=np.minimum(dist2,np.sum((src-src[i])**2,axis=1))
    centers=src[chosen];r=np.minimum(.30*L,.997*(L-np.linalg.norm(centers,axis=1)))
    field=kernel(W,centers,r)
    f=np.einsum('ni,ni->i',field,field);normal=field.T@field+np.diag(.001+.0015*f)
    node_x=disk.node_x;node_p=disk.node_p;raw,_=mer.read(w,node_x,node_p)
    R0=np.linalg.norm(raw[:,0]-disk.c,axis=1);offers=[]
    best={}
    for q,data in opts:
        key=data['radial'];criterion=(data['FEM_metric_Gram_peak'],data['relative_spherical_density_rms'])
        if key not in best or criterion<best[key][0]:best[key]=(criterion,q,data)
    # Each distinct radius objective keeps its best complete-field solve before any ambient line search.
    for _,c,rep in best.values():
        step=disk.node_modes@c;newR=R0+step[:,0]
        if np.min(newR)<=.01:continue
        target=np.column_stack((np.log(newR/R0),step[:,1:]))
        coef=np.linalg.solve(normal,field.T@target)
        for gain in (1.,.63,.36,.16,.07,.025,.009):
            try:obj=Ambient(w,disk.c,centers,r,gain*coef,preview)
            except ValueError:continue
            dist=np.max(np.linalg.norm(field@(gain*coef)-gain*target,axis=1))
            offers.append((obj,dict(kind='ambient',gain=gain,lip_upper=obj.lip,projected_field_error=float(dist),source=rep['radial']),
                           ('ambient',centers,r,gain*coef)))
    return offers
