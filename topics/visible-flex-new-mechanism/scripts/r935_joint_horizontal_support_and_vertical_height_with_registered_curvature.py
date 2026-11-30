"""One closed horizontal support and free physical height, with a global fit to the remaining meridian and mixed strains."""
import numpy as np
from scipy.linalg import lstsq

from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import A,B
from r935_actual_horizontal_circumference_root_and_its_registered_two_jets import (
    HorizontalCorrection,axis,columns,dot,norm,quintic_window)
from r935_support_angle_moments_from_the_actual_periodic_cartesian_six import recover
from r935_full_shoulder_fourier_metric_equations_without_a_vertical_speed_divisor import radial_basis
from r935_couple_the_complete_fourier_shoulder_modes_to_actual_metric_and_curvature import (
    shape_operator,curvature_variation,gram_rows,current_gram)


def knots(F,c):
    fixed=sorted([0.,A,B]+[float(B-(B-A)*t) for t in F.metric_turn.u if 0<t<1])
    for x in np.r_[np.linspace(0.,B,c['radial_nodes']),c.get('witness_radii',[]),c['window']]:
        if 0<x<B and min(abs(x-y) for y in fixed)>2.e-8:fixed.append(float(x))
    return np.array(sorted(fixed))


def variations(y,p,az,c):
    lo,li,ri,ro=c['window'];inside=(y>=lo)&(y<=ro)
    e=np.linspace(lo,ro,c['radial_breaks'])
    basis=radial_basis(np.clip(y,lo,ro),e)
    for r in basis:r[~inside]=0.
    n=axis(p+az);t=axis(p+az+np.pi/2);up=np.array([0.,0.,1.])
    shp=(len(y),len(p),7,3)
    for i in range(basis[0].shape[1]):
        b,by,byy=(v[:,i] for v in basis);z=np.zeros_like(b)
        yield ['angular_anchor',i],np.zeros(shp),np.stack((b,by,byy),axis=1)
        for mode in range(c['shape_modes']+1):
            for s in ((1.,1j) if mode else (1.,)):
                k=1j*mode;a=np.exp(k*p)*s
                for kind in ('horizontal_support','height'):
                    if kind=='horizontal_support':
                        vec=a[:,None]*n+(k*a)[:,None]*t
                        vp=((1+k*k)*a)[:,None]*t
                        vpp=((1+k*k)*a)[:,None]*(k*t-n)
                    else:
                        vec=a[:,None]*up;vp=k*vec;vpp=k*vp
                    vec,vp,vpp=(q.real for q in (vec,vp,vpp))
                    u=np.stack([v[:,None,None]*f for v,f in
                                ((b,vec),(by,vec),(b,vp),(byy,vec),(by,vp),(b,vpp),(byy,vp))],axis=2)
                    yield [kind,i,mode,'cos' if s==1 else 'sin'],u,np.zeros((len(y),3))


