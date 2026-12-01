"""Two independent material scalars driving noncoaxial spatial frames on the entire closed B0 surface."""
import numpy as np
from scipy.optimize import linprog
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


PAIRS=((1,1),(1,2),(2,2))


def prod(f,g):
    a=[f[:,0]*g[:,0]]
    for i in (1,2):a.append(f[:,i]*g[:,0]+f[:,0]*g[:,i])
    for k,(i,j) in enumerate(PAIRS,3):
        a.append(f[:,k]*g[:,0]+f[:,i]*g[:,j]+f[:,j]*g[:,i]+f[:,0]*g[:,k])
    return np.stack(a,axis=1)


def rotate(y,w,axis):
    cs=chain(w,np.cos,lambda x:-np.sin(x),lambda x:-np.cos(x))
    sn=chain(w,np.sin,np.cos,lambda x:-np.sin(x))
    block=(y@axis)[:,:,None]*axis
    return block+prod(cs[:,:,None],y-block)+prod(sn[:,:,None],np.cross(axis,y))


class TwoCoordinates:
    def __init__(self,first,axis,pitch):
        self.first=first;self.axis=np.array(axis,float);self.axis/=np.linalg.norm(self.axis)
        self.pitch=float(pitch);self.center=first.center
    def field(self,S,t,co):
        a,B,_=self.first.material_field(S)
        n=B.shape[-1];uv=co[:n]
        u=self.first.coordinate(S,uv)
        B0=prod(4.*chain(a,lambda x:x*(1.-x),lambda x:1.-2.*x,lambda x:-2.+0.*x)[:,:,None],B)
        c=clock(t);W=np.concatenate((c*B0,(4.*c*(1.-c))*B0),axis=2)
        return u,uv,B,W,W@co[n:]
    def apply(self,X,S,t,co,derivative=False):
        if t==0.:
            return (X,np.zeros((*X.shape,len(co)))) if derivative else X
        u,uv,B,W,w=self.field(S,t,co)
        first=self.first;old=first.apply(X,S,t,uv)
        d=old.copy();d[:,0]-=self.center
        y=rotate(d,w,self.axis)+self.pitch*w[:,:,None]*self.axis;y[:,0]+=self.center
        if not derivative:return y
        z=u[:,0];Q,Qp,Qpp,_=first.frame.value(t,z)
        fr=first.frame;freq=fr.freq*clock(t)
        P=np.exp(1j*(z[:,None]-.5)*freq)*(1j*freq)**3
        Q3=np.einsum('nk,kij->nij',P,fr.M,optimize=True).real
        def act(M,v):return np.einsum('nij,nj->ni',M,v,optimize=True)
        arm=X[:,0]-self.center-first.d*(z[:,None]-.5)*first.e
        v=act(Qp,arm);a=act(Qpp,arm)-first.d*(Qp@first.e);b=act(Q3,arm)-2.*first.d*(Qpp@first.e)
        V=np.empty_like(X);V[:,0]=v
        for i in (1,2):V[:,i]=act(Qp,X[:,i])+u[:,i,None]*a
        for k,(i,j) in enumerate(PAIRS,3):
            V[:,k]=(act(Qp,X[:,k])+u[:,i,None]*act(Qpp,X[:,j])+u[:,j,None]*act(Qpp,X[:,i])
                +u[:,k,None]*a+(u[:,i]*u[:,j])[:,None]*b)
        V=rotate(V,w,self.axis)
        du=prod(chain(u,lambda x:x*(1.-x),lambda x:1.-2.*x,lambda x:-2.+0.*x)[:,:,None],B)
        J0=prod(V[:,:,:,None],du[:,:,None,:])
        # The spatial velocity with respect to the independent second screw coordinate.
        Wv=np.cross(self.axis,y);Wv[:,0]+=self.pitch*self.axis-np.cross(self.axis,self.center)
        J1=prod(Wv[:,:,:,None],W[:,:,None,:])
        return y,np.concatenate((J0,J1),axis=3)
    def description(self):
        return dict(first_frame=self.first.description(),second_spatial_axis=self.axis,second_pitch=self.pitch,
                    material_variables='independent positive logit and two phase profiles of a free spherical scalar',
                    common_open_end_control='4a(1-a) is identically zero at both witness neighbourhoods',
                    returned_endpoints_inherited_from_first_frame=True)


