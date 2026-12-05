"""Compose the mass map with the saved material clock and the true surface in both derivative slots."""
import numpy as np
import r939_match_positive_material_meridian_speeds_by_two_cumulative_integrals_on_whole_open_collars_and_differentiate_the_actual_diffeomorphism_twice as clock
import r939_fit_both_physical_principal_bend_signs_and_the_entire_radius_on_positive_normalized_horizontal_sections_with_two_realized_outer_mirrors as physical

old=physical.old;PER=2*np.pi

class Identity:
    def read(self,x,u):
        return x,u,np.broadcast_to(np.eye(2),(len(x),2,2))

def previous_jet(field,x,u):
    q,a,J=field.read(x,u);out=np.zeros((len(x),2,2,2))
    if np.any(field.previous.c):raise ValueError('This stored parent has an additional material layer')
    idx,B,Du,Duu=clock.circle(u,field.na);c=field.c.reshape(-1,field.na,2)
    z=np.clip(x,field.k[3],field.k[-4]);active=(x>field.k[3])&(x<field.k[-4])
    # Contract the four angular weights before evaluating the three radial derivatives.
    def value(dr,angular):
        R=field.rad(z,nu=dr)[:,3:-3]*active[:,None]
        v=np.zeros((len(x),2))
        for j in range(4):
            v+=angular[:,j,None]*np.einsum('ni,inm->nm',R,c[:,idx[:,j],:])
        v[:,1]*=PER
        return v
    out[:,0,0]=value(2,B);out[:,0,1]=value(1,Du);out[:,1,0]=out[:,0,1];out[:,1,1]=value(0,Duu)
    return q,a,J,out

class Surface:
    def __init__(self,body,previous,transport):
        self.inner=body;self.w=body.w;self.previous=previous;self.map=transport;self.id=Identity()
    def registered(self,x,u,second,shape=False):
        M=self.map.read(x,u);tx=M[0]
        J0=np.zeros((len(x),2,2));J0[:,0,0]=M[1];J0[:,1,0]=M[2];J0[:,1,1]=1.
        if second:q,b,Jp,Hp=previous_jet(self.previous,tx,u)
        else:q,b,Jp=self.previous.read(tx,u)
        A=J0@Jp
        if shape:F=old.joint.tangents(self.inner,self.id,q,b)
        else:F=self.inner.eval(q,b,second)
        T=F['frame']
        if second:
            H=np.einsum('nri,nsj,nijk->nrsk',J0,J0,Hp)
            for i,j,m in ((0,0,3),(0,1,4),(1,0,4),(1,1,5)):H[:,i,j]+=M[m,:,None]*Jp[:,0]
            F['acc']=np.einsum('nri,nsj,nijk->nrsk',A,A,F['acc'])+np.einsum('nrsj,njk->nrsk',H,T)
        if shape:F['shape']=np.einsum('nij,njkd->nikd',A,F['shape'])
        F.update(frame=A@T,mass_det=M[1],physical_z=F['X'][:,2])
        return F
    def eval(self,x,u,second=False):
        return self.registered(x,u,second,False)
    def center_material_tangents(self,f,x,u):
        q,b,Jm=f.read(x,u);F=self.registered(q,b,True,True);T=Jm@F['frame']
        F.update(shape=np.einsum('nij,njkd->nikd',Jm,F['shape']),T=T,I=T@T.transpose(0,2,1),Jm=Jm)
        return F

