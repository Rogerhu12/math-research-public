"""Advance the genuinely returned repaired torus using Gauss normals, spin and closed positions."""
import json,time
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import CubicSpline
import r940_continue_the_four_actual_coframe_steps_after_repairing_the_initial_diameter_and_rotating_the_frozen_metric_frames as prev
import r940_eliminate_the_tangent_frame_angle_and_both_periods_of_a_fixed_torus_metric_from_real_surface_jets as spin

old,cf=prev.old,prev.cf
chart,END,MARK=prev.chart,prev.END,prev.MARK


def restore():
    parent,four,trace=prev.restore()
    data=prev.saved.phys.read('whole-cropped-torus-after-diameter-repair-and-closed-frame-rotation.npz')
    report=json.loads(str(data['initial_repair']))
    a,w=report['a'],report['width']
    if report['fallback']=='per-phase similarity':
        repaired=prev.Similarity(four,a,w)
    elif report['fallback']=='local fourth increment release':
        class Repair:
            def six(self,h,x):
                F=four.six(h,x);return F+a*prev.gauge(h,w)*(parent.six(h,x)-F)
        repaired=Repair()
    else:raise ValueError(report['fallback'])
    b=cf.Basis(9,5)
    if not np.array_equal(b.freq,data['freq']):raise ArithmeticError('previous spatial basis')
    field=cf.Correction(repaired,b,data['clock'],data['coefficients'])
    saved=data['six'];x=chart.grid(96,32);ids=np.arange(55,len(x),147)
    checks=[]
    for k in [0,7,19,36,47]:
        v=field.six(float(data['phase'][k]),x[ids])
        checks.append(np.max(abs(v-saved[k].reshape(-1,6,3)[ids]),axis=(0,2)).tolist())
    if np.max(checks)>2e-7:raise ArithmeticError(checks)
    return parent,field,dict(replay=checks,previous_four=trace,repair=report['fallback'],size=a,width=w)


def shape_reference(parent,n,m):
    x=chart.grid(n,m)
    chartfield=spin.FrozenChart(old.frozen_metric(parent,x),n,m)
    query=np.array([[.19375,.125622],[.51452,.322876],[.1271,.615162],[.7531,.621]]);audit={}
    A,dA,_=chartfield.eval(query)
    X,dx,_=spin.material_jet(parent,query,old.DEFINITION,old.base)
    for h in [.00010,.000035,.000012,.000004]:
        actual=[];trig=[]
        for k in range(2):
            shift=np.eye(2)[k]*h
            plus,minus=(np.linalg.cholesky(old.frozen_metric(parent,(query+s)%1)) for s in (shift,-shift))
            v=(plus-minus)/(2*h)
            actual.append(float((abs(v-dx[:,k])/(1+abs(v))).max()))
            cplus,cminus=(chartfield.eval((query+s)%1)[0] for s in (shift,-shift))
            z=(cplus-cminus)/(2*h)
            trig.append(float((abs(z-dA[:,k])/(1+abs(z))).max()))
        audit[str(h)]=dict(center_jet=actual,smooth_chart_jet=trig)
    compare=np.linalg.solve(A,X)
    audit['independent_center_log_error']=float(np.max(abs(np.log(np.linalg.eigvalsh(compare@compare.swapaxes(-1,-2))))))
    return chartfield,audit


def actual_spectral_support(W,H,number=280):
    T=W[:,:,1:3];z=np.linalg.inv(np.linalg.cholesky(H))
    t=z[None]@T;v,U=np.linalg.eigh(t@t.swapaxes(-1,-2));lv=np.log(v)
    # Union of the largest sites globally, strongest at every true phase,
    # and the top sites at both eigenvalue signs.
    flat=np.abs(lv).max(axis=-1);ids=set(np.argpartition(flat.ravel(),-number)[-number:].tolist())
    for phase in range(len(W)):
        for r in [flat[phase],lv[phase,:,1],-lv[phase,:,0]]:
            ids.update((phase*len(H)+np.argpartition(r,-8)[-8:]).tolist())
    i,j=np.divmod(np.array(sorted(ids),dtype=int),len(H))
    return i,j,z[j],t[i,j],lv[i,j],U[i,j]


