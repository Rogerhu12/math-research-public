"""Measure actual connecting mirror arcs and calibrate the three world-axis lengths."""
from r940_replay_a_two_component_material_chart_at_the_true_displaced_feet_of_the_eleven_patch_motion import *


def arc_domain(setup,order,angular):
    points,weights=np.polynomial.legendre.leggauss(order)
    edges=np.linspace(0.,np.pi/2,241) if angular else np.asarray(setup.sites)
    radius=np.diff(edges)/2
    samples=((edges[:-1]+edges[1:])[:,None]/2+radius[:,None]*points[None,:]).ravel()
    measure=(radius[:,None]*weights[None,:]).ravel()
    if angular:
        D,_,indices=paired_domain(setup,np.array([0.]),samples)
    else:
        D,indices,_=paired_domain(setup,samples,np.array([0.,np.pi/2]))
    return D,indices,measure


def measure(setup,old,plan,table,records,order,steps):
    meridian,ir,wr=arc_domain(setup,order,False)
    waist,ia,wa=arc_domain(setup,order,True)
    Vm=basis(meridian,old,False)
    Vw=basis(waist,old,False)
    fm=position_stream(meridian,Vm,plan,table,records,steps)
    fw=position_stream(waist,Vw,plan,table,records,steps)
    arcs=[];mid=71*steps
    for i,(a,b) in enumerate(zip(fm,fw,strict=True)):
        assert a[:2]==b[:2]
        M=a[2][1][:,ir,:]*meridian.N.L
        W=b[2][2][:,0,ia]*waist.N.C
        # Store squared Cartesian tangent components, one row per world axis.
        arcs.append((M[:,:,0]**2,M[:,:,-1]**2,W**2))
    assert len(arcs)==mid+1
    weights=(wr,wr,wa)
    def length(parts,alpha):
        scale=np.exp(2*alpha)
        rows=[];slope=[]
        for T,w in zip(parts,weights):
            sq=scale[:,None]*T
            speeds=np.sqrt(sq.sum(axis=0))
            rows.append(w@speeds)
            slope.append((sq/speeds)@w)
        return np.asarray(rows),np.asarray(slope)
    original=np.array([length(parts,np.zeros(3))[0] for parts in arcs])
    target=original[-1].copy()
    target[:2]=target[:2].mean()
    all_time=np.concatenate((original,original[::-1,[1,0,2]]),axis=0)
    low=np.argmin(all_time,axis=0);high=np.argmax(all_time,axis=0)
    lo=all_time[low,np.arange(3)];hi=all_time[high,np.arange(3)]
    prices=(hi*hi-lo*lo)/(hi*hi+lo*lo)*1.e6
    print('MIRROR_ARCS',order,steps,'low',low.tolist(),lo.tolist(),'high',high.tolist(),hi.tolist(),
          'price_ppm',prices.tolist(),'target',target.tolist(),flush=True)
    logs=[];errs=[];jac=[];geometric=[]
    for i,T in enumerate(arcs):
        alpha=np.zeros(3)
        for _ in range(7):
            value,d=length(T,alpha)
            step=np.linalg.solve(d,target-value)
            alpha+=step
            if abs(step).max()<2.e-15:
                break
        value,d=length(T,alpha)
        logs.append(alpha)
        errs.append(np.max(abs(value-target)))
        jac.append(np.linalg.svd(d/target[:,None],compute_uv=False)[-1])
        geometric.append(np.exp(2*alpha.min()-alpha.max()))
    logs=np.asarray(logs)
    init_scale=np.exp(logs[0].max())
    original_r=.298672
    D=2.986446*init_scale
    R=original_r*min(geometric)
    print('AXIS_CALIBRATION',order,steps,'min_singular',min(jac),'max_arc_error',max(errs),
          'log_ppm_range',[logs.min(axis=0).tolist(),logs.max(axis=0).tolist()],
          'worst_clock',int(np.argmin(geometric))/steps,'sampled_guarantee_from_old_tube',R,
          'sampled_D0_upper',D,'gap',R-.1*D,flush=True)
    # The first and the second half have the same spatial reflection group. Three
    # unequal fixed target lengths are allowed; solve the same equations on the
    # exchanged physical arcs, including their exchanged world components.
    second=[(T[1][[1,0,2]],T[0][[1,0,2]],T[2][[1,0,2]]) for T in arcs[::-1]]
    both=arcs+second
    al=np.concatenate((logs,logs[::-1][:,[1,0,2]]))
    inv=[]
    for T,alpha in zip(both,al):
        l,j=length(T,alpha)
        inv.append(np.linalg.inv(j/l[:,None]))
    inv=np.array(inv)
    # Common changes in log lengths differing by a constant only rescale the
    # entire world. Fix the waist length in this optimization.
    plane=np.array([[1.,1.],[1.,-1.],[0.,0.]])
    der=inv@plane
    from scipy.optimize import linprog
    output=[]
    for symmetric_target in (True,False):
        mat=[];rhs=[]
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    delta=2*der[:,i]-der[:,j]-der[0,k]
                    value=(2*al[:,i]-al[:,j]-al[0,k])*1.e6
                    mat.extend(np.column_stack((-delta,np.ones(len(delta)))))
                    rhs.extend(value)
        opt=linprog([0.,0.,-1.],A_ub=np.asarray(mat),b_ub=np.asarray(rhs),
                    bounds=[(-120.,120.),(0.,0.) if symmetric_target else (-120.,120.),(-500.,500.)],method='highs')
        assert opt.success
        target2=target*np.exp(plane@opt.x[:2]*1.e-6)
        rates=[];drift=[];least=[]
        for T,start in zip(both,al+np.einsum('tij,j->ti',der,opt.x[:2])*1.e-6):
            alpha=start.copy()
            for _ in range(5):
                leng,j=length(T,alpha)
                da=np.linalg.solve(j,target2-leng)
                alpha+=da
                if np.max(abs(da))<1.e-15:break
            leng,j=length(T,alpha);drift.append(np.max(abs(leng-target2)))
            rates.append(alpha);least.append(np.linalg.svd(j/leng[:,None],compute_uv=False)[-1])
        rates=np.array(rates)
        cc=(2*rates.min(1)-rates.max(1))
        sparse_D=2.986446*np.exp(rates[0].max())
        sparse_R=.298672*np.exp(cc.min())
        Dprobe=Domain(setup,setup.sites,260,4)
        first=next(position_stream(Dprobe,basis(Dprobe,old,False),plan,table,records,4))[2][0]
        true0=2*np.linalg.norm(first*np.exp(rates[0])[:,None,None],axis=0).max()
        row=dict(symmetric=symmetric_target,increment=opt.x.tolist(),target=target2.tolist(),
                 min_scale_ratio_ppm=float((cc.min()-rates[0].max())*1.e6),tube_estimate=sparse_R,
                 old_radius_spectral_upper=sparse_D,true_sampled_diameter=true0,
                 old_radius_budget=sparse_R-.1*sparse_D,sampled_radius_budget=sparse_R-.1*true0,
                 max_log=abs(rates).max(),min_singular=min(least),max_arc_error=max(drift),
                 initial_ppm=(rates[0]*1.e6).tolist(),terminal_ppm=(rates[-1]*1.e6).tolist(),
                 determinant_change_ppm=float((rates[-1].sum()-rates[0].sum())*1.e6))
        print('OPTICAL_MIRROR_LENGTH_TARGET',json.dumps(row,default=float),flush=True)
        output.append((row,rates))
    return dict(raw=original,target_symmetric=output[0][0]['target'],target_free=output[1][0]['target'],
                logs_symmetric=output[0][1],logs_free=output[1][1],initial=original[0],
                diameter=np.array([item[0]['true_sampled_diameter'] for item in output]))


def main():
    cfg,af = [json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup = Files(cfg,af); plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1])); x[::2]=raw; x[1::2]=.5*(raw[:-1]+raw[1:])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    records=None
    if Path('belt-quartic.npz').is_file():
        from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore
        x=np.load('belt-quartic.npz',allow_pickle=False)['x']
        assert x.shape==(285,5649)
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
        records=restore()
        assert len(records)==11 and sum(map(len,records.values()))==68
    result=measure(setup,old,plan,x,records,7,4)
    np.savez_compressed('optimized-real-arc-targets.npz',**result)


if __name__=='__main__':
    main()