class Independent:
    """Add signed angular changes while preserving each of the prescribed physical mirror positions."""
    def __init__(self,w,settings):
        self.inner=w
        for k in ('p','r','z','smooth','raw_breaks','width','rk','stops','nseg'):setattr(self,k,getattr(w,k))
        self.degree=settings['correction_frequencies'];self.fq=2*np.arange(self.degree);self.rad=w.spline
        self.ids=np.arange(3,w.spline.c.shape[0]-3)
        self.co=np.zeros((len(self.ids),self.degree));self.grids=settings['guard_stations']
    def operators(self,z,phi):
        x=np.clip((z-self.p.lo)/(self.p.hi-self.p.lo),0,1);L=self.p.hi-self.p.lo
        R=[self.rad(x,nu=k)[:,self.ids]/L**k for k in range(3)]
        m=self.fq[None,:];c=np.cos(phi[:,None]*m);s=np.sin(phi[:,None]*m)
        g=np.sin(2*phi)[:,None]**2;g1=2*np.sin(4*phi)[:,None];g2=8*np.cos(4*phi)[:,None]
        H=g*c;D=g1*c-g*m*s;rho=(g+g2)*c-2*g1*m*s-g*m*m*c
        return [(R[i][:,:,None]*b[:,None,:]).reshape(len(z),-1) for i,b in ((0,H),(1,H),(2,H),(0,D),(1,D),(0,rho))]
    @property
    def delta(self):return self.co
    @delta.setter
    def delta(self,v):self.co=np.array(v,copy=True)
    def support(self,z,phi):
        H=self.inner.support(z,phi);ii=(z>self.p.lo)&(z<self.p.hi)
        if ii.any() and self.co.any():
            A=self.operators(z[ii],phi[ii]);H[:,ii]+=np.stack([v@self.co.ravel() for v in A])
        return H
    def variation(self,z,u):return self.operators(z,u)
    def bump(self,z,u,k):return self.inner.bump(z,u,k)
    def curvature_radius_perturbation(self):
        # Every radial active B-spline is nonnegative and the active sum is at most one.
        # Bound the entire angular polynomial of each control by angular nodes plus a second derivative remainder.
        n=self.grids;u=PER*np.arange(n)/n;m=self.fq[None,:]
        c=np.cos(u[:,None]*m);s=np.sin(u[:,None]*m);g=np.sin(2*u)[:,None]**2
        D2=(g+8*np.cos(4*u)[:,None]-g*m*m)*c-4*np.sin(4*u)[:,None]*m*s
        # sin²(2u) cos(mu) = .5cos(mu) - .25cos((m+4)u) - .25cos((m-4)u).
        amp=lambda k:abs(1-k*k)*k*k
        M=.5*amp(m)+.25*amp(m+4)+.25*amp(m-4)
        rem=(abs(self.co)@M.ravel())*.5*(np.pi/n)**2
        vals=D2@self.co.T
        return float(np.max(np.maximum(0.,-vals.min(axis=0)+rem))),float(np.max(abs(vals).max(axis=0)+rem))

class PreciseOuter(physical.Outer):
    """Recover the exact stored normal directions for a replay and polish new roots before differentiating."""
    def eval(self,x,u,second=False,archived_phi=None):
        self.calls+=1
        chart=old.bearing.chart2(self.p,x,u+self.p.t*np.pi/2)
        z,beta=chart[:,0];J=chart[:,1:3].transpose(2,1,0)
        if np.linalg.det(J).min()<=0:raise ArithmeticError('The physical height-bearing coordinates lost orientation')
        if archived_phi is None:
            initial=super().eval(x,u,False)
            phi=initial['phi'].copy()
            for _ in range(8):
                H=self.w.support(z,phi);h,p,k,hp,b,rho=H
                res=phi-beta+np.arctan2(hp,h)
                if abs(res).max()<3e-14:break
                phi-=res*((h*h+hp*hp)/(h*rho))
        else:phi=np.asarray(archived_phi)
        H=self.w.support(z,phi);h,p,k,hp,b,rho=H
        res=phi-beta+np.arctan2(hp,h)
        if abs(res).max()>(2.05e-8 if archived_phi is not None else 5e-12):
            raise ArithmeticError(f'Actual material-bearing inverse residual {abs(res).max()}')
        F=old.direct.actual(H,z,phi,0.);R=np.hypot(h,hp);s=R/h
        Z,U=J[:,:,0],J[:,:,1];Fq=p/h;Fa=hp/h;v=b/h-p*hp/h**2
        l1=Z*Fq[:,None]+U*Fa[:,None]
        er=np.c_[np.cos(beta),np.sin(beta),0*beta];et=np.c_[-er[:,1],er[:,0],0*beta]
        X=R[:,None]*er;X[:,2]=z
        T=R[:,None,None]*(l1[:,:,None]*er[:,None,:]+U[:,:,None]*et[:,None,:]);T[:,:,2]=Z
        F.update(X=X,frame=T,chart=J,Z=z,phi=phi,H=H,C=H,R=R,bearing_error=abs(res).max())
        if second:
            zz=k/h-Fq*Fq-h/rho*v*v;zu=h/rho*v*s*s;aa=s*s-h/rho*s**4
            A=np.empty((len(x),2,2,3))
            for i,j,col in ((0,0,3),(0,1,4),(1,1,5)):
                zj,uj=chart[:,col]
                l2=zz*Z[:,i]*Z[:,j]+zu*(Z[:,i]*U[:,j]+U[:,i]*Z[:,j])+aa*U[:,i]*U[:,j]+Fq*zj+Fa*uj
                v1=R*(l2+l1[:,i]*l1[:,j]-U[:,i]*U[:,j]);v2=R*(l1[:,i]*U[:,j]+l1[:,j]*U[:,i]+uj)
                val=v1[:,None]*er+v2[:,None]*et;val[:,2]=zj;A[:,i,j]=A[:,j,i]=val
            F['acc']=A
        return F
