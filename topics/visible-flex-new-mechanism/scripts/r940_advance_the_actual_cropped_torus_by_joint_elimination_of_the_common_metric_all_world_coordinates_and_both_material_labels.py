"""Advance a returned registered torus with a single free SPD field and all physical coordinates."""
import json,time
import numpy as np
from scipy.interpolate import CubicSpline
import r940_continue_the_returned_torus_by_eliminating_the_scalar_spin_and_both_world_periods_and_updating_its_physical_gauss_normal as spinjob
import r940_eliminate_all_constrained_periodic_world_fields_into_one_free_spatial_cholesky_factor_on_the_actual_torus as joint

prev,old,cf=spinjob.prev,spinjob.old,spinjob.cf
chart,MARK,END=spinjob.chart,spinjob.MARK,spinjob.END


def restore():
    parent,field,replay=spinjob.restore()
    d=prev.saved.phys.read('whole-cropped-torus-after-the-global-spin-angle-and-normal-update.npz')
    bv=cf.Basis(8,5)
    if not np.array_equal(bv.freq,d['freq']):raise ArithmeticError('previous spatial basis changed')
    actual=cf.Correction(field,bv,d['clock'],d['coefficients'])
    ids=np.arange(31,3072,129);x=chart.grid(96,32)
    errs=[]
    for i in [0,13,35,47]:
        v=actual.six(float(d['phase'][i]),x[ids]);sv=d['six'][i].reshape(-1,6,3)[ids]
        errs.append(np.max(abs(v-sv),axis=(0,2)).tolist())
    if max(np.ravel(errs))>2e-7:raise ArithmeticError('actual spin continuation replay')
    return parent,actual,dict(spin=errs,previous=replay)


def constraints(W,wmark,include_mark,j,last,omega,B,V,M,qmark,invariant,invrows,mu):
    core,_=cf.principal_rows(W,B,14)
    extra,_=prev.active_rows(W,B,j==0)
    world_rows=core+extra
    zero=np.zeros(2*M.shape[-1])
    rows=[np.r_[r.ravel(),zero] for r in world_rows];values=[0.]*len(rows)
    for k,r in enumerate(invrows):
        rows.append(np.r_[r.ravel(),zero]);values.append(float(mu*(omega[k]-invariant[k])))
    if include_mark and (j==0 or j==last):
        sep=wmark[0,0]-wmark[1,0];sep=sep/np.linalg.norm(sep)
        dv=(V[0]-V[1])[:,None]*sep
        dq=(qmark[0,:,None]*(wmark[0,1:3]@sep)[None,:]
            -qmark[1,:,None]*(wmark[1,1:3]@sep)[None,:])
        rows.append(np.r_[dv.ravel(),dq.ravel()]);values.append(0.)
    return rows,values


def work_values(tangent,H):
    Z=np.linalg.inv(np.linalg.cholesky(H));S=Z[None]@tangent
    val=np.linalg.eigvalsh(S@S.swapaxes(-1,-2));R=np.log(val)
    return dict(peak=float(abs(R).max()),relative=float(abs(val-1).max()),
                rms=float(np.sqrt(np.mean(R**2))),eigen=[float(val.min()),float(val.max())])


def world_increment(basis,x,coeff,times,clock,W):
    affine=CubicSpline(clock,coeff[:,basis.size:],axis=0)(times)
    return old.values(basis,x,coeff[:,:basis.size],times,clock)+np.einsum('tpij,tjk->tpik',W,affine,optimize=True)


def predict(W,V,Q):
    T=W[:,:,1:3]+V[:,:,1:3]
    D=(W[:,:,3:]+V[:,:,3:])[:,:,[0,1,1,2]].reshape(*T.shape[:2],2,2,3)
    t=T+np.einsum('tpijd,tpj->tpid',D,Q[:,:,0],optimize=True)
    return (np.eye(2)[None,None]+Q[:,:,1:3])@t


