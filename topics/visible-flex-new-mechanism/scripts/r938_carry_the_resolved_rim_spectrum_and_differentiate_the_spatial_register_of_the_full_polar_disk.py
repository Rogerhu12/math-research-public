"""Keep the full registered high-angle Hopf data during a new whole-disk development."""
import numpy as np
from scipy.special import roots_laguerre,roots_legendre
from r938_eliminate_the_signed_Hopf_moments_on_one_entire_regular_polar_disk import FullDisk


class ExpandedDisk(FullDisk):
    def __init__(self,g,spectral,cfg):
        first=cfg['first_high_mode']//2
        super().__init__(g,spectral[:first],cfg)
        self.spectral=spectral;self.high=np.arange(first,len(spectral),dtype=int)*2
        self.fixed=spectral[first:]
        self.ord=cfg['tail_laguerre_order'];self.work={}
    def factors(self,order):
        if order in self.work:return self.work[order]
        # Integral x^m f(x) dx becomes the non-concentrated exp(-z) dz rule with x=exp(-z/(m+1)).
        k=self.high[:,None];t,w=roots_laguerre(order);x=np.exp(-t[None,:]/(k+1))
        q,d,_=self.g.jet(x);D=2*x*d-(k+1)*q
        q1=self.g.jet(1.)[0];f0=self.fixed[:,0]/q1**3
        den=(((1-x)*D*D)@w)/(self.high+1)
        proj=(D@w)/(self.high+1)
        if np.min(den)<1.e-11:raise ValueError('Unresolved high moment denominator')
        fac=(self.fixed[:,2]-(q1+proj)*f0)/den
        self.work[order]=(f0,fac)
        return f0,fac
    def data_block(self,x,k,base,fac):
        q,d,dd=self.g.jet(x);D=2*x*d-(k+1)*q
        f=base+(1-x)*D*fac
        df=(-D+(1-x)*((1-k)*d+2*x*dd))*fac
        return q,d,f,df
    def tail(self,r,u,extra):
        r=np.asarray(r);u=np.asarray(u);x=r[:,None]**2
        order=self.ord+extra;f0,fac=self.factors(order);lg,lw=roots_laguerre(order);gl,gw=roots_legendre(16)
        vals=np.zeros((3,len(r),len(u)));qbase=self.g.jet(r*r)[0]
        dense=len(u)>max(self.high)+1 and np.max(abs(u-u[0]-np.pi*np.arange(len(u))/len(u)))<3e-13
        fourier=np.zeros((3,len(r),len(u)//2+1),complex) if dense else None
        for idx in range(0,len(self.high),64):
            I=slice(idx,idx+64);kv=self.high[I];k=kv[None,:];f=f0[I][None,:];a=fac[I][None,:]
            q,d,ff,_=self.data_block(x,k,f,a)
            rad=r[:,None]**np.maximum(k-2,0)
            # Drop only if the actual floating powers vanish throughout the entire group.
            if not rad.any():continue
            h=q**3*rad*x*ff
            fac_t=np.exp(-lg[None,None,:]/(k[...,None]+2))
            y=x[...,None]*fac_t
            qv,dv,v,vp=self.data_block(y,k[...,None],f[...,None],a[...,None])
            nm=(rad*x*x/(k+2))*((qv*vp+3*dv*v)@lw)
            pm=np.broadcast_to(self.fixed[I,1],rad.shape).copy()
            for lo,hi in ((x,np.maximum(x,self.g.cut)),(np.maximum(x,self.g.cut),np.ones_like(x))):
                mid=(lo+hi)/2;half=(hi-lo)/2;y=mid[...,None]+half[...,None]*gl
                qv,dv,v,vp=self.data_block(y,k[...,None],f[...,None],a[...,None])
                pm-=half*(((k[...,None]*qv+3*y*dv)*v+y*qv*vp)@gw)
            pm*=rad
            if dense:
                phase=np.exp(1j*kv*u[0])*len(u);ii=kv//2
                fourier[0][:,ii]=h*phase
                fourier[1][:,ii]=.5*qbase[:,None]**2*(pm+nm)*phase
                fourier[2][:,ii]=-.5j*qbase[:,None]**2*(pm-nm)*phase
                continue
            ang=kv[:,None]*u[None,:];co=np.cos(ang);si=np.sin(ang)
            vals[0]+=2*h@co;vals[1]+=(qbase[:,None]**2*(pm+nm))@co;vals[2]+=(qbase[:,None]**2*(pm-nm))@si
        return np.fft.irfft(fourier,n=len(u),axis=-1) if dense else vals
    def affine(self,r,u,extra=0):
        vals=super().affine(r,u,extra);vals[...,0]+=self.tail(r,u,extra)
        return vals
    def fields(self,r,u,control,extra=0):
        return super().fields(r,u,control,extra)+self.tail(r,u,extra)


def hat(x):
    x=np.asarray(x);a,b,c=np.moveaxis(x,-1,0);z=a*0
    return np.stack((z,-c,b,c,z,-a,-b,a,z),axis=-1).reshape((*x.shape[:-1],3,3))


def skewjets(v):
    from scipy.spatial.transform import Rotation
    t=np.linalg.norm(v,axis=-1);S=hat(v);S2=S@S
    c=.5*np.sinc(t/(2*np.pi))**2
    s=np.empty_like(t);s[:]=1/6-t*t/120+t**4/5040
    np.divide(1-np.sinc(t/np.pi),t*t,out=s,where=t>.015)
    return Rotation.from_rotvec(v).as_matrix(),np.eye(3)-c[:,None,None]*S+s[:,None,None]*S2


class PhysicalLeastSquares:
    """Differentiate the same meridian rotations and midpoint positions used for the rim residual."""
    def __init__(self,disk,sh,axes,parameters,H,cfg):
        from r938_select_one_regular_pole_and_two_true_mirror_meridians_from_an_entire_registered_waist_rim import Boundary
        self.disk=disk;self.height=H
        count,angles=cfg['spatial_fit_grid']
        nodes=np.unique(np.r_[np.linspace(0.,1.,count),np.sqrt(disk.g.cut)])
        mid=(nodes[:-1]+nodes[1:])/2;self.length=np.diff(disk.g.arclength(nodes,48))
        u=2*np.pi*np.arange(angles)/angles
        self.bd=Boundary(sh,u);M=disk.affine(mid,u)
        self.generator=np.stack((M[0]+M[1],M[2],0*M[1]),axis=-2)
        read=axes.read(parameters)
        self.desired_n=np.stack([np.interp(mid,axes.r,read['n'][:,i]) for i in (0,1)],axis=1)
        self.axis_cols=self.generator[:,[0,angles//4],0]
        self.cfg=cfg
    def rim(self,z,with_jacobian):
        init=self.bd.start;F=init.copy();X=np.zeros_like(self.bd.X);X[:,2]+=self.height
        C=len(z)-1;A=len(F);D=np.zeros((A,3,C));dX=np.zeros_like(D)
        for ds,M in zip(self.length,self.generator,strict=True):
            omega=(M@z)*ds;rot,JR=skewjets(omega);half,Jh=skewjets(omega/2)
            Fh=F@half
            X+=ds*Fh[:,:,1]
            if with_jacobian:
                dOm=M[...,1:]*ds
                Dh=half.swapaxes(1,2)@D+Jh@(dOm/2)
                # b cross e_2=(-b_z,0,b_x).
                dX+=ds*(Fh@np.stack((-Dh[:,2],0*Dh[:,0],Dh[:,0]),axis=1))
                D=rot.swapaxes(1,2)@D+JR@dOm
            F=F@rot
        out=[X-self.bd.X,F[:,:,1]-self.bd.end[:,:,1],F[:,:,0]-self.bd.end[:,:,0]]
        if with_jacobian:
            dT=F@np.stack((-D[:,2],0*D[:,0],D[:,0]),axis=1)
            dE=F@np.stack((0*D[:,0],D[:,2],-D[:,1]),axis=1)
            return out,[dX,dT,dE]
        return out
    def fit(self,z,out,doc,save,alternatives=()):
        from r938_fit_a_whole_regular_positive_core_and_free_transition_to_the_registered_relief_shoulder import archive
        nr,nu=self.cfg['work_grid']
        r=np.unique(np.r_[(1-np.cos(np.linspace(0,np.pi,nr)))/2,np.sqrt(self.disk.g.cut)])
        u=np.pi*(np.arange(nu)+.317)/nu
        A=self.disk.affine(r,u);K=self.disk.g.geometry(r)[2][:,None]
        B=self.cfg['shape_cap'];weights=self.cfg['physical_weights']
        C=len(z)-1
        def read(zz,ja):
            H,re,im=A@zz
            e=H**2-re**2-im**2-K;d=np.hypot(re,im);kap=abs(H)+d
            axes=self.axis_cols@zz-self.desired_n
            rim=self.rim(zz,ja)
            if ja:R,Jrim=rim
            else:R=rim
            vals=[e,np.maximum(kap-B,0),axes,*R]
            v=[];M=[]
            if ja:
                rad=np.maximum(d,1e-13)
                ax=A[...,1:]
                tangent=2*(H[...,None]*ax[0]-re[...,None]*ax[1]-im[...,None]*ax[2])
                kg=np.sign(H)[...,None]*ax[0]+(re[...,None]*ax[1]+im[...,None]*ax[2])/rad[...,None]
                deriv=[tangent,(kap>B)[...,None]*kg,self.axis_cols[...,1:],*Jrim]
            for j,arr in enumerate(vals):
                c=weights[j]/np.sqrt(arr.size)
                v.append(c*arr.ravel())
                if ja:M.append(c*deriv[j].reshape(-1,C))
            V=np.concatenate(v)
            return float(V@V),np.array([np.max(abs(q)) for q in vals]),V,(np.vstack(M) if ja else None)
        route=doc['physical_steps']
        A0=self.axis_cols[...,1:].reshape(-1,C);target=(self.desired_n-self.axis_cols[...,0]).ravel()
        scales=np.maximum(np.linalg.norm(A0,axis=0),1e-5)
        Af=A0/scales
        dz=np.linalg.solve(Af.T@Af+.01*np.eye(C),Af.T@target)/scales
        seeds=[('neutral',z),('axis-linear',np.r_[1.,dz]),*alternatives]
        choice=None;doc['pose_starts']=[]
        for name,y in seeds:
            base,pk,_,_=read(y,False)
            doc['pose_starts'].append(dict(name=name,weighted_cost=base,peaks=pk))
            if choice is None or base<choice[0]:choice=(base,y.copy(),name)
        z=choice[1];doc['chosen_seed']=choice[2];save()
        lo=read(z,True)
        test=np.cos(np.arange(C)+.238);test/=np.linalg.norm(test)
        dz=np.r_[0.,test]*2.e-6;delta=(read(z+dz,False)[2]-read(z-dz,False)[2])/(4e-6)
        doc['full_first_variation']=float(np.linalg.norm(delta-lo[3]@test)/max(1e-12,np.linalg.norm(delta)));save()
        for i in range(self.cfg['physical_steps']):
            cost,peak,R,M=read(z,True);scale=np.maximum(np.linalg.norm(M,axis=0),1e-5);J=M/scale
            dy=np.linalg.solve(J.T@J+self.cfg['damping']*np.eye(C),-J.T@R)/scale
            best=(cost,z,0.,peak)
            for f in (1.,.5,.25,.125,.0625,.03125):
                y=z.copy();y[1:]+=f*dy;nc,pk,_,_=read(y,False)
                if nc<best[0]-1e-12:best=(nc,y,f,pk)
            cost,z,f,peak=best
            state=archive(out,'registered-pose-step-%02d'%i,control=z,weights=weights,cost=cost,peaks=peak)
            route.append(dict(step=i,accepted=f,weighted_cost=cost,peak_Gauss_shape_axis_X_T_e=peak,state=state));save()
            if not f:break
        return z
