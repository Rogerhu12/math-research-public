"""Compare the moving first form to its own free initial first form in fixed units."""
import gc
import hashlib
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor,cho_solve


def spectral(z):
    e,f,d=np.moveaxis(z,-1,0)
    return abs(e+d)+np.hypot(e-d,np.sqrt(2.)*f)


def install(C,sliced):
    digest=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()

    class DiscoverySpace(C.R.Space):
        def identity(self):
            old=super().identity()
            return {**old,'whitening_metric':old['metric'],'metric':'free induced form discovery',
                    'fixed_target_refinement':'false','residual_objective':'induced phase minus free induced initial phase',
                    'discovery_source':digest}

    class DiscoveryGrid(sliced.Grid):
        def initial(self):
            if not len(self.h) or self.h[0]!=0. or np.any(self.h[1:]==0.):
                raise ValueError('one actual zero phase at the first index is required')
            return 0

        def evaluate(self,c,details=False):
            self.initial()
            rows,arrays=[],[]
            if details:
                for index in range(4):
                    shape=self.point_shape if index==3 else (*self.point_shape,3)
                    path=sliced.S.CACHE/(self.prefix('discovery-%d'%index)+'.new.npy')
                    arrays.append(np.lib.format.open_memmap(path,mode='w+',dtype=float,shape=shape))
            fixed_peak=0.
            for ih in range(len(self.h)):
                with self.slice(ih):
                    out,z,v,u,_=sliced.S.OriginalGrid.evaluate(self,c,True)
                    if ih==0:
                        initial=z.copy()
                    pair=z-initial
                    peak=spectral(pair)
                    rows.append({**out,'peak':float(peak.max()),'at':self.site(peak)})
                    fixed_peak=max(fixed_peak,out['peak'])
                    for dest,value in zip(arrays,(pair,v,u,peak)):
                        dest[ih:ih+1]=value
                        dest.flush()
                        sliced.discard(dest)
                sliced.discard(self.base)
            result=dict(self.reduce(rows),fixed_reference_peak_for_scale=fixed_peak,
                        free_initial_induced_metric=True)
            if not details:
                return result
            saved=[]
            for index,value in enumerate(arrays):
                dst=sliced.S.CACHE/(self.prefix('discovery-%d'%index)+'.npy')
                os.replace(value.filename,dst)
                saved.append(np.load(dst,mmap_mode='r',allow_pickle=False))
            return (result,*saved)

        def contact_scores(self,c,original):
            self.initial()
            metrics=np.empty(self.point_shape)
            curvatures=np.empty(self.point_shape)
            for ih in range(len(self.h)):
                with self.slice(ih):
                    V=self.base[...,1,:]+self.apply(c,1)
                    U=self.base[...,2,:]+self.apply(c,2)
                    v=self.l[None,...,None]*V
                    u=self.b[None,...,None]*V+self.m[None,...,None]*U
                    form=np.stack(((C.B.dot(v,v)-1)/2,C.B.dot(v,u)/np.sqrt(2.),
                                   (C.B.dot(u,u)-1)/2),axis=-1)
                    if ih==0:
                        initial=form.copy()
                    metrics[ih:ih+1]=spectral(form-initial)
                    curvatures[ih:ih+1]=original(self,c)[1]
                sliced.discard(self.base)
            return metrics,curvatures

        def tangent(self,c,v,u):
            self.initial()
            j=super().tangent(c,v,u)
            return j-j[:1]

        def tangent_adjoint(self,y,v,u):
            self.initial()
            weighted=np.array(y,copy=True)
            # The h=0 residual and its differential vanish identically.
            weighted[0]=-np.sum(y[1:],axis=0)
            return super().tangent_adjoint(weighted,v,u)

    class DiscoveryContacts(C.Contacts):
        def add(self,candidate):
            start=len(self.metric),len(self.walls)
            checks=[]
            for ig,g in enumerate(self.gs):
                scores,curvature=C.scores(g,candidate)
                peak=float(scores.max())
                threshold=.55*peak if peak>0. else -1.
                for at in C.sites(g,scores,threshold):
                    if at[0]==0:
                        continue
                    at0=(0,*at[1:])
                    def form(value):
                        trial=C.reference_metric(C.actual_six(g,value,at),g,at)[0]
                        ref=C.reference_metric(C.actual_six(g,value,at0),g,at0)[0]
                        return trial-ref
                    A=form(candidate)
                    eig,dirs=np.linalg.eigh(A)
                    error=abs(max(abs(eig))-scores[at])
                    if error>2e-11*(1.+peak):
                        raise ArithmeticError(('contact score and paired tensor differ',at,error))
                    for w in dirs.T:
                        bias,row=ray(C,g,self.c,at,w,1.)
                        outer=tuple(np.round(np.outer(w,w).ravel(),10))
                        for sig in (1.,-1.):
                            key=(ig,*at,sig,*outer)
                            self.metric[key]=(sig*row,sig*bias)
                        if not self.fixture_done and len(checks)<3:
                            d=np.random.default_rng(4271201+len(checks)).normal(size=g.s.shape)*1e-4
                            eps=1e-5
                            measured=w@((form(self.c+eps*d)-form(self.c-eps*d))/(2*eps))@w
                            predicted=float((row@d.ravel()).item())
                            checks.append(abs(measured-predicted)/max(1.,abs(measured)))
                for at in C.sites(g,curvature,self.cap-.04):
                    current=C.actual_six(g,self.c,at)
                    trial=C.actual_six(g,candidate,at)
                    vals,dirs=C.principal(trial)
                    for k in np.flatnonzero(abs(vals)>=max(abs(vals))-1e-10):
                        sig=1. if vals[k]>=0 else -1.
                        cov,bias,pq=C.curvature_covectors(current,dirs[:,k],sig)
                        key=(ig,*at,sig,*np.round(np.outer(pq,pq).ravel(),9))
                        row=C.coefficient_row(g,at,cov)
                        self.walls[key]=row,bias-self.cap
                del scores,curvature
                gc.collect()
            if not self.metric:
                raise ArithmeticError('no positive-time paired first-form contacts')
            if not self.fixture_done:
                if not checks or max(checks)>3e-7:
                    raise ArithmeticError(('discovery signed contact derivative',checks))
                self.fixture_done=True
            C.R.emit('actual-paired-discovery-contacts',metric_rows=len(self.metric),
                     added_metric=len(self.metric)-start[0],physical_walls=len(self.walls),
                     added_walls=len(self.walls)-start[1],paired_FD=checks)

    previous_emit=C.R.emit
    def discovery_emit(stage,**data):
        data['objective_stage']='common-metric-discovery'
        data['fixed_target_refinement']='false'
        previous_emit(stage,**data)
    C.R.emit=discovery_emit
    C.Contacts=DiscoveryContacts
    C.R.Space=DiscoverySpace
    sliced.Grid=DiscoveryGrid


