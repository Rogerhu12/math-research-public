"""Physical normal loads of annular energies, and actual compactly supported Cartesian variations without third derivatives."""
import numpy as np


def normal_first_jets(W,orientation=1.):
    """Y, Y_x, Y_u, Y_xx, Y_xu, Y_uu; positive orientation gives Y_u cross Y_x."""
    _,T,U,TT,TU,UU=W
    raw=np.cross(U,T);area=np.linalg.norm(raw,axis=-1)
    if min(area)<=1e-12:raise ValueError('The position is not a regular working chart')
    N=raw/area[:,None]
    rx=np.cross(TU,T)+np.cross(U,TT);ru=np.cross(UU,T)+np.cross(U,TU)
    def project(v):
        return (v-N*np.sum(v*N,axis=1)[:,None])/area[:,None]
    return orientation*N,orientation*project(rx),orientation*project(ru)


def normal_load(W,stress,measure,free,knots):
    """stress[k,i,a,c] differentiates a physical functional against delta Y_a at a working point i."""
    N,Nx,Nu=normal_first_jets(W);S=np.asarray(stress)
    T=np.stack((Nx,Nu),axis=1)
    integrated=np.einsum('knac,nac->kn',S,T)
    residual=np.einsum('knac,nc->kna',S,N)
    total=np.sum(abs(integrated),axis=1)
    free_fraction=np.sum(abs(integrated[:,free]),axis=1)/np.maximum(total,1e-30)
    density=integrated/measure[None,:]
    bins=[]
    for qr in knots:
        bins.append((abs(integrated[:,qr]).sum(axis=1)/np.maximum(total,1e-30)).tolist())
    return N,density,dict(absolute_integrated=total.tolist(),free_fraction=free_fraction.tolist(),
          maximum_stress_normal_component=float(abs(residual).max()),radial_fractions=bins)


def choose_centers(world,normals,loads,weights,free,max_count,widths,reflections,blocked=()):
    """Select distinct physical sites modulo the specified orthogonal symmetries."""
    X=world[0];weights=np.asarray(weights)
    scale=np.sqrt(np.einsum('i,ki,ki->k',weights,loads,loads)/weights.sum())
    signal=abs(loads)/np.maximum(scale[:,None],1e-12)
    signal[:,~free]=0
    priority=np.max(signal,axis=0)
    centers=[];directions=[];radii=[]
    # Alternate high combined stress with a row whose local pressure has not yet supplied a site.
    pools=[np.argsort(-priority)]+[np.argsort(-v) for v in signal]
    veto=np.asarray(blocked).reshape(-1,3)
    while len(centers)<max_count:
        start=len(centers)
        for k,idx in enumerate(pools):
            weight=priority if k==0 else signal[k-1]
            for j in idx:
                if weight[j]<=0:break
                x=X[j];n=normals[j]
                if len(veto) and np.min(np.linalg.norm(veto-x,axis=1))<.04:continue
                width=float(widths[len(centers)%len(widths)])
                copies=np.einsum('sij,j->si',reflections,x)
                if centers and np.min(np.linalg.norm(np.asarray(centers)[:,None,:]-copies[None,:,:],axis=2))<.60*width:continue
                centers.append(x.copy());directions.append(n.copy());radii.append(width)
                break
            if len(centers)>=max_count:break
        if start==len(centers):break
    return np.array(centers).reshape(-1,3),np.array(directions).reshape(-1,3),np.asarray(radii)


def product(v,w):
    a,b,c,d,e,f=v;x,y,z,u,p,q=w
    return np.stack((a*x,b*x+a*y,c*x+a*z,d*x+2*b*y+a*u,e*x+b*z+c*y+a*p,f*x+2*c*z+a*q))


def transition(v,start,end):
    t=np.clip((v[0]-start)/(end-start),0.,1.)
    f=t**3*(10+t*(-15+6*t))
    d=30*t**2*(1-t)**2/(end-start)
    dd=60*t*(1-t)*(1-2*t)/(end-start)**2
    return np.stack((f,d*v[1],d*v[2],d*v[3]+dd*v[1]**2,
                     d*v[4]+dd*v[1]*v[2],d*v[5]+dd*v[2]**2))


class PhysicalPatches:
    """Each coefficient moves the actual surface in one fixed world direction and its chosen symmetry images."""
    def __init__(self,centers,normals,radii,reflections):
        self.centers=np.asarray(centers).reshape(-1,3)
        self.normals=np.asarray(normals).reshape(-1,3)
        self.radii=np.asarray(radii)
        self.reflections=np.asarray(reflections).reshape(-1,3,3)
        if (len(self.radii)!=len(self.centers) or len(self.normals)!=len(self.centers) or
            np.any(self.radii<=0) or not len(self.reflections)):
            raise ValueError('Every physical center needs a direction, a radius and a symmetry group')
        if abs(self.reflections@self.reflections.transpose(0,2,1)-np.eye(3)).max()>1e-10:
            raise ValueError('World point and tangent symmetries must be orthogonal')

    def columns(self,W,gate=None):
        X,T,U,A,M,V=W;cols=[]
        dot=lambda x,y:np.einsum('ni,ni->n',x,y)
        for x,n,r in zip(self.centers,self.normals,self.radii):
            jac=np.zeros(W.shape,dtype=np.float64)
            # Averaging fixes the coefficient scale when several mirror images coincide.
            for R in self.reflections:
                d=X-R@x;nr=R@n;inv=1/r**2
                h=np.maximum(0.,1.-dot(d,d)*inv)
                h1=-2*inv*dot(d,T);h2=-2*inv*dot(d,U)
                h11=-2*inv*(dot(T,T)+dot(d,A));h12=-2*inv*(dot(T,U)+dot(d,M))
                h22=-2*inv*(dot(U,U)+dot(d,V))
                first=4*h**3;second=12*h**2
                smooth=np.stack((h**4,first*h1,first*h2,second*h1*h1+first*h11,
                                 second*h1*h2+first*h12,second*h2*h2+first*h22))
                if gate is not None:smooth=product(gate,smooth)
                jac+=smooth[:,:,None]*nr
            cols.append(jac/len(self.reflections))
        return np.stack(cols,axis=-1) if cols else np.zeros((*W.shape,0))


def polar_gate(W,q,hard_end,right=.997):
    qjet=np.zeros(W.shape[:2]);qjet[0]=q;qjet[1]=1.
    z=transition(W[:,:,2],.5005,.516)
    g=transition(qjet,hard_end+.0004,hard_end+.024)
    # Reversing the endpoints gives a C2 gate equal to one in the interior and zero in the cap collar.
    return product(product(z,g),transition(qjet,right,right-.035))
