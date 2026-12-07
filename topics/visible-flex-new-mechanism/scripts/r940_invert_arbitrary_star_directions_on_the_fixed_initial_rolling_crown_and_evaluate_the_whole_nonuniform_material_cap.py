"""Invert incoming spatial directions on the fixed radial reference, including its true y=.30 boundary."""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
import r940_evaluate_the_relative_signed_distance_smoothing_of_the_complete_initial_rolling_sphere_in_orthonormal_physical_tangent_charts as core
g=core.g
class RadialInitial(core.Initial):
    def make_directions(self):
        if hasattr(self,'bearing'):return
        self.prepare_tree()
        self.bgrid=np.r_[self.grid,self.cycle]
        C,T,U,k,Q=self.profile(self.bgrid);v=C-core.O
        self.bearing=np.unwrap(np.arctan2(v[:,2],v[:,0]))
        if np.min(np.diff(self.bearing))<=0 or abs(self.bearing[-1]-self.bearing[0]-2*np.pi)>3.e-12:
            raise ArithmeticError('incoming bearing is not a single positive circle')
        self.poly=Q[:-1][:,[0,2]]
        self.py0=self.poly[:,1];self.py1=np.roll(self.py0,-1);self.pdx=np.roll(self.poly[:,0],-1)-self.poly[:,0]
        l=np.linspace(0,self.cycle,960,endpoint=False);w=np.linspace(0.,1.,33)
        F=self.frame(l);theta=F[-1][:,None]*w
        n=-F[2][:,None,:]*np.cos(theta)[:,:,None]+F[-2][:,None,:]*np.sin(theta)[:,:,None]
        X=F[10][:,None,:]+core.r*n
        d=X-core.O;rho=np.linalg.norm(d,axis=2)
        self.ray_tree=cKDTree((d/rho[:,:,None]).reshape(-1,3))
        self.ray_l=np.repeat(l,len(w));self.ray_h=rho.ravel();self.ray_frac=np.tile(w,len(l))
    def label_for_bearing(self,beta):
        self.make_directions()
        th=(np.ravel(beta)-self.bearing[0])%(2*np.pi)+self.bearing[0]
        s=np.interp(th,self.bearing,self.bgrid)
        dx=np.cos(th);dz=np.sin(th)
        for _ in range(5):
            C,T,U,k,Q=self.profile(s);C=C-core.O
            f=C[:,0]*dz-C[:,2]*dx
            jac=T[:,0]*dz-T[:,2]*dx
            if np.min(abs(jac))<1.e-10:raise ArithmeticError('planar star inverse lost transversality')
            step=f/jac;s-=step
            if np.max(abs(step),initial=0)<4.e-14:break
        return np.remainder(s,self.cycle)
    def sphere_membership(self,P):
        # At a distance larger than the arclength mesh error the straight winding polygon
        # is homotopic to the true inward curve off this point. Near it use the actual normal foot.
        Q=core.C0+core.S*core.normalize(P-core.C0)
        q=Q[:,[0,2]];distance,ind=self.tree.query(q)
        close=distance<2*(1+core.r)*self.cycle/len(self.grid)
        inside=np.zeros(len(q),bool);ii=np.flatnonzero(~close)
        a=self.poly
        for i in ii:
            x,z=q[i];cross=np.flatnonzero((self.py0>z)!=(self.py1>z))
            at=a[cross,0]+(z-self.py0[cross])*self.pdx[cross]/(self.py1[cross]-self.py0[cross])
            inside[i]=np.count_nonzero(at>x)%2==1
        if close.any():inside[close]=self.roof_valid(P[close],self.grid[ind[close]])
        return inside,q
    def _canal_inverse(self,u):
        _,seed=self.ray_tree.query(u,k=3)
        n=len(u);l=self.ray_l[seed[:,0]].copy();rho=self.ray_h[seed[:,0]].copy()
        for it in range(18):
            C,T,U,k,Q,b,m,w,a,mp,P,t,v,phi=self.frame(l)
            d=core.O+rho[:,None]*u-P;z=T+m[:,None]*core.ey
            f1=core.dot(d,z);f2=(core.dot(d,d)-core.r**2)/2
            j11=-a*w*w+k*core.dot(d,U)+mp*d[:,1];j12=core.dot(u,z)
            j21=-a*f1;j22=core.dot(d,u);det=j11*j22-j12*j21
            small=abs(det)<1.e-12;det=np.where(small,1.,det)
            dl=(-f1*j22+j12*f2)/det;dr=(j21*f1-j11*f2)/det
            damp=np.maximum(1,np.maximum(np.abs(dl)/.22,np.abs(dr)/.30))
            l+=np.where(small,0.,dl/damp);rho+=np.where(small,0.,dr/damp)
            if max(abs(dl).max(initial=0),abs(dr).max(initial=0))<3.e-14:break
        def unpack():
            C,T,U,k,Q,b,m,w,a,mp,P,t,v,phi=self.frame(l);d=core.O+rho[:,None]*u-P
            theta=np.arctan2(core.dot(d,v),-core.dot(d,U));ratio=theta/phi
            err=np.maximum(np.abs(np.linalg.norm(d,axis=1)-core.r),np.abs(core.dot(d,t)))
            return ratio,err
        ratio,err=unpack()
        fallback=np.flatnonzero((err>3.e-12)|(ratio< -3.e-11)|(ratio>1+3.e-11)|(rho<0))
        for i in fallback:
            # The constrained search is only an initializer. It is accepted after direct ray validation.
            basis=core.plane(u[i:i+1])[0]
            def fun(a):
                X=self.raw('canal',[a[0]],[a[1]])[0][0]
                return basis@(X-core.O)
            best=None
            for j in seed[i]:
                fit=least_squares(fun,[self.ray_l[j],np.clip(self.ray_frac[j],1.e-8,1-1.e-8)],
                            bounds=([-np.inf,0.],[np.inf,1.]),ftol=1.e-14,xtol=1.e-14,gtol=1.e-14,max_nfev=80)
                xx=self.raw('canal',[fit.x[0]],[fit.x[1]])[0][0];d=xx-core.O
                if d@u[i]<=0:continue
                cost=np.max(abs(d-u[i]*(d@u[i])))
                if best is None or cost<best[0]:best=(cost,fit.x[0],d@u[i])
            if best is None or best[0]>2.e-10:raise ArithmeticError(('canal directional inverse',i,best))
            l[i]=best[1];rho[i]=best[2]
        ratio,err=unpack()
        if err.max(initial=0)>2.e-10 or np.any((ratio< -2.e-9)|(ratio>1+2.e-9)):
            raise ArithmeticError(('canal inverse residual',err.max(),ratio.min(),ratio.max()))
        return np.remainder(l,self.cycle),np.clip(ratio,0,1)
    def directions(self,u,order=3,solid_angle_weight=None):
        self.make_directions();u=core.normalize(np.atleast_2d(np.asarray(u,float)))
        if not np.isfinite(u).all() or np.min(u[:,1])<0:raise ValueError('nonzero upper hemisphere directions required')
        n=len(u);h=np.linalg.norm(u[:,[0,2]],axis=1);kind=np.full(n,-1,int)
        q=np.zeros(n);v=np.zeros(n);ii=np.flatnonzero(h>1.e-12)
        if len(ii):
            l=self.label_for_bearing(np.arctan2(u[ii,2],u[ii,0]));F=self.frame(l);d=F[0]-core.O
            rho=np.linalg.norm(d[:,[0,2]],axis=1)/h[ii];y=rho*u[ii,1]
            wall=y<=F[5];ids=ii[wall];kind[ids]=0;q[ids]=l[wall];v[ids]=y[wall]
        ii=np.flatnonzero(kind<0)
        if len(ii):
            z=core.O-core.C0;b0=u[ii]@z;rs=-b0+np.sqrt(b0*b0+(core.S+core.r)**2-z@z)
            P=core.O+rs[:,None]*u[ii];inside,xy=self.sphere_membership(P)
            ids=ii[inside];kind[ids]=2;q[ids]=xy[inside,0];v[ids]=xy[inside,1]
        ii=np.flatnonzero(kind<0)
        if len(ii):
            l,t=self._canal_inverse(u[ii]);q[ii]=l;v[ii]=t;kind[ii]=1
        fields={}
        for k,name in enumerate(['wall','canal','roof']):
            ids=np.flatnonzero(kind==k)
            if not len(ids):continue
            z=self.chart(name,q[ids],v[ids],order=order)
            for key,w in z.items():
                dim=1 if key in ('W','physical_W') else 0
                if key not in fields:
                    shape=list(w.shape);shape[dim]=n;fields[key]=np.empty(shape,w.dtype)
                if dim:fields[key][:,ids]=w
                else:fields[key][ids]=w
        rad=np.linalg.norm(fields['W'][0]-core.O,axis=1);nu=core.dot(fields['N'],u)
        fields.update(weight=rad**2/nu,requested_direction=u,patch=kind,raw_q=q,raw_v=v)
        if solid_angle_weight is not None:fields['weight']*=np.broadcast_to(solid_angle_weight,(n,))
        err=np.max(np.linalg.norm(fields['spherical_direction']-u,axis=1),initial=0)
        if err>3.e-10:raise ArithmeticError(('raw direction mismatch',err))
        return fields
    def cap_disk(self,beta,t,edge=.30,order=3,parameter_weight=None):
        beta,t=np.broadcast_arrays(np.asarray(beta,float),np.asarray(t,float));beta=beta.ravel();t=t.ravel()
        if np.any((t<0)|(t>1)) or not 0<edge<.38:raise ValueError('cap disk chart or literal cut')
        l=self.label_for_bearing(beta);F=self.hard(l,l*0+edge)[0]
        cb=edge/np.linalg.norm(F-core.O,axis=1);cy=1-t*(1-cb);sn=np.sqrt(np.maximum(0,1-cy**2))
        u=np.column_stack((sn*np.cos(beta),cy,sn*np.sin(beta)))
        w=(1-cb)*(1 if parameter_weight is None else np.broadcast_to(parameter_weight,t.shape))
        out=self.directions(u,order=order,solid_angle_weight=w);out.update(disk_beta=beta,disk_radius=t,edge_material_l=l)
        return out
