"""Continue the actual fourth cropped field with two real metric-independent repairs."""
import json,time
import numpy as np
from scipy.spatial.distance import pdist,squareform
from scipy.spatial import ConvexHull
import r940_continue_the_cropped_thick_torus_in_actual_periodic_world_coordinates_toward_one_frozen_integrable_orthonormal_coframe as old
import r940_rotate_torus_coframes_without_changing_the_frozen_metric_and_differentiate_their_nonintegrable_parts as rotation
import r940_price_every_ordered_time_window_of_the_saved_complete_torus_by_all_actual_sampled_tensors_rolling_radii_and_marked_chords as witness

saved,cf,chart,END=old.saved,old.coframe,old.chart,old.END
MARK=old.MARKS


def gauge(h,width):
    x=np.clip(h/width,0,1)
    return 1-x**3*(10+x*(-15+6*x))


class Similarity:
    def __init__(self,parent,amplitude,width):
        self.parent=parent;self.a=amplitude;self.w=width
    def six(self,h,x):return (1-self.a*gauge(h,self.w))*self.parent.six(h,x)


def radius_profile(W):
    result=[];dia=[]
    for i,w in enumerate(W):
        r,idx=old.focal(w[None]);t=w[:,1:3];n=np.cross(t[:,1],t[:,0])
        n/=np.linalg.norm(n,axis=1)[:,None]
        v,_=saved.joint.ambient.collect_balls(w[:,0],n)
        result.append([r,*map(float,v)])
        if i==0 or i==len(W)-1:
            X=w[:,0];dia.append(float(pdist(X[ConvexHull(X).vertices]).max()))
    return np.array(result),dia


def scaled_table(w,a,width,hs):
    return (1-a*gauge(hs,width))[:,None,None,None]*w


def choose_scale(W,hs,mark,initial_four):
    profile,dd=radius_profile(W)
    r=profile.min(axis=1);D=dd[0]
    choices=[]
    for target in [.00048,.00035,.00022,.00012,.00006]:
        for width in [.0125,.025,.05,.09,.14]:
            w=gauge(hs,width)
            # (1-a*w)r_h >= (1-a)*D/10+target at every guarded phase.
            rhs=D/10+target-r
            slope=D/10-w*r
            low=0.;hi=.012
            if np.any((abs(slope)<1e-12)&(rhs>0)):continue
            if np.any(slope>1e-12):low=max(0.,float(np.max(rhs[slope>1e-12]/slope[slope>1e-12])))
            if np.any(slope< -1e-12):hi=min(hi,float(np.min(rhs[slope< -1e-12]/slope[slope< -1e-12])))
            if low+2e-6<=hi:
                a=low+2e-6
                choices.append((target,a,width))
        if choices:break
    if not choices:
        return None,dict(profile=profile.tolist(),initial_diameter=D,
            min_index=list(map(int,np.unravel_index(profile.argmin(),profile.shape))))
    target,a,width=min(choices,key=lambda v:(v[1],-v[2]))
    scaled=scaled_table(W,a,width,hs)
    mk=scaled_table(mark,a,width,np.array([0,END]))
    return Similarity(initial_four,a,width),dict(profile=profile.tolist(),initial_diameter=D,
        min_index=list(map(int,np.unravel_index(profile.argmin(),profile.shape))),width=width,
        a=a,target=target,geometry=old.true_geo(scaled,mk))


