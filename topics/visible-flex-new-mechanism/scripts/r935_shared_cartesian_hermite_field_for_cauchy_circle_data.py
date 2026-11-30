"""One C2 Cartesian band with shared angular, mixed and radial traces at each selected physical ring."""
import numpy as np
from scipy.interpolate import BPoly,CubicSpline
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import FullRegistered


class RingBands:
    def __init__(self,clock,rings,widths,count):
        self.clock=clock;self.radial=clock.radial;self.radial_count=clock.radial_count
        self.rings=np.asarray(rings,float);self.widths=np.asarray(widths,float);self.count=int(count)
        if len(self.rings)!=len(self.widths) or not len(self.rings) or self.count<6:
            raise ValueError('missing rings, widths or periodic angular data')
        if not np.isfinite([self.rings,self.widths]).all() or np.min(self.widths)<=0.:
            raise ValueError('nonpositive or nonfinite collar width')
        if np.min(self.rings-self.widths)<=0 or np.max(self.rings+self.widths)>=1:
            raise ValueError('a collar touches a fixed hard port')
        if np.any(np.diff(self.rings)<self.widths[:-1]+self.widths[1:]):
            raise ValueError('overlapping independent finite Cauchy bands')
        self.size=len(rings)*3*self.count*3
        self.name=['R935 moving conormal ring strips v1',clock.name,self.rings.tolist(),self.widths.tolist(),self.count]

    def interpolants(self,co):
        data=np.asarray(co,float).reshape(len(self.rings),3,self.count,3,3)
        if not np.isfinite(data).all():raise ValueError('nonfinite ring controls')
        out=[];angles=np.linspace(0.,2*np.pi,self.count+1)
        for row in data:
            # Each node contributes its value and both derivatives in radians.
            d=np.transpose(row,(1,2,0,3))
            out.append(BPoly.from_derivatives(angles,np.concatenate([d,d[:1]],axis=0)))
        return out

    def value(self,y,p,co):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));dim=y.shape
        y=y.ravel();p=np.remainder(p.ravel(),2*np.pi)
        out=np.zeros((len(y),6,3))
        if not hasattr(self,'_cache') or self._cache[0] is not co:
            self._cache=(co,self.interpolants(co))
        for center,width,angular in zip(self.rings,self.widths,self._cache[1],strict=True):
            mask=abs(y-center)<width
            if not mask.any():continue
            dy=y[mask]-center;r=abs(dy)/width
            v=(1.-r)**3*(1.+3*r+6*r*r)
            vy=-30*r*r*(1.-r)**2*np.sign(dy)/width
            vyy=-60*r*(1-r)*(1-2*r)/width**2
            h=np.stack((v,dy*v,.5*dy**2*v),axis=1)
            hy=np.stack((vy,v+dy*vy,dy*v+.5*dy**2*vy),axis=1)
            hyy=np.stack((vyy,2*vy+dy*vyy,v+2*dy*vy+.5*dy**2*vyy),axis=1)
            for j,(rad,k) in enumerate(((h,0),(hy,0),(h,1),(hyy,0),(hy,1),(h,2))):
                out[mask,j]=np.einsum('ni,niv->nv',rad,angular(p[mask],nu=k))
        return out.reshape(*dim,6,3)

    def displacement_bound(self,co):
        answer=0.
        for width,ang in zip(self.widths,self.interpolants(co),strict=True):
            # On nonoverlapping supports the absolute radial scalar weights
            # are at most 1,width,width squared/2. Angular controls are convex.
            peak=np.linalg.norm(ang.c,axis=-1).max(axis=(0,1))
            answer=max(answer,np.dot([1.,width,width*width/2.],peak))
        return float(answer)


