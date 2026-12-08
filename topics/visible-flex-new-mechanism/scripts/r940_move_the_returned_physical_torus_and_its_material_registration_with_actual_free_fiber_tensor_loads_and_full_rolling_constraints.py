"""Use all phase Gram matrices at each material point in a physical cone."""
import json,time
import numpy as np
import scipy.sparse as sp
import clarabel
import r940_continue_the_full_torus_joint_cone_from_the_returned_contact_shell_with_active_fejer_peak_phases_and_untouched_spectral_supports as returned
import r940_eliminate_the_complete_free_common_torus_tensor_in_the_hyperbolic_plane_and_differentiate_the_actual_metric_radius as center

joint=returned.joint
mat,post,phys,chart,peak=returned.mat,returned.post,returned.phys,returned.chart,returned.peak
FINE=((24.,.01),(96.,.002),(450.,.0004),(2000.,.00008))
FAST=((48.,.003),(250.,.0006),(1100.,.00015))
KNOTS=np.linspace(0.,.7,33)

def restore():
    raw,sc,sh,orig,old_errors=returned.restore()
    d=phys.read('returned-torus-with-common-spd-and-active-harmonic-origin-controls.npz')
    w=joint.NewShape(sc,d['sites'],d['widths']);w.coeff=d['world']
    reg=joint.Registered(w,d)
    x=chart.grid(96,32);ids=np.arange(7,len(x),113)
    err=[]
    for j in (0,len(d['phase'])//2,len(d['phase'])-1):
        y=reg.six(float(d['phase'][j]),x[ids])
        err.append(np.max(abs(y-d['six'][j].reshape(-1,6,3)[ids]),axis=(0,2)).tolist())
    if np.max(err)>3e-7:raise ArithmeticError('latest complete field mismatch '+str(err))
    return raw,reg,d,err

def gram(w):
    T=w[...,1:3,:];return T@T.swapaxes(-1,-2)

def surface6(shape,h,x,v):
    return joint.compose(shape,float(h),x,v) if np.any(v) else shape.six(float(h),x)

def field(shape,x,v,hs):
    return np.asarray([surface6(shape,h,x,v) for h in hs])

def errors(G,H):
    P=np.linalg.inv(np.linalg.cholesky(H))
    a=P[:,None]@G@P[:,None].swapaxes(-1,-2)
    val=np.linalg.eigvalsh(a)
    return np.max(abs(np.log(val)),axis=(1,2)),np.max(abs(val-1.),axis=(1,2))

def fit(G,need=False,stages=FINE):
    H=[];info=[]
    for i in range(0,len(G),96):
        h,m=center.solve(G[i:i+96],stages=stages,need_load=need);H.append(h);info.append(m)
    keys=['log_upper','unrestricted_log_lower','soft_value','grad_norm','hyperbolic_center']+(['metric_load'] if need else [])
    data={k:np.concatenate([a[k] for a in info]) for k in keys}
    return np.concatenate(H),data

def audit(shape,x,v,hs,stages=FINE):
    # Every spatial site uses strictly the same 33 fit phases, even when the
    # geometry is evaluated at another set of material points or audit times.
    h_unique,ix=np.unique(np.r_[KNOTS,hs],return_inverse=True)
    W=field(shape,x,v,h_unique);g=gram(W).swapaxes(0,1)
    G=g[:,ix[:len(KNOTS)]];gg=g[:,ix[len(KNOTS):]]
    H,info=fit(G,stages=stages)
    log,rel=errors(gg,H)
    inv=np.linalg.inv(np.linalg.cholesky(H));E=inv[:,None]@gg@inv[:,None].swapaxes(-1,-2)
    info['audit_time']=hs[np.max(abs(np.log(np.linalg.eigvalsh(E))),axis=2).argmax(axis=1)]
    balanced=np.cosh(info['soft_value'])[:,None,None]*H
    bg,br=errors(gg,balanced)
    old_ratio=info['log_upper']-info['unrestricted_log_lower']
    j=int(np.argmax(log));k=int(np.argmax(info['unrestricted_log_lower']))
    report=dict(fit33_peak=float(max(info['log_upper'])),all_returned_log=float(max(log)),
        all_returned_relative=float(max(rel)),all_returned_balanced_relative=float(max(br)),
        arbitrary_target_fitted_lower=float(max(info['unrestricted_log_lower'])),
        fiber_worst_gap=float(max(old_ratio)),stationarity_max=float(max(info['grad_norm'])),
        upper_site=x[j].tolist(),lower_site=x[k].tolist())
    return report,log,H,balanced,info

def actual_peak_refinement(shape,v,sites,initial_time,values,grid=(113,47),nt=97):
    order=np.argsort(-values);keep=[]
    for j in order:
        if not keep or min(np.sum((((sites[j]-sites[k]+.5)%1-.5)*[grid[0]/3,grid[1]/3])**2)
                           +(nt*(initial_time[j]-initial_time[k])/(4*.7))**2 for k in keep)>1:keep.append(j)
        if len(keep)>=9:break
    coords=sites[keep];time=initial_time[keep];score=values[keep];levels=[]
    dx,du=np.meshgrid([-1.,0.,1.],[-1.,0.,1.],indexing='ij')
    offset=np.stack([dx.ravel()/grid[0],du.ravel()/grid[1]],axis=1)
    for size in (.5,.25,.125,.0625):
        x=(coords[:,None,:]+size*offset[None])%1
        xx=x.reshape(-1,2);H,_=fit(gram(field(shape,xx,v,KNOTS)).swapaxes(0,1))
        ti=np.clip(time[:,None]+size*.7*np.array([-1.,0.,1.])[None]/(nt-1),0.,.7)
        hh=np.broadcast_to(ti[:,None,:],(len(time),len(offset),3)).ravel()
        xi=np.repeat(np.arange(len(xx)),3);out=np.empty(len(hh))
        for h in np.unique(hh):
            take=np.flatnonzero(hh==h);ind=xi[take]
            G=gram(surface6(shape,h,xx[ind],v))
            out[take]=errors(G[:,None],H[ind])[0]
        out=out.reshape(len(time),-1)
        best=out.argmax(axis=1);r=np.arange(len(time))
        coords=x[r,best//3];time=ti[r,best%3];score=out[r,best]
        levels.append(float(score.max()))
    return np.column_stack([time,coords]),score,levels

def spectrum_rows(shape,x,c,v,stages=FINE):
    hs=np.linspace(0.,.7,97);fit_ids=np.arange(0,97,3);hs[fit_ids]=KNOTS
    W=field(shape,x,v,hs);gg=gram(W).swapaxes(0,1);gg_fit=gg[:,fit_ids]
    H,info=fit(gg_fit,True,stages)
    paired,direct,query,sig,ray,val=center.query_loads(gg_fit,gg,H,info,*stages[-1])
    n=len(x);clock=mat.Basis(x)
    Jw=np.zeros((2,n,mat.NT,phys.BLOCK));Jm=np.zeros((2,n,mat.NT,mat.SITES,2))
    for t,h in enumerate(hs):
        which=np.flatnonzero(query==t)
        if t%3 and not len(which):continue
        loads=np.zeros((2,n,2,2))
        if t%3==0:
            loads[0]+=info['metric_load'][:,t//3]
            loads[1]+=paired[:,t//3]
        loads[1,which]+=direct[which]
        vec,der=clock.field(mat.at(v,h));A=np.eye(2)+der
        w0=shape.scene.six(float(h),x+vec);w1=shape.six(float(h),x+vec)
        T=W[t,:,1:3];grad=joint.ambient.phys(w0[:,0],shape.centers(float(h)),shape.widths)[1]
        dg=np.einsum('pid,pbd->pib',A@w0[:,1:3],grad)
        V=w1[:,[3,4,4,5]].reshape(n,2,2,3)
        knot,b=mat.clock(h)
        for typ in (0,1):
            L=2*(loads[typ]@T)
            local=np.einsum('pib,pid->pbd',dg,L).reshape(n,-1)*phys.SCALE
            lm=np.einsum('pij,pia,pabj->pb',L,A,V)
            dm=L@w1[:,1:3].swapaxes(1,2)
            jac=(clock.v[:,:,None]*lm[:,None,:]+np.einsum('pik,pib->pkb',clock.d,dm))*mat.DM
            for off,wt in enumerate(b):
                Jw[typ,:,knot+off]+=wt*local
                Jm[typ,np.arange(n)[:,None],knot+off,clock.ids]+=wt*jac
    info['observed_log']=val;info['query_phase_index']=query
    info['query_sign']=sig;info['fixed_ray']=ray
    return H,info,Jw.reshape(2*n,-1),Jm.reshape(2*n,-1)

def fd(shape,x,c,v,Jw,Jm,info):
    sel=np.arange(min(5,len(x)));rng=np.random.default_rng(92417)
    cw=rng.normal(size=c.shape)*.31
    mv=rng.normal(size=v.shape)*.21
    dc=cw*phys.SCALE.reshape(-1,3);dv=mv*mat.DM
    ix=np.r_[sel,len(x)+sel];expected=Jw[ix]@cw.ravel()+Jm[ix]@mv.ravel()
    q=info['query_phase_index'][sel];u=info['fixed_ray'][sel];sign=info['query_sign'][sel]
    hs=np.linspace(0.,.7,97)
    checks=[]
    try:
        for size in (.001,.00035,.00012,.00004):
            sides=[]
            for side in (-1.,1.):
                shape.coeff=c+side*size*dc;v1=v+side*size*dv
                g=gram(field(shape,x[sel],v1,KNOTS)).swapaxes(0,1)
                H,ii=fit(g)
                out=np.zeros(len(q))
                for t in np.unique(q):
                    ids=np.flatnonzero(q==t);U=u[ids]
                    G=gram(surface6(shape,hs[t],x[sel[ids]],v1))
                    out[ids]=sign[ids]*np.log(np.einsum('pi,pij,pj->p',U,G,U)/np.einsum('pi,pij,pj->p',U,H[ids],U))
                sides.append(np.r_[ii['soft_value'],out])
            observed=(sides[1]-sides[0])/(2*size)
            checks.append([size,float(max(abs(observed[:len(q)]-expected[:len(q)]))),
                                 float(max(abs(observed[len(q):]-expected[len(q):])))])
    finally:shape.coeff=c
    if max(checks[-1][1:])>max(8e-5,float(np.max(abs(expected)))*8e-4):
        raise ArithmeticError('full fit and held phase world/material derivatives '+str([expected,checks]))
    return dict(physical_and_material_direction=expected.tolist(),actual_query_97=q.tolist(),centered=checks)

def choose(surface,saved,x,rough):
    p=np.vstack((saved['material_time_extrema'][:,1:],x[np.argsort(-rough)[:680]],chart.grid(8,6)))
    w=np.array([surface.six(float(h),p)[:,0] for h in mat.TIME])
    selected=[]
    for sep in (1.55,1.18,.85):
        for i in range(len(p)):
            if not selected or np.min(np.linalg.norm(w[:,selected]-w[:,i,None],axis=2))>sep:selected.append(i)
            if len(selected)>=21:break
        if len(selected)>=21:break
    return p[selected],np.resize([.98,1.40,1.92],len(selected))

def cone(shape,ev,geo,tar,window,shift,values,Jw,Jm):
    qp=peak.CoupledPeaks(shape,ev,geo,tar,window,shift)
    A,b,up,low=qp.inequalities();nw=qp.size;nm=mat.NM;n=nw+nm+1
    A=sp.hstack((A,sp.csr_matrix((len(b),nm+1))),format='csr')
    curr=float(np.max(values))
    mid=sp.csr_matrix((len(values),nw-phys.NPHYS))
    D=sp.hstack((sp.csr_matrix(Jw),mid,sp.csr_matrix(Jm),sp.csr_matrix(-np.ones((len(values),1)))),format='csr')
    I=sp.eye(n,format='csr');scale=.44
    M=sp.vstack((A,D,I,-I),format='csc')
    rhs=np.r_[b,curr-values,up,np.full(nm,scale),.09,low,np.full(nm,scale),min(curr,.09)]
    objective=np.r_[qp.linear,np.zeros(nm),1.]
    P=sp.diags(np.r_[qp.penalty,np.full(nm,.00032),.015],format='csc')
    st=clarabel.DefaultSettings();st.max_iter=150;st.verbose=False;st.max_threads=1
    sol=clarabel.DefaultSolver(P,objective,M,rhs,[clarabel.NonnegativeConeT(len(rhs))],st).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):raise ArithmeticError('fiber cone '+str(sol.status))
    z=np.asarray(sol.x)
    dc=z[:phys.NPHYS].reshape(shape.coeff.shape)*phys.SCALE.reshape(-1,3)
    ds=np.vstack((np.zeros(2),z[qp.ordinary_size:nw].reshape(-1,2)*peak.SHIFT_UNIT))
    dv=z[nw:-1].reshape(mat.NT,mat.NX,mat.NY,2)*mat.DM
    return dc,dv,ds,z[phys.ITARGET:phys.ITARGET+3]*phys.TARGET_SCALE,dict(
        predicted=float(z[-1]),constraints=len(rhs),iterations=sol.iterations,max_linear_violation=float(np.max(M@z-rhs)))

def two_phase_check(G):
    from scipy.linalg import solve_sylvester
    actual=G[:,[0,-1]];A,B=actual[:,0],actual[:,1]
    validation_stages=((32.,.014),(90.,.005))
    H,inf=fit(actual,True,validation_stages)
    ai=np.linalg.inv(A);dr=np.sqrt(np.linalg.det(B)/np.linalg.det(A))
    exact=(B+dr[:,None,None]*A)/np.sqrt(np.trace(ai@B,axis1=1,axis2=2)+2*dr)[:,None,None]
    P=np.broadcast_to(np.array([[.37,-.21],[-.21,.56]]),H.shape)
    JJ=center.target_pullback(actual,inf['hyperbolic_center'],P,*validation_stages[-1])
    K=ai@exact;Z=np.array([solve_sylvester(k,k.T,p) for k,p in zip(K,P)])
    expected=np.stack([K@Z@K.swapaxes(1,2),Z],axis=1)
    er=float(np.max(abs(exact-H))/max(1.,np.max(abs(H))))
    ed=float(np.max(abs(expected-JJ))/max(1.,np.max(abs(expected))))
    if max(er,ed)>4e-6:raise ArithmeticError('two-phase geometric mean and Sylvester adjoint '+str([er,ed]))
    return dict(exact_geometric_mean_error=er,independent_sylvester_load_error=ed)

def physical_stress_witness(shape,v,labels,full_marks,full6):
    """Form a broad physical descent field for actual held-ray loads."""
    import r940_form_physical_spacetime_gaussian_jet_representers_from_the_whole_torus_common_tensor_stresses as rr
    allW=np.asarray(full6).reshape(len(full6),-1,6,3)
    T=allW[:,:,1:3];G=T@T.swapaxes(-1,-2)
    N=np.cross(T[:,:,1],T[:,:,0]);N/=np.linalg.norm(N,axis=2)[:,:,None]
    II=np.einsum('tpij,tpj->tpi',allW[:,:,3:6],N)[:,:,[0,1,1,2]].reshape(G.shape)
    inv=np.linalg.inv(np.linalg.cholesky(G))
    cur=np.max(abs(np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))),axis=(0,2))
    chosen=[]
    for k in np.argsort(-cur):
        if not chosen or np.min(np.linalg.norm(allW[:,chosen,0]-allW[:,k,None,0],axis=2))>1.2:chosen.append(k)
        if len(chosen)>=8:break
    guarded_labels=full_marks[chosen]
    all_h=np.linspace(0.,.7,97);all_h[::3]=KNOTS
    W=field(shape,labels,v,all_h);gg=gram(W).swapaxes(0,1);fitG=gg[:,::3]
    H,ii=fit(fitG,True)
    P,D,when,sign,ray,val=center.query_loads(fitG,gg,H,ii,*FINE[-1])
    B=np.linalg.cholesky(fitG)
    normalized=B.swapaxes(-1,-2)@ii['metric_load']@B
    signed,U=np.linalg.eigh(normalized)
    pred=np.sum(np.trace(normalized,axis1=-2,axis2=-1),axis=1)
    fk=signed[...,0].argmin(axis=1);ix=np.arange(len(labels))
    xi=np.einsum('pij,pj->pi',B[ix,fk],U[ix,fk,:,0])
    normal_stress=dict(minimum_principal_load=float(signed[...,0].min()),
        maximum_principal_load=float(signed[...,1].max()),pointwise_sum_of_scale_work=float(np.max(abs(pred))),
        negative_labels=int(np.sum(signed[ix,fk,0]<-1e-11)),
        phase=KNOTS[fk].tolist(),material_covector=xi.tolist(),local_minimum=signed[ix,fk,0].tolist())

    weights=np.exp(80*(val-max(val)));weights/=weights.sum()
    P*=weights[:,None,None,None];D*=weights[:,None,None]
    all_load=np.zeros(gg.shape);all_load[:,::3]=P
    all_load[np.arange(len(labels)),when]+=D
    uses=np.any(all_load!=0,axis=(2,3))
    j,t=np.nonzero(uses);src=W[t,j];matL=all_load[j,t]
    ws=np.zeros_like(matL[...,0,0]);grad=np.zeros((len(ws),3));bank={}
    for ti in np.unique(t):
        anchor=surface6(shape,all_h[ti],guarded_labels,v)[:,0]
        rad=returned.shell.patch.radii(anchor);m=1/(1+np.sum(1/rad));bank[ti]=(anchor,rad,m)
        use=np.flatnonzero(t==ti);w,dw=rr.guard_samples(src[use,0],anchor,rad)
        ws[use]=m*w;grad[use]=m*dw
    M,forces=rr.guarded_gram_sources(src,matL,ws,grad)
    wfield=rr.WorldStressField(all_h[t],src[:,0],M,1.3,.13,force=forces)
    en=wfield.envelope()
    bound=en['spatial_lipschitz']+2.391*en['displacement']
    an=1/max(1.,bound)
    deriv=np.zeros_like(W)
    for ti in np.unique(t):
        ap,rad,m=bank[ti]
        deriv[ti]=rr.apply_guarded(wfield,all_h[ti],W[ti],ap,rad,an*m,True)
    direct=0.
    for ti in np.unique(t):
        dt=deriv[ti,:,1:3];g=dt@W[ti,:,1:3].swapaxes(1,2)
        direct+=float(np.sum(all_load[:,ti]*(g+g.swapaxes(1,2))))
    # At other phases no weights enter the 33 defining metrics or the
    # listed query directions, so only the cited derivatives are required.
    checks=[]
    for d in (.0008,.0003,.0001):
        sides=[]
        for sg in (-1,1):
            moved=gram(W+sg*d*deriv).swapaxes(0,1)
            newH,_=fit(moved[:,::3]);qG=moved[np.arange(len(labels)),when]
            ratio=np.einsum('pi,pij,pj->p',ray,qG,ray)/np.einsum('pi,pij,pj->p',ray,newH,ray)
            sides.append(float(np.dot(weights,sign*np.log(ratio))))
        checks.append([d,(sides[1]-sides[0])/(2*d),abs((sides[1]-sides[0])/(2*d)-direct)])
    return dict(direct_full_gram_normal_stresses=normal_stress,weighted_query_work=direct,finite_difference=checks,source_count=len(src),
            guard_count=len(chosen),kernel_space_width=1.3,kernel_time_width=.13,raw_envelope=en,
            normalized_lipschitz_upper=an*bound,normalization=an),dict(riesz_time=all_h[t],negative_normal_phase=KNOTS[fk],negative_normal_covector=xi,negative_normal_pressure=signed[ix,fk,0],
            riesz_points=src[:,0],riesz_world_stress=M,riesz_world_force=forces,
            riesz_anchored_material=guarded_labels,riesz_query_material=labels,riesz_query_time=all_h[when],
            riesz_query_rays=ray,riesz_weights=weights,riesz_normalization=an)

def main():
    start=time.monotonic()
    raw,surface,saved,recon=restore()
    x0=chart.grid(96,32)
    oldG=gram(saved['six'][::2].reshape(-1,len(x0),6,3)).swapaxes(0,1)
    _,prepared=fit(oldG,stages=FAST)
    sites,width=choose(surface,saved,x0,prepared['unrestricted_log_lower'])
    shape=joint.NewShape(surface,sites,width);joint.phys_size(len(sites))
    c=shape.coeff.copy();v=np.zeros((mat.NT,mat.NX,mat.NY,2))
    train_x=chart.grid(60,27);held_x=(chart.grid(89,37)+[.309/89,.127/37])%1
    dense_x=(chart.grid(113,47)+[.387/113,.191/47])%1
    hs65=np.linspace(0.,.7,65);hs97=np.linspace(0.,.7,97)
    ev=joint.Evaluation(shape,np.linspace(0,.7,17),99,41,57,29)
    high=joint.Evaluation(shape,np.linspace(0,.7,43),137,47,93,47)
    gc=high.geometry(c);gc0=gc;a0=ev.invariants(c)
    target=(a0.max(0)+a0.min(0))/2;window=np.maximum(np.ptp(a0,axis=0)/2+5e-6,1.8e-5)
    spans=np.ptp(high.invariants(c),axis=0);shift=saved['density_shifts']
    den=high.density(c,shift);den0=den
    seed,r0,_,_,_=audit(shape,train_x,v,hs65)
    first,fr,_,_,_=audit(shape,held_x,v,hs97);prev=first
    dense_initial,d0,_,_,source_info=audit(shape,dense_x,v,hs97)
    start_sites,start_peaks,start_levels=actual_peak_refinement(shape,v,dense_x,source_info['audit_time'],d0)
    anchors=np.unique(np.vstack((held_x[np.argsort(-fr)[:80]],start_sites[:,1:])),axis=0)
    base_mark=mat.mark(shape,v)[0]
    history=[];reviews=[];gradtest=None;lastdirs=None
    print('INITIAL',recon,seed,first,den,gc,flush=True)
    for iteration in range(5):
        if iteration and time.monotonic()-start>5300:break
        # Carry held-time labels into the next full fit. Never identify two
        # independently refitted spatial charts with a common target.
        ids=np.argsort(-r0)[:105]
        x=np.unique(np.vstack([train_x[ids],anchors,sites]),axis=0)
        H,soft,Jw,Jm=spectrum_rows(shape,x,c,v)
        if gradtest is None:
            try:
                gradtest=fd(shape,x,c,v,Jw,Jm,soft)
                two_phase_check(gram(field(shape,x[:5],v,KNOTS)).swapaxes(0,1))
            except ArithmeticError as exc:
                reviews.append(dict(iteration=iteration,accepted=0.,derivative_guard=str(exc)))
                print('DERIVATIVE GUARD',str(exc),flush=True)
                break
        try:
            dc,dv,ds,dt,disc=cone(shape,ev,gc,target,window,shift,np.r_[soft['soft_value'],soft['observed_log']],Jw,Jm)
        except ArithmeticError as exc:
            reviews.append(dict(iteration=iteration,accepted=0.,conic_guard=str(exc)))
            print('CONE GUARD',str(exc),flush=True);break
        lastdirs=(dc,dv,ds,dt);rec=dict(iteration=iteration,cone=disc,attempts=[],accepted=0.);reviews.append(rec)
        base_measure=high.measure(c);mark0=mat.mark(shape,v)[0]
        original=len(anchors)
        for step in (1.,.55,.28,.14,.068,.03,.012,.005):
            if time.monotonic()-start>6250:break
            ac=c+step*dc
            if post.pr.lip(ac,width)>.55:continue
            iv=np.rint(mat.Q*(v+step*dv)).astype(np.int64)
            if chart.integral_det(iv)<=0:continue
            v1=iv/mat.Q;shape.coeff=ac
            limited,err1,_,_,_=audit(shape,x,v1,hs65)
            if limited['all_returned_log']>=prev['all_returned_log']-1e-6:
                rec['attempts'].append([step,'spectral active set',limited]);continue
            gg=high.geometry(ac);gp=joint.gap(gg);old=joint.gap(gc)
            need=(min(.0007,old-.00002) if old>0 else old+min(.0002,-.1*old))
            mk=mat.mark(shape,v1)[0];span=np.ptp(high.invariants(ac),axis=0)
            if gp<need or mk<.3*gg['diameters'][0] or gg['diameters'][1]<=gg['diameters'][0] or np.any(span>spans+5e-5):
                rec['attempts'].append([step,'geometry',gp,mk,span.tolist()]);continue
            hm=high.measure(ac);tb=peak.TranslationTable(hm,mat.TIME)
            b,d,opt=tb.feasible(shift,shift+step*ds,den,3)
            if d['value']>den['value']+3e-6 or d['peak_true_mesh_log_range']>den['peak_true_mesh_log_range']+.00012:
                rec['attempts'].append([step,'full positive density',d]);continue
            held,hr,_,_,_=audit(shape,held_x,v1,hs97)
            newtrain,rn,_,_,_=audit(shape,train_x,v1,hs65)
            if held['all_returned_log']>=prev['all_returned_log']-2e-6 or newtrain['all_returned_log']>max(seed['all_returned_log'],prev['all_returned_log'])+1e-5:
                bad=held_x[np.argsort(-hr)[:16]]
                anchors=np.unique(np.vstack((anchors,bad)),axis=0)
                rec['attempts'].append([step,'whole held 97',held,newtrain]);continue
            c,v,gc,prev,shift,den,target=ac,v1,gg,held,b,d,target+step*dt
            r0=rn;anchors=np.unique(np.vstack((anchors,held_x[np.argsort(-hr)[:36]])),axis=0)
            history.append(np.r_[c.ravel(),v.ravel(),shift.ravel()])
            rec.update(accepted=step,true_97=held,geometry=gg,density=d,macro=mk)
            break
        shape.coeff=c;print('STEP',iteration,rec,flush=True)
        if not rec['accepted'] and len(anchors)==original:break
    dense,err,H,Hrel,di=audit(shape,dense_x,v,hs97)
    end_sites,end_peaks,end_levels=actual_peak_refinement(shape,v,dense_x,di['audit_time'],err)
    ag=joint.Evaluation(shape,hs65,169,57,117,55);g65=ag.geometry(c);m=ag.measure(c)
    densities=[m.price(mat.TIME,shift,k,n) for k,n in ((6,24),(12,40),(20,48),(28,64))]
    x=chart.grid(96,32);hs=np.linspace(0,.7,57)
    out=field(shape,x,v,hs).reshape(57,96,32,6,3)
    marks,pair=mat.mark(shape,v);cc=joint.atlas_bounds.quantitative_map(np.rint(v*mat.Q).astype(np.int64),mat.Q)
    # Direct basis equivariance and well-defined noncommuting tensors on
    # the actual worst material fibers, with the same analytic target rule.
    worst=dense_x[np.argsort(-err)[:12]]
    G=gram(field(shape,worst,v,KNOTS)).swapaxes(0,1);S=np.array([[1.17,-.34],[.11,-.92]])
    try:two=two_phase_check(G)
    except ArithmeticError as exc:two=dict(independent_audit_failed=str(exc))
    spread=[]
    for idx in np.argsort(-err):
        if not spread or np.min(np.linalg.norm((dense_x[spread]-dense_x[idx]+.5)%1-.5,axis=1))>.048:spread.append(idx)
        if len(spread)>=11:break
    try:rw,rdata=physical_stress_witness(shape,v,dense_x[spread],x,out)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
        rw,rdata=dict(physical_direction_unverified=str(exc)),{}
    original,ii=fit(G,True);changed,jj=fit(S.T@G@S)
    congr=float(np.max(abs(changed-S.T@original@S))/np.max(abs(original)))
    if congr>8e-7:raise ArithmeticError('congruence equivariance '+str(congr))
    max_lower_index=int(np.argmax(di['unrestricted_log_lower']))
    result=dict(reconstruction=recon,initial_train65=seed,initial_held97=first,final_held97=prev,
        initial_shifted_fine97=dense_initial,new_shifted_fine97=dense,initial_nested=start_levels,final_nested=end_levels,full_world_gram_load_fd=gradtest,coordinate_change_relative=congr,two_phase_sylvester=two,whole_world_gaussian_work=rw,
        shared_smoothing={'eta':FINE[-1][1],'beta':FINE[-1][0],'fit_phase_count':len(KNOTS)},
        all_time_ambient_lipschitz=post.pr.lip(c,width),all_material_map=cc,
        initial_geometry=gc0,held65_geometry=g65,held65_finite_margin=joint.gap(g65),initial_density=den0,
        held65_density=densities,held65_area_periods=np.ptp(ag.invariants(c),axis=0).tolist(),
        initial_mark=base_mark,final_mark=marks,mark_pair=pair,accepted=len(history))
    np.savez_compressed('registered-world-and-analytic-free-fiber-metric-on-the-whole-torus.npz',six=out,phase=hs,
        fit_phases=KNOTS,world=c,widths=width,sites=sites,material=np.rint(v*mat.Q).astype(np.int64),
        unit=mat.Q,metric_sites=dense_x,log_metric_targets=H,relative_balanced_targets=Hrel,
        fitted_log_lower=di['unrestricted_log_lower'],held_log_upper=err,shape_load_labels=worst,
        exact_stationary_gram_load_numeric=ii['metric_load'],density_shifts=shift,history=np.asarray(history),
        finite_time_material_maxima=end_sites,sampled_extreme_values=end_peaks,
        last_world_direction=lastdirs[0] if lastdirs is not None else np.empty(0),last_material_direction=lastdirs[1] if lastdirs is not None else np.empty(0),material_time_extrema=anchors,**rdata)
    with open('free-common-torus-tensor-and-full-world-step.json','w') as f:
        json.dump(dict(summary=result,iterations=reviews),f)
    print('RESULT '+json.dumps(result,separators=(',',':')))
if __name__=='__main__':main()