def support_rates(C,d):
    q=C.Y[:,:,2];qp=C.Y[:,:,5];vs=C.Y[:,:,1]/C.m[:,:,None];n=C.n;t=C.t
    rho=dot(q,t);rhopp=dot(qp,t)-dot(q,n);z=q[:,:,2];zp=qp[:,:,2]
    L=np.hypot(rho,z)
    if L.min()<=1.e-10:raise ValueError('projected horizontal-support longitude degenerates')
    cs=rho/L;sn=z/L;lp=(rho*zp-z*rhopp)/L**2
    h=dot(vs,n);W=cs*vs[:,:,2]-sn*dot(vs,t);V=sn*vs[:,:,2]+cs*dot(vs,t)
    direct=cs*h-lp*W-d[:,None]*L/C.D;ksq=cs**2+lp**2
    full=C.window[0][:,0]==1.
    if not np.any(full) or np.min(rho[full])<=0:raise ValueError('projected radius is not positive on the full-correction circles')
    gap=ksq-(d[:,None]*L/C.D)**2
    root_surplus=ksq-(d[:,None]*L/C.D)**2
    feasible=full&(np.min(root_surplus,axis=1)>1.e-9)
    wanted0=np.zeros_like(h);wanted1=np.zeros_like(W);selected=0
    if np.any(feasible):
        mask=feasible[:,None];frac=(d[:,None]*L/C.D)/np.maximum(ksq,1.e-15)
        extra=np.zeros_like(ksq)
        extra[feasible]=np.sqrt(root_surplus[feasible])/ksq[feasible]
        def error(sign):
            return np.sum(((h-frac*cs-sign*extra*lp)**2+(W+frac*lp-sign*extra*cs)**2)*mask)
        selected=1 if error(1)<=error(-1) else -1
        wanted0=frac*cs+selected*extra*lp;wanted1=-frac*lp+selected*extra*cs
    mask=feasible[:,None]
    branch=np.stack(((h-wanted0)*mask,(W-wanted1)*mask),axis=-1)
    def derivative(v):
        dq=v[:,:,2];dqp=v[:,:,5];ds=v[:,:,1]/C.m[:,:,None]
        dr=dot(dq,t);drr=dot(dqp,t)-dot(dq,n);dz=dq[:,:,2];dzp=dqp[:,:,2]
        dl=cs*dr+sn*dz;dlambda=(cs*dz-sn*dr)/L
        dlp=(dr*zp+rho*dzp-dz*rhopp-z*drr)/L**2-2*lp*dl/L
        dW=cs*ds[:,:,2]-sn*dot(ds,t)-V*dlambda;dh=dot(ds,n)
        mixed=cs*dh-sn*dlambda*h-dlp*W-lp*dW-d[:,None]*dl/C.D
        return mixed,np.stack((dh*mask,dW*mask),axis=-1)
    count=int(np.count_nonzero(np.min(gap[full],axis=1)>0))
    return direct,derivative,branch,dict(selected_common_branch=selected,minimum_measured_two_branch_margin=float(np.min(gap[full])),
            complete_sampled_latitudes_with_two_distinct_rates=count,number_complete_sampled_latitudes=int(full.sum()),
            largest_circumferential_mixed_derivative=float(np.max(abs(direct[full]))),
            smallest_sampled_positive_horizontal_radius=float(rho[full].min()))


