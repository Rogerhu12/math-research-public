"""Complete material sphere coordinates and finite latitude boosts and twists with two real jets."""
import numpy as np
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import meridian,reference,T,L
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import scalar_columns
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import times,chain,sphere
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def coordinate(name,t):
    # The coordinate increases from the lower pole to the upper pole.  Both regular
    # polar charts measure their radius outward, so the last radial derivative is negative.
    u,v,a=meridian(name,t);c=np.pi/(T+1.13)
    if name=='upper-disk':return np.pi-c*t,np.full_like(t,-c),np.zeros_like(t)
    return c*T*u,c*T*v,c*T*a


def material(nm,raw):
    t,p=raw.T;z=np.empty(len(t));v=z.copy();d=z.copy()
    for name in np.unique(nm):
        ix=nm==name;z[ix],v[ix],d[ix]=coordinate(name,t[ix])
    return sphere(z,p,v,d,(t==0)&np.isin(nm,['lower-flat','upper-disk']))


def vtimes(A,B):return np.stack([times(A,B[:,:,j]) for j in range(3)],axis=2)


def quad_value(z,a):
    u=np.zeros_like(z);u[:,0]=1.
    return a[0]*u+a[1]*z+a[2]*(1.5*times(z,z)-.5*u)


def boost_twist(P,axis,b,s):
    # At the two poles the same Cartesian expression remains smooth.
    z=P@axis;q=quad_value(z,b);v=quad_value(z,s)
    if np.max(abs(q[:,0]))>18:raise ValueError('latitude boost outside the finite representation')
    if abs(b[1])+3*abs(b[2])>=.98:raise ValueError('the global latitude clock needs a positive derivative')
    sh=chain(q,np.sinh,np.cosh,np.sinh);ch=chain(q,np.cosh,np.sinh,np.cosh)
    inv=chain(ch+times(z,sh),lambda x:1/x,lambda x:-1/x**2,lambda x:2/x**3)
    zz=times(times(z,ch)+sh,inv);sin=chain(v,np.sin,np.cos,lambda x:-np.sin(x));cos=chain(v,np.cos,lambda x:-np.sin(x),lambda x:-np.cos(x))
    tang=P-z[:,:,None]*axis;out=vtimes(times(inv,cos),tang)+vtimes(times(inv,sin),np.cross(axis,P))
    return out+zz[:,:,None]*axis


def transformed(P,axes,steps):
    for a,c in zip(axes,steps,strict=True):
        if np.any(c):P=boost_twist(P,a,c[:3],c[3:])
    return P


def transform_columns(P,axes):
    unit=np.zeros(P.shape[:2]);unit[:,0]=1.;cols=[]
    for a in axes:
        z=P@a;coeff=[unit,z,1.5*times(z,z)-.5*unit]
        grad=unit[:,:,None]*a-vtimes(z,P);rot=np.cross(a,P)
        cols.extend(vtimes(c,v) for v in (grad,rot) for c in coeff)
    return np.stack(cols,axis=-1)


def jet2(a,b,f,fa,fb,faa,fab,fbb):
    y=fa[:,None]*a+fb[:,None]*b;y[:,0]=f
    for i,j,l in ((1,1,3),(1,2,4),(2,2,5)):
        y[:,l]+=faa*a[:,i]*a[:,j]+fab*(a[:,i]*b[:,j]+a[:,j]*b[:,i])+fbb*b[:,i]*b[:,j]
    return y


def angle(x,y):
    d=x[:,0]**2+y[:,0]**2;xx=x[:,0];yy=y[:,0]
    return jet2(x,y,np.arctan2(yy,xx),-yy/d,xx/d,2*xx*yy/d**2,(yy*yy-xx*xx)/d**2,-2*xx*yy/d**2)


def pull(y,u,v):
    d=np.stack((u[:,1:3],v[:,1:3]),axis=1)
    B=np.stack((y[:,3],y[:,4],y[:,4],y[:,5]),axis=1).reshape(-1,2,2,3)
    C=np.einsum('nai,nbj,nabd->nijd',d,d,B)
    Z=np.empty_like(y);Z[:,0]=y[:,0];Z[:,1:3]=d.swapaxes(1,2)@y[:,1:3]
    Z[:,3:]=np.stack((C[:,0,0],C[:,0,1],C[:,1,1]),axis=1)+np.stack((u[:,3:],v[:,3:]),axis=2)@y[:,1:3]
    return Z


