"""Choose separated true material peaks, vary actual world chords, and price both induced Grams, periods and physical normal feet."""
import hashlib
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.spatial import ConvexHull,QhullError
from moving_convex_hull_segments import MovingSegments,directions
from joint_segment_period_gram import fit,harmonic
from joint_hull_graph_fit import Slice
from actual_moving_initial_torus_inside_its_old_convex_hull import price,blend,DEN,true_audit
from finite_cylindrical_world_cones import spectrum
from joint_period_physical_torus_step import points,unique_rows,distances,report
from affine_conformal_rows import Periods

OUTPUT='joint_surface_chord_hull_torus_and_its_new_induced_initial_metric.json'
COEFF='several_actual_surface_chord_hull_controls_and_material_centers.npz'


def centers(A):
    q=unique_rows(np.vstack((A.hot,A.required[::8],points((31,37),.299))))
    q=np.unique(np.rint(q*2**24).astype(np.int64),axis=0)/2**24
    ends=[A.frame(t,q,True)[0] for t in (0.,1.)]
    mask=np.ones(len(q),dtype=bool)
    for t,X in zip((0.,1.),ends):
        marks=A.frame(t,A.protected,True)[0]
        mask&=np.min(np.linalg.norm(X[:,None,:]-marks,axis=2),axis=1)>.025*float(A.D)
    I=A.frame(0.,q,True)[1]
    H=I@I.swapaxes(1,2)
    score=np.zeros((len(q),2))
    for t in np.unique(np.r_[np.arange(1,12)/11,A.hot_times]):
        Q=A.frame(t,q,True)[1]
        score=np.maximum(score,spectrum(Q,H)[0])
    labels=[]
    for sign in (1,0,1,0):
        ix=np.where(mask)[0]
        if not len(ix):break
        i=ix[np.argmax(score[ix,sign])]
        labels.append(q[i])
        for X in ends:mask&=np.linalg.norm(X-X[i],axis=1)>.105*float(A.D)
    if len(labels)<2:raise ArithmeticError('no separated material peak pair')
    return np.stack(labels)


def metric_baseline(W,q,times,width):
    T=W.A.frame(0.,q,True)[1]
    H=T@T.swapaxes(1,2)
    rows=[]
    for t in times:rows.append(spectrum(W.A.frame(t,q,True)[1],H)[0].max(0))
    return np.max(rows,axis=0),H


def period_checks(W,width,qr,probes,scale):
    ans=[]
    for t in (0.,.613,1.):
        q=W.field(t,qr,width,False)
        h,j,_=harmonic(q,scale,probes)
        # Audit the direction with greatest harmonic response, all along the same physical field.
        i=np.unravel_index(np.argmax(abs(j)),j.shape)[1]
        e=np.eye(q.m)[i]
        step=2**-18
        data=[]
        for a in (-step,step):
            T=q.shape(a*e)[1]
            p=Periods(T.reshape(*scale,2,3))
            data.append(np.log(np.r_[np.einsum('mi,ij,mj->m',probes,p.H,probes),p.density.mean()]))
        err=np.max(abs((data[1]-data[0])/(2*step)-j[:,i]))
        if err>1e-6:raise ArithmeticError(('world period load',t,i,err))
        ans.append([t,int(i),float(err)])
    return ans


def center_responses(W,width,times):
    radii=[]
    worst=None
    second=[]
    naxis=len(W.axes)
    block=3*naxis+1
    for t in times:
        field=W.field(t,W.labels,width)
        T=field.raw[1]
        for j,J in enumerate(T):
            E=np.linalg.solve(np.linalg.cholesky(J@J.T),J)
            B=E[None]@field.dV[block*j:block*j+2*naxis+1,j]@E.T
            points=np.stack((B[:,0,0],(B[:,0,1]+B[:,1,0])/np.sqrt(2.),B[:,1,1]),axis=1)
            if np.linalg.matrix_rank(points[1:]-points[0])<3:
                r=0.
            else:
                try:
                    planes=ConvexHull(points).equations
                    r=float(np.min(-planes[:,-1]/np.linalg.norm(planes[:,:-1],axis=1)))
                except QhullError:
                    r=0.
            # A finite exchange with the constant target keeps J fixed at
            # this center. Compare the true normal Hessian responses.
            k=block*j
            hf=field.ddV[k+2*naxis+1:k+block,j]-field.ddV[k,j]
            normal=field.raw[2][j]
            curves=W.A.r*np.einsum('ia,kabc,jb,c->kij',E,hf,E,normal)
            modes=np.stack((curves[:,0,0],np.sqrt(2.)*curves[:,0,1],curves[:,1,1]),axis=1)
            second.append(float(np.linalg.svd(modes,compute_uv=False)[-1]))
            radii.append(r)
            if worst is None or r<worst[0]:worst=[r,float(t),j]
    return dict(samples=len(radii),minimum=worst,median=float(np.median(radii)),
        fraction_containing_identity=float(np.mean(np.asarray(radii)>0)),second_form_sigma_min=min(second),
        second_form_sigma_median=float(np.median(second)))