def active_rows(W,B,include_diameter):
    _,_,where,_=witness.features(W)
    ids=sorted(set(int(x) for pair in where[1:] for x in pair))
    T=W[:,1:3];N=np.cross(T[:,1],T[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]
    rows=cf.point_rows(B[ids,0])
    for q in ids:
        rows.extend([B[q,i,:,None]*N[q] for i in (1,2)])
    if include_diameter:
        x=W[:,0];h=ConvexHull(x).vertices
        d=squareform(pdist(x[h]));order=np.argsort(d.ravel())[::-1]
        accepted=set()
        for ind in order:
            i,j=int(h[ind//len(h)]),int(h[ind%len(h)])
            if i==j:continue
            key=tuple(sorted((i,j)))
            if key in accepted:continue
            accepted.add(key)
            dr=x[i]-x[j];dr/=np.linalg.norm(dr)
            rows.append((B[i,0]-B[j,0])[:,None]*dr)
            if len(accepted)>=6:break
    return rows,ids


def restore():
    parent,_,err=saved.reconstruct()
    d=saved.phys.read('complete-cropped-physical-torus-and-spectral-coframe-corrections.npz')
    basis=cf.Basis(8,4)
    if not np.array_equal(basis.freq,d['Fourier_frequency']):raise ArithmeticError('material basis changed')
    four=cf.Correction(parent,basis,d['correction_clock'],d['coefficients'])
    mat=chart.grid(96,32);select=np.arange(11,len(mat),131);prices=[]
    for j in [0,16,32,47]:
        a=four.six(float(d['clock'][j]),mat[select])
        prices.append(np.max(abs(a-d['six'][j].reshape(-1,6,3)[select]),axis=(0,2)).tolist())
    if np.max(prices)>2e-7:raise ArithmeticError('four-step six-jet replay')
    return parent,four,prices


def main():
    start=time.monotonic();parent,four,replay=restore()
    dense_t=np.linspace(0,END,81);dense_x=chart.grid(149,53)
    initial_dense=old.sample(four,dense_x,dense_t)
    mark4=old.sample(four,MARK,[0,END])
    repaired,phase1=choose_scale(initial_dense,dense_t,mark4,four)
    if repaired is None:
        # Use the same actual fourth repair as input, with a true finite
        # physical displacement toward the last feasible parent, localized
        # by a smooth time cutoff. Re-evaluate every candidate world jet.
        class Back:
            def __init__(self,amount,width):
                self.a=amount;self.w=width
            def six(self,h,x):
                w=four.six(h,x);return w+self.a*gauge(h,self.w)*(parent.six(h,x)-w)
        difference=old.sample(parent,dense_x,dense_t)-initial_dense
        dm=old.sample(parent,MARK,[0,END])-mark4
        candidates=[]
        for width in [.05,.14,.31]:
            for amp in [.125,.25,.5,.75,1.]:
                coef=amp*gauge(dense_t,width)
                test=initial_dense+coef[:,None,None,None]*difference
                mk=mark4+amp*gauge(np.array([0,END]),width)[:,None,None,None]*dm
                g=old.true_geo(test,mk)
                if min(g['work_surplus']-.00008,g['marked_surplus'])>=0:
                    candidates.append((amp,width,g));break
        if candidates:
            a,b,g=min(candidates,key=lambda v:(v[0],v[1]));repaired=Back(a,b)
            phase1.update(fallback='local fourth increment release',a=a,width=b,geometry=g)
        else:
            raise ArithmeticError('fine physical phase I requires a different world deformation '+str(phase1))
    else:phase1['fallback']='per-phase similarity'
    del initial_dense
    clock=np.unique(np.r_[np.linspace(0,END,17),.025,.075,.10])
    nh,mh=63,33;x=chart.grid(nh,mh)
    H=old.frozen_metric(parent,x);L=np.linalg.cholesky(H)
    b=cf.Basis(9,5);B=b.six(x);marks=b.six(MARK)[:,0]
    angular=cf.Basis(5,3);P=angular.six(x)[:,0];proj=rotation.Complement(nh,mh)
    reg_rot=np.repeat(.0004*(1+(np.linalg.norm(angular.freq,axis=1)/(2*np.pi))**2),3)
    W=old.sample(repaired,x,clock)
    # Include the actual independence witnesses of the four-step parent.
    val=np.unique(np.r_[np.linspace(0,END,65),old.DEFINITION])
    hx=(chart.grid(111,45)+[.417/111,.113/45])%1
    hx=np.vstack([hx,[.5075785123966942,.5512352941176472],
        [2447//39/91+.213/91,2447%39/39+.317/39]])
    HH=old.frozen_metric(parent,hx);ww=old.sample(repaired,hx,val)
    starting=old.costs(ww,HH);price=starting
    geom_t=np.unique(np.r_[np.linspace(0,END,41),.025,.075,.10,.1125,.125])
    gx=chart.grid(123,47);gw=old.sample(repaired,gx,geom_t);mark=old.sample(repaired,MARK,[0,END])
    oldgeo=old.true_geo(gw,mark)
    coeff=np.zeros((len(clock),b.size,3));rot_hist=[];trials=[];accepted=[];invs=[]
    for stage in range(3):
        frame=[];extra=[];iv=[];ir=[];direction_by_method=[];base_vis=[]
        for j,sw in enumerate(W):
            T=sw[:,1:3];A,_=cf.nearest_coframe(T,L);v=A.copy()
            rr=[]
            for it in range(2):
                op=rotation.RotationStep(v,T,L,P,proj,reg_rot)
                v,p,info=op.step(debug=(j==len(W)//2 and it==0))
                info.update(h=float(clock[j]),stage=stage,k=it)
                rr.append(info);rot_hist.append(info)
            err=float(np.max(abs(v@v.swapaxes(1,2)-H)))
            if err>2e-9:raise ArithmeticError('rotated material Gram '+str(err))
            rr[-1]['max_gram_error']=err
            frame.append((A,v))
            q,rows=rotation.invariant_rows(T.reshape(nh,mh,2,3),B[:,1:3],saved.post.adj.Periods)
            iv.append(q);ir.append(rows)
            other,sites=active_rows(sw,B,j==0)
            extra.append(other)
        iv=np.array(iv);target=np.mean(iv,axis=0)
        invs.append(np.ptp(iv,axis=0).tolist())
        proposals=[]
        for use_rot,expo,correction in [(True,12,1.),(True,48,1.),(True,48,0.),(False,30,1.)]:
            ds=[];fd=[]
            ridge=.00004*(1+(np.linalg.norm(b.freq,axis=1)/(2*np.pi))**4)
            for j,world in enumerate(W):
                other=extra[j];constraints=[*other,*ir[j]]
                rhs=[*np.zeros(len(other)),*(correction*(target-iv[j]))]
                v,info=cf.solve_step(world,L,B,marks,ridge,expo,True,
                    prescribed_frame=frame[j][int(use_rot)],extra_constraints=constraints,extra_values=rhs)
                ds.append(v);fd.append(info)
            ds=np.asarray(ds)
            dh=old.values(b,hx,ds,val,clock);dg=old.values(b,gx,ds,geom_t,clock);dm=old.values(b,MARK,ds,[0,END],clock)
            for alpha in [1,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625]:
                pc=old.costs(ww+alpha*dh,HH)
                rec=dict(stage=stage,use_rot=use_rot,exponent=expo,equalize=correction,
                    alpha=alpha,peak=pc['peak'],RMS=pc['rms'])
                trials.append(rec)
                if pc['peak']>=price['peak']-2e-7 or pc['rms']>1.002*price['rms']:
                    rec['result']='frozen Gram';continue
                rf,_=old.focal(gw+alpha*dg)
                if rf-.1*oldgeo['diameters'][0]<-.0003:
                    rec['result']='focal';continue
                g=old.true_geo(gw+alpha*dg,mark+alpha*dm)
                if g['work_surplus']<.0001 or g['marked_surplus']<.005:
                    rec.update(result='rolling and diameter',geometry=g);continue
                rec.update(result='eligible',geometry=g,max_constraint_error=max(q['kernel_residual'] for q in fd),
                    descent_identity_gap=max(q['constrained_identity']-q['derivative'] for q in fd))
                proposals.append((pc['peak'],pc,g,alpha*ds,dict(rec)));break
        if not proposals:break
        _,price,oldgeo,d,rec=min(proposals,key=lambda v:v[0])
        W+=old.values(b,x,d,clock,clock);ww+=old.values(b,hx,d,val,clock)
        gw+=old.values(b,gx,d,geom_t,clock);mark+=old.values(b,MARK,d,[0,END],clock)
        coeff+=d;accepted.append(rec)
        print('STEP',len(accepted),price,oldgeo,flush=True)
    current=cf.Correction(repaired,b,clock,coeff)
    qx=(chart.grid(127,57)+[.126/127,.361/57])%1;qt=np.linspace(0,END,113)
    peaks=np.zeros(3);rel=np.zeros(3);rms=np.zeros(3);worst=[None]*3;free_any=0.
    for lo in range(0,len(qx),224):
        xi=qx[lo:lo+224];hh=old.frozen_metric(parent,xi)
        wr=old.sample(repaired,xi,qt)
        last=wr+old.values(b,xi,coeff,qt,clock)
        for j,w in enumerate([old.sample(four,xi,qt),wr,last]):
            pc=old.costs(w,hh);rel[j]=max(rel[j],pc['relative'])
            rms[j]+=len(xi)*pc['rms']**2
            ti,si,_=pc['extreme_index']
            if pc['peak']>peaks[j]:
                peaks[j]=pc['peak'];worst[j]=[float(qt[ti]),*xi[si].tolist()]
        _,inf=old.base.fit(old.base.gram(last[::4]).swapaxes(0,1))
        free_any=max(free_any,float(max(inf['unrestricted_log_lower'])))
    wx=chart.grid(153,61);wt=np.linspace(0,END,89)
    Wg=old.sample(current,wx,wt);r,dia=radius_profile(Wg)
    geometry=old.true_geo(Wg,old.sample(current,MARK,[0,END]));foot=np.unravel_index(r.argmin(),r.shape)
    geometry['worst_phase_type']=[float(wt[foot[0]]),int(foot[1])]
    refs=old.sample(current,chart.grid(96,32),old.DEFINITION).reshape(48,96,32,6,3)
    finalinv=old.audit_invariants(W,nh,mh)
    result=dict(replay=replay,repair=phase1,accepted=len(accepted),geometry=geometry,
        fixed113_log_peaks=peaks.tolist(),fixed113_relative_peaks=rel.tolist(),
        fixed113_rms=np.sqrt(rms/len(qx)).tolist(),fixed113_worst=worst,free_tensor_lower29=free_any,
        starting_held=starting,ending_held=price,invariant_spans_before_each= invs,
        invariant_spans_after=np.ptp(finalinv,axis=0).tolist(),
        rotation_frames=len(rot_hist),rotation_min_ratio=min(q['after']/q['before'] for q in rot_hist),
        maximum_frame_gram_error=max(q.get('max_gram_error',0) for q in rot_hist),
        rotation_adjoint_FD=[(q['adjoint_error'],q['rotation_fd_error']) for q in rot_hist if 'adjoint_error'in q],
        elapsed=time.monotonic()-start)
    np.savez_compressed('whole-cropped-torus-after-diameter-repair-and-closed-frame-rotation.npz',
        six=refs,phase=old.DEFINITION,coefficients=coeff,clock=clock,freq=b.freq,
        spatial_phase=b.phase,initial_repair=json.dumps(phase1),rolling_phase=wt,rolling=r)
    with open('actual-world-and-rotation-corrections-on-the-periodic-cropped-torus.json','w') as f:
        json.dump(dict(summary=result,accepted=accepted,trials=trials,rotation=rot_hist),f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
