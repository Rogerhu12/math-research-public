"""Combine the clamped full-shoulder solutions by their actual metric and curvature variations on both principal directions."""
import numpy as np
from scipy.linalg import lstsq

from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
from r935_full_shoulder_fourier_metric_equations_without_a_vertical_speed_divisor import ShoulderResponse


def dot(a,b):
    return np.sum(a*b,axis=-1)


def shape_operator(six):
    t=six[:,:,1:3]
    h=np.stack((six[:,:,3],six[:,:,4],six[:,:,4],six[:,:,5]),axis=2).reshape(*six.shape[:2],2,2,3)
    normal=np.cross(t[:,:,0],t[:,:,1]);area=np.linalg.norm(normal,axis=-1)
    if np.min(area)<=1.e-12 or not np.isfinite(area).all():raise ValueError('degenerate actual shoulder in two-jet shape read')
    normal=normal/area[:,:,None];g=t@t.swapaxes(-1,-2)
    inv=np.linalg.inv(np.linalg.cholesky(g))
    second=np.einsum('...c,...ijc->...ij',normal,h)
    eig,frame=np.linalg.eigh(inv@second@inv.swapaxes(-1,-2))
    v=inv.swapaxes(-1,-2)@frame
    tv=np.einsum('...ia,...ic->...ac',v,t)
    hv=np.einsum('...ia,...ja,...ijc->...ac',v,v,h)
    gamma=np.einsum('...ij,...jc,...ac->...ai',inv.swapaxes(-1,-2)@inv,t,hv)
    return eig,(t,normal,v,tv,gamma)


def curvature_variation(J,data,k):
    t,N,v,T,G=data
    dv=J[:,:,1:3]
    h=np.stack((J[:,:,3],J[:,:,4],J[:,:,4],J[:,:,5]),axis=2).reshape(*J.shape[:2],2,2,3)
    vh=np.einsum('...ia,...ja,...ijc->...ac',v,v,h)-np.einsum('...ai,...ic->...ac',G,dv)
    return np.einsum('...c,...ac->...a',N,vh)-2*k*dot(T,np.einsum('...ia,...ic->...ac',v,dv))


def fields(S,ridge,rot):
    vs,ws,debit=S.coefficients(ridge);us=S.C-S.j*vs
    for k,j in enumerate(S.j):
        for plane in ('in_plane','transverse'):
            U=us[:,:,k] if plane=='in_plane' else np.zeros_like(us[:,:,k])
            V=vs[:,:,k] if plane=='in_plane' else np.zeros_like(vs[:,:,k])
            W=ws[:,:,k] if plane=='transverse' else np.zeros_like(ws[:,:,k])
            for phase in ((1.,1j) if k else (1.,)):
                z=S.Q[:,k]*phase
                def f(u,v,w):
                    return (np.real(u[:,None]*z)[:,:,None]*S.n+np.real(v[:,None]*z)[:,:,None]*S.t+
                            np.real(w[:,None]*z)[:,:,None]*S.z)@rot
                a,b,c=U.T;v,vy,vyy=V.T;w,wy,wyy=W.T
                Y=np.stack((f(a,v,w),f(b,vy,wy),f(j*a-v,j*v+a,j*w),f(c,vyy,wyy),
                            f(j*b-vy,j*vy+b,j*wy),f((j*j-1)*a-2*j*v,(j*j-1)*v+2*j*a,j*j*w)),axis=2)
                if np.max(abs(Y[:,:,0]))>1.e-13:yield Y,[k,plane,'sine' if phase==1j else 'cosine'],debit


def gram_rows(t,v):
    return np.stack((2*dot(t[:,:,0],v[:,:,0]),
                     np.sqrt(2)*(dot(t[:,:,0],v[:,:,1])+dot(t[:,:,1],v[:,:,0])),
                     2*dot(t[:,:,1],v[:,:,1])),axis=-1)


def current_gram(t):
    return np.stack((dot(t[:,:,0],t[:,:,0])-1,np.sqrt(2)*dot(t[:,:,0],t[:,:,1]),dot(t[:,:,1],t[:,:,1])-1),axis=-1)