def ball_responses(W,width,times):
    radii=[]
    first=[]
    second=[]
    D=float(W.A.D)
    for t in times:
        for c,E,n,balls in W.anchors(t,width):
            radii.append(max(R for O,R,b,g in balls)/D)
            first.append(max(g*b/R if R>0 else 0. for O,R,b,g in balls))
            second.append(max(2*W.A.r*g*b/R**2 if R>0 else 0. for O,R,b,g in balls))
    return dict(center_times=len(radii),minimum_relative_radius=min(radii),median_relative_radius=float(np.median(radii)),
        minimum_gradient_coefficient=min(first),minimum_dimensionless_normal_hessian_coefficient=min(second))


def run(A,world_class,parent_id,output,coeff_name,ball_mode=False):
    out=Path('world')
    out.mkdir(exist_ok=True)
    labels=centers(A)
    W=world_class(A,labels)
    work=unique_rows(np.vstack((labels,A.hot,A.required[::16],points((25,29),.173))))
    clock=np.unique(np.r_[0.,1.,A.hot_times,A.clock[::6],(np.arange(16)+.411)/16])
    ts=np.unique(np.r_[clock,A.ts[::9],(np.arange(31)+.273)/31])
    width=.052 if ball_mode else .064
    before,H=metric_baseline(W,work,ts,width)
    shape=(21,23)
    qr=points(shape)
    ps=[]
    ss=[]
    probes=None
    for t in ts:
        ss.append(Slice(W.field(t,work,width),H,A.r))
        ht,jt,probes=harmonic(W.field(t,qr,width,False),shape,probes)
        ps.append((ht,jt))
    maxwidth=arb(str(width))*arb(float(A.D))*(1+arb('1e-12'))
    block=W.group_size
    ng=len(labels)
    displacement=1 if ball_mode else 4
    limit=min(.115 if ball_mode else .075,float(A.image/(4*displacement*maxwidth))*(1.-1e-10))
    spans=np.max(np.stack([abs(p[0]-ps[0][0]) for p in ps]),axis=0)
    goals=np.maximum(0.,spans-np.array([.02,.02,.02,.02,.00015]))
    load_weights=np.array([.80,.80,.80,.80,8.])
    zero=np.zeros((len(clock),ss[0].nparam))
    rows=[zero]
    info=[]
    for regime in (0,1,2):
        Hodge=regime>0
        eps=float(np.max(before))-.02
        if regime==2:
            deficit,excess=before
            symmetric=max(deficit/(2-deficit),excess/(2+excess))-.008
            ratio=(1+symmetric)/(1-symmetric)
            eps=(1/ratio,ratio)
        args=ps+[(load_weights,goals)] if Hodge else None
        x,rec=fit(ts,clock,ss,eps,limit=limit,periods=args,group_size=block)
        info.append(rec)
        if x is None:continue
        x=np.maximum(x,0.).reshape(len(clock),ng,block)
        x=(x/np.maximum(1.,x.sum(2)/limit)[:,:,None]).reshape(len(clock),-1)
        for gain in (1.,.5,.25,.125):rows.append(gain*x)
    direct=[]
    if ball_mode:
        from tetrahedral_hull_ball_fields import actual_center_path
        center_bank,direct=actual_center_path(W,clock,width,limit)
        if np.any(center_bank):
            for strength in (1.,.5,.25):rows.append(strength*center_bank)
    ticks=np.floor(np.stack(rows)*DEN).astype(np.int64)
    _,ii=np.unique(ticks.reshape(len(ticks),-1),axis=0,return_index=True)
    ticks=ticks[np.sort(ii)]
    if ticks.min()<0 or ticks.reshape(len(ticks),len(clock),ng,block).sum(3).max()>limit*DEN:raise ArithmeticError('nonnegative insert weight budget')
    # Retain the actual costly directions even if the independent full scan
    # reaches the native wall clock. A pending bank has selected=-1.
    np.savez_compressed(out/coeff_name,centers=labels,width=width,clock=clock,coef=ticks,selected=-1,denominator=DEN)
    partial=dict(stage='coefficients saved; independent test pending',source=A.world,parent=parent_id,
        centers=labels.tolist(),width=width,models=info,direct_center_fractions=direct,bank_size=len(ticks))
    report(out,output,partial)
    print('saved actual hull-supported world coefficient bank',len(ticks),len(clock),ss[0].nparam,flush=True)
    del ss
    hwork=unique_rows(np.vstack((work,A.hot,points((33,37),.527))))
    v,s=price(W,width,clock,ticks,ts,hwork,None)
    partial.update(stage='working grids completed; full geometric and metric checks pending',coarse=v.tolist(),sites=s.tolist())
    report(out,output,partial)
    q=unique_rows(np.vstack((hwork,A.required,points((53,55),.349),s.reshape(-1,3)[:,1:])))
    fg=unique_rows(np.vstack((labels,A.hot,A.audit_feet,points((39,43),.589))))
    q=unique_rows(np.vstack((q,fg)))
    tt=np.unique(np.r_[clock,ts,A.ts,A.clock,(clock[1:]+clock[:-1])/2,(np.arange(83)+.687)/83])
    base,bsite=price(W,width,clock,ticks[:1],tt,q,fg)
    threshold=max(base[0,:2])
    def scores(row):
        deficit,excess=row[:2]
        lo=1-deficit
        hi=1+excess
        return np.array([max(deficit,excess),max(deficit/(2-deficit),excess/(2+excess)),(hi-lo)/(hi+lo)])
    baseline_scores=scores(base[0])
    partial.update(stage='independent unchanged control checked; finite directions pending',base=base.tolist(),base_sites=bsite.tolist())
    report(out,output,partial)
    ids=[i for i in range(1,len(ticks)) if np.any(scores(v[i])<baseline_scores) and v[i,2]<1.]
    pv,pw=price(W,width,clock,ticks[ids],tt,q,fg) if ids else (np.empty((0,5)),np.empty((0,5,3)))
    good=[j for j in range(len(ids)) if max(pv[j,:2])<threshold and max(pv[j,2:])<1.]
    selected=ids[min(good,key=lambda j:max(pv[j,:2]))] if good else 0
    secondary=[]
    for metric in (1,2):
        alternatives=[j for j in range(len(ids)) if max(pv[j,2:])<1. and scores(pv[j])[metric]<baseline_scores[metric]]
        if alternatives:
            j=min(alternatives,key=lambda j:scores(pv[j])[metric])
            secondary.append(dict(metric=metric,index=ids[j],scores=scores(pv[j]).tolist(),
                scalar_target=(2+pv[j,1]-pv[j,0])/2))
    coeff=ticks[selected]
    end=arb(int(coeff[0].reshape(ng,block).sum(1).max())+int(coeff[-1].reshape(ng,block).sum(1).max()))/DEN
    image=(A.image-displacement*maxwidth*end).lower()
    if image<=0:raise ArithmeticError('unmarked image reserve exhausted')
    hq=points((31,35))
    metrics=[[0.,0.] for _ in range(2 if selected else 1)]
    hbase=[]
    for it,t in enumerate(tt):
        field=W.field(t,hq,width,False)
        tangents=[field.raw[1]]
        if selected:tangents.append(field.shape(blend(clock,coeff,t))[1])
        for i,T in enumerate(tangents):
            ph=Periods(T.reshape(31,35,2,3))
            area=float(ph.density.mean())
            if it==0:hbase.append((ph.H.copy(),area))
            err=float(distances(ph.H[None],hbase[i][0])[0])
            metrics[i][0]=max(metrics[i][0],err)
            metrics[i][1]=max(metrics[i][1],abs(float(np.log(area/hbase[i][1]))))
    if not selected:metrics.append(metrics[0][:])
    audit=coeff if selected else ticks[-1]
    if not np.any(audit):
        audit=np.zeros_like(coeff)
        audit[:,::block]=int(DEN*min(limit,.01)/len(labels))
    sha=hashlib.sha256(A.world.encode()+labels.tobytes()+np.asarray([width]).tobytes()+clock.tobytes()+coeff.tobytes()).hexdigest() if selected else A.world
    data=dict(source=A.world,parent=parent_id,new_world=sha,selected=int(selected),centers=labels.tolist(),
        diameter_upper=str(A.D),signed_marks=list(map(str,A.mark)),image_lower=str(image),endpoint_loss=str((displacement*maxwidth*end).upper()),
        before=base.tolist(),base_sites=bsite.tolist(),direct_center_fractions=direct,comparison_baselines=baseline_scores.tolist(),additional_feasible=secondary,coarse=v.tolist(),independent_ids=ids,values=pv.tolist(),sites=pw.tolist(),
        grids=[len(tt),len(q),len(fg)],periods_and_area=metrics,models=info,period_checks=period_checks(W,width,qr,probes,shape),
        jet_checks=true_audit(W,width,audit,clock),point_responses=ball_responses(W,width,ts) if ball_mode else center_responses(W,width,ts))
    report(out,output,data)
    np.savez_compressed(out/coeff_name,centers=labels,width=width,clock=clock,coef=ticks,selected=selected,denominator=DEN)
    print('physical chord mixture with its actual induced initial tensor',dict(selected=selected,base=data['before'],
        grid=data['grids'],ids=ids,values=data['values'],periods=metrics,marks=data['signed_marks'],image=str(image)),flush=True)


def main():
    from returned_actual_moving_initial_hull import Source,ID
    ctx.prec=192
    run(Source(Path('previous')),MovingSegments,ID,OUTPUT,COEFF)


if __name__=='__main__':main()