def blocks(g,phi,dphi,av,au,sw,jv,ju):
    """All four time-pair contributions at one radial observation, with its actual weights."""
    g.initial()
    nh,nt=g.T.shape
    nc=av.shape[-1]
    na=phi.shape[-1]
    dim=nc*na
    # Both phase-zero first forms are multiplied by each CURRENT row's weight.
    # This construction also permits the h=0 objective row to carry zero weight.
    j0v=(phi[:1,:,None,:,None]*av[:1,:,:,None,:]*sw).reshape(nh,-1,dim)
    j0u=(dphi[:1,:,None,:,None]*au[:1,:,:,None,:]*sw).reshape(nh,-1,dim)
    th=g.T[1:]
    tz=np.broadcast_to(g.T[0],th.shape)
    def lift(ta,tb,left,right):
        k=left[1:].swapaxes(1,2)@right[1:]
        t=np.einsum('hl,hk->lkh',ta,tb).reshape(nt*nt,nh-1)
        return (t@k.reshape(nh-1,-1)).reshape(nt,nt,dim,dim)
    def pair(a,b,a0,b0):
        c=(lift(th,th,a,b)-lift(th,tz,a,b0)
           -lift(tz,th,a0,b)+lift(tz,tz,a0,b0))
        return c.transpose(0,2,1,3).reshape(nt*dim,nt*dim)
    return pair(jv,jv,j0v,j0v),pair(jv,ju,j0v,j0u),pair(ju,ju,j0u,j0u)


