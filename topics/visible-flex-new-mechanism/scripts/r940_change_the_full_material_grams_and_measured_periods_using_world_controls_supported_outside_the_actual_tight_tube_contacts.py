"""Continue actual physical descent using controls whose complete spline supports avoid tight geometric contacts."""
from finite_spectral_exchange import *
from off_grid_period_repair import high_trial,visited_peaks
from scipy.ndimage import distance_transform_edt

class SupportedProjection(Projection):
    def __init__(self,eq,mask):
        self.eq=np.asarray(eq).reshape(len(eq),-1)
        self.mask=np.repeat(mask.ravel(),3)
        self.z=self.solve_unconstrained(self.eq)
        self.inv=np.linalg.pinv(self.eq@self.z.T,rcond=1.e-11,hermitian=True)
    def solve_unconstrained(self,rows):
        return self.mask*inverse(rows*self.mask)
    def apply(self,rows):
        v=self.solve_unconstrained(rows)
        return v-(v@self.eq.T@self.inv)@self.z

def safe_controls(P,scale,r,raw,fun,t,locked):
    peaks=visited_peaks(P,raw,scale,r);z=np.vstack((raw,peaks))
    W=scale*Basis(z,*SH,2).jets(P);T=W[:,1:3];G=T@T.swapaxes(1,2)
    st=Stage(W,None,z,z,G,np.zeros((*TARGET,3)),r,fun)
    active=[z[np.max(abs(st.k),axis=1)*r>.974],peaks]
    for side,sg in ((0,-1.),(1,1.)):
        h=np.flatnonzero(sg*r*st.edge[:,side]>.975)
        if len(h):active.extend((z[h],z[st.ids[h,side]]))
    if len(locked):active.append(locked)
    u=np.vstack(active);block=np.zeros(SH,bool)
    ix=np.floor((u%1.)*np.asarray(SH)).astype(int)
    for i in range(-3,5):
        for j in range(-3,5):block[(ix[:,0]+i)%SH[0],(ix[:,1]+j)%SH[1]]=True
    return block,peaks
def weights(block):
    n,m=SH
    if not np.any(block):return np.ones(SH)
    distance=distance_transform_edt(np.tile(~block,(3,3)))[n:2*n,m:2*m]
    s=np.clip(distance/3,0,1)
    return s*s*(3-2*s)