def joint_direction(candidates,clock,basis,xh,ht,W,H):
    # Variable mixing coefficients act on real Fourier XYZ increments. The
    # directions retain marked-site rows at every time. A component may
    # change its sign. The cone proposal is checked on the actual full field.
    i,j,R,T,ell,V=actual_spectral_support(W,H)
    bx=basis.six(xh)[:,1:3];C=3
    phase=np.stack([np.ones(len(clock)),clock/END, (clock/END)*(1-clock/END)],axis=1)
    # Reinterpolate the product itself. This is the exact temporal basis of
    # the correction that will actually be added to the material surface.
    def calc(q):
        cc=CubicSpline(clock,q,axis=0)(ht)[i]
        delta=R@np.einsum('pae,ped->pad',bx[j],cc)
        return 2*np.einsum('pan,pad,pbn,pbd->pn',V,delta,V,T)/np.exp(ell)
    blocks=np.stack([d*phase[:,k,None,None] for d in candidates for k in range(C)])
    dv=np.stack([calc(q) for q in blocks],axis=-1)
    lin=dv.reshape(-1,len(blocks));y=ell.ravel()
    AA=np.block([[lin,-np.ones((len(lin),1))],[-lin,-np.ones((len(lin),1))]])
    rr=linprog(np.r_[np.zeros(len(blocks)),1],A_ub=AA,b_ub=np.r_[-y,y],
        bounds=[(-1.25,1.25)]*len(blocks)+[(0,None)],method='highs')
    if not rr.success:return None,dict(success=False,message=rr.message)
    return np.einsum('q,qtkd->tkd',rr.x[:-1],blocks),dict(success=True,
        active_material_times=len(i),spectrum_directions=int(2*len(i)),mix=rr.x.tolist(),before=float(max(abs(y))))