class Actual:
    def __init__(self,w,space,donor):
        self.w=w;self.space=space;self.donor=donor
        self.bands=[];self.inverse_grids={}
        for n,a,b in (('lower-flat',0.,.32),('lower',1.,0.),('tube',L,0.),('upper',0.,1.),('upper-flat',1.16,1.13),('upper-disk',1.13,0.)):
            u=coordinate(n,np.array([a,b]))[0]
            if u[1]<=u[0]:raise ValueError('the true reference meridian is not increasing')
            if self.bands and abs(self.bands[-1][4]-u[0])>2.e-8:raise ValueError('disconnected reference sphere coordinate')
            self.bands.append((n,a,b,u[0],u[1]))
            if n in ('lower','upper'):
                nodes=np.linspace(a,b,2049);values=coordinate(n,nodes)[0]
                if np.min(np.diff(values))<=0:raise ArithmeticError(f'nonmonotone true reference cap {n}')
                self.inverse_grids[n]=(values,nodes)
        self.bounds=np.array([r[4] for r in self.bands])
    def read(self,name,t,p,q):
        y=reference(self.w,name,t,p)
        if not np.any(q):return y
        d=self.donor;G=scalar_columns(y,d['ambient_centres'],d['ambient_widths'],d['coordinate_origin'],float(d['scale']))
        B=self.space.basis(name,t,p);m=self.space.count
        return y+np.stack([x@q[:m]+a@q[m:] for a,x in zip(G,B,strict=True)],axis=1)
    @measured('B11_analytic_material_relabelling_at_actual_moved_sphere_points_with_both_position_derivatives')
    def at(self,P,q):
        x,y,z=P[:,:,0],P[:,:,1],P[:,:,2];rr=np.hypot(x[:,0],y[:,0]);pole=rr==0.
        Z=np.empty_like(P)
        if pole.any():
            for name,selector in (('lower-flat',z[:,0]>0),('upper-disk',z[:,0]<0)):
                ids=np.flatnonzero(pole&selector)
                if not len(ids):continue
                yp=self.read(name,np.zeros(4),np.array([0.,np.pi/2,np.pi/4,0.]),q)
                r=yp[[0]].copy();r[:,2]=yp[1,1];r[:,4]=yp[2,3]-(yp[0,3]+yp[1,3])/2;r[:,5]=yp[1,3]
                scale=(T+1.13)/np.pi
                Z[ids]=pull(np.repeat(r,len(ids),axis=0),x[ids]*scale,y[ids]*scale)
        ids=np.flatnonzero(~pole)
        if len(ids):
            xx=x[ids];yy=y[ids];zz=z[ids];rr=rr[ids];d=rr**2
            h=jet2(xx,yy,rr,xx[:,0]/rr,yy[:,0]/rr,yy[:,0]**2/rr**3,-xx[:,0]*yy[:,0]/rr**3,xx[:,0]**2/rr**3)
            theta=angle(zz,h);phi=angle(xx,yy);n=np.minimum(np.searchsorted(self.bounds,theta[:,0]),len(self.bands)-1)
            for j,(name,a,b,u0,u1) in enumerate(self.bands):
                ii=np.flatnonzero(n==j)
                if not len(ii):continue
                th=theta[ii];goal=th[:,0];t=a+(b-a)*(goal-u0)/(u1-u0)
                if name in ('lower','upper'):
                    mesh,nodes=self.inverse_grids[name];m0=np.clip(np.searchsorted(mesh,goal),1,len(mesh)-1)
                    left=nodes[m0-1];right=nodes[m0]
                    t=left+(right-left)*np.clip((goal-mesh[m0-1])/(mesh[m0]-mesh[m0-1]),0,1)
                    for _ in range(4):
                        val,rate,_=coordinate(name,t)
                        t=np.clip(t-(val-goal)/rate,np.minimum(left,right),np.maximum(left,right))
                    error=abs(coordinate(name,t)[0]-goal)
                    bad=np.flatnonzero(error>2.e-13)
                    if bad.size:
                        lo=left[bad].copy();hi=right[bad].copy()
                        for _ in range(48):
                            mid=(lo+hi)/2;v=coordinate(name,mid)[0]
                            lo=np.where(v<=goal[bad],mid,lo);hi=np.where(v>goal[bad],mid,hi)
                        t[bad]=(lo+hi)/2
                val,rate,acc=coordinate(name,t)
                residual=abs(val-goal);bad=np.flatnonzero((residual>1e-10)|(~np.isfinite(rate))|(rate==0))
                if bad.size:
                    k0=int(bad[0]);raise ValueError(f'true meridian inverse {name} angle={goal[k0]:.17g} t={t[k0]:.17g} residual={residual[k0]:.6g} dtheta_dt={rate[k0]:.6g}')
                u=th/rate[:,None];u[:,0]=t
                for a0,b0,k0 in ((1,1,3),(1,2,4),(2,2,5)):u[:,k0]-=acc*th[:,a0]*th[:,b0]/rate**3
                v=phi[ii];Z[ids[ii]]=pull(self.read(name,t,v[:,0],q),u,v)
        return Z
