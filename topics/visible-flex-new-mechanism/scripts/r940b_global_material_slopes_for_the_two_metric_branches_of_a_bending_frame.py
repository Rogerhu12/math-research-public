"""Physical two-dimensional bend coordinates chosen by the two exact point-gradient branches."""
import numpy as np
from r940b_a_two_dimensional_material_coordinate_for_a_whole_surface_circular_bend import MaterialBend,native_cut,rotate
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain,times,basis
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class SpectralBend(MaterialBend):
    def __init__(self,*args,degree=4):
        super().__init__(*args)
        self.degree=degree
        self.cache={}

    def material_field(self,S):
        key=id(S)
        if key not in self.cache:
            x=S@self.ell;x[:,0]-=self.u0;x/=self.span
            x[:,0]-=self.rim;x/=1.-2.*self.rim
            a=native_cut(x)
            modes,names=basis(S,self.degree)
            self.cache[key]=(S,a,modes,names)
        return self.cache[key][1:]

    def coordinate(self,S,coeff):
        a,B,_=self.material_field(S)
        h=B@coeff
        if np.max(np.abs(h[:,0]))>45.:
            raise ValueError('selected material coordinate exceeds the floating exponential range used by the solver')
        e=chain(h,np.exp,np.exp,np.exp);num=times(a,e);den=num-a;den[:,0]+=1.
        return times(num,chain(den,lambda x:1./x,lambda x:-1./x**2,lambda x:2./x**3))

    def rotated_velocity(self,source,U,t):
        u=U[:,0];psi0=self.spin*clock(t);alpha=self.alpha*clock(t)
        psi=psi0*np.sin(np.pi*u);rate=psi0*np.pi*np.cos(np.pi*u)
        e=self.e
        axis_in_frame=rotate(e,-psi,np.broadcast_to(self.n,source[:,0].shape))
        omega=2.*alpha*axis_in_frame+rate[:,None]*e
        arm=source[:,0]-self.center-self.d*(u[:,None]-.5)*e
        return np.cross(omega,arm)

    def slope_rows(self,S,t,X,g,Rinv,coeff,previous):
        u=self.coordinate(S,coeff);s=u[:,0];grad=u[:,1:3]
        v=self.rotated_velocity(X,u,t);l2=np.sum(v*v,axis=1)
        active=(l2>(1.e-11*self.d)**2)&(s>1.e-8)&(s<1.-1.e-8)
        ids=np.flatnonzero(active)
        if not len(ids):return None
        A=X[:,1:3];h=A@A.swapaxes(1,2)
        b=(A@v[:,:,None])[:,:,0]
        bi=(Rinv@b[:,:,None])[:,:,0]
        R=Rinv[ids];beta=bi[ids];L=l2[ids]
        target=R@(g[ids]-h[ids])@R.swapaxes(1,2)+beta[:,:,None]*beta[:,None,:]/L[:,None,None]
        lam,rot=np.linalg.eigh(target)
        fr=(R@grad[ids,:,None])[:,:,0]
        base=-beta/L[:,None]
        delta=rot[:,:,1]*np.sqrt(np.maximum(lam[:,1],0.)/L)[:,None]
        tangent=fr-base
        choose=np.sum(tangent*delta,axis=1)>=0.
        if previous=='reflected':
            # Choose the canonical slope farthest from zero. This supplies a separate
            # starting model when the physical donor is nearly isometric.
            choose=np.sum(base*delta,axis=1)>=0.
        ideal=base+np.where(choose[:,None],delta,-delta)
        _,B,_=self.material_field(S);win=s[ids]*(1.-s[ids])
        dgrad=win[:,None,None]*B[ids,1:3]+(1.-2.*s[ids])[:,None,None]*grad[ids,:,None]*B[ids,0,None,:]
        J=R@dgrad
        relative=fr-ideal
        # A unit change in the material gradient enters the physical tangent with |v|.
        scale=np.sqrt(L)[:,None]
        return (J*scale[:,:,None],relative*scale,ids,choose,np.abs(lam[:,0]))

    @measured('B0_integrable_global_material_slope_and_eigenbranch_recovery_on_actual_shapes')
    def fit(self,S,phases,g,D,start,policy,iterations):
        R=np.linalg.inv(np.linalg.cholesky(g));B=self.material_field(S)[1]
        co=np.array(start,dtype=float);trace=[]
        def true_values(code):
            z=[]
            for t,x in phases:
                y=self.apply(x,S,t,code)
                eig,curv,*_=spectra(y,g)
                z.append(np.stack((np.max(np.abs(eig),axis=1),.1*D*np.max(np.abs(curv),axis=1)),axis=1))
            return np.asarray(z)
        def loss(rows):
            a=rows[:,:,0];k=rows[:,:,1]
            return (float(np.max(a)+.16*np.sqrt(np.mean(a*a))+
                    2.5*max(0.,np.max(k)-1.)+.18*np.sqrt(np.mean(np.maximum(0.,k-1.)**2))))
        vals=true_values(co);score=loss(vals)
        for loop in range(iterations):
            JS=[];rs=[];info=[];residuals=[]
            for j,(t,x) in enumerate(phases):
                use=self.slope_rows(S,t,x,g,R,co,policy if loop==0 else 'nearest')
                if use is None:continue
                mat,err,ii,sg,floor=use
                weights=np.sqrt(.14+np.minimum(6.,vals[j,ii,0])**2+
                                .8*np.minimum(6.,np.maximum(0.,vals[j,ii,1]-1.))**2)
                JS.append((mat*weights[:,None,None]).reshape(-1,len(co)))
                rs.append((err*weights[:,None]).ravel())
                residuals.append(float(np.max(np.linalg.norm(err,axis=1))))
                info.append(dict(time=t,active=len(ii),positive_top_eigenbranch=int(np.sum(sg)),
                                 maximum_local_fixed_value_floor=float(np.max(floor))))
            if not JS:break
            J=np.vstack(JS);r=np.concatenate(rs);scale=np.sqrt(np.maximum(np.sum(J*J,axis=0),1.e-12))
            jn=J/scale
            # Leaving the initial frame and the high latitude derivatives available
            # prevents a fit in the value map from pinning its first-order geometry.
            move=-np.linalg.lstsq(np.vstack((jn,np.eye(len(co))*.045)),
                                  np.r_[r,np.zeros(len(co))],rcond=1.e-10)[0]/scale
            log_step=float(np.max(np.abs(B[:,0]@move)))
            move*=min(1.,.85/max(1.e-12,log_step))
            proposals=[]
            for gain in (1.,.5,.22,.08,.025,-.10):
                c=co+gain*move
                if np.max(np.abs(B[:,0]@c))>13.:continue
                val=true_values(c);proposals.append((loss(val),gain,c,val))
            if not proposals:break
            best=min(proposals,key=lambda q:q[0])
            trace.append(dict(iteration=loop,old=score,new=best[0],gain=best[1],material_slope_models=info,
                              maximum_weighted_slope_residuals=residuals))
            if best[0]>=score-1.e-10:break
            score,gain,co,vals=best
        return co,trace