def fit_modes(S,cfg,ridge,curvature_weight):
    # Use a frozen radius only in this working model. The full physical trial recomputes diameter, curvatures and both ball orders.
    tau=cfg['current_working_radius'];limit=cfg['curvature_aim']
    k,K=shape_operator(S.X);g0=current_gram(S.T)
    c0=tau*k-np.clip(tau*k,-limit,limit)
    radii=np.stack((S.m,S.D),axis=1)[:,None,:,None]
    wg=np.sqrt(S.weights)[:,None,None]*(1+cfg['peak_weight']*np.linalg.norm(g0,axis=-1,keepdims=True))
    wk=np.sqrt(S.weights)[:,None,None]*curvature_weight*np.where(abs(tau*k)>limit,.9,.10)
    def pack(a,b):return np.r_[(a*wg).reshape(-1),(b*wk).reshape(-1)]
    target=pack(-g0,-c0);J=[];valid=[];names=[];debit=None
    for a,n,debit in fields(S,ridge,S.R):
        dz=a[:,:,1:3]/radii
        J.append(pack(gram_rows(S.T,dz),tau*curvature_variation(a,K,k)))
        valid.append(a.astype('float64',copy=False));names.append(n)
    if not J:raise ValueError('no nonzero mode in the global response')
    M=np.stack(J,axis=1);scl=np.linalg.norm(M,axis=0)
    ok=scl>1.e-10*max(1.,scl.max());cut=M[:,ok]/scl[ok]
    if not np.any(ok):raise ValueError('true selected residuals have no measurable directions')
    damp=cfg['joint_ridge']
    w,_,rank,sv=lstsq(np.vstack((cut,damp*np.eye(cut.shape[1]))),np.r_[target,np.zeros(cut.shape[1])],
                       lapack_driver='gelsd')
    co=np.zeros(len(valid));co[ok]=w/scl[ok]
    direction=np.einsum('i,iypsd->ypsd',co,np.stack(valid))
    peak=np.linalg.norm(direction[:,:,0],axis=-1).max()
    maxscale=min(cfg['maximum_scale'],cfg['maximum_motion']/max(float(peak),1.e-14))
    def actual(alpha):
        field=S.X+alpha*direction;eigs,_=shape_operator(field)
        tangents=field[:,:,1:3]/radii
        gram=current_gram(tangents);c=tau*eigs-np.clip(tau*eigs,-limit,limit)
        x=pack(gram,c)
        return dict(scale=alpha,loss=float(x@x),eta=float(np.max(abs(np.linalg.eigvalsh(tangents@tangents.swapaxes(-1,-2)-np.eye(2))))),
                    curvature_ratio=float(np.max(abs(tau*eigs))),components=np.max(abs(gram),axis=(0,1)).tolist())
    trials=[actual(0.)]
    for a in cfg['replay_scales']:
        if a==0:continue
        try:trials.append(actual(float(a*maxscale)))
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:trials.append(dict(scale=float(a*maxscale),error=repr(exc)))
    best=min((v for v in trials if 'loss' in v),key=lambda v:v['loss'])
    data=best['scale']*direction[:,:,[0,1,3]].transpose(0,2,1,3)
    return Table.from_grid(S.y,data),np.zeros(S.W.basis.count),dict(method='actual all-angle Gram and curvature response '+str(curvature_weight),
        joint_rot=S.R.tolist(),ridge=ridge,curvature_weight=curvature_weight,mode_columns=names,amplitudes=co.tolist(),
        direction_rank=int(rank),number_nonzero_columns=int(ok.sum()),smallest_regularized_singular=float(sv[-1]),
        curvature_signed_original=[float(k.min()),float(k.max())],working_radius=tau,hard_source_debits=S.edge_sources,
        finite_usable_scales=trials,selected_working=best,frozen_mode_equation_debits=debit,
        full_shell_reach_checked_in_this_unit=False)


class InteriorPrototype:
    """Actual zero-phase table plus a pure axial cap displacement, evaluated at its own material labels."""
    def __init__(self,W,table,pose,amount):
        self.start=W;self.table=table;self.pose=pose;self.amount=amount
        self.base=W.base;self.basis=W.basis
        if np.any(pose[:W.basis.n]):raise ValueError('prototype composition expects an axial increment')
    def orbit(self,y,p,beta):
        if beta!=0.:raise ValueError('interior residuals use the registered zero phase')
        parent=self.start.orbit(y,p,0.)['six']
        val=np.zeros_like(parent);inside=(y>self.table.y[0])&(y<self.table.y[-1])
        if np.any(inside):
            val[inside]=np.stack([self.table.values(y[inside],p[inside],a,b) for a,b in
                                  ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=-2)
        _,lift=self.basis.motions(y,self.pose)
        for j,k in ((0,0),(1,1),(3,2)):val[...,j,2]+=lift[...,k]
        return dict(six=parent+self.amount*val)



def stages(W,cfg):
    from r935_close_the_support_evolution_to_the_two_shallow_folded_caps import ThroughShoulder
    s=ShoulderResponse(W,cfg);circular=ThroughShoulder(W,s,cfg)
    tables=[];poses=[];rows=[]
    for candidate in cfg['variants']:
        try:
            if candidate['method']=='full support and folded cap':
                tab,po,info=circular.stage(candidate)
            elif candidate['method']=='repaired complete folded support body':
                i=candidate['from_variant'];e=candidate['initial_spatial_fraction']
                if not rows[i]['available']:raise ValueError('the preceding complete physical prototype was unavailable')
                mid=InteriorPrototype(W,tables[i],poses[i],e)
                full=ShoulderResponse(mid,cfg)
                correction,increment,inf=fit_modes(full,cfg,candidate['ridge'],candidate['curvature_weight'])
                if not np.array_equal(correction.y,tables[i].y):raise ValueError('full correction and prototype have different radial knots')
                tab=Table(correction.y,e*tables[i].c+correction.c);po=e*poses[i]+increment
                info=dict(method='new nonplanar complete-shoulder repair of the true folded prototype',full_body=rows[i]['method'],
                          initial_spatial_fraction=e,actual_intermediate_residual_and_finite_correction=inf)
            elif candidate['method']=='whole circular response':
                tab,po,info=s.stage(candidate['ridge'],True)
            else:tab,po,info=fit_modes(s,cfg,candidate['ridge'],candidate['curvature_weight'])
            info['available']=True
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            z=np.zeros((len(s.y),3,len(s.p),3))
            tab,po=Table.from_grid(s.y,z),np.zeros(W.basis.count)
            info=dict(method=candidate['method'],available=False,error=repr(exc))
        tables.append(tab);poses.append(po);rows.append(info)
    return tables,poses,dict(initial_center_spread=circular.spread,finite_table_end_debits=rows,comparison_frame=s.R.tolist(),
                            actual_shape_read_on_complete_return=True,common_endpoints=s.y[[0,-1]].tolist())
