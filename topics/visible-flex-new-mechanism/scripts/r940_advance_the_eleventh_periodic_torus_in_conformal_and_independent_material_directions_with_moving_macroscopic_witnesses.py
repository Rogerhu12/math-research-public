"""Reprice actual shapes under one smooth metric and a freely moving material witness."""
import json
import time

import numpy as np
from scipy.optimize import linprog

import r940_advance_the_actual_cropped_torus_by_joint_elimination_of_the_common_metric_all_world_coordinates_and_both_material_labels as prior
import r940_split_actual_closed_torus_conformal_dirac_and_material_shear_directions_before_a_true_peak_and_macroscopic_support_exchange as response

joint,old,cf=prior.joint,prior.old,prior.cf
chart,MARK,END=prior.chart,prior.MARK,prior.END


def restore():
    _,scene,previous=prior.restore()
    saved=prior.prev.saved.phys.read('whole-cropped-torus-with-one-schur-eliminated-spatial-metric-and-all-physical-directions.npz')
    bw,bq=cf.Basis(7,4),cf.Basis(3,2)
    for v,q in zip(saved['world_steps'],saved['material_steps']):
        scene=joint.Total(scene,bw,bq,saved['clock'],v,q)
    x=chart.grid(96,32)
    ids=np.arange(23,len(x),103)
    check=[]
    for i in (0,12,29,47):
        jet=scene.six(float(saved['phase'][i]),x[ids])
        check.append(abs(jet-saved['six'][i].reshape(-1,6,3)[ids]).max(axis=(0,2)).tolist())
    if np.max(check)>2e-7:
        raise ArithmeticError('returned physical derivatives failed replay')
    H=object.__new__(prior.spinjob.spin.FrozenChart)
    H.c=saved['analytic_reference']
    H.n,H.m=H.c.shape[:2]
    H.ku=2*np.pi*np.fft.fftfreq(H.n)*H.n
    H.kv=2*np.pi*np.fft.fftfreq(H.m)*H.m
    bg=joint.MaterialBasis(cf.Basis(4,3))
    b0=saved['beta'].copy()
    def reference(u):
        return joint.common(prior.physical_metric(H,u),bg(u),b0)
    return scene,reference,bg,dict(last=check,previous=previous)


def price(scene,reference,bg,steps,x,t):
    out=reference(x)
    for b in steps:
        out=joint.common(out,bg(x),b)
    W=old.sample(scene,x,t)
    return W,out,prior.work_values(W[:,:,1:3],out)


def best_mixture(W,H,phi,supp,group,clock,bw,bq,hx,ht):
    it,ix,k,a,y,v,lg,val=supp
    slopes=[]
    for V,Q,b in group:
        dW=prior.world_increment(bw,hx,V,ht,clock,W)
        dq=old.values(bq,hx,Q,ht,clock)
        slopes.append(response.scalar_load(it,ix,a,y,v,val,W,dW,dq,phi,b))
    S=np.column_stack(slopes)
    # Both signs of the actual ordinary relative spectrum enter the LP.
    sign=np.where(val>1,1.,-1.);offset=abs(val-1)
    peak=offset.max();mat=sign[:,None]*val[:,None]*S
    A=np.c_[mat,-np.ones(len(mat))]
    cap=np.r_[np.ones(len(group)),0.]
    solve=linprog(np.r_[np.zeros(len(group)),1.],
        A_ub=np.vstack([A,cap]),b_ub=np.r_[-offset,1.],
        bounds=[(0,1)]*len(group)+[(0,None)],method='highs')
    if not solve.success:raise ArithmeticError(solve.message)
    vq=solve.x[:-1]
    mixed=tuple(sum(float(w)*g[j] for w,g in zip(vq,group)) for j in range(3))
    return mixed,dict(coefficients=vq.tolist(),active_sites=len(it),baseline=float(peak),
        model_peak=float(solve.x[-1]),minimum_gap=float(np.min(abs(lg))))


def dir_fd(scene,Hbase,bg,bw,bq,clock,direction):
    x=np.array([[.19548,.36210],[.175,.749],[.511,.548],[.875,.157],[.491,.325]])
    h=np.array([0.,.132,END]);W=old.sample(scene,x,h)
    H=Hbase(x);phi=bg(x);V,Q,b=direction
    d=prior.world_increment(bw,x,V,h,clock,W);q=old.values(bq,x,Q,h,clock)
    it,ix,k,a,y,v,ell,val=response.literal_support(W,H,8)
    analytic=response.scalar_load(it,ix,a,y,v,val,W,d,q,phi,b)
    vals=[]
    for step in (1e-3,3e-4,1e-4):
        ends=[]
        for sign in (-1.,1.):
            c=sign*step
            shape=joint.Total(scene,bw,bq,clock,c*V,c*Q)
            L=np.linalg.cholesky(joint.common(H,phi,c*b))
            T=np.linalg.solve(L[None],old.sample(shape,x,h)[:,:,1:3])
            ends.append(np.log(np.linalg.eigvalsh(T@T.swapaxes(-1,-2)))[it,ix,k])
        vals.append([step,float(abs((ends[1]-ends[0])/(2*step)-analytic).max())])
    return vals


