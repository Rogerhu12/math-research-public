"""Choose a spatially induced target with the full angular field, then freeze the selected one for refinement."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r930_registered_cartesian_surface_and_full_orbit import metric,covariance
from r933_two_positive_area_inverses_and_physical_pullback import metric_rows
from r935_tangent_of_both_mass_roots_on_the_r937_core import derivatives
from r935_analytic_core_columns_on_the_shared_r937_world import displacement


def tensor_change(W,t,p,data):
    sp,du,dn,dm,twist,_=data;rr=W.orbit(t,p,0.)
    x,theta,J=rr['raw_x'],rr['raw_phi'],rr['J']
    dx,dp,dJ,debit=displacement(W.prepared(),du,dn,dm,twist,t,theta,J,x)
    Y=W.raw(x,theta);V=sp.field(x,theta)
    U=V[...,1,:]+Y[...,3,:]*dx[...,None]+Y[...,4,:]*dp[...,None]
    A=V[...,2,:]+Y[...,4,:]*dx[...,None]+Y[...,5,:]*dp[...,None]
    dT=J.swapaxes(-2,-1)@np.stack([U,A],axis=-2)+dJ.swapaxes(-2,-1)@Y[...,1:3,:]
    T=rr['six'][...,1:3,:];prod=T@dT.swapaxes(-2,-1)
    return T@T.swapaxes(-2,-1),prod+prod.swapaxes(-2,-1),debit


def angles(O,phases):return np.unique(np.remainder(np.concatenate([O.p+b for b in phases]),2*np.pi))


def score(W,O,phases):
    def compute():
        t=O.y;p=angles(O,phases)
        ref=W.reference(t);Y=W.orbit(t[:,None],p[None,:],0.)['six'];g=metric(Y)
        cov,eig=covariance(g,ref['M'][:,None,:,:])
        rr=metric_rows(Y,ref['G'][:,None],ref['F'][:,None],ref['m'][:,None])['rows']
        vec=np.r_[cov.ravel(),rr.ravel()]/np.sqrt(cov.size)
        if not np.isfinite(vec).all():raise ArithmeticError('nonfinite state of the variable-material search')
        peak=np.unravel_index(abs(eig).argmax(),eig.shape)
        return dict(rows=vec,eta=float(abs(eig[peak])),rms=float(np.linalg.norm(vec)),
                    peak_labels=[float(t[peak[0]]),float(p[peak[1]])],target=ref['M'],phase_angles=p)
    return W.book.unit('whole_annulus_physically_induced_target_during_preparatory_search',[W.tag(),O.id,phases],compute)


def linear(W,observations,phases,d):
    def compute():
        data=derivatives(W,d);dm=data[3];cols=[];debits=[]
        for O in observations:
            t=O.y;pm=2*np.pi*np.arange(W.rule['target_angles'])/W.rule['target_angles']
            ref=W.reference(t);m,F,G=ref['m'],ref['F'],ref['G']
            _,dg0,e0=tensor_change(W,t[:,None],pm[None,:],data)
            dF=np.mean(dg0[...,0,1],axis=1);dG=np.mean(dg0[...,1,1],axis=1)
            dz=dm.row(t)
            dE=(2*m*dz+2*F*dF)/G-ref['M'][:,0,0]*dG/G
            dM=np.stack([np.stack([dE,dF],axis=-1),np.stack([dF,dG],axis=-1)],axis=-2)
            p=angles(O,phases);g,dg,e=tensor_change(W,t[:,None],p[None,:],data)
            L=np.linalg.cholesky(ref['M'])[:,None,:,:]
            def normalize(A):
                Z=np.linalg.solve(L,A)
                return np.linalg.solve(L,Z.swapaxes(-1,-2)).swapaxes(-1,-2)
            U=normalize(g);S=normalize(dM[:,None,:,:]);A=np.tril(S,-1)
            A[...,0,0]=S[...,0,0]*.5;A[...,1,1]=S[...,1,1]*.5
            C=normalize(dg)-A@U-U@A.swapaxes(-2,-1)
            cov=np.stack([C[...,0,0],(C[...,0,1]+C[...,1,0])/np.sqrt(2.),C[...,1,1]],axis=-1)
            f,gg,z,df,dgg,dz=map(lambda x:x[:,None],(F,G,m,dF,dG,dz))
            u=g[...,1,1]/gg;du=dg[...,1,1]/gg-u*dgg/gg
            v=(g[...,0,1]-u*f)/z
            dv=(dg[...,0,1]-du*f-u*df)/z-v*dz/z
            ds=np.trace(np.linalg.solve(g,dg),axis1=-2,axis2=-1)/2-dz/z
            extra=np.stack([du/u-ds,dv,ds],axis=-1)
            cols.append(np.r_[cov.ravel(),extra.ravel()]/np.sqrt(cov.size));debits.extend([e,e0])
        v=np.concatenate(cols)
        if not np.isfinite(v).all():raise ArithmeticError('nonfinite shape derivative of the moving target')
        return v,max(debits)
    return W.book.unit('total_spatial_derivative_including_all_three_target_changes',
                       [W.tag(),[o.id for o in observations],phases,aid(d)],compute)


def direction(W,obs,phases,d,h,attempts):
    for _ in range(attempts):
        try:
            L=W.shifted(d,-h);R=W.shifted(d,h)
            return np.concatenate([(score(R,o,phases)['rows']-score(L,o,phases)['rows'])/(2*h)
                                   for o in obs]),h
        except (ArithmeticError,ValueError):h*=.5
    raise ArithmeticError('no common neighborhood for a moving-target derivative')


def design(book,cfg,World,Obs,initial,progress):
    from r935_direct_public_search_on_the_shared_open_wings import physical,improves,step,FAIL
    W=World(book,initial);lev=cfg['levels'][0];P=np.linspace(0.,np.pi,lev['phase_count']).tolist()
    obs=[Obs(book,lev,h) for h in (False,True)];history=[]
    for it in range(cfg['design_iterations']):
        if W.frozen is not None:raise ValueError('fixed-target refinement cannot enter target selection')
        seed=[score(W,o,P) for o in obs];before=physical(W,obs,P)
        n=len(W.q)+len(W.area)
        basis=[linear(W,obs,P,d) for d in np.eye(n)]
        J=np.stack([v for v,h in basis],axis=1);r=np.concatenate([v['rows'] for v in seed])
        signed=[]
        for s in cfg['seeds']:
            d=np.random.default_rng(s).normal(size=n);d/=np.linalg.norm(d)
            errors=[]
            for h in [cfg['check_step'],cfg['check_step']/4,cfg['check_step']/16]:
                v,actual=direction(W,obs,P,d,h,cfg['halvings']+1);delta=v-J@d
                errors.append(dict(h=actual,relative=float(np.linalg.norm(delta)/max(1.,np.linalg.norm(v))),
                                   peak=float(np.max(abs(delta)))))
            signed.append(errors)
        record=dict(iteration=it,start=W.desc,geometry_and_common_metric=before,
                    spectrum=np.linalg.svd(J,compute_uv=False).tolist(),checks=signed,
                    hard_endpoint_derivative=max(h for v,h in basis),trials=[])
        history.append(record);progress(history,W.desc)
        if any(min(v['relative'] for v in z)>cfg['direction_tol'] for z in signed):break
        scales=np.r_[np.full(len(W.q),lev['shape_width']),np.full(len(W.area),lev['coord_width'])]
        best=None
        for method in ['damped','peak']:
            v=step(J,r,np.zeros(n),0.,method,scales)
            for f in cfg['fractions']:
                B=W.shifted(v,f)
                try:
                    scores=[score(B,o,P) for o in obs]
                    enough=all(a['eta']<=b['eta'] and a['rms']<b['rms'] for a,b in zip(scores,seed,strict=True))
                    real=physical(B,obs,P) if enough else None;take=bool(real and improves(real,before))
                    record['trials'].append(dict(method=method,f=f,eta=[z['eta'] for z in scores],
                        all_physical=real,take=take))
                except FAIL as err:record['trials'].append(dict(method=method,f=f,error=str(err)));take=False
                if take:best=B;break
            if best:break
        if best is not None:W=best
        progress(history,W.desc)
        if best is None:break
    return W.desc
