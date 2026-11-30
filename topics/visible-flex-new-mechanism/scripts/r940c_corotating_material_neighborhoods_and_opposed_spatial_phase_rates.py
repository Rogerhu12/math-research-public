"""Co-rotating compact two-jets and relative motions of the full C19 material sphere."""
import numpy as np
from scipy import sparse
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import rotation
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def mul(a,b):
    return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
            a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
            a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]]


def site(names,labels,key):
    k,t,p=key;dist=np.where(names==k,abs(labels[:,0]-t)+abs(np.angle(np.exp(1j*(labels[:,1]-p)))),np.inf)
    j=int(np.argmin(dist))
    if dist[j]>1.e-10:raise ValueError('explicit physical material site is absent')
    return j


def atoms(Y,target,names,labels,keys):
    spec=[]
    for k,t,p in keys:
        if k not in ('upper','lower','tube') or not (0.02<t<(6.48 if k=='tube' else .98)):continue
        j=site(names,labels,(k,t,p))
        _,kap,V,_,N=spectra(Y[j:j+1],target[j:j+1]);n=N[0];tv=V[0].T@Y[j,1:3]
        ts=.36 if k=='tube' else .09;ts=min(ts,.75*t,.75*((6.5 if k=='tube' else 1)-t))
        dirs=tv@Y[j,1:3].T
        for wide in (1.,1.8):
            wt=min(ts*wide,.95*t,.95*((6.5 if k=='tube' else 1)-t));wp=.53*wide
            for h in range(2):
                spec.append((k,t,p,wt,wp,2,dirs[h,0],dirs[h,1],*n))
            spec.append((k,t,p,wt,wp,0,0.,0.,*n))
        for d in tv:
            spec.extend([(k,t,p,ts,.63,1,1.,0.,*d),(k,t,p,ts,.63,1,0.,1.,*d)])
    return spec


def scalar(t,p,spec):
    _,t0,p0,dt,dp,order,a,b,*_=spec
    r=t-t0;si=np.sin(p-p0);co=np.cos(p-p0);z=np.zeros_like(t);one=np.ones_like(t)
    q=1-(r/dt)**2-2*(1-co)/dp**2
    u=np.maximum(0.,q)
    qt=-2*r/dt**2;qp=-2*si/dp**2
    w=[u**4,4*u**3*qt,4*u**3*qp,12*u*u*qt**2-8*u**3/dt**2,12*u*u*qt*qp,
       12*u*u*qp**2-8*u**3*co/dp**2]
    h=[a*r+b*si,a*one,b*co,z,z,-b*si]
    if order==0:return w
    if order==2:h=[v*.5 for v in mul(h,h)]
    return mul(w,h)


@measured('C19_piecewise_material_two_jets_and_global_relative_region_rate_columns')
def build(data,spec,origin):
    y,_,names,labels=data;n=len(y)
    mats=[[] for _ in range(6)]
    for a in spec:
        ids=names==a[0];w=scalar(labels[ids,0],labels[ids,1],a)
        for b,v in zip(mats,w,strict=True):
            z=np.zeros(n);z[ids]=v;b.append(sparse.csr_matrix(z[:,None]))
    mats=[sparse.hstack(w,format='csr') for w in mats]
    # All regional motions use the same smooth ambient z taper on the two pieces.
    xyz=y.copy();xyz[:,0]-=origin;regional=[]
    h=np.tanh(xyz[:,0,2]/2.25)
    hd=(1-h*h)/2.25;hdd=-2*h*hd/2.25
    dz=[xyz[:,i,2] for i in range(6)]
    g=[h,hd*dz[1],hd*dz[2],hd*dz[3]+hdd*dz[1]**2,
       hd*dz[4]+hdd*dz[1]*dz[2],hd*dz[5]+hdd*dz[2]**2]
    for axis in np.eye(3):
        unit=np.zeros_like(y);unit[:,0]=axis
        for base in (unit,np.cross(axis,xyz)):
            vals=mul([v[:,None] for v in g],[base[:,i] for i in range(6)])
            regional.append(np.stack(vals,axis=1))
    return mats,np.array([a[-3:] for a in spec]),np.stack(regional,axis=-1)


class Repair:
    @measured('C19_build_one_field_in_the_true_moving_and_stationary_spatial_frames')
    def __init__(self,data,angles,spec,origin):
        self.Y,self.metric,self.names,self.material=data;self.angles=angles;self.n=len(self.Y)
        self.moving=self.names!='upper-disk';self.orientation=np.where(np.isin(self.names,['upper','lower-flat']),-1.,1.)
        self.B,self.dirs,self.regional=build(data,spec,origin)
        self.local=len(spec);self.count=self.local+3*self.regional.shape[-1]
    def shift(self,idx,j):return (idx//self.angles)*self.angles+(idx%self.angles-j)%self.angles
    def target(self,idx,j,new):return self.metric[self.shift(idx,j)]
    def world(self,y,idx,j):return y
    def parts(self,co):
        nl=self.local
        loc=np.stack([b@(co[:nl,None]*self.dirs) for b in self.B],axis=1)
        return self.Y+loc,co[nl:].reshape(3,2,3)
    def raw(self,idx,j):
        return np.where(self.moving[idx],idx,self.shift(idx,j))
    def value(self,parts,idx,j,new):
        u=self.raw(idx,j);a=2*np.pi*j/self.angles;R=rotation(a)
        rates=parts[1]@np.array([1.,np.sin(a),1.-np.cos(a)])
        z=parts[0][u].copy();m=self.moving[idx]
        if np.any(m):
            z[m]+=np.einsum('nijk,k->nij',self.regional[u[m]],(R.T@rates).ravel())
            z[m]=z[m]@R.T
        if np.any(~m):z[~m]+=np.einsum('nijk,k->nij',self.regional[u[~m]],rates.ravel())
        return z
    def columns(self,idx,j):
        u=self.raw(idx,j);a=2*np.pi*j/self.angles;R=rotation(a);m=self.moving[idx]
        loc=np.stack([b[u].toarray() for b in self.B],axis=1)[:,:,None,:]*self.dirs.T[None,None,:,:]
        loc[m]=np.einsum('ij,ntjk->ntik',R,loc[m])
        reg=self.regional[u].reshape(len(u),6,3,3,2).copy()
        # A world-fixed axis gives R F_(R^T axis)(X) on the turned part.
        reg[m]=np.einsum('ab,ntbki,ck->ntaci',R,reg[m],R)
        f=np.array([1.,np.sin(a),1.-np.cos(a)])
        glob=(reg[...,None]*f).reshape(len(u),6,3,-1)
        return np.concatenate((loc,glob),axis=-1)
