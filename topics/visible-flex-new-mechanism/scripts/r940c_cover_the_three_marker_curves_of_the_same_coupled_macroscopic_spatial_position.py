"""Cover the three actual marker rims of a joint macroscopic C position through one spatial extension."""
import numpy as np
from r940c_distances_between_three_moving_spatial_marker_rims import (
    CIRCLES,RADIUS,PAIRS,basis_bounds,farthest)
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import chart
from r940c_coupled_macroscopic_positions_and_physical_two_jets_on_the_returned_marker_spheres import AXES,shape_weights


def smooth_field_bounds(model,q,beta,s1,s2):
    f=basis_bounds(model)
    cl=np.abs((1. if model.initial_free else .25*(1.-np.cos(beta))**2,.5*(1.-np.cos(beta)),np.sin(beta)))
    mag=np.linalg.norm(np.asarray(q).reshape(3,20,3),axis=2)
    upper=model.D*(cl@mag)@f
    return np.array([upper[0],s1*upper[1],s1*s1*upper[2]+s2*upper[1]])


def bending_bounds(op,beta,rot):
    norm=np.linalg.norm(rot,ord=2)
    if op is None or op.periodic(beta)==0.:return np.zeros(3)
    from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
    lam=op.limit*clock(op.periodic(beta))**(2 if op.slow_start else 1)
    a=lam*lam;den=1.+a*op.I2;dh=30./(16.*op.width)
    distance=op.L*(a*op.I2+2*lam*op.I1/np.pi)/den
    second=(4*a*dh+2*lam*dh+4*np.pi*lam/op.I1)*den/op.L
    return np.array([distance,2*norm,second*norm*norm])


def z_derivative(op,X,beta,z):
    if op is None or op.periodic(beta)==0.:return np.zeros_like(X)
    _,first,_,_=op.profiles((X-op.x1[0])@op.e,op.periodic(beta))
    return first*(op.e@z)


class Rims:
    def __init__(self,original,family,beta,n):
        self.n=int(n);self.beta=float(beta);self.family=family
        ang=2*np.pi*np.arange(self.n)/self.n
        xy=(CIRCLES[:,None,:]+RADIUS*np.column_stack((np.cos(ang),np.sin(ang)))).reshape(-1,2)
        rad=np.linalg.norm(xy,axis=1);p=np.arctan2(xy[:,1],xy[:,0])
        coords=np.column_stack((rad,p));R,b=original.op.pose(beta)
        f=np.zeros((len(xy),6,3));f[:,0,:2]=xy;f[:,0,2]=1.24
        er=np.column_stack((np.cos(p),np.sin(p)));ep=np.column_stack((-er[:,1],er[:,0]))
        f[:,1,:2]=er;f[:,2,:2]=rad[:,None]*ep;f[:,4,:2]=ep;f[:,5,:2]=-rad[:,None]*er
        X=f@R.T;X[:,0]+=b
        S=chart(original.world.mer,np.full(len(rad),'upper-disk'),coords)
        empty=np.zeros(family.size)
        self.base,self.J=family.apply(X,S,beta,empty,True)
        self.rad=rad;self.er=er;self.ep=ep;self.R=R
        w=shape_weights(S)[:,0];h=.5*(1.-np.cos(beta));self.clocks=np.array([1.,h,np.sin(beta)])
        self.W=(w[:,None,:]*self.clocks[None,:,None]).reshape(len(rad),30)
        self.z=R[:,2];self.dz=[];self.bounds=[];self.vertical=[]
        s1=np.pi/(original.world.mer.total+1.13)
        s2=s1*s1*np.hypot(1.+s1*.014/3.,1.)
        self.s1,self.s2=s1,s2
        bends=[]
        for op,m,q in family.sources:
            z=z_derivative(op,X[:,0],beta,self.z);bnd=bending_bounds(op,beta,R)
            bends.append((z,bnd));self.dz.append(z);self.vertical.append(bnd[1:])
            self.bounds.append(bnd+smooth_field_bounds(m,q,beta,s1,s2))
        for i,op in family.variants:
            z=z_derivative(op,X[:,0],beta,self.z);bnd=bending_bounds(op,beta,R)
            old,prev=bends[i];self.dz.append(z-old);self.vertical.append((bnd+prev)[1:])
            self.bounds.append(bnd+prev)
        bounds=[]
        for i in range(4):
            for j in range(i,4):
                p0=.25*(1.+.72*max(np.linalg.norm(AXES[i]),np.linalg.norm(AXES[j])))
                d=.18*max(np.linalg.norm(AXES[i]),np.linalg.norm(AXES[j]))
                fac=1. if i==j else 2.
                bounds.append((fac*2*p0*d*s1,fac*(2*d*d*s1*s1+2*p0*d*s2)))
        self.dweights=np.asarray(bounds)

    def read(self,c):
        c=np.asarray(c).reshape(self.family.size)
        y=self.base+self.J@c
        U=y[:,1,None,:]*self.er[:,:,None]+(y[:,2]/self.rad[:,None])[:,None,:]*self.ep[:,:,None]
        coeff=c[:self.family.cut].reshape(self.family.count,3,10)
        Z=np.broadcast_to(self.z,(len(y),3)).copy()
        first=np.linalg.norm(self.R,ord=2)
        second=0.;vertical=0.
        for p,delta,bound,vert in zip(coeff,self.dz,self.bounds,self.vertical,strict=True):
            v=self.clocks@p;constant=(float(v.min())+float(v.max()))/2
            norm=float(np.max(abs(v)));d1,d2=abs(v-constant)@self.dweights
            Z+=(self.W@p.ravel())[:,None]*delta
            first+=norm*bound[1]+d1*bound[0]
            second+=norm*bound[2]+2*d1*bound[1]+d2*bound[0]
            vertical+=norm*vert[1]+d1*vert[0]
        _,u,v=smooth_field_bounds(self.family.extra,c[self.family.cut:],self.beta,self.s1,self.s2)
        first+=u;second+=v
        full=np.concatenate((U,Z[:,None,:]),axis=1)
        least=np.linalg.svd(full,compute_uv=False)[:,-1].reshape(3,self.n)
        least=least.min(axis=1)-np.pi*RADIUS/self.n*np.hypot(np.sqrt(2.)*second,vertical)
        sag=.5*(np.pi/self.n)**2*(RADIUS*first+RADIUS**2*second)
        return y[:,0].reshape(3,self.n,3),least,float(sag)


def measured_pair(a,b,c):
    X,mx,sx=a.read(c);Y,my,sy=b.read(c);gap=-np.inf;details=[]
    for j,k in PAIRS:
        x,ix,jx=farthest(X[j],X[k]);y,iy,jy=farthest(Y[j],Y[k])
        g=max(y-x-2*sx,x-y-2*sy)
        details.append(dict(rims=(j,k),first=(ix,jx),second=(iy,jy),gap=float(g)))
        gap=max(gap,float(g))
    regular=bool(min(mx.min(),my.min())>0.)
    return dict(floating_rim_gap=gap,rim_extension_nonsingularity=regular,
                eligible_gap=gap if regular else None,least=(mx,my),sag=(sx,sy),details=details,
                directed_roundoff_verified=False,global_embedding_verified=False)