def main():
    begin=time.monotonic();parent,field,replay=restore()
    n,m=53,29
    x=chart.grid(n,m);gauge=spin.Gauge(n,m)
    reference,audit=shape_reference(parent,85,43)
    L,_,alpha=reference.eval(x)
    bf=cf.Basis(8,5);b=bf.six(x);marks=bf.six(MARK)[:,0]
    af=cf.Basis(4,3);ab=af.six(x);clock=np.unique(np.r_[np.linspace(0,END,17),.025,.075,.10])
    W=old.sample(field,x,clock)
    hx=(chart.grid(102,45)+[.241/102,.373/45])%1;ht=np.unique(np.r_[np.linspace(0,END,73),old.DEFINITION])
    hx=np.vstack([hx,[.5075785123966942,.5512352941176472]])
    H=old.frozen_metric(parent,hx);Wh=old.sample(field,hx,ht);base=old.costs(Wh,H);price=base
    gx=chart.grid(137,55);gt=np.unique(np.r_[np.linspace(0,END,57),.025,.075,.10,.1125])
    Wg=old.sample(field,gx,gt);Ym=old.sample(field,MARK,[0,END]);geom=old.true_geo(Wg,Ym)
    coeff=np.zeros((len(clock),bf.size,3));accept=[];trial_log=[];spin_log=[];phase_lp=[]
    init_geom=geom
    for stage in range(3):
        rhs=[];irs=[];fields=[];constraints=[]
        for j,w in enumerate(W):
            a,rep=spin.spin_update(w,L,alpha,gauge,ab,af.freq,iterations=3,check=(stage==0 and j==len(clock)//2))
            rep.update(time=float(clock[j]),stage=stage);spin_log.append(rep);fields.append(a)
            h,ir=prev.rotation.invariant_rows(w[:,1:3].reshape(n,m,2,3),b[:,1:3],prev.saved.post.adj.Periods)
            rhs.append(h);irs.append(ir);rows,_=prev.active_rows(w,b,j==0);constraints.append(rows)
        rhs=np.asarray(rhs);mean=rhs.mean(axis=0)
        systems=[(1.,15,1.),(.32,45,1.),(0.,50,1.),(1.,55,0.)]
        ds=[]
        for amount,ex,co in systems:
            result=[]
            for j,w in enumerate(W):
                a0,_=cf.nearest_coframe(w[:,1:3],L)
                # Only the normal-generated target itself has pointwise exact
                # Gram. Blending here just generates spatial search directions.
                target=a0+amount*(fields[j]-a0)
                extra=constraints[j]
                direction,_=cf.solve_step(w,L,b,marks,.00005*(1+(np.linalg.norm(bf.freq,axis=1)/(2*np.pi))**4),
                    ex,True,prescribed_frame=target,extra_constraints=extra+irs[j],
                    extra_values=[*np.zeros(len(extra)),*(co*(mean-rhs[j]))])
                result.append(direction)
            ds.append(np.asarray(result))
        combination,lp=joint_direction(ds,clock,bf,hx,ht,Wh,H);phase_lp.append(lp)
        if combination is not None:ds.insert(0,combination)
        passed=[]
        for method,step in enumerate(ds):
            dh=old.values(bf,hx,step,ht,clock);dg=old.values(bf,gx,step,gt,clock)
            dm=old.values(bf,MARK,step,[0,END],clock)
            for trust in [1,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125]:
                new=old.costs(Wh+trust*dh,H)
                rec=dict(stage=stage,method=method,trust=trust,log=new['peak'],rms=new['rms'])
                trial_log.append(rec)
                if new['peak']>=price['peak']-2e-7 or new['rms']>1.005*price['rms']:
                    rec['status']='metric';continue
                f,_=old.focal(Wg+trust*dg)
                if f-.1*geom['diameters'][0]<-.00025:
                    rec['status']='focal';continue
                gg=old.true_geo(Wg+trust*dg,Ym+trust*dm)
                if gg['work_surplus']<max(.00006, min(.00026,init_geom['work_surplus']*.25)) or gg['marked_surplus']<.008:
                    rec.update(status='rolling',geometry=gg);continue
                rec.update(status='eligible',geometry=gg);passed.append((new['peak'],new,trust*step,gg,rec));break
        if not passed:break
        _,price,step,geom,rec=min(passed,key=lambda z:z[0]);accept.append(rec)
        Wh+=old.values(bf,hx,step,ht,clock);Wg+=old.values(bf,gx,step,gt,clock)
        Ym+=old.values(bf,MARK,step,[0,END],clock);W+=old.values(bf,x,step,clock,clock);coeff+=step
        print('ACCEPT',rec,flush=True)
    final=cf.Correction(field,bf,clock,coeff)
    qx=(chart.grid(131,59)+[.197/131,.447/59])%1;qt=np.linspace(0,END,117)
    maxlog=np.zeros(2);maxrel=np.zeros(2);ss=np.zeros(2);lower=0.;worst=[None,None];ref_shift=0.
    for i in range(0,len(qx),200):
        q=qx[i:i+200];hh=old.frozen_metric(parent,q);f=old.sample(field,q,qt)
        w=f+old.values(bf,q,coeff,qt,clock)
        lr=reference.eval(q)[0];comp=np.linalg.solve(np.linalg.cholesky(hh),lr)
        ref_shift=max(ref_shift,float(np.max(abs(np.log(np.linalg.eigvalsh(comp@comp.swapaxes(-1,-2)))))))
        for j,v in enumerate([f,w]):
            r=old.costs(v,hh)
            if r['peak']>maxlog[j]:
                ti,si,_=r['extreme_index'];maxlog[j]=r['peak'];worst[j]=[float(qt[ti]),*q[si].tolist()]
            ss[j]+=len(q)*r['rms']**2;maxrel[j]=max(maxrel[j],r['relative'])
        G=old.base.gram(w[::4]).swapaxes(0,1)
        _,inf=old.base.fit(G)
        lower=max(lower,float(inf['unrestricted_log_lower'].max()))
    geo=old.true_geo(old.sample(final,chart.grid(155,63),np.linspace(0,END,91)),old.sample(final,MARK,[0,END]))
    refs=old.sample(final,chart.grid(96,32),old.DEFINITION).reshape(48,96,32,6,3)
    checks=[z['differential_test'] for z in spin_log if z['differential_test']]
    report=dict(replay=replay,fixed_reference_derivatives=audit,guide_log_shift=ref_shift,
        accepted=len(accept),working_start=base,working_end=price,geometry_before=init_geom,geometry=geo,
        fine117_log=maxlog.tolist(),fine117_relative=maxrel.tolist(),fine117_rms=np.sqrt(ss/len(qx)).tolist(),
        worst=worst,any_metric_log_lower30=lower,spin_stage_solves=len(spin_log),
        largest_gram_error=max(z['worst_gram_error'] for z in spin_log),
        lowest_spin_ratio=min(z['final']/z['baseline'] for z in spin_log),spin_FD=checks,seconds=time.monotonic()-begin)
    np.savez_compressed('whole-cropped-torus-after-the-global-spin-angle-and-normal-update.npz',
        six=refs,clock=clock,coefficients=coeff,freq=bf.freq,phase=old.DEFINITION,metric_guide=reference.c)
    with open('actual-fixed-torus-metric-and-eliminated-spin-evolution.json','w') as f:
        json.dump(dict(summary=report,spin=spin_log,accepted=accept,trials=trial_log,active_mix=phase_lp),f)
    print('RESULT '+json.dumps(report,separators=(',',':')),flush=True)


if __name__=='__main__':main()