def observations(op,co,S,ph,h,D,pairs,orientation,derivative=False):
    vals=[];jac=[]
    for t,X in ph:
        raw=op.apply(X,S,t,co,derivative)
        y,J=raw if derivative else (raw,None)
        e,k,V,L,n=spectra(y,h);T=y[:,1:3]
        vals.extend((-e[:,0],e[:,1],-2.5*.1*D*k[:,0]-2.5,2.5*.1*D*k[:,1]-2.5))
        if derivative:
            A=L@T;_,axes=np.linalg.eigh(A@A.swapaxes(1,2));U=L.swapaxes(1,2)@axes
            def metric_direction(v):
                tang=np.einsum('ni,nic->nc',v,T)
                delta=np.einsum('ni,nicm->ncm',v,J[:,1:3])
                return 2.*np.einsum('nc,ncm->nm',tang,delta)
            normal_component=np.einsum('nicm,nc->nim',J[:,1:3],n)
            dn=-np.einsum('nic,nim->ncm',T,np.linalg.solve(T@T.swapaxes(1,2),normal_component))
            dII=np.einsum('nicm,nc->nim',J[:,3:],n)+np.einsum('nic,ncm->nim',y[:,3:],dn)
            jac.extend((-metric_direction(U[:,:,0]),metric_direction(U[:,:,1])))
            for j,sign in ((0,-1.),(1,1.)):
                v=V[:,:,j];vec=np.stack((v[:,0]**2,2.*v[:,0]*v[:,1],v[:,1]**2),axis=1)
                dk=np.einsum('ni,nim->nm',vec,dII)-k[:,j,None]*metric_direction(v)
                jac.append(sign*(2.5*.1*D)*dk)
        if len(pairs):
            ia,ib,sg=pairs.T;d=y[ib,0]-y[ia,0];ss=(2.*.1*D*sg*orientation[ia])
            sr=ss*np.sum(n[ia]*d,axis=1)-np.sum(d*d,axis=1);vals.append(60.*sr/D**2)
            if derivative:
                dd=J[ib,0]-J[ia,0]
                row=ss[:,None]*(np.einsum('nc,ncm->nm',d,dn[ia])+np.einsum('nc,ncm->nm',n[ia],dd))-2.*np.einsum('nc,ncm->nm',d,dd)
                jac.append(60.*row/D**2)
    return np.concatenate(vals),np.vstack(jac) if derivative else None