def main():
    tic=time.monotonic()
    scene,baseH,bg,replay=restore()
    bw,bq=cf.Basis(7,4),cf.Basis(3,2)
    x=chart.grid(51,29);B=bw.six(x);M=bq.six(x);phi=bg(x)
    clock=np.unique(np.r_[np.linspace(0,END,15),.025,.075,.10])
    ht=np.unique(np.r_[np.linspace(0,END,65),old.DEFINITION])
    hx=(chart.grid(93,41)+[.217/93,.364/41])%1
    hx=np.vstack([hx,[[.19548062015503878,.36210169491525424],[.5049291338582678,.5501929824561403],
        [.5075785123966942,.5512352941176472],[.18470992366412214,.7533389830508475]]])
    # Exchange both signs of the maximum relative spectrum from an independent
    # fine mesh before fitting. Physical points and all phase endpoints move.
    xp=(chart.grid(129,59)+[.217/129,.364/59])%1
    tq=np.linspace(0,END,35)
    low=[];high=[]
    for ix in range(0,len(xp),192):
        u=xp[ix:ix+192]
        w,HH,_=price(scene,baseH,bg,[],u,tq)
        T=np.linalg.solve(np.linalg.cholesky(HH)[None],w[:,:,1:3])
        e=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
        low.extend(e[:,:,0].min(axis=0).tolist());high.extend(e[:,:,1].max(axis=0).tolist())
    added=np.unique(np.r_[np.argsort(low)[:28],np.argsort(high)[-28:]])
    hx=np.vstack([hx,xp[added]]);ph=bg(hx)
    gx=chart.grid(131,55);gt=np.unique(np.r_[np.linspace(0,END,57),clock])
    mx=np.vstack([chart.grid(79,33),MARK])
    mw=old.sample(scene,mx,[0,END])[:,:,0]
    ids,weights,mark0=response.witness(mw[0],mw[1],np.array([len(mx)-2,len(mx)-1]))
    witness=mx[ids]
    def macro(surface):
        mark=old.sample(surface,witness,[0,END])[:,:,0]
        return response.pose_price(mark[0],mark[1],weights,True)[0]
    def fullH(u):
        H=baseH(u)
        for bb in metric_steps:H=joint.common(H,bg(u),bb)
        return H
    metric_steps=[];world_steps=[];mat_steps=[]
    gm=old.true_geo(old.sample(scene,gx,gt),old.sample(scene,MARK,[0,END]))
    initial_geom=gm
    rm=.0025*(1+(np.linalg.norm(bq.freq,axis=1)/(2*np.pi))**4)
    rh=.0008*np.repeat(1+np.r_[0.,(np.linalg.norm(bg.base.freq,axis=1)/(2*np.pi))**4],3)
    trials=[];steps=[];solves=[];fd=None
    W,H,work=price(scene,baseH,bg,metric_steps,hx,ht)
    initial_price=work
    for iteration in range(3):
        Ws=old.sample(scene,x,clock);L=np.linalg.cholesky(fullH(x))
        geom_W=old.sample(scene,gx,gt);groups=[];spaces=[];bases=[];guards=[]
        for j,w in enumerate(Ws):
            spatial,info=response.table(x,w,(51,29),bw)
            ext=np.concatenate([B,w],axis=2)
            spatial=response.add_spatial_stress(w,L,ext,bw,spatial)
            core,_=cf.principal_rows(w,ext,12)
            extra,_=prior.prev.active_rows(w,ext,False)
            spaces.append(spatial);bases.append(ext);guards.append(list(core)+list(extra))
            info.update(stage=iteration,time=float(clock[j]),physical_columns=spatial.shape[1])
            solves.append(info)
        for power,nrows in ((10,None),(42,10)):
            blocks=[]
            for w,d,ext,column in zip(Ws,spaces,bases,guards):
                rows=column if nrows is None else column[:nrows]
                blocks.append(response.block(w,L,M,phi,d,ext,rows,power,rm))
            S=np.mean([b[1] for b in blocks],axis=0)
            load=np.mean([b[2] for b in blocks],axis=0)
            beta=np.linalg.solve(.5*(S+S.T)+np.diag(rh),load)
            V=[];Q=[]
            for d,bl in zip(spaces,blocks):
                co=bl[0][:,0]+bl[0][:,1:]@beta
                dim=d.shape[1]
                V.append((d@co[:dim]).reshape(bw.size+3,3))
                Q.append(co[dim:].reshape(bq.size,2))
            V,Q=np.asarray(V),np.asarray(Q)
            groups.extend([(V,Q,beta),(V,np.zeros_like(Q),np.zeros_like(beta)),
                           (np.zeros_like(V),Q,beta)])
        support=response.literal_support(W,H)
        mixed,mixinfo=best_mixture(W,H,ph,support,groups,clock,bw,bq,hx,ht)
        if fd is None:
            fd=dir_fd(scene,fullH,bg,bw,bq,clock,groups[0])
            if fd[-1][1]>2e-5:raise ArithmeticError(('true spectral differential',fd))
        print('MIX',iteration,mixinfo,'FD',fd,flush=True)
        chosen=None
        for gidx,(V,Q,b) in enumerate([mixed,groups[0],groups[3],groups[2],groups[5]]):
            d=prior.world_increment(bw,hx,V,ht,clock,W)
            q=old.values(bq,hx,Q,ht,clock)
            qc=joint.coordinate_bound(clock,Q,bq)
            geom_inc=None
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                if qc*alpha>.48 or np.min(joint.global_diagonal_margin(alpha*b))<.6:continue
                HH=joint.common(H,ph,alpha*b)
                pred=prior.work_values(prior.predict(W,alpha*d,alpha*q),HH)
                rec=dict(stage=iteration,proposal=gidx,alpha=alpha,model=pred)
                trials.append(rec)
                if pred['relative']>work['relative']-1e-5 or pred['peak']>work['peak']+.00012:continue
                candidate=joint.Total(scene,bw,bq,clock,alpha*V,alpha*Q)
                # Work geometry uses the unchanged image under an invertible
                # relative material chart. The terminal O(3) marks move with it.
                if geom_inc is None:geom_inc=prior.world_increment(bw,gx,V,gt,clock,geom_W)
                ww=geom_W+alpha*geom_inc
                rr,_=old.focal(ww)
                if rr<.1*gm['diameters'][0]-.0003:
                    rec['gate']='focal pretest';continue
                ge=old.true_geo(ww,old.sample(candidate,MARK,[0,END]))
                mac=macro(candidate);rec.update(geometry=ge,all_O3_support=mac)
                if ge['work_surplus']<.00008 or mac<.3*ge['diameters'][0]+.005:
                    rec['gate']='actual physical geometry';continue
                newW=old.sample(candidate,hx,ht) if np.any(Q) else W+alpha*d
                actual=prior.work_values(newW[:,:,1:3],HH);rec['actual']=actual
                if actual['relative']<work['relative']-2e-6 and actual['peak']<work['peak']+.00012 and actual['rms']<1.007*work['rms']:
                    if chosen is None or actual['relative']<chosen[0]:
                        chosen=(actual['relative'],candidate,newW,HH,actual,ge,alpha*V,alpha*Q,alpha*b,rec)
                    break
        if chosen is None:break
        _,scene,W,H,work,gm,V,Q,b,rec=chosen
        metric_steps.append(b);world_steps.append(V);mat_steps.append(Q)
        steps.append(dict(transaction=rec,epigraph=mixinfo))
        print('ACCEPT',iteration,work,flush=True)
    held=rel=rms=free=0.;worst=None
    qx=(chart.grid(133,61)+[.351/133,.283/61])%1
    qt=np.linspace(0,END,121)
    for i in range(0,len(qx),192):
        u=qx[i:i+192];ww,HH,pc=price(scene,baseH,bg,metric_steps,u,qt)
        if pc['relative']>rel:
            T=np.linalg.solve(np.linalg.cholesky(HH)[None],ww[:,:,1:3])
            e=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
            ti,xi,sg=np.unravel_index(abs(e-1).argmax(),e.shape)
            rel=pc['relative'];worst=[float(qt[ti]),*u[xi].tolist(),int(sg)]
        held=max(held,pc['peak']);rms+=len(u)*pc['rms']**2
        _,info=old.base.fit(old.base.gram(ww[::4]).swapaxes(0,1))
        free=max(free,float(info['unrestricted_log_lower'].max()))
    geo=old.true_geo(old.sample(scene,chart.grid(159,67),np.linspace(0,END,95)),
        old.sample(scene,MARK,[0,END]))
    finalmark=macro(scene)
    refs=old.sample(scene,chart.grid(96,32),old.DEFINITION).reshape(48,96,32,6,3)
    result=dict(previous_state=replay,steps=len(steps),initial_work=initial_price,final_work=work,
        initial_geometry=initial_geom,end_geometry=geo,initial_O3_witness=float(mark0),
        final_O3_witness=float(finalmark),support_size=len(ids),held121_relative=rel,
        held121_max_log=held,held121_rms=np.sqrt(rms/len(qx)),worst=worst,
        free_lower_31=free,differential=fd,exchange_labels=len(added),elapsed=time.monotonic()-tic)
    np.savez_compressed('actual-torus-after-dirac-and-material-fields-with-free-endpoint-witnesses.npz',
        six=refs,phase=old.DEFINITION,clock=clock,world_steps=np.asarray(world_steps),
        material_steps=np.asarray(mat_steps),metric_steps=np.asarray(metric_steps),
        witness=witness,weights=weights,exchange=xp[added])
    with open('true-physical-conformal-and-material-response-on-the-cropped-torus.json','w') as f:
        json.dump(dict(summary=result,accepted=steps,proposals=trials,subspace=solves),f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