def joint_direction(P,t,f,c,ix,chart,q,H,Astar,BA,r,grid,HB,goal,qg,fun,locked,mask,cuts_type=Cuts):
    y,J=mapped(q,t,f,c,ix,chart);B=Basis(y,*SH,1)
    area,da=area_and_gradient(P,BA,True);scale=np.sqrt(Astar/area)
    T=scale*(J@B.jets(P)[:,1:3]);Y=np.linalg.solve(np.linalg.cholesky(H),T)
    ew=np.linalg.eigvalsh(Y@Y.swapaxes(1,2));err=np.max(abs(ew-1.))
    # Homotopy towards the single fixed actual embedded comparison tensor.
    target_peak=max(.15,err-min(.040,.125*err))
    ft,gr=invariants(P,grid,HB,True)
    debt=ft-goal;eq=[da.ravel()]
    if len(locked):
        z,_=mapped(locked,t,f,c,ix,chart);C=Basis(z,*SH,0)
        for i in range(len(z)):
            for v in np.eye(3):eq.append(atrow(C,i,[v]).ravel())
    proj=SupportedProjection(eq,mask)
    wanted=clip_rows(T,H,.19);errs=np.max(abs(ew-1),axis=1)
    w=(.18+5*(errs/max(.12,err))**6)/len(q);w/=max(w.sum(),1.e-6)
    load=scale*w[:,None,None]*(J.swapaxes(1,2)@(wanted-T))
    grad=(B.b[1].T@load[:,0]+B.b[2].T@load[:,1]).ravel()
    raw=fit_coframe(grad[None],B,J,scale,w,proj)
    D=gr[[0,1,5]].reshape(3,-1);Z=proj.apply(D);S=D@Z.T
    mu=np.linalg.pinv(S,rcond=4.e-5,hermitian=True)@(-.42*debt[[0,1,5]]-D@raw)
    raw+=mu@Z
    amp=np.max(np.linalg.norm(raw.reshape(-1,3),axis=1))
    raw*=min(1.,.13/max(amp,1.e-15))
    cuts=cuts_type(proj,raw)
    V=Basis(qg,*SH,2);W=scale*V.jets(P)
    G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    st=Stage(W,None,qg,qg,G,np.zeros((*TARGET,3)),r,fun)
    rows=[];bounds=[]
    for side,sg in ((0,-1.),(1,1.)):
        ratios=sg*r*st.edge[:,side]
        for i in spatial_reps(ratios,qg,18):
            j=int(st.ids[i,side]);d=st.X[j]-st.X[i];d2=d@d
            if d2<1.e-12:continue
            k=st.edge[i,side];n=st.N[i]
            a=2*(n-k*d)/d2;b=2*np.linalg.solve(G[i],st.T[i]@d)/d2
            row=atrow(V,i,[-a,-b[0]*n,-b[1]*n])+atrow(V,j,[a])
            rows.append(sg*r*scale*row);bounds.append(.994-ratios[i])
    if t==0.:
        # These are actual material surface positions. The control hull enters only in
        # the subsequent independent all-patch diameter certificate.
        near_a,near_b,_=extreme_pairs(W[:,0],28)
        for i,j in zip(near_a,near_b):
            chord=W[i,0]-W[j,0];length=np.linalg.norm(chord)
            if length<1.e-8:continue
            axis=chord/length
            rows.append(scale*(atrow(V,int(i),[axis])-atrow(V,int(j),[axis])))
            bounds.append(10*r-.00012-length)
    for k,(A,e) in enumerate(zip(gr,debt)):
        for sign in (-1.,1.):
            rows.append(sign*A);bounds.append(max(.0004,abs(e)*(.68 if k==5 else .99))-sign*e)
    cuts.extend(rows,bounds);dx=cuts.solve()
    for epoch in range(10):
        cones=spectral_rows(B,J,scale,T,H,dx,target_peak)
        geom=focal_cuts(st,V,dx,scale)
        if not cones and not geom:break
        combined=cones+geom
        cuts.extend([z[1] for z in combined],[z[2] for z in combined]);dx=cuts.solve()
    eqerr=np.max(abs(proj.eq@dx));violation=max(0.,np.max(cuts.rows@dx-cuts.b,initial=0))
    if eqerr>2.e-6 or not np.isfinite(dx).all() or np.max(abs(dx.reshape(*SH,3)[mask==0]),initial=0)>1.e-12:raise ArithmeticError('finite spectral step lost equality')
    return dx.reshape(*SH,3),[len(cuts.b),eqerr,violation,err,*st.price,*debt]

def receiver(read):
    f,root,second,high,prior,trial,_=high_trial(read)
    frame=read('off_grid_curvature_repair_of_the_large_fifty_six_over_256_true_spectral_cone_world.npz')
    rec=json.loads((Path('previous')/'true_geometry_repair_of_the_larger_period_improving_quintic_torus_world.json').read_text())
    k=int(frame['selected']);price=rec['trials'][k]
    if rec['selection']=='simultaneous' and max(price['geometry'])<1:
        K=high+frame['increment'];label='repaired high-gain image'
    else:
        rec=json.loads((Path('previous')/'joint_finite_step_spectral_cone_and_measured_harmonic_class_world_prices.json').read_text())
        frame=prior;k=int(frame['selected']);price=rec['trials'][k]
        if not rec['selection']=='simultaneous' or max(price['geometry'])>=1:raise ArithmeticError('missing feasible finite physical seed')
        K=second+frame['increment'];label='accepted finite spectral update'
    key=hashlib.sha256(K[0].astype('<i8').tobytes()).hexdigest()
    cap_cache[key]=rec['actual_diameter_certificates'][key]
    print('actual physical seed for compactly supported harmonic and full Gram update',label,k,price['metric'],flush=True)
    return f,root,K,frame,k,label