@measured('R940B0_joint_physical_two_material_coordinate_screw_and_bend_coefficients_metric_curvature_and_signed_balls')
def fit_two(first,co,p,ph,S,h,D,pairs,orientation,axis,pitch):
    op=TwoCoordinates(first,axis,pitch);q=np.r_[co,np.zeros(2*len(co))]
    # Recover a globally defined second gradient from the local reflected branch on the true donor.
    # This supplies an independent nonzero physical start even when one pinned endpoint dominates the max norm.
    n0=len(co);design=[];rhs=[];L=np.linalg.inv(np.linalg.cholesky(h))
    for t,X in ph:
        u,_,_,W,w=op.field(S,t,q);yy=first.apply(X,S,t,co)
        V=np.cross(op.axis,yy[:,0]-op.center)+pitch*op.axis;length=np.linalg.norm(V,axis=1)
        ids=np.flatnonzero((length>1.e-8*D)&(u[:,0]>1.e-5)&(u[:,0]<1.-1.e-5))
        if not len(ids):continue
        T=(L@yy[:,1:3])[ids];ell=length[ids];bb=(T@V[ids,:,None])[:,:,0]/ell[:,None]
        aim=np.eye(2)[None]-T@T.swapaxes(1,2)+bb[:,:,None]*bb[:,None,:]
        values,vec=np.linalg.eigh(aim);off=vec[:,:,1]*np.sqrt(np.maximum(values[:,1],0.))[:,None]
        direction=np.where(np.sum(off*bb,axis=1)>=0.,-1.,1.)
        J=ell[:,None,None]*(L[ids]@W[ids,1:3])
        design.append(J.reshape(-1,2*n0));rhs.append((-bb+direction[:,None]*off).ravel())
    starts=[('single_coordinate_parent',q.copy())]
    if design:
        mat=np.vstack(design);r=np.concatenate(rhs);sc=np.maximum(np.linalg.norm(mat,axis=0),1.e-6)
        delta=np.linalg.lstsq(np.vstack((mat/sc,.04*np.eye(2*n0))),np.r_[r,np.zeros(2*n0)],rcond=1.e-10)[0]/sc
        theta=max(float(np.max(abs(op.field(S,t,np.r_[co,delta])[-1][:,0]))) for t,_ in ph)
        delta*=min(1.,.8/max(1.e-9,theta))
        starts.extend((str(gain)+'_reflected_gradient',np.r_[co,gain*delta]) for gain in (1.,.33,-.45))
    # A broad transverse spherical label has nonparallel latitude gradients even if a symmetric LS column vanishes.
    seed=np.zeros_like(q);seed[n0+min(2,n0-1)]=.24;seed[n0+min(3,n0-1)]=-.18
    starts.extend((name,q+sg*seed) for name,sg in (('positive_broad_transverse',1.),('negative_broad_transverse',-1.)))
    scored=[]
    for name,c0 in starts:
        yy=observations(op,c0,S,ph,h,D,pairs,orientation)[0]
        u,_,_,_,w=op.field(S,.58,c0);wedge=float(np.max(abs(u[:,1]*w[:,2]-u[:,2]*w[:,1])))
        scored.append((float(np.max(yy)),name,wedge,c0))
    independent=[z for z in scored if z[2]>1.e-10]
    _,origin,_,q=min(independent or scored,key=lambda z:z[0])
    trace=[];fd=None;use_fd=False
    for it in range(4):
        v,J=observations(op,q,S,ph,h,D,pairs,orientation,True)
        if it==0:
            direction=np.cos(np.arange(len(q))+.37);direction/=np.linalg.norm(direction)
            audits=[]
            for t,x in (ph[len(ph)//2],ph[-1]):
                y,j=op.apply(x,S,t,q,True);exact=np.einsum('nicm,m->nic',j,direction);checks=[]
                for eps in (3.e-5,7.5e-6):
                    d=(op.apply(x,S,t,q+eps*direction)-op.apply(x,S,t,q-eps*direction))/(2.*eps)
                    checks.append(np.max(abs(d-exact),axis=(0,2))/np.maximum(1.,np.max(abs(exact),axis=(0,2))))
                audits.append(dict(time=t,relative_maxima_per_jet=checks))
                use_fd|=bool(np.min(np.max(checks,axis=1))>2.e-5)
            fd=dict(common_coefficient_ray=direction,steps=(3.e-5,7.5e-6),actual_checks=audits,
                    repeated_original_observations_by_finite_difference=use_fd)
        if use_fd:
            eps=1.5e-5
            J=np.stack([(observations(op,q+eps*v0,S,ph,h,D,pairs,orientation)[0]
                         -observations(op,q-eps*v0,S,ph,h,D,pairs,orientation)[0])/(2.*eps) for v0 in np.eye(len(q))],axis=1)
        ids=np.unique(np.r_[np.argsort(v)[-145:],np.linspace(0,len(v)-1,140,dtype=int)])
        row=J[ids];scale=np.maximum(np.max(abs(row),axis=0),.5);trust=np.minimum(.36,.65/scale)
        opt=linprog(np.r_[np.zeros(len(q)),1.],A_ub=np.column_stack((row,-np.ones(len(ids)))),
                    b_ub=-v[ids],bounds=[(-b,b) for b in trust]+[(0.,None)],method='highs')
        if not opt.success:break
        before=float(v.max());best=None;tr=[]
        for gain in (.045,.16,.42,.75,1.):
            c=q+gain*opt.x[:-1]
            try:val=observations(op,c,S,ph,h,D,pairs,orientation)[0];score=float(val.max())
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                tr.append(dict(gain=gain,error=str(err)));continue
            tr.append(dict(gain=gain,worst=score))
            if score<before-1.e-9 and (best is None or score<best[0]):best=(score,c)
        trace.append(dict(initial=before,linear_prediction=float(opt.fun),offers=tr))
        if best is None:break
        q=best[1]
    # The wedge of the actual material differentials records whether level curves moved independently.
    u,_,_,_,w=op.field(S,1.,q)
    wedge=u[:,1]*w[:,2]-u[:,2]*w[:,1]
    return op,q,dict(steps=trace,actual_second_coordinate_starts=[z[:3] for z in scored],selected_initial=origin,
        position_and_two_jet_directional_check=fd,
        maximum_absolute_material_gradient_wedge=float(np.max(abs(wedge))),sampled_witness_end_positions=p)
