"""Genuine full-torus rolling, angular Jacobi field, and variation at actual material targets."""
import numpy as np
from rolling_true_lip_geometry import Geometry,perp,wedge,rotate,inner

def transform(M,v):
    return np.einsum("nij,nj->ni",M,v)

def transform_many(M,v):
    return np.einsum("nij,nkj->nki",M,v)

class Sweep:
    """read(t,x,q) and variation(t,x,q) evaluate the same original full Cartesian immersion."""
    def __init__(self,read,phase,x0,q,variation=None):
        self.read=read;self.t=phase;self.q=np.asarray(q);self.var=variation
        self.x0=x0;x=np.full_like(self.q,x0,dtype=float)
        g=Geometry(read(0.,x,self.q));h=Geometry(read(phase,x,self.q))
        theta=h.rim_angle-g.rim_angle
        a=h.L[:,:,1]-rotate(g.L[:,:,1],theta)
        self.b0=h.rim_connection-g.rim_connection
        self.seed=np.column_stack((x,self.q,theta,a,self.b0,np.zeros(len(x))))
        self.nvar=0
        if variation is not None:
            _,_,gr=g.variation(variation(0.,x,self.q))
            _,_,hr=h.variation(variation(phase,x,self.q))
            self.nvar=gr.shape[1]
            zs=np.zeros((len(x),self.nvar,3));zs[:,:,2]=hr-gr
            self.seed=np.concatenate((self.seed,zs.reshape(len(x),-1)),axis=1)
    def site(self,x,z,observe):
        xs=np.full_like(self.q,x,dtype=float);y=z[:,:2];theta=z[:,2];a=z[:,3:5];b=z[:,5];I=z[:,6]
        g=Geometry(self.read(0.,xs,self.q))
        jh=self.read(self.t,y[:,0],y[:,1]);h=Geometry(jh)
        pu=rotate(g.L[:,:,0],theta);pv=rotate(g.L[:,:,1],theta)
        yc=transform(h.E,pu);jv=pv+a
        om=inner(h.omega,yc)
        Q=h.K*wedge(pu,jv)-g.K*g.D
        d0=np.column_stack((yc,g.omega[:,0]-om,b[:,None]*perp(pu)-om[:,None]*perp(a),-Q,self.b0-b))
        obs=None
        if observe:
            trans=np.linalg.norm(a,axis=1)/g.L[:,1,1]
            cn=inner(a,pu)/(g.lt*g.L[:,1,1])
            dn=wedge(pu,a)/(g.lt*g.L[:,1,1])
            uu=cn**2+2*dn+dn**2
            op=(abs(uu)+np.sqrt(uu*uu+4*cn*cn))/2
            obs=dict(y=y.copy(),frame_angle=theta.copy(),angular_defect=a.copy(),angular_connection=b.copy(),
                 double_curvature_primitive=I.copy(),curvature_measure=Q,source_area=g.D,source_width=g.L[:,1,1],source_tangent_turn=g.omega[:,0],
                 signed_area_measure=wedge(pu,jv)-g.D,source_radial_speed=g.lt,
                 physical_curvature_difference=h.K-g.K,transverse_strain=trans,exact_Gram_operator=op,
                 signed_area_ratio=1+dn,mixed_shear=cn,
                 first_map_jacobian=np.stack((yc,transform(h.E,jv)),axis=2),
                 physical_world_position=jh[:,0,:])
        if not self.nvar:return d0,obs
        Cg,mg,_=g.variation(self.var(0.,xs,self.q))
        Ch,mh,_=h.variation(self.var(self.t,y[:,0],y[:,1]))
        variations=z[:,7:].reshape(len(z),self.nvar,3)
        zz=variations[:,:,:2];beta=variations[:,:,2]
        gu=g.L[:,:,0]
        ug=np.einsum("nkij,nj->nki",Cg,gu)
        uh=np.einsum("nkij,nj->nki",Ch,pu)
        dz=beta[:,:,None]*perp(pu)[:,None,:]+rotate(ug,theta[:,None])-uh-om[:,None,None]*perp(zz)
        db=-h.K[:,None]*wedge(pu[:,None,:],zz)+mg[:,:,0]-np.einsum("nki,ni->nk",mh,yc)
        dr=np.concatenate((dz,db[:,:,None]),axis=2)
        if observe:
            zc=transform_many(h.E,zz)
            obs["position_variation"]=zc
            obs["angle_variation"]=beta-inner(h.omega[:,None,:],zc)-Ch[:,:,1,0]+Cg[:,:,1,0]
            jp=transform(h.E,jv)
            etax=mg[:,:,0]-np.einsum("nki,ni->nk",mh,yc)+h.K[:,None]*wedge(zz,pu[:,None,:])
            etaq=mg[:,:,1]-np.einsum("nki,ni->nk",mh,jp)+h.K[:,None]*wedge(zz,jv[:,None,:])
            obs["curvature_shape_current"]=np.stack((etax,etaq),axis=2)
            obs["area_shape_current"]=np.stack((wedge(zz,pu[:,None,:]),wedge(zz,jv[:,None,:])),axis=2)
            obs["area_shape_volume"]=np.trace(Ch,axis1=2,axis2=3)*wedge(pu,jv)[:,None]-np.trace(Cg,axis1=2,axis2=3)*g.D[:,None]
        return np.concatenate((d0,dr.reshape(len(z),-1)),axis=1),obs
    def integrate(self,stations,max_step):
        points=np.asarray(stations,dtype=float)
        if len(points)==0 or abs(points[0]-self.x0)>1.e-13:raise ValueError("true rolling stations must start at the seeded rim")
        delta=np.diff(points)
        if np.any(delta<0) and np.any(delta>0):raise ValueError("intrinsic rolling stations must be ordered")
        state=self.seed.copy();rows=[];last=points[0]
        for target in points:
            span=target-last;n=max(1,int(np.ceil(abs(span)/max_step)))
            if span:
                step=span/n
                for k in range(n):
                    x=last+k*step
                    v1=self.site(x,state,False)[0]
                    v2=self.site(x+.5*step,state+.5*step*v1,False)[0]
                    v3=self.site(x+.5*step,state+.5*step*v2,False)[0]
                    v4=self.site(x+step,state+step*v3,False)[0]
                    state=state+(step/6)*(v1+2*v2+2*v3+v4)
                    if not np.all(np.isfinite(state)):raise ArithmeticError("nonfinite full physical rolling state")
            rows.append(self.site(target,state,True)[1]);last=target
        return {k:np.stack([r[k] for r in rows]) for k in rows[0]}