def main(*, direction=joint_direction, steps=(0,8,24,56,112,192,256), prefix=""):
    ctx.prec=178;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda name:np.load(p/name)
    f,K0,K,frame,trial,seed_label=receiver(read)
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    g=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    u=dict(layers=frame['clock_layers'],nodes=frame['clock_nodes'],denominator=frame['denominator'])
    old=read('whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    geo=json.loads((p/'the_actual_all_time_geometric_status_of_the_period_driven_second_twenty_four_over_256_world.json').read_text())
    point_gate=json.loads((p/'actual_spline_initial_diameter_and_curvature_at_the_persistent_cell_centers_of_the_full_physical_step.json').read_text())
    geo['strict_obstruction']=bool(geo['strict_obstruction'] or point_gate['strict_failure'])
    geo['contacts']+= [dict(kind=0,coordinates=row['coordinates'],ratio=row['true_ratio_lower']) for row in point_gate['sites'][:8]]
    ts=f['time'];ix=int(h['shear_parent']);kt=c['time'];mc=c['chart'][ix]/int(c['chart_denominator'])
    BA=Basis(points((79,87),.452),*SH,1);Astar=area_and_gradient(K0[0]/DEN,BA)
    tau=float(g['section']);root=g['layers']/int(g['denominator']);Pstar=mix(ts,tau,K0)/DEN
    dn,dd=true_cap(K[0]);r=dn/(10*dd)*np.sqrt(Astar/area_and_gradient(K[0]/DEN,BA))
    gs0=gauss10();a0=moments(I(K[0]/DEN),gs0,2);a1=moments(I(K[-1]/DEN),gs0,2)
    low=(a0[0]/a1[1]).sqrt().lower();high=(a0[1]/a1[0]).sqrt().upper()
    wts=frame['weights'];sg,idx=signed(K,f,c,ix,list(u['layers']),low,high,arb(dn)/dd,wts)
    if min(sg)<=.3:raise ArithmeticError('stored simultaneous material witnesses do not clear the true diameter')
    anchors=points((25,29))[np.unique(np.concatenate(idx))]
    hit,x=work_coordinates(geo['contacts'],ts)
    pr=frame['prices'][trial];hot=np.unique(np.r_[np.argsort(pr[:,0])[:10],np.argsort(-pr[:,1])[:10]])
    times=np.unique(np.r_[np.linspace(0,1,38),hit,frame['held'][hot],ts[[0,1,2,138,139,140,141,142]],tau])
    q=points((39,45),.19);H=reference(K0,f,tau,kt,mc,q,root,Astar,BA)[0]
    hot=np.asarray(point_gate['sites'][0]['coordinates'][2:4])
    local=np.asarray([(hot+np.array([i,j])/np.asarray(SH)/7.)%1 for i in (-2,-1,0,1,2) for j in (-2,-1,0,1,2)])
    qg=np.unique(np.vstack((points((39,45),.335),x,local)),axis=0)
    grid=(33,39);HB=Basis(points(grid),*SH,1);goal=invariants(Pstar,grid,HB)
    dirs=[];diagnostics=[];fun=compiled()
    danger=[];all_peaks=[]
    for j,t in enumerate(times):
        P=mix(ts,t,K)/DEN;scale=np.sqrt(Astar/area_and_gradient(P,BA))
        marks=mapped(anchors,t,f,c,ix,u)[0] if t==0 or t==1 else []
        bb,pp=safe_controls(P,scale,r,qg,fun,t,marks);danger.append(bb);all_peaks.extend(pp)
    for j,t in enumerate(times):
        block=np.any(danger[max(0,j-1):min(len(times),j+2)],axis=0)
        mask=weights(block)
        dx,diag=direction(mix(ts,t,K)/DEN,t,f,c,ix,u,q,H,Astar,BA,r,grid,HB,goal,qg,fun,
                     anchors if t==0 or t==1 else [],mask)
        dirs.append(dx);diagnostics.append([float(np.mean(mask==0)),*diag])
        if j%12==0:print('actual inactive-control fraction and harmonic response',j,len(times),diagnostics[-1][:7],flush=True)
    dirs=np.array(dirs)
    increment=np.asarray([np.rint(DEN*mix(times,t,dirs)).astype(np.int64) for t in ts])
    # Endpoint locks constrain the differential. All final signed witnesses use actual positions.
    qh=points((49,55),.619);HH=reference(K0,f,tau,kt,mc,qh,root,Astar,BA)[0]
    raw=np.unique(np.vstack((points((51,57),.771),x,local,np.asarray(all_peaks).reshape(-1,2))),axis=0)
    _,ii=np.unique(np.rint(raw*36000).astype(np.int64),axis=0,return_index=True);raw=raw[np.sort(ii)];BB=Basis(raw,*SH,2)
    test=np.unique(np.r_[times,ts[::5],(np.arange(68)+.43)/68,1.]);part=np.unique(np.r_[hit[::3],np.linspace(0,1,32),ts[[0,139,140,141,-1]],tau])
    hg=(43,47);bh=Basis(points(hg),*SH,1);target=invariants(Pstar,hg,bh);gs=gauss10();frozen=moments(I(K0[0]/DEN),gs,2)
    rec=[];allp=[];curves=[];gains=[];physical_witnesses=[]
    def evaluate(hstep,gain):
        cand=K+(gain[:,None,None,None]*increment+128)//256;dn,dd=true_cap(cand[0]);D=arb(int(dn))/int(dd)
        rr=dn/(10*dd)*np.sqrt(Astar/area_and_gradient(cand[0]/DEN,BA));vv=[];feet=[]
        for t in test:
            P=mix(ts,t,cand)/DEN;s=np.sqrt(Astar/area_and_gradient(P,BA));y,J=mapped(qh,t,f,c,ix,u)
            T=s*(J@Basis(y,*SH,1).jets(P)[:,1:3])
            W=s*BB.jets(P);G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
            st=Stage(W,None,raw,raw,G,np.zeros((*TARGET,3)),rr,fun)
            vv.append([*range0(T@T.swapaxes(1,2),HH),*st.price[2:]])
            k0=np.unravel_index(np.argmax(abs(st.k)),st.k.shape)[0]
            i,j=np.unravel_index(np.argmax(abs(st.edge)),st.edge.shape)
            feet.append([*raw[k0],*raw[i],*raw[int(st.ids[i,j])]])
        physical_witnesses.append(feet)
        vv=np.asarray(vv);allp.append(vv);lo,hi=vv[:,0].min(),vv[:,1].max();e=max(1.-lo,hi-1.)
        hf=np.array([invariants(mix(ts,t,cand)/DEN,hg,bh) for t in part])
        debt=np.max(abs(hf-target),axis=0)
        a=moments(I(cand[0]/DEN),gs,2);b=moments(I(cand[-1]/DEN),gs,2)
        sl=(a[0]/b[1]).sqrt().lower();su=(a[1]/b[0]).sqrt().upper()
        sg,labels=signed(cand,f,c,ix,list(u['layers']),sl,su,D,wts)
        ab=(arb(motion_interval(cand,old['motion_weights'],f['registered_shift'][-1],sl,su,D)[2])*(frozen[0]/a[1]).sqrt()).lower()
        geom=vv[:,2:].max(0);Dphys=D*(frozen[1]/a[0]).sqrt()
        item=dict(step=hstep,spectrum=[float(lo),float(hi)],metric=float(e),geometry=geom.tolist(),intrinsic=debt.tolist(),
                  raw_D=[int(dn),int(dd)],physical_D_bound=str(Dphys.upper()),signed=sg,labels=labels,image_motion_lower=str(ab))
        j0=int(np.argmin(abs(part-ts[0])));j1=int(np.argmin(abs(part-ts[140])))
        if part[j0]!=ts[0] or part[j1]!=ts[140]:raise ArithmeticError('the two measured physical knots must be sampled')
        item['class_pair_log_span']=float(abs(hf[j1,-1]-hf[j0,-1]))
        rec.append(item);curves.append(hf);gains.append(gain.copy())
        print('actual current world response to its full marked (11,12) energy and fixed metric',item,flush=True)
    amplitudes=steps
    for hstep in amplitudes:evaluate(hstep,np.full(len(ts),hstep,dtype=np.int64))
    base=rec[0]
    # Local schedules retain both endpoint gains. A fresh all-time price checks each new interpolated physical world.
    local_eps=np.array([np.maximum(1-z[:,0],z[:,1]-1) for z in allp])
    geo_cost=np.array([np.max(z[:,2:],axis=1) for z in allp])
    class_cost=np.array([np.interp(test,part,abs(z[:,-1]-target[-1])) for z in curves])
    cost=local_eps+.82*class_cost+45*np.maximum(0.,geo_cost-.9945)
    ind=np.argmin(cost,axis=0)
    local=np.asarray(amplitudes)[ind]
    possible=[i for i,z in enumerate(rec) if min(z['signed'])>.302 and max(z['geometry'])<1.]
    end=amplitudes[min(possible,key=lambda i:rec[i]['metric']+.7*rec[i]['intrinsic'][-1])] if possible else 0
    for j,width in enumerate((1.8,4.)):
        ranged=np.interp(ts,test,local);smooth=gaussian_filter1d(ranged,width,mode='nearest')
        gf=np.rint(smooth).astype(np.int64);gf[[0,-1]]=end
        evaluate(-1-j,gf)
    def merit(z):
        return z['metric']+16*max(0.,max(z['geometry'])-.997)+.8*max(np.array(z['intrinsic'])*[1,1,2,2,2,1])+.85*z['intrinsic'][-1]
    ok=[i for i,z in enumerate(rec) if min(z['signed'])>.301 and arb(z['image_motion_lower'])>0 and
        max(z['geometry'])<min(1.,max(.9997,max(base['geometry'])+.00004)) and
        z['intrinsic'][2]<=base['intrinsic'][2]+.00015 and
        z['intrinsic'][-1]<=base['intrinsic'][-1]-.00001 and
        z['metric']<=base['metric']-.00005 and
        z['class_pair_log_span']<=max(.001,base['class_pair_log_span']-.00001)]
    sel=min(ok,key=lambda i:merit(rec[i])) if ok else 0;kind='simultaneous' if sel else 'parent'
    if not sel and (geo.get('strict_obstruction') or max(base['geometry'])>=1.):
        repair=[i for i,z in enumerate(rec[1:],1) if min(z['signed'])>.301 and arb(z['image_motion_lower'])>0
                and max(z['geometry'])<max(base['geometry'])-.00003 and z['metric']<base['metric']+.012
                and z['intrinsic'][2]<base['intrinsic'][2]+.001]
        if repair:
            sel=min(repair,key=lambda i:max(rec[i]['geometry']));kind='geometry-first'
    step=rec[sel]['step'];inc=(gains[sel][:,None,None,None]*increment+128)//256
    pos=positive_area_every_time(dict(controls=K+inc,denominator=DEN))
    np.savez_compressed(o/(prefix+'entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz'),
                        increment=inc,unit_control_update=increment,work=times,held=test,tested_steps=[z['step'] for z in rec],prices=allp,
                        diagnoses=diagnostics,selected=sel,gains=gains,harmonic_times=part,
                        class_histories=curves,objective_peak_coordinates=np.asarray(physical_witnesses)[sel],protected_focal_sites=np.asarray(all_peaks).reshape(-1,2),clock_layers=u['layers'],clock_nodes=u['nodes'],weights=wts,denominator=int(u['denominator']))
    report(o,prefix+'actual_masked_full_coframe_and_two_period_response_with_spatially_fixed_tight_spline_patches.json',
           dict(physical_seed=seed_label,world_variables=3*N,material_torus_shape=SH,time_controls=len(times),target_time=tau,
                actual_diameter_certificates=cap_cache,class_vector=[11,12],clock="actual returned positive layers",two_endpoint_baseline=sg,parent_strict_obstruction=geo.get('strict_obstruction'),selection=kind,positive_area=str(pos),trials=rec,selected=sel))
if __name__=='__main__':main()
