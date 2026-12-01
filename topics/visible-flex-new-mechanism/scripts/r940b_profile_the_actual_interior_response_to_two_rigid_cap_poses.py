"""Profile out the shared spatial correction while solving for both labelled cap poses on the returned B1 sphere."""
import numpy as np
from scipy.linalg import lstsq
from scipy.optimize import minimize
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def select(values,cap):
    return np.argsort(values)[-min(cap,len(values)):]


def rigid(x,y,J,D):
    rigid=registration(x,y,16)
    rows=[];values=[]
    for part in rigid['components']:
        ids=part['indices'];w=part['weights']
        d=(y[ids]-x[ids]@part['rotation'].T-part['translation'])
        rows.append(2.*np.einsum('n,nc,nck->k',w,d,J[ids])/D**2)
        values.append(part['lower_squared']/D**2)
    return np.array(values),np.stack(rows)


def assembly(model,co,records,D,jacobian):
    design=[];rhs=[];anchors=[];worst_eta=0.;worst_bend=0.;worst_ball=-np.inf
    for t,X,S,h,x0,orientation,contacts,is_material,field in records:
        v=model.apply(X,field,t,co,jacobian)
        y,J=v if jacobian else (v,None);T=y[:,1:3]
        E,K,V,L,N=spectra(y,h);g=T@T.swapaxes(1,2)
        if jacobian:
            H=L@T
            eig,axes=np.linalg.eigh(H@H.swapaxes(1,2))
            def metric_dir(vec,idx):
                yv=np.einsum('na,nac->nc',vec,T[idx])
                dv=np.einsum('na,nack->nck',vec,J[idx,1:3])
                return 2.*np.einsum('nc,nck->nk',yv,dv)
            nd=np.einsum('nhcm,nc->nhm',J[:,1:3],N)
            dn=-np.einsum('nhc,nhm->ncm',T,np.linalg.solve(g,nd))
            dII=np.einsum('nhcm,nc->nhm',J[:,3:],N)+np.einsum('nhc,ncm->nhm',y[:,3:],dn)
        if is_material:
            worst_eta=max(worst_eta,float(np.max(abs(E))))
            # Separate both eigendirections, including a distributed set of lower-strain locations.
            for j in (0,1):
                idx=np.unique(np.r_[select(abs(E[:,j]),42),np.linspace(0,len(E)-1,min(45,len(E)),dtype=int)])
                wt=np.sqrt((.20+np.minimum(abs(E[idx,j]),4.))/len(idx))
                if jacobian:
                    vec=(L[idx].swapaxes(1,2)@axes[idx,:,j,None])[:,:,0]
                    design.append(metric_dir(vec,idx)*wt[:,None]);rhs.append(-E[idx,j]*wt)
            if t==1. or abs(t-.8)<1.e-9:
                if jacobian:
                    val,ar=rigid(x0,y[:,0],J[:,0],D);anchors.append((t,val,ar))
                else:
                    al=registration(x0,y[:,0],16);anchors.append((t,al['lower']**2/D**2))
        bend=.1*D*abs(K);worst_bend=max(worst_bend,float(np.max(bend)))
        for j in (0,1):
            ids=select(bend[:,j],35)
            if jacobian:
                v=V[ids,:,j];prod=np.stack((v[:,0]**2,2.*v[:,0]*v[:,1],v[:,1]**2),axis=1)
                dk=np.einsum('nh,nhk->nk',prod,dII[ids])-K[ids,j,None]*metric_dir(v,ids)
                wt=2.2*np.sqrt((.2+np.maximum(0.,bend[ids,j]-.78))/len(ids))
                desired=np.clip(.1*D*K[ids,j],-.91,.91)-.1*D*K[ids,j]
                design.append((wt*.1*D)[:,None]*dk);rhs.append(wt*desired)
        if len(contacts):
            a,b,sg=contacts.T;d=y[b,0]-y[a,0];fac=.2*D*sg*orientation[a]
            upper=(fac*np.einsum('nc,nc->n',N[a],d)-np.sum(d*d,axis=1))/D**2
            worst_ball=max(worst_ball,float(upper.max()))
            if jacobian:
                ids=select(upper,40);a,b,d,fac=a[ids],b[ids],d[ids],fac[ids]
                dv=J[b,0]-J[a,0]
                cut=(fac[:,None]*(np.einsum('nc,ncm->nm',d,dn[a])+np.einsum('nc,ncm->nm',N[a],dv))
                     -2.*np.einsum('nc,ncm->nm',d,dv))/D**2
                w=58./np.sqrt(len(ids));design.append(w*cut);rhs.append(-w*np.maximum(0.,upper[ids]+8.e-6))
    if not np.isfinite(worst_ball):worst_ball=0.
    lower=max((float(np.min(v)) for _,v,*_ in anchors),default=0.)**.5
    cost=worst_eta+3.*max(0.,worst_bend-1.)+60.*max(0.,worst_ball)+2.*max(0.,.3-lower)
    stats=dict(eta=worst_eta,maximum_tau_times_curvature=worst_bend,ball_defect_over_D2=worst_ball,
               largest_both_component_finite_lower_ratio=lower,objective=cost)
    if not jacobian:return stats
    return np.vstack(design),np.concatenate(rhs),max(anchors,key=lambda a:np.min(a[1])),stats


