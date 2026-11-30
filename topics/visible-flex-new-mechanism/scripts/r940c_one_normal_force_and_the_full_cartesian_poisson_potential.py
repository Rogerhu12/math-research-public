"""One scalar normal force, one fixed material Laplacian and three actual Cartesian coordinates."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import cho_factor,cho_solve,null_space
from scipy.spatial.transform import Rotation
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import sphere,basis,times,chain
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def refined_rule(mer,k):
    length=mer.total+1.13;seam=mer.total/length
    sites=np.array([.49,.510,.518,.522,.526,.535,.55,.65,.675,.6916744186046512,.705,.735])
    inner=mer.chart('upper',sites)[0]
    cuts=np.pi*np.unique(np.r_[0.,mer.ends*seam,inner*seam,1.])
    z,w=leggauss(8);ts=[];wt=[]
    for a,b in zip(cuts[:-1],cuts[1:],strict=True):
        t=(a+b+(b-a)*z)/2;ts.extend(t);wt.extend((b-a)*w*np.sin(t)/2)
    t=np.asarray(ts);x=t/(np.pi*seam);free=np.flatnonzero(x<1.);last=np.flatnonzero(x>=1.)
    names=np.empty(len(t),dtype=object);val=np.empty_like(t);der=np.empty_like(t)
    for nm,i,v,ds,_ in mer.split(x[free]):
        ii=free[i];names[ii]=nm;val[ii]=v;der[ii]=ds/(np.pi*seam)
    names[last]='upper-disk';val[last]=length*(1-t[last]/np.pi);der[last]=-length/np.pi
    phase=.319*2*np.pi/k
    rings=[(str(n),float(r),phase) for n,r in zip(names,val,strict=True)]
    p=phase+np.arange(k)*2*np.pi/k
    return rings,np.repeat(t,k),np.tile(p,len(t)),np.repeat(der,k),np.repeat(wt,k)*(2*np.pi/k)

def augmented_basis(mer,S,degree):
    harmonics=basis(S,degree)[0];parts=[]
    z=S[:,:,2];x=S[:,:,0];y=S[:,:,1];one=np.zeros_like(z);one[:,0]=1.
    chart_rate=np.pi*mer.total/(mer.total+1.13)
    for site0,width_t in ((.522,.02),(.6916744186046512,.053)):
        phi=chart_rate*mer.chart('upper',np.array([site0,site0-width_t,site0+width_t]))[0]
        centre=np.cos(phi[0]);width=max(.002,abs(np.cos(phi[1])-np.cos(phi[2]))/2)
        h=z.copy();h[:,0]-=centre
        envelope=chain(-.5*times(h,h)/width**2,np.exp,np.exp,np.exp)
        sc=max(.1,abs(np.sin(phi[0])))
        for wave in (one,x/sc,y/sc,(times(x,x)-times(y,y))/sc**2,2*times(x,y)/sc**2):
            parts.append(times(envelope,wave))
    return np.concatenate((harmonics,np.stack(parts,axis=-1)),axis=-1)


def covariants(q,n):
    B=q[:,[3,4,4,5]].reshape(-1,2,2,3)
    return np.einsum('nijd,nd->nij',B,n)


class Force:
    @measured('C_full_material_closed_normal_force_weak_operator_and_actual_parent_curvatures')
    def __init__(self,old,mer,k,A,degree):
        rr,t,p,dt,w=refined_rule(mer,k);ix=[]
        for row in rr:
            j=site(old.names,old.material,row)
            ix.extend(j-j%k+(j%k+np.arange(k))%k)
        ix=np.asarray(ix);rho=np.sin(t);g0=old.metric[ix];g=g0.copy()
        u=np.stack((dt,1/rho),axis=1);g*=u[:,:,None]*u[:,None,:]
        self.sw=w*np.sqrt(np.linalg.det(g));self.area=self.sw.sum();self.w=self.sw/self.area
        self.S=augmented_basis(mer,sphere(t,p,np.ones_like(t),np.zeros_like(t)),degree)
        self.Z=self.S[:,0,1:];self.F=np.column_stack((self.S[:,0,:36],self.S[:,0,(degree+1)**2:]))
        self.L=np.linalg.inv(np.linalg.cholesky(g));self.Ds=self.L@(self.S[:,1:3,1:]*np.stack((np.ones_like(t),1/rho),axis=1)[:,:,None])
        # Enforce the same quadrature-mean gauge in all vector components.
        self.zbar=self.w@self.Z;self.Zc=self.Z-self.zbar
        K=np.einsum('nim,n,nik->mk',self.Ds,self.w,self.Ds,optimize=True)
        self.diag=np.sqrt(np.diag(K))
        if not np.all(np.isfinite(self.diag)&(self.diag>0)):raise ValueError('invalid Poisson energy column')
        self.K=cho_factor(K/(self.diag[:,None]*self.diag[None,:]));self.phase=[];self.D=old.old_d if hasattr(old,'old_d') else None
        scale=np.sqrt(np.linalg.det(g0))
        for j in range(0,k,k//A):
            q=old.current(old.shift(ix,-j),j);tans=q[:,1:3]
            T=self.L@(tans*u[:,:,None]);area=np.cross(tans[:,0],tans[:,1])
            density=np.linalg.norm(area,axis=1);N=area*np.sign(dt)[:,None]/density[:,None]
            h=tans@tans.swapaxes(1,2);second=covariants(q,N)
            mean2=np.einsum('nij,nji->n',np.linalg.inv(h),second)
            self.phase.append((q[:,0],T,N,mean2*density/scale))
        X=self.phase[0][0];self.centre=self.w@X;self.xx=X-self.centre
        if self.D is None:self.D=2*np.max(np.linalg.norm(self.xx,axis=1))
        e,V=np.linalg.eigh((self.xx*self.w[:,None]).T@self.xx)
        V[:,-1]*=1. if np.linalg.det(V)>0 else -1.
        self.axes=V;self.rad=self.xx@V/max(self.D,1e-7)
        self.A=len(self.phase)
    def poisson(self,rhs):
        return cho_solve(self.K,rhs/self.diag[:,None])/self.diag[:,None]
    def desired(self,j,amount,variant):
        n=self.phase[j][2];b=2*np.pi*j/self.A;x=self.rad
        e=(1-np.cos(b))/2;v=self.axes
        if variant==0:
            w=(e*np.tanh(4*x[:,2]))[:,None]*v[:,0]+(.5*np.sin(b)*np.tanh(5*x[:,0]))[:,None]*v[:,1]
        else:
            w=(np.sin(b)*np.tanh(5*x[:,1]))[:,None]*v[:,2]+(e*np.tanh(5*(x[:,2]-.08)))[:,None]*v[:,1]
        return Rotation.from_rotvec(amount*w).apply(n)
    def correction(self,j,amount,variant,reg):
        W=self.w;F=self.F;Ds=self.Ds;_,T,_,force=self.phase[j];n=self.desired(j,amount,variant)
        # Zero resultant force in all three world axes, with no arbitrary gauge mass.
        C=(n*W[:,None]).T@F;U,s,Vt=np.linalg.svd(C,full_matrices=False)
        use=s>max(1e-12,s[0]*1e-10)
        shift=Vt[use].T@((U[:,use].T@((n*W[:,None]).T@force))/s[use])
        base=force-F@shift;Z=null_space(C,rcond=1e-10);free=F@Z
        target=(n*base[:,None]*W[:,None])
        parent=np.einsum('nim,n,nid->md',Ds,W,T,optimize=True)
        c0=self.poisson(-self.Zc.T@target-parent)
        rhs=-np.einsum('nm,n,nd,nk->mdk',self.Zc,W,n,free,optimize=True)
        cols=self.poisson(rhs.reshape(rhs.shape[0],-1)).reshape(rhs.shape)
        T0=T+Ds@c0;J=np.einsum('nim,mdk->nidk',Ds,cols,optimize=True)
        O=np.einsum('nidk,nd->nik',J,n)
        loss=J.reshape(-1,J.shape[-1]);r=np.zeros(J.shape[-1])
        baseH=(loss*np.repeat(W,6)[:,None]).T@loss
        force_normal=6.*np.einsum('nik,n,nil->kl',O,W,O,optimize=True)
        def terms(v):
            B=T0+np.einsum('nidk,k->nid',J,v)
            g=B@B.swapaxes(1,2);err=g-np.eye(2);normal=np.einsum('nid,nd->ni',B,n)
            val=float(W@np.sum(err**2,axis=(1,2))+6*(W@np.sum(normal**2,axis=1))+reg*(v@baseH@v))
            return B,err,normal,val
        initial=terms(r)[-1]
        for _ in range(5):
            B,e,normal,val=terms(r);X=np.einsum('nidk,njd->nijk',J,B);X+=X.swapaxes(1,2).copy()
            m=np.linalg.norm(e,axis=(1,2));w=W*(.25+.75*m/max(1.e-10,m.max()))
            gram=np.einsum('nijk,n,nijl->kl',X,w,X,optimize=True)+force_normal+reg*baseH
            grad=np.einsum('nijk,n,nij->k',X,w,e,optimize=True)+6*np.einsum('nik,n,ni->k',O,W,normal)+reg*baseH@r
            d=-np.linalg.solve(gram+1.e-7*np.eye(len(r)),grad)
            for s0 in (1.,.5,.2,.065,.02):
                if terms(r+s0*d)[-1]<val:r+=s0*d;break
            else:break
        coeff=c0+np.einsum('mdk,k->md',cols,r)
        actual=base+free@r;B,e,normal,last=terms(r)
        residual=(self.Zc*W[:,None]).T@(n*actual[:,None])+np.einsum('nim,n,nid->md',Ds,W,B,optimize=True)
        src=n*actual[:,None]
        dc=np.zeros((self.Z.shape[1]+1,3));dc[1:]=coeff;dc[0]=-self.zbar@coeff
        return dc,src,dict(weak_Poisson=float(abs(residual).max()),net_force=(n*W[:,None]).T@actual,
                          scalar_count=free.shape[1],initial_loss=initial,final_loss=last,
                          orthogonality_peak=float(np.linalg.norm(normal,axis=1).max()),
                          full_Gram_peak=float(np.max(abs(np.linalg.eigvalsh(e)))))
    @measured('C_closed_normal_force_scalar_elimination_and_actual_nonlinear_spectral_trace_at_all_phases')
    def path(self,amount,variant,reg):
        q=[];sources=[];info=[]
        for j in range(self.A):
            a,f,s=self.correction(j,amount,variant,reg);q.append(a);sources.append(f);info.append(s)
        mass=self.w;src=sources[0]
        for j,F in enumerate(sources):
            u,d,v=np.linalg.svd((F*mass[:,None]).T@src);Q=u@v
            gap=F-src@Q.T
            info[j]['both_orthogonal_force_rms']=float(np.sqrt(mass@np.sum(gap**2,axis=1)))
        return np.stack(q),info