class ChainOfRings(RingBands):
    """Radial quintic Hermite interpolation of the very same periodic ring traces."""
    def __init__(self,clock,rings,count,limits):
        self.clock=clock;self.radial=clock.radial;self.radial_count=clock.radial_count
        self.rings=np.asarray(rings,float);self.count=int(count)
        self.knots=np.r_[limits[0],self.rings,limits[1]]
        if self.count<6 or not len(self.rings) or not np.isfinite(self.knots).all() or np.min(np.diff(self.knots))<=0.:
            raise ValueError('invalid radial Hermite chain')
        if self.knots[0]<=0. or self.knots[-1]>=1.:
            raise ValueError('the open hard collars need interior clamp knots')
        self.size=len(self.rings)*3*self.count*3
        self.name=['R935 coupled complete-ring quintic chain v1',clock.name,self.rings.tolist(),self.count,list(limits)]
        basis=np.eye(3*len(self.rings)).reshape(len(self.rings),3,-1)
        zero=np.zeros_like(basis[:1])
        self.radial_fields=BPoly.from_derivatives(self.knots,np.concatenate((zero,basis,zero),axis=0))
    def value(self,y,p,co):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));dim=y.shape
        y=y.ravel();p=np.remainder(p.ravel(),2*np.pi);out=np.zeros((len(y),6,3))
        if not hasattr(self,'_cache') or self._cache[0] is not co:
            self._cache=(co,self.interpolants(co))
        for i,angular in enumerate(self._cache[1]):
            mask=(y>=self.knots[i])&(y<=self.knots[i+2])
            if not mask.any():continue
            yy=y[mask];pp=p[mask];n=slice(3*i,3*i+3)
            R=[self.radial_fields(yy,nu=k)[:,n] for k in range(3)]
            P=[angular(pp,nu=k) for k in range(3)]
            for h,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                out[mask,h]+=np.einsum('ni,niv->nv',R[a],P[b])
        return out.reshape(*dim,6,3)
    def displacement_bound(self,co):
        angular=np.concatenate([np.linalg.norm(a.c,axis=-1).max(axis=(0,1)) for a in self.interpolants(co)])
        return float(np.max(abs(self.radial_fields.c)@angular))


class BandSurface(FullRegistered):
    def __init__(self,parent,basis,shape,radial,nangle,rq,aq):
        super().__init__(parent,basis,shape,radial,nangle,rq,aq)
        self.bound=basis.displacement_bound(self.shape)
    def added_displacement(self):
        return self.parent.added_displacement()+self.bound


def make_controls(profiles,goals,field,indices):
    X,Yp,V,Vp,Ypy,acc,second_p,ids,kmax=goals
    S=profiles.source;nodes=profiles.phase;a=np.r_[nodes,2*np.pi];records=[]
    for i in indices:
        j=np.flatnonzero(ids==i)
        if len(j)!=1:raise ValueError('conormal branch missing on a selected complete circle')
        j=int(j[0]);base=S[i]
        C=X[i]-base[:,0];Cp=Yp[i]-base[:,2];Cpp=second_p[i]-base[:,5]
        U=V[j]-base[:,1];Up=Vp[j]-base[:,4];D=acc[j]-base[:,3]
        def cubic(v):
            return CubicSpline(a,np.concatenate([v,v[:1]],axis=0),axis=0,bc_type='periodic')
        # Only higher angular derivatives of the two transverse differences are
        # estimated. They do not enter the six traces at an interpolation node.
        G=np.stack((C,Cp,Cpp),1);H=np.stack((U,Up,cubic(Up)(nodes,1)),1)
        L=cubic(D);K=np.stack((D,L(nodes,1),L(nodes,2)),1)
        records.append(np.stack((G,H,K)))
    return np.stack(records).reshape(field.size,3)


def center_debits(Y,profiles,data,co,factor,indices,jet_weights):
    C,P,V,M,_,L,PP,ids,_=data;j=np.asarray([np.flatnonzero(ids==i)[0] for i in indices])
    ix=np.asarray(indices);s=profiles.source[ix];y,p=profiles.y[ix],profiles.p[ix]
    goal=np.stack((C[ix],V[j],P[ix],L[j],M[j],PP[ix]),axis=2)
    actual=s+Y.value(y,p,factor*co)
    gains=np.asarray(jet_weights,float).reshape(len(indices),3)[:,[0,1,0,2,1,0]]
    expected=s+factor*gains[:,None,:,None]*(goal-s)
    return np.max(np.linalg.norm(actual-expected,axis=-1),axis=(0,1)).tolist()