@measured('B1_cap_rigid_pose_compliance_and_the_full_spatial_field_on_the_actual_material_and_physical_labels')
def fit(model,records,D,start):
    co=np.array(start,copy=True);history=[];n=model.count
    for it in range(3):
        A,r,anchor,before=assembly(model,co,records,D,True);t,vals,rows=anchor
        scale=np.maximum(.02,np.linalg.norm(A,axis=0));Z=A/scale
        # Interior position columns have positive bending/size regularization, including unresolved directions.
        aug=np.vstack((Z,.065*np.eye(n)));b=np.r_[r,np.zeros(n)]
        C,B=aug[:,:24],aug[:,24:]
        fit=lstsq(B,np.column_stack((b,C)),lapack_driver='gelsd')[0]
        v0,V=fit[:,0],fit[:,1:];reduced=C-B@V;target=b-B@v0
        R=rows/scale;rhs=vals+R[:,24:]@v0;mat=R[:,:24]-R[:,24:]@V
        # Both O(3) components constrain the same time and the same finite pose parameters.
        goal=min(.304**2,float(np.min(vals))+.023)
        weight=55.;lo=np.maximum(0.,goal-rhs)
        def obj(q):
            x=q[:24];res=reduced@x-target
            return .5*res@res+.5*weight**2*q[24]**2
        def grad(q):return np.r_[reduced.T@(reduced@q[:24]-target),weight**2*q[24]]
        lim=scale[:24]*np.tile([.60,.60,.60,.095,.095,.095],4)
        startpose=np.r_[np.zeros(24),max(float(lo.max()),0.)]
        opt=minimize(obj,startpose,jac=grad,method='SLSQP',bounds=[(-u,u) for u in lim]+[(0.,None)],
            constraints=[dict(type='ineq',fun=lambda q:rhs+mat@q[:24]+q[24]-goal,
                              jac=lambda q:np.column_stack((mat,np.ones(2))))],
            options=dict(maxiter=65,ftol=4.e-11))
        pose=opt.x[:24] if np.isfinite(opt.x).all() else np.zeros(24)
        qsd=np.r_[pose,v0-V@pose]/scale
        # A simultaneous unconstrained least-squares step remains available on the same body.
        qall=lstsq(aug,b,lapack_driver='gelsd')[0]/scale
        options=[('cap_and_profiled_interior',qsd),('whole_position',qall)]
        take=None;line=[]
        for name,d in options:
            for gain in (1.,.48,.19,.065,.018):
                q=co+gain*d
                try:z=assembly(model,q,records,D,False)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as er:
                    line.append((name,gain,str(er)));continue
                line.append((name,gain,z))
                if z['objective']<before['objective']-1.e-9 and (take is None or z['objective']<take[0]):
                    take=z['objective'],q,name,gain
        rec=dict(start=before,anchored_time=t,initial_squared_hand_bounds=vals,predicted_component_response=rhs+mat@pose,
                 ls_solver_success=bool(opt.success),ls_message=str(opt.message),trials=line);history.append(rec)
        if take is None:break
        _,co,name,gain=take;rec.update(chosen=name,gain=gain)
    return co,history