def literal_dense(g,z,w,scale,reg):
    """Independently build each paired physical Jacobian row BEFORE any product."""
    nt,nr,na,nc=g.s.shape
    n=g.s.size
    index=np.arange(n).reshape(g.s.shape)
    out=np.eye(n)*reg**2
    angles=[g.factors_at(h) for h in g.h]
    q=np.stack([p[1] for p in angles])
    angular=[np.stack([p[0][k] for p in angles]) for k in range(2)]
    for x,(r,dr) in enumerate(zip(g.R[0],g.R[1],strict=True)):
        ids=np.flatnonzero((r!=0)|(dr!=0))
        # Derive the directional rows for each whitened component explicitly.
        v,u=z[2][:,x]@q,z[3][:,x]@q
        factors=[]
        for dv,du in ((v,np.zeros_like(u)),(u/np.sqrt(2),v/np.sqrt(2)),(np.zeros_like(v),u)):
            av=g.l[x][None,:,None]*dv+g.b[x][None,:,None]*du
            au=g.m[x][None,:,None]*du
            def temporal(ctype,az):
                raw=az[:,:,None,:,None]*ctype[:,:,None,None,:]
                t=g.T[:,None,:,None,None]*raw
                return t-t[:1]
            sv=temporal(av,angular[0])
            su=temporal(au,angular[1])
            row=(sv[:,:,:,None,:,:]*dr[ids][None,None,None,:,None,None]
                 +su[:,:,:,None,:,:]*r[ids][None,None,None,:,None,None])
            row*=np.sqrt(w[:,x])[:,:,None,None,None,None]
            factors.append(row.reshape(-1,len(ids)*nt*na*nc))
        a=np.concatenate(factors)
        cols=index[:,ids,:,:].ravel()
        out[np.ix_(cols,cols)]+=a.T@a
    diag=np.broadcast_to(scale[...,None],g.s.shape).ravel()
    return (out*diag[:,None])*diag[None,:]


def ray(C,g,c,at,direction,sign):
    initial=(0,*at[1:])
    y=C.actual_six(g,c,at)
    y0=C.actual_six(g,c,initial)
    plus,a=C.metric_covectors(y,g,at,direction,sign)
    minus,b=C.metric_covectors(y0,g,initial,direction,sign)
    return a-b,C.coefficient_row(g,at,plus)-C.coefficient_row(g,initial,minus)