def analytic_start(scene):
    n,m=109,55;x=chart.grid(n,m);parts=[]
    for start in range(0,len(x),160):
        u=x[start:start+160];raw=old.sample(scene,u,old.DEFINITION)
        g=old.base.gram(raw).swapaxes(0,1);y,info=old.base.fit(g)
        parts.append(y*np.cosh(info['soft_value'])[:,None,None])
    return spinjob.spin.FrozenChart(np.concatenate(parts),n,m)


def physical_metric(reference,x):
    L=reference.eval(x)[0]
    return L@L.swapaxes(1,2)


def difference_audit(scene,reference,bv,bq,bg):
    x=np.array([[.213234,.10023],[.45193,.06981],[.2313,.5239],[.54412,.34931],[.87342,.75122]])
    h=.172811;T=scene.six(h,x);L=reference.eval(x)[0]
    Z=np.linalg.inv(L);B=bv.six(x);M=bq.six(x);phi=bg(x)
    rng=np.random.default_rng(12729)
    B=np.concatenate((B,T),axis=2)
    p=rng.standard_normal((bv.size+3,3))*.001/np.sqrt(bv.size)
    q=rng.standard_normal((bq.size,2))*.001/np.sqrt(bq.size)
    b=rng.standard_normal(3*bg.size)*.002/np.sqrt(bg.size)
    J=joint.metric_block(T,L,L,B,M,phi,np.ones(bv.size),np.ones(bq.size),[],[],8,
        probe=(np.r_[p.ravel(),q.ravel()],b))
    def log_matrix(a):
        E,V=np.linalg.eigh(a)
        return (V*np.log(E)[:,None,:])@V.swapaxes(1,2)
    def evaluate(c):
        m=M@q;y=(x+c*m[:,0])%1
        tangent=scene.six(h,y)[:,1:3]@(np.eye(3)+c*p[bv.size:])+c*(bv.six(y)[:,1:3]@p[:bv.size])
        t=(np.eye(2)[None]+c*m[:,1:3])@tangent
        G=(Z@t)@(Z@t).swapaxes(1,2)
        H=joint.relative_factor(phi,c*b);H=H@H.swapaxes(1,2)
        E,V=np.linalg.eigh(H)
        U=(V*(1/np.sqrt(E))[:,None,:])@V.swapaxes(1,2)
        return joint.svec(log_matrix(U@G@U))
    audit=[]
    for eps in [.01,.003,.001,.0003,.0001]:
        fd=(evaluate(eps)-evaluate(-eps))/(2*eps)
        audit.append([eps,float(np.max(abs(fd-J)))])
    return dict(seed=12729,rows=5,actual_fd=audit,maximum_derivative=float(abs(J).max()))


