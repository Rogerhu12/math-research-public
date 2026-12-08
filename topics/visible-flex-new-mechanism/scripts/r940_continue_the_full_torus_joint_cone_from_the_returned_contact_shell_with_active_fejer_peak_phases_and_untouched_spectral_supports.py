"""Continue the returned whole torus, including the actual positive-density peaks."""
import json,time
import numpy as np
from scipy.interpolate import CubicSpline
import r940_adjust_the_complete_physical_torus_through_disjoint_focal_preserving_contact_fields_with_full_tensor_density_and_rolling_gates as shell
import r940_differentiate_the_active_positive_torus_density_extrema_in_world_strain_and_its_two_periodic_translation_coordinates as peak

joint=peak.joint
mat,post,chart,act,phys,ray,exchange=joint.material,joint.post,joint.chart,joint.act,joint.phys,joint.ray,joint.exchange

def restore():
    z=phys.read('joint-world-common-metric-and-positive-charts-on-the-real-torus.npz')
    v=phys.read('whole-torus-after-focal-preserving-contact-field-updates.npz')
    raw=mat.World()
    first=joint.Registered(raw,dict(material=z['earlier_material'],unit=mat.Q))
    shape=joint.NewShape(first,z['sites'],z['widths']);shape.coeff=z['world']
    known=joint.Registered(shape,z)
    sc=object.__new__(shell.Scene)
    sc.raw,sc.parent,sc.sites=raw,known,v['material_sites']
    sc.coefficient=v['contact_controls']
    physical=sc if np.any(sc.coefficient) else known
    # The fixed coefficients represent exactly the returned world even when
    # the full shell solve retained zero displacement. Check the physical
    # six-jet against saved independent material stations before using it.
    x=chart.grid(96,32);ids=np.arange(5,len(x),137)
    errors=[]
    for j in (0,len(v['phase'])//2,len(v['phase'])-1):
        W=physical.six(float(v['phase'][j]),x[ids])
        errors.append(np.max(abs(W-v['six'][j].reshape(-1,6,3)[ids]),axis=(0,2)).tolist())
    if np.max(errors)>3e-7:raise ArithmeticError('returned physical jet reconstruction: '+str(errors))
    # The precursor saved its exact physical coefficients, registration and target.
    # Its selected harmonic-origin knots were optional, so reprice a fresh
    # canonical shift on this same physical image when they were not persisted.
    origin=v['density_shifts'] if 'density_shifts' in v else z['density_shifts']
    return raw,physical,v,origin,errors

def choose_sites(physical,v):
    unchanged=v['untouched_material'][np.argsort(-v['untouched_log_pair_diameter'])[:600]]
    pts=[*v['time_material_extrema'][:,1:],*unchanged,*((chart.grid(9,5)+[.053,.017])%1)]
    pts=np.array(pts)
    loc=np.array([physical.six(float(h),pts)[:,0] for h in mat.TIME])
    sel=[]
    for dist in (1.42,1.14,.86):
        for i in range(len(pts)):
            if not sel or np.min(np.linalg.norm(loc[:,sel]-loc[:,i,None],axis=2))>dist:sel.append(i)
            if len(sel)>=22:break
        if len(sel)>=22:break
    return pts[sel],np.resize([1.10,1.61,2.13],len(sel))

def derivative_check(ev,c,shifts):
    m=ev.measure(c);tab=peak.TranslationTable(m,mat.TIME)
    rr,g,pairs,v,MM=tab.pairs(shifts)
    ind=int(np.argmax(v));h,l,x,y=map(int,pairs[ind]);w=tab.basis@shifts
    rng=np.random.default_rng(17503)
    dc=rng.normal(size=c.shape)*.017;ds=rng.normal(size=shifts.shape)*.012;ds[0]=0
    def compute(d):
        s0=tab.basis@(shifts+d*ds);z=[]
        for i in (h,l):
            pp=post.adj.Periods(ev.station[i].tensors(mat.at(c+d*dc,ev.hs[i])))
            z.append(np.log(post.heat.HeatImage(pp,s0[i],12,40).rho[x,y]))
        return z[0]-z[1]
    deriv=[]
    for i in (h,l):
        img=post.heat.HeatImage(m.P[i],w[i],12,40);wgt=np.zeros((40,40));wgt[x,y]=1/img.rho[x,y]
        vel,gauge=img.adjoint(wgt)
        dT=np.einsum('pib,bd->pid',ev.station[i].DP,mat.at(dc,ev.hs[i]))
        deriv.append(float(np.sum(vel.reshape(dT.shape)*dT)+gauge@(tab.basis@ds)[i]))
    exact=deriv[0]-deriv[1]
    errs=[]
    for d in (.004,.002,.001,.0005):
        numerical=(compute(d)-compute(-d))/(2*d);errs.append([d,numerical,abs(numerical-exact)])
    if errs[-1][2]>max(2e-7,abs(exact)*2e-5):raise ArithmeticError('true density peak world/translation FD '+str(errs))
    return dict(phase_indices=[h,l],site=[x,y],value=float(v[ind]),actual_derivative=exact,centered=errs)

def main():
    start=time.monotonic();raw,surface,saved,shift,reconstruction=restore()
    sites,width=choose_sites(surface,saved);shape=joint.NewShape(surface,sites,width)
    joint.phys_size(len(sites));c=shape.coeff.copy();q=saved['common_coeff']/int(saved['unit'])
    v=np.zeros((mat.NT,mat.NX,mat.NY,2))
    contacts=saved['time_material_extrema'].copy()
    train=joint.frozen_layout(raw,shape,np.linspace(0,.7,25),chart.grid(61,25))
    held=joint.frozen_layout(raw,shape,np.linspace(0,.7,39),(chart.grid(85,31)+[.231/85,.371/31])%1)
    fine=joint.frozen_layout(raw,shape,np.linspace(0,.7,81),(chart.grid(115,49)+[.387/115,.191/49])%1)
    ev=joint.Evaluation(shape,np.linspace(0,.7,19),101,39,57,29)
    check=derivative_check(ev,c,shift)
    high=joint.Evaluation(shape,np.linspace(0,.7,43),137,47,93,47)
    a0=ev.invariants(c);target=(a0.max(0)+a0.min(0))/2
    window=np.maximum(np.ptp(a0,axis=0)/2+5e-6,1.8e-5)
    scale_area=np.ptp(high.invariants(c),axis=0)
    first=high.measure(c);den=first.price(mat.TIME,shift,12,40)
    tab=peak.TranslationTable(first,mat.TIME)
    shift,den,st=tab.feasible(shift,first.translate(mat.TIME,shift,12,40),den)
    den0=den;geo=high.geometry(c);geo0=geo;mark0=mat.mark(shape,v)[0]
    f=exchange.bank(fine,v,q);fresh,fc,_=exchange.refine(raw,shape,v,q,exchange.peaks(fine,f,22))
    contacts=np.unique(np.vstack((contacts,fresh)),axis=0)
    score=max(float(f.max()),float(fc.max()),float(exchange.scattered(raw,shape,v,q,contacts).max()));initial=score
    hist=[];logs=[];all_directions=[]
    print('INITIAL',reconstruction,check,score,geo,den,flush=True)
    for iteration in range(6):
        if iteration and time.monotonic()-start>5400:break
        tr,e,rr,H=train.evaluate(v,q,True);hr,he,rs,hh=held.evaluate(v,q,True)
        hot=joint.frozen_layout(raw,shape,np.unique(contacts[:,0]),np.unique(contacts[:,1:],axis=0))
        hotv,ee,er,gt=hot.evaluate(v,q,True)
        current=max(score,tr['peak'],hr['peak'],hotv['peak'])
        model=peak.CoupledPeaks(shape,ev,geo,target,window,shift)
        dv,dq,dt,info,z=mat.cone_direction(train,v,q,current,(e,rr,H,61,25),
            [(held,he,rs,hh,mat.held_rows(he,150)),(hot,ee,er,gt,mat.held_rows(ee,min(260,ee.shape[0]*ee.shape[1])))],trust=.60,coupled=model)
        dc=z[:phys.NPHYS].reshape(c.shape)*phys.SCALE.reshape(-1,3)
        ds=np.vstack((np.zeros(2),z[model.ordinary_size:].reshape(-1,2)*peak.SHIFT_UNIT))
        dtarget=z[phys.ITARGET:phys.ITARGET+3]*phys.TARGET_SCALE
        all_directions.append(np.r_[dc.ravel(),dv.ravel(),dq.ravel(),ds.ravel(),dtarget])
        rec=dict(iteration=iteration,enter=current,prediction=dt,solver=info,peak_rows=model.peak_meta,attempts=[],accepted=0.)
        before=len(contacts)
        base_measure=high.measure(c);base_tab=peak.TranslationTable(base_measure,mat.TIME)
        for step in (1.,.55,.3,.16,.08,.035,.012,.005):
            vc=np.rint(mat.Q*(v+step*dv)).astype(np.int64);v1=vc/mat.Q
            q1=np.rint(mat.Q*(q+step*dq))/mat.Q
            if chart.integral_det(vc)<=0 or mat.positive_metric(q1)<=0:continue
            a=ray.assemble(held,v1,q1,shape,c,step*dc,mat,joint.ambient)
            b=ray.assemble(hot,v1,q1,shape,c,step*dc,mat,joint.ambient)
            m0,m1,m2=[np.concatenate([u.reshape(-1,2,2),v0.reshape(-1,2,2)]) for u,v0 in zip(a,b)]
            u,cost,cert=ray.minimum_on_sampled_ray(m0,m1,m2)
            opts=[]
            for mul in set((u,0.,.25,.5,.75,1.)):
                lo,hi=ray.eigen(m0+mul*(m1+mul*m2));val=ray.maximum_log(lo,hi)
                if val<score-8e-7:opts.append((val,mul))
            rec['attempts'].append([step,'material and unrestricted physical amplitude',u,cost,cert])
            for predicted,mul in sorted(opts):
                if time.monotonic()-start>6350:break
                ac=c+step*mul*dc
                if post.pr.lip(ac,width)>.55:continue
                shape.coeff=ac
                local=max(hot.evaluate(v1,q1)[0]['peak'],held.evaluate(v1,q1)[0]['peak'])
                if abs(local-predicted)>4e-9:raise ArithmeticError('fresh material and world six-jet disagrees with ray')
                if local>=score-8e-7:continue
                if mul==0.:
                    gg=geo;spans=np.ptp(high.invariants(c),axis=0);hm=base_measure;table=base_tab
                else:
                    gg=high.geometry(ac);spans=np.ptp(high.invariants(ac),axis=0);hm=table=None
                gp=joint.gap(gg);old=joint.gap(geo);need=(min(.0007,old-.00002) if old>0 else old+min(.0002,-.1*old))
                mark=mat.mark(shape,v1)[0]
                if gp<need or mark<.3*gg['diameters'][0] or gg['diameters'][1]<=gg['diameters'][0]:
                    rec['attempts'].append([step,mul,'world geometry',gp,mark]);continue
                if np.any(spans>scale_area+5e-5):
                    rec['attempts'].append([step,mul,'area and periods',spans.tolist()]);continue
                if hm is None:
                    hm=high.measure(ac);table=peak.TranslationTable(hm,mat.TIME)
                sh,dd,corr=table.feasible(shift,shift+step*ds,den,iterations=3)
                if dd['value']>den['value']+3e-6 or dd['peak_true_mesh_log_range']>den['peak_true_mesh_log_range']+.00012:
                    rec['attempts'].append([step,mul,'actual full density',dd,corr]);continue
                coarse=exchange.bank(fine,v1,q1)
                sx,sv,_=exchange.refine(raw,shape,v1,q1,exchange.peaks(fine,coarse,20))
                actual=max(local,float(coarse.max()),float(sv.max()))
                if actual>=score-8e-7:
                    contacts=np.unique(np.vstack((contacts,sx[int(np.argmax(sv))])),axis=0)
                    rec['attempts'].append([step,mul,'full held tensor',actual]);continue
                c,v,q,shift,geo,den,score=ac,v1,q1,sh,gg,dd,actual
                target=target+step*mul*dtarget
                contacts=np.unique(np.vstack((contacts,sx)),axis=0);hist.append(np.r_[c.ravel(),v.ravel(),q.ravel(),shift.ravel()])
                rec.update(accepted=step,physical_amplitude=step*mul,confirmed=actual,actual_density=dd,mark=mark)
                break
            if rec['accepted'] or time.monotonic()-start>6350:break
        shape.coeff=c;logs.append(rec);print('STEP',iteration,rec,flush=True)
        if not rec['accepted'] and len(contacts)==before:break
    x=chart.grid(96,32);tt=np.linspace(0,.7,57);s=joint.frozen_layout(raw,shape,tt,x)
    out=np.array([s.transform(h,v,True).reshape(96,32,6,3) for h in tt])
    audit=joint.Evaluation(shape,np.linspace(0,.7,65),170,57,117,55)
    ag=audit.geometry(c);m=audit.measure(c)
    density=[m.price(mat.TIME,shift,k,n) for k,n in ((6,24),(12,40),(20,48),(28,64))]
    fm=fine.evaluate(v,q)[0];m1,pair=mat.mark(shape,v)
    result=dict(source_reconstruction_errors=reconstruction,peak_direction_fd=check,initial_nested=initial,final_nested=score,
        initial_geometry=geo0,held65_geometry=ag,finite_rolling_margin=joint.gap(ag),first_density=den0,
        final_density=den,held65_fejer=density,initial_mark=mark0,final_mark=m1,mark_pair=pair,accepted=len(hist),
        held81_material_tensor=fm,all_material_certificate=joint.atlas_bounds.quantitative_map(np.rint(mat.Q*v).astype(np.int64),mat.Q),
        all_common_spd_lower=mat.positive_metric(q),all_world_lipschitz=post.pr.lip(c,width),
        period_area_span65=np.ptp(audit.invariants(c),axis=0).tolist())
    np.savez_compressed('returned-torus-with-common-spd-and-active-harmonic-origin-controls.npz',
        six=out,phase=tt,world=c,sites=sites,widths=width,material=np.rint(mat.Q*v).astype(np.int64),
        common_coeff=np.rint(mat.Q*q).astype(np.int64),unit=mat.Q,time_knots=mat.TIME,
        density_shifts=shift,actual_world_material_tensor_origin_directions=np.asarray(all_directions),
        history=np.asarray(hist),material_time_extrema=contacts,**model.pressure)
    with open('whole-registered-torus-and-positive-density-peak-directions.json','w') as f:json.dump(dict(summary=result,iterations=logs),f)
    print('RESULT '+json.dumps(result,separators=(',',':')))
if __name__=='__main__':main()