def build(W,c,tau):
    y=knots(W.base,c);nangle=c['angles'];p=2*np.pi*np.arange(nangle)/nangle
    yy,pp=np.meshgrid(y,p,indexing='ij');window=quintic_window(y,c['window'])
    old=W.orbit(yy,pp,0.)['six'];original=old[:,:,[0,1,3]].transpose(0,2,1,3)
    D,Dy,Dyy,m,my=W.base.radial_data(y)
    if c['chart']=='support_angle':
        tab,az,chart=recover(W,y,p,c['moment_nodes'],c['moment_degree'],window)
    else:
        first=old[:,:,2];base=axis(p);t=axis(p+np.pi/2)
        weight=window[0]
        az=float(np.arctan2(-np.sum(weight*dot(first,base)),np.sum(weight*dot(first,t))))
        tab=Table.from_grid(y,original);chart=dict(raw_material_angle=True,comparison_axis=az)
    X=columns(tab,yy,pp);zero=np.zeros((len(y),3));source=X.copy();anchor=zero.copy()
    rw=np.sqrt(np.gradient(y)*m*D/np.sum(np.gradient(y)*m*D))[:,None,None]*window[0][:,:,None]
    active=window[0][:,0]>0
    mode=lambda Y,q:HorizontalCorrection(y,p,D,Dy,Dyy,m,Y,az,window,c['angular_floor'],
                                         tuple(q[:,i,None] for i in range(3)))
    def rows(C):
        T=C.tangent();G=current_gram(T);k,frame=shape_operator(C.Y[:,:,:6])
        kk=tau*k-np.clip(tau*k,-c['curvature_aim'],c['curvature_aim'])
        if c['chart']=='support_angle':r,dr,branch,info=support_rates(C,Dy/m)
        else:r,dr,branch,info=np.zeros_like(G[:,:,0]),None,None,{}
        metrics=dict(eta=float(np.max(abs(np.linalg.eigvalsh(T[active]@T[active].swapaxes(-1,-2)-np.eye(2))))),
             largest_curvature_ratio=float(np.max(abs(tau*k[active]))),raw_relative_components=np.max(abs(G[active]),axis=(0,1)).tolist(),**info)
        return T,G,k,frame,kk,r,dr,metrics,branch
    def weighted(G,k,r,wg,wk):
        return np.r_[(G*wg).ravel(),(k*wk).ravel(),(r*rw[:,:,0]*c['compatibility_weight']).ravel()]
    initial_root=mode(X,zero);angle_registration=None
    if c.get('match_first_harmonic',True):
        trial,imap=initial_root.register()
        # For the same material longitude and a fixed horizontal frame, a shift of the new registered angle
        # multiplies its first spatial Fourier coefficient by exp(-i shift). Centering is automatic at k=1.
        u=np.fft.rfft(trial,axis=2)[:,:,1,:]/nangle
        v=np.fft.rfft(original,axis=2)[:,:,1,:]/nangle
        cm=dot(u[:,0],v[:,0].conj());cm1=dot(u[:,1],v[:,0].conj())+dot(u[:,0],v[:,1].conj())
        cm2=dot(u[:,2],v[:,0].conj())+2*dot(u[:,1],v[:,1].conj())+dot(u[:,0],v[:,2].conj())
        if np.min(abs(cm[active]))>1.e-7:
            denominator=np.where(active,cm,1.+0j)
            h=np.zeros(len(y));h[active]=np.unwrap(np.angle(cm[active]))
            h1=np.imag(cm1/denominator);h2=np.imag(cm2/denominator-(cm1/denominator)**2)
            w,wy,wyy=(a[:,0] for a in window)
            anchor=np.stack((w*h,wy*h+w*h1,wyy*h+2*wy*h1+w*h2),axis=1);anchor[~active]=0.
            angle_registration=dict(minimum_first_harmonic_overlap=float(np.min(abs(cm[active]))),
                actual_anchor_range=[float(anchor[:,0].min()),float(anchor[:,0].max())],first_inverse=imap)
    iterations=[]
    for it in range(c['iterations']):
        C=mode(source,anchor);T,G,k,frame,kk,r,dr,info,branch=rows(C)
        wg=rw*(1+c['gram_peak_weight']*np.max(abs(G),axis=-1,keepdims=True))
        wk=rw*c['curvature_weight']*np.where(abs(tau*k)>c['curvature_aim'],1.,.1)
        f=weighted(G,kk,r,wg,wk);old_loss=float(f@f)
        if branch is not None:f=np.r_[f,(c['branch_weight']*rw*branch).ravel()]
        name=[];J=[]
        for lab,u,t in variations(y,p,az,c):
            v=C.spatial_variation(u)
            jt=C.jacobian(v,t[:,1,None])
            mix,branch_der=dr(v) if dr is not None else (np.zeros_like(r),None)
            field=weighted(gram_rows(T,jt),tau*curvature_variation(v[:,:,:6],frame,k),mix,wg,wk)
            if branch_der is not None:field=np.r_[field,(c['branch_weight']*rw*branch_der).ravel()]
            J.append(field);name.append(lab)
        M=np.stack(J,axis=1);sc=np.linalg.norm(M,axis=0)
        keep=sc>max(1.e-10,sc.max()*1.e-10)
        if not keep.any():raise ValueError('no measured joint support, height or angular direction')
        scaled=M[:,keep]/sc[keep];damp=c['ridge']
        coef,_,rank,sv=lstsq(np.vstack((scaled,damp*np.eye(scaled.shape[1]))),np.r_[-f,np.zeros(scaled.shape[1])],lapack_driver='gelsd')
        delta=np.zeros(M.shape[1]);delta[keep]=coef/sc[keep]
        U=np.zeros_like(X);da=zero.copy()
        for a,(_,v,t) in zip(delta,variations(y,p,az,c),strict=True):U+=a*v;da+=a*t
        size=max(norm(U[:,:,0]).max(),float(np.max(D*np.abs(da[:,0]))),1.e-12)
        eps=c['signed_step']/max(1.,size)
        signed={'step':float(eps)}
        try:
            plus=mode(source+eps*U,anchor+eps*da);minus=mode(source-eps*U,anchor-eps*da)
            Jv=C.spatial_variation(U);dt=C.jacobian(Jv,da[:,1,None])
            fd=(plus.tangent()-minus.tangent())/(2*eps)
            signed['relative_tangent_error']=float(np.max(abs(fd-dt))/(1+np.max(abs(fd))))
            kp=shape_operator(plus.Y[:,:,:6])[0];km=shape_operator(minus.Y[:,:,:6])[0]
            test=(k[:,:,1]-k[:,:,0]>.01/tau)&active[:,None]
            if np.any(test):
                dk=curvature_variation(Jv[:,:,:6],frame,k);fdk=(kp-km)/(2*eps)
                signed['relative_separated_curvature_error']=float(np.max(abs(dk[test]-fdk[test]))/(1+np.max(abs(fdk[test]))))
            if signed['relative_tangent_error']>c['signed_tolerance']:
                iterations.append(dict(initial=info,selected_scale=0.,signed=signed,reason='signed material-tangent derivative on the common raw grid'))
                break
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            iterations.append(dict(initial=info,selected_scale=0.,signed=signed,reason=repr(exc)))
            break
        cap=min(1.,c['trust']/size);minloss=old_loss;best=0.;trials=[]
        for scale in c['scales']:
            h=scale*cap
            try:
                trial=mode(source+h*U,anchor+h*da)
                _,ng,_,_,nk,nr,_,ninfo,_=rows(trial)
                residual=weighted(ng,nk,nr,wg,wk);score=float(residual@residual)
                trials.append(dict(scale=h,loss=score,**ninfo))
                if score<minloss:minloss=score;best=h
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:trials.append(dict(scale=h,error=repr(exc)))
        iterations.append(dict(initial=info,initial_loss=old_loss,model_with_frozen_branch=float(f@f),finite_steps=trials,selected_scale=best,
                         signed=signed,regularized_rank=int(rank),smallest_regularized_singular=float(sv[-1]),names=name,
                         coefficients=delta.tolist()))
        if best==0:break
        source=source+best*U;anchor=anchor+best*da
    finish=mode(source,anchor);_,_,_,_,_,_,_,last,_=rows(finish);v,imap=finish.register()
    w,wy,wyy=window
    d=v-original
    # Retain exactly both incoming spatial maps on the inactive radial knots, including all their radial traces.
    f=np.stack((w[:,:,None]*d[:,0],wy[:,:,None]*d[:,0]+w[:,:,None]*d[:,1],
         wyy[:,:,None]*d[:,0]+2*wy[:,:,None]*d[:,1]+w[:,:,None]*d[:,2]),axis=1)
    f[~active]=0.
    out=Table.from_grid(y,f)
    return out,np.zeros(W.basis.count),dict(method=c['label'],chart=chart,initial_spatial_root=initial_root.info,first_harmonic_registration=angle_registration,
        terminal_spatial_root=finish.info,angular_reconstruction=imap,complete_spatial_search=iterations,
        last_comoving_model=last,end_displacement_two_jets=float(np.max(abs(f[[0,-1]]))),positive_projection_certified=False,
        optimized_raw_height_change=float(np.max(abs(source[:,:,0,2]-X[:,:,0,2]))),
        optimized_raw_horizontal_change=float(np.max(norm((source-X)[:,:,0,:2]))),
        registered_spatial_table_motion=float(np.max(norm(f[:,0]))),
        fixed_raw_models_and_fixed_material_trials_measured_separately=True)


def stages(W,cfg):
    tabs=[];poses=[];rec=[]
    for sc in cfg['variants']:
        c=dict(cfg,**sc)
        try:
            tab,q,row=build(W,c,cfg['current_working_radius']);row['available']=True
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            y=knots(W.base,c);p=np.zeros((len(y),3,c['angles'],3))
            tab=Table.from_grid(y,p);q=np.zeros(W.basis.count)
            row=dict(available=False,method=c['label'],error=repr(exc))
        tabs.append(tab);poses.append(q);rec.append(row)
    return tabs,poses,dict(finite_table_end_debits=rec,initial_center_spread=None)