def main():
    start=time.monotonic();parent,scene,replay=restore()
    bv,bq=cf.Basis(7,4),cf.Basis(3,2);bg=joint.MaterialBasis(cf.Basis(4,3))
    reference=analytic_start(scene)
    audit=difference_audit(scene,reference,bv,bq,bg)
    print('ACTUAL LOG DERIVATIVE',audit,flush=True)
    beta=np.zeros(3*bg.size)
    n,m=51,29;x=chart.grid(n,m);B=bv.six(x);M=bq.six(x);phi=bg(x)
    H0=physical_metric(reference,x);L0=np.linalg.cholesky(H0)
    clock=np.unique(np.r_[np.linspace(0,END,15),.025,.075,.10])
    ht=np.unique(np.r_[np.linspace(0,END,58),old.DEFINITION])
    hx=(chart.grid(93,39)+[.205/93,.449/39])%1
    # Prior peak (from the independent seven-step audit) and nearby labels.
    special=np.array([[.5049291338582678,.5501929824561403],[.5075785123966942,.5512352941176472],[.18470992366412214,.7533389830508475]])
    hx=np.vstack([hx,special]);Hh0=physical_metric(reference,hx);ph=bg(hx)
    gx=chart.grid(125,53);gt=np.unique(np.r_[np.linspace(0,END,53),.025,.075,.10,.1125])
    W=old.sample(scene,x,clock);Wh=old.sample(scene,hx,ht);Wg=old.sample(scene,gx,gt)
    Wm=old.sample(scene,MARK,clock);Vmark=bv.six(MARK)[:,0];Qmark=bq.six(MARK)[:,0]
    price=work_values(Wh[:,:,1:3],Hh0);initialprice=price
    geo=old.true_geo(Wg,Wm[[0,-1]]);initialgeo=geo
    rWorld=np.r_[.00013*(1+(np.linalg.norm(bv.freq,axis=1)/(2*np.pi))**4),[.00007]*3]
    rMat=.004*(1+(np.linalg.norm(bq.freq,axis=1)/(2*np.pi))**4)
    rH=.0008*np.repeat(1+np.r_[0.,(np.linalg.norm(bg.base.freq,axis=1)/(2*np.pi))**4],3)
    history=[];trials=[];coeff_world=[];coeff_material=[];factor_steps=[];solves=[]
    for step in range(3):
        L=L0@joint.relative_factor(phi,beta)
        hs=[];irs=[]
        for w in W:
            h,r=prev.rotation.invariant_rows(w[:,1:3].reshape(n,m,2,3),np.concatenate([B[:,1:3],w[:,1:3]],axis=2),prev.saved.post.adj.Periods)
            hs.append(h);irs.append(r)
        hmean=np.mean(hs,axis=0)
        alternatives=[]
        for power,correct,regscale in [(12,.35,1.),(40,0.,.5)]:
            blocks=[]
            for j,w in enumerate(W):
                BB=np.concatenate([B,w],axis=2);VV=np.concatenate([Vmark,Wm[j,:,0]],axis=1)
                rows,vals=constraints(w,Wm[j],True,j,len(clock)-1,hmean,BB,VV,M,Qmark,hs[j],irs[j],correct)
                block=joint.metric_block(w,L0,L,BB,M,phi,rWorld,rMat,rows,vals,power)
                blocks.append(block)
            c,db,info=joint.solve_metric(blocks,regscale*rH)
            end=3*(bv.size+3)
            V=c[:,:end].reshape(len(clock),bv.size+3,3);Q=c[:,end:].reshape(len(clock),bq.size,2)
            info.update(step=step,weight=power,before_invariants=np.ptp(np.array(hs),axis=0).tolist())
            solves.append(info);del blocks
            qc=joint.coordinate_bound(clock,Q,bq)
            dv=world_increment(bv,hx,V,ht,clock,Wh);dq=old.values(bq,hx,Q,ht,clock)
            for variant,qa in [('coupled',1.),('fixed material',0.)]:
                for a in [1,.5,.25,.125,.0625,.03125,.015625,.0078125]:
                    be=beta+a*db
                    if np.min(joint.global_diagonal_margin(be))<.5 or a*qa*qc>.55:continue
                    H=joint.common(Hh0,ph,be)
                    pc=work_values(predict(Wh,a*dv,qa*a*dq),H)
                    rec=dict(stage=step,weight=power,chart=variant,alpha=a,
                        proposal_peak=pc['peak'],proposal_rms=pc['rms'],chart_bound=a*qa*qc)
                    trials.append(rec)
                    if pc['peak']>price['peak']-.00005 or pc['rms']>1.01*price['rms']:continue
                    # The physical image is exactly the image of scene+V:
                    # the relative coordinate map has the certified degree one
                    # and <1 derivative deviation throughout the entire torus.
                    dgeo=world_increment(bv,gx,V,gt,clock,Wg)
                    candidate=joint.Total(scene,bv,bq,clock,a*V,qa*a*Q)
                    marker=old.sample(candidate,MARK,[0,END])
                    rr,_=old.focal(Wg+a*dgeo)
                    if rr-.1*geo['diameters'][0]<-.0003:
                        rec['reject']='focus before remote test';continue
                    gg=old.true_geo(Wg+a*dgeo,marker)
                    if gg['work_surplus']<.00005 or gg['marked_surplus']<.007:
                        rec.update(reject='sampled rolling/marks',geometry=gg);continue
                    if qa:
                        # Full nonlinear sampling, not the tangent extrapolation.
                        actual=old.sample(candidate,hx,ht)
                    else:actual=Wh+a*dv
                    truth=work_values(actual[:,:,1:3],H)
                    rec.update(actual_peak=truth['peak'],actual_rms=truth['rms'],geometry=gg)
                    if truth['peak']<price['peak']-2e-6 and truth['rms']<=1.008*price['rms']:
                        alternatives.append((truth['peak'],truth,rec,candidate,actual,be,a*V,qa*a*Q,gg))
                        break
                # keep separate choices, never combine their holdout minima
        if not alternatives:break
        _,price,best,scene,Wh,newbeta,V,Q,geo=min(alternatives,key=lambda a:a[0])
        factor_steps.append(newbeta-beta);beta=newbeta
        coeff_world.append(V);coeff_material.append(Q);history.append(best)
        W=old.sample(scene,x,clock);Wg=old.sample(scene,gx,gt);Wm=old.sample(scene,MARK,clock)
        print('STEP',step,price,geo,flush=True)
    qx=(chart.grid(129,59)+[.217/129,.364/59])%1;qt=np.linspace(0,END,119)
    peak=rel=ss=free=0.;worst=None
    for i in range(0,len(qx),200):
        u=qx[i:i+200];HH=joint.common(physical_metric(reference,u),bg(u),beta);ww=old.sample(scene,u,qt)
        price2=work_values(ww[:,:,1:3],HH)
        if price2['peak']>peak:
            A=np.linalg.solve(np.linalg.cholesky(HH)[None],ww[:,:,1:3])
            d=np.linalg.eigvalsh(A@A.swapaxes(-1,-2))
            tu,pu,_=np.unravel_index(abs(np.log(d)).argmax(),d.shape)
            peak=price2['peak'];worst=[float(qt[tu]),*u[pu].tolist()]
        rel=max(rel,price2['relative']);ss+=len(u)*price2['rms']**2
        _,inf=old.base.fit(old.base.gram(ww[::4]).swapaxes(0,1));free=max(free,float(inf['unrestricted_log_lower'].max()))
    geom=old.true_geo(old.sample(scene,chart.grid(157,65),np.linspace(0,END,93)),old.sample(scene,MARK,[0,END]))
    refs=old.sample(scene,chart.grid(96,32),old.DEFINITION).reshape(48,96,32,6,3)
    result=dict(replay=replay,differential=audit,accepted=len(history),starting=initialprice,ending=price,initial_geometry=initialgeo,
        geometry=geom,held119_log=peak,held119_relative=rel,held119_rms=np.sqrt(ss/len(qx)),
        held119_worst=worst,free_lower_30=free,global_diagonal_margin=joint.global_diagonal_margin(beta).tolist(),
        final_invariant_spans=np.ptp(old.audit_invariants(W,n,m),axis=0).tolist(),elapsed=time.monotonic()-start)
    np.savez_compressed('whole-cropped-torus-with-one-schur-eliminated-spatial-metric-and-all-physical-directions.npz',
        six=refs,phase=old.DEFINITION,clock=clock,beta=beta,analytic_reference=reference.c,world_steps=np.asarray(coeff_world),
        material_steps=np.asarray(coeff_material),metric_steps=np.asarray(factor_steps))
    with open('actual-joint-schur-complement-of-the-full-metric-and-physical-torus.json','w') as f:
        json.dump(dict(summary=result,accepted=history,proposals=trials,schur=solves),f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