def fixture(C,N,g,c):
    rng=np.random.default_rng(202612010624)
    d=rng.normal(size=c.shape)*2e-5
    z=g.evaluate(c,True)
    eps=2e-5
    j=g.tangent(d,z[2],z[3])
    gp=g.evaluate(c+eps*d,True)
    gm=g.evaluate(c-eps*d,True)
    fd=float(np.max(abs((gp[1]-gm[1])/(2*eps)-j)))
    wtest=rng.normal(size=j.shape)
    adj=float(abs(np.sum(j*wtest)-np.sum(d*g.tangent_adjoint(wtest,z[2],z[3]))))
    zero=float(max(np.max(abs(z[1][0])),np.max(abs(j[0]))))
    pure_initial=np.zeros_like(c)
    # A time polynomial with nonzero zero-phase response is left free.
    pure_initial[1]=rng.normal(size=c.shape[1:])*1e-5
    with g.slice(0,need_base=False):
        initial_motion=float(np.max(abs(g.apply(pure_initial,0))))
    if initial_motion<=1e-8:
        raise ArithmeticError('initial material surface inadvertently fixed')
    max_ray=0.
    for ih in range(len(g.h)):
        at=(ih,(23*ih+7)%len(g.labels),(9*ih+3)%len(g.u))
        direction=rng.normal(size=2);direction/=np.linalg.norm(direction)
        for sign in (1,-1):
            val,row=ray(C,g,c,at,direction,sign)
            fm=ray(C,g,c-eps*d,at,direction,sign)[0]
            fp=ray(C,g,c+eps*d,at,direction,sign)[0]
            max_ray=max(max_ray,abs((row@d.ravel()).item()-(fp-fm)/(2*eps)))
    reg=.003
    weights,scale=N.P.weights_and_scale([g],[z],reg,15.)
    normal=N.P.normal_operator([g],[z],weights,scale,reg)
    direct=N.CompleteNormal([g],[z],weights,scale,reg)
    independent=literal_dense(g,z,weights[0],scale,reg)
    if np.linalg.eigvalsh(independent)[0]<=0:
        raise ArithmeticError('regularized physical discovery matrix is not positive')
    test=rng.normal(size=(c.size,3))
    diff=max(float(np.max(abs(direct.matvec(x)-independent@x))/max(1.,np.max(abs(independent@x)))) for x in test.T)
    hchecks=direct.verify(normal)
    direct.factor()
    fac=cho_factor(independent,lower=True,check_finite=True)
    ref=lambda rhs:cho_solve(fac,rhs,check_finite=False)
    inv=float(np.linalg.norm(direct(test)-ref(test))/np.linalg.norm(ref(test)))
    b=test[:,0]
    delta,grad=g.s.optimization_material(c,True)
    ell=(grad*scale[...,None]).ravel()
    target=max(float(ell@direct(b)),float(ell@ref(b)))+.0001
    a,k=N.constrained_solve(direct,normal,b,ell,target)
    aa,kk=N.constrained_solve(ref,normal,b,ell,target)
    kkt=float(np.linalg.norm(a-aa)/np.linalg.norm(aa))
    if (fd>3e-7 or adj>3e-8 or zero!=0 or max_ray>3e-7 or diff>3e-11 or inv>5e-8
            or kkt>5e-8 or not(k['constrained'] and kk['constrained'])):
        raise ArithmeticError(('discovery full physical fixture',fd,adj,zero,max_ray,diff,inv,kkt))

    # Exercise the production signed rows, the complete inverse used by the
    # contact solver and the actual nonlinear surfaces at its returned trial.
    restoration=C.module('3f95_root_full_feasibility_restoration')
    contacts=restoration.contact_class(C)([g],c,g.s.curvature_search)
    contacts.add(c)
    old_context=getattr(C.S.solve_direction,'contact_riesz',None)
    try:
        C.S.solve_direction.contact_riesz=N.CompletePhysicalRiesz(g.s,c,scale,direct)
        rhs=(-g.tangent_adjoint(z[1]*weights[0][...,None],z[2],z[3])*scale[...,None]).ravel()
        step=direct(rhs).reshape(c.shape)*scale[...,None]
        merit=restoration.components(g.s,[z[0]],g.s.material(c))['merit']
        priced=contacts.price_restore(step,scale,delta,grad,max(merit,1e-12))(2.)
        if priced is None:
            raise ArithmeticError('actual discovery feasibility pricing did not produce a direction')
        change,epigraph,newton_weight=priced
        trial=c+.125*change
        nonlinear=g.evaluate(trial)
        pair_scores,_=C.scores(g,trial)
        if abs(float(pair_scores.max())-nonlinear['peak'])>3e-11:
            raise ArithmeticError('nonlinear discovery score changed after pricing')
        before=len(contacts.metric)
        contacts.add(trial)
        for key,(r,bias) in contacts.metric.items():
            negative=(*key[:4],-key[4],*key[5:])
            nr,nb=contacts.metric[negative]
            if (r+nr).nnz or bias+nb!=0. or key[1]==0:
                raise ArithmeticError('opposite signed physical contact is missing')
        price_report=dict(initial_rows=before,exchange_rows=len(contacts.metric),
            physical_walls=len(contacts.walls),predicted=epigraph,newton_weight=newton_weight,
            true_trial_peak=nonlinear['peak'],true_trial_curvature=nonlinear['K'],
            true_trial_material=g.s.material(trial)['material_lower'])
    finally:
        C.S.solve_direction.contact_riesz=old_context
    freeze=C.module('3f95_r262_freeze_initial_first_form')
    import tempfile
    with tempfile.TemporaryDirectory() as scratch:
        path=Path(scratch)/'discovery-test.npz'
        C.R.save(path,g.s,c)
        fresh=freeze.FrozenInitialForm.from_archive(g.s,path,C.B)
        endpoint_error=0.
        gram_error=0.
        for chart in range(6):
            ix=next(i for i,(j,x) in enumerate(g.labels) if j==chart)
            iu=(3+9*chart)%len(g.u)
            at=(0,ix,iu)
            x,u=g.labels[ix][1],g.u[iu]
            got=fresh.six(chart,[x],[u])[:,0,0]
            orig=C.actual_six(g,c,at)
            endpoint_error=max(endpoint_error,float(np.max(abs(got-orig))))
            gram,connection,curvature=fresh.geometry(chart,[x],[u])
            gram_error=max(gram_error,float(np.max(abs(gram[0,0]-orig[1:3]@orig[1:3].T))))
            if not np.isfinite(connection).all() or not np.isfinite(curvature).all():
                raise ArithmeticError('nonfinite frozen intrinsic quantities')
        if max(endpoint_error,gram_error)>2e-9:
            raise ArithmeticError(('frozen actual initial field mismatch',endpoint_error,gram_error))
        frozen_test=dict(metric_id=fresh.metric_id,archive_sha=fresh.definition['source_archive_sha256'],
                         maximum_sixjet_difference=endpoint_error,maximum_first_form_difference=gram_error)
    return dict(production_pricing=price_report,separate_frozen_fixture=frozen_test,field=hashlib.sha256(np.ascontiguousarray(c).tobytes()).hexdigest(),
        parent=g.s.parent.physical,axes=list(g.point_shape),shape=list(g.s.shape),
        objective=g.s.identity()['residual_objective'],reference_for_units=g.s.parent.original.metric_id,
        zero_phase_residual_and_jacobian=zero,zero_phase_material_motion=initial_motion,
        phase_difference_true_FD=fd,tangent_adjoint=adj,paired_signed_Rayleigh_FD=max_ray,
        full_difference_H_vs_direct_physical_rows=diff,full_H_vs_JT_W_J=hchecks,
        multiple_RHS_difference=inv,material_lower=delta,material_KKT=k,
        dense_paired_rows_material_KKT=kk,KKT_direction_difference=kkt,
        geometry=g.evaluate(c),frozen_new_metric=False)
