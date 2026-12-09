"""Repair the 56/256 physical spectrum trial at its actual high-curvature material neighborhoods."""
from finite_spectral_exchange import *
from actual_between_site_two_contacts import approx

def high_trial(read):
    f,root,prior,parent,old,index,_=actual_trial(read)
    frame=read('full_spectral_cone_update_on_the_returned_period_driven_physical_torus_and_its_actual_material_clock.npz')
    ids=np.flatnonzero(frame['tested_steps']==56)
    if len(ids)!=1:raise ArithmeticError('missing cone trial')
    trial=int(ids[0]);gain=frame['gains'][trial]
    if not np.all(gain==56):raise ArithmeticError('time dependent physical gain')
    K=parent+(56*frame['unit_control_update']+128)//256
    info=json.loads((Path('previous')/'joint_finite_step_spectral_cone_and_measured_harmonic_class_world_prices.json').read_text())
    cap=info['trials'][trial]['raw_D']
    key=hashlib.sha256(K[0].astype('<i8').tobytes()).hexdigest()
    if cap!=[42722324,16777216] or info['actual_diameter_certificates'][key]['upper']!=cap:
        raise ArithmeticError('wrong high-gain physical world')
    cap_cache[key]=info['actual_diameter_certificates'][key]
    return f,root,parent,K,frame,trial,cap

def curvature(W):
    T=W[:,1:3];U=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    h=np.einsum('nki,ni->nk',W[:,3:],n)
    II=h[:,[0,1,1,2]].reshape(-1,2,2)
    k,v=np.linalg.eigh(U@II@U.swapaxes(1,2))
    return k,v,U,n

def visited_peaks(P,raw,scale,r):
    K=P*DEN;W=approx(K,raw);val=np.max(abs(curvature(W)[0]),axis=1)*r/scale
    ids=spatial_reps(val,raw,8);peaks=[]
    for i in ids:
        if val[i]<.942:continue
        z=raw[i]
        def neg(y):return -np.max(abs(curvature(approx(K,y))[0]))*r/scale
        opt=minimize(neg,z,method='L-BFGS-B',bounds=list(zip(z-.027,z+.027)),options=dict(maxiter=32,ftol=5e-13))
        if np.isfinite(opt.fun):peaks.append(opt.x%1.)
    return np.array(peaks).reshape(-1,2)

def repair(P,t,f,c,ix,chart,q,H,Astar,BA,r,grid,HB,goal,qg,fun,locked):
    area,da=area_and_gradient(P,BA,True);scale=np.sqrt(Astar/area)
    y,J=mapped(q,t,f,c,ix,chart);B=Basis(y,*SH,1)
    TT=scale*(J@B.jets(P)[:,1:3]);Y=np.linalg.solve(np.linalg.cholesky(H),TT)
    eig=np.linalg.eigvalsh(Y@Y.swapaxes(1,2));e=np.max(abs(eig-1.))
    val,rows=invariants(P,grid,HB,True);eq=[da.ravel(),*[a.ravel() for a in rows]]
    if len(locked):
        z,_=mapped(locked,t,f,c,ix,chart);bb=Basis(z,*SH,0)
        for j in range(len(z)):
            for v in np.eye(3):eq.append(atrow(bb,j,[v]).ravel())
    extra=visited_peaks(P,qg,scale,r)
    # Reject coincident near-duplicates before testing nonlocal chords.
    work=list(qg)
    for v in extra:
        for u in [v,*[(v+np.asarray(d)/np.asarray(SH)/3)%1. for d in ((1,0),(-1,0),(0,1),(0,-1))]]:
            if np.min(np.linalg.norm((np.asarray(work)-u+.5)%1.-.5,axis=1))>1.e-5:work.append(u)
    raw=np.asarray(work);BB=Basis(raw,*SH,2);W=scale*BB.jets(P)
    T=W[:,1:3];G=T@T.swapaxes(1,2);st=Stage(W,None,raw,raw,G,np.zeros((*TARGET,3)),r,fun)
    pr=Projection(eq);dx=np.zeros(3*N);cuts=Cuts(pr,dx)
    k,vec,U,n=curvature(W)
    gamma=np.linalg.solve(G,T@W[:,3:].swapaxes(1,2)).swapaxes(1,2)
    A=[];b=[];risk=r*abs(k)
    for sign in (0,1):
        for i in np.argsort(-risk[:,sign])[:42]:
            if risk[i,sign]<.966:continue
            p=vec[i,:,sign]@U[i];w=p@T[i];h=np.array([p[0]**2,2*p[0]*p[1],p[1]**2])
            g=h@gamma[i];co=r*np.sign(k[i,sign]);v=co*n[i];rk=risk[i,sign]
            loads=[np.zeros(3),-g[0]*v-2*rk*p[0]*w,-g[1]*v-2*rk*p[1]*w,*[z*v for z in h]]
            A.append(scale*atrow(BB,i,loads));b.append(.988-rk)
    for side,sg in ((0,-1.),(1,1.)):
        er=sg*r*st.edge[:,side]
        for i in spatial_reps(er,raw,20):
            if er[i]<.958:continue
            j=int(st.ids[i,side]);d=W[j,0]-W[i,0];den=d@d
            if den<1e-10:continue
            h=st.edge[i,side];a=2*(n[i]-h*d)/den;g=2*np.linalg.solve(G[i],T[i]@d)/den
            A.append(sg*r*scale*(atrow(BB,i,[-a,-g[0]*n[i],-g[1]*n[i]])+atrow(BB,j,[a])));b.append(.988-er[i])
    if t==0.:
        ii,jj,_=extreme_pairs(W[:,0],25)
        for i,j in zip(ii,jj):
            d=W[i,0]-W[j,0];leng=np.linalg.norm(d);w=d/leng
            A.append(scale*(atrow(BB,int(i),[w])-atrow(BB,int(j),[w])));b.append(10*r-.0015-leng)
    cuts.extend(A,b)
    for _ in range(7):
        dx=cuts.solve()
        rr=spectral_rows(B,J,scale,TT,H,dx,e+.0028)
        if not rr:break
        cuts.extend([o[1] for o in rr],[o[2] for o in rr])
    change=dx.reshape(*SH,3)
    if np.max(abs(pr.eq@dx))>2.e-6 or not np.isfinite(change).all():raise ArithmeticError('area or invariant row')
    return change,[len(A),float(risk.max()),float(np.max(abs(st.edge))*r),e,float(np.linalg.norm(change,axis=2).max())],extra

def main():
    ctx.prec=178;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda name:np.load(p/name)
    f,K0,unused_parent,K,frame,trial,proved_cap=high_trial(read)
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
    pr=frame['prices'][trial];hot=np.unique(np.r_[np.argsort(pr[:,0])[:10],np.argsort(-pr[:,1])[:10],np.argsort(-np.max(pr[:,2:],axis=1))[:20]])
    times=np.unique(np.r_[np.linspace(0,1,61),ts[:12],hit,frame['held'][hot],ts[[0,1,2,138,139,140,141,142]],tau])
    q=points((39,45),.19);H=reference(K0,f,tau,kt,mc,q,root,Astar,BA)[0]
    hot=np.asarray(point_gate['sites'][0]['coordinates'][2:4])
    local=np.asarray([(hot+np.array([i,j])/np.asarray(SH)/7.)%1 for i in (-2,-1,0,1,2) for j in (-2,-1,0,1,2)])
    qg=np.unique(np.vstack((points((39,45),.335),x,local)),axis=0)
    grid=(33,39);HB=Basis(points(grid),*SH,1);goal=invariants(Pstar,grid,HB)
    dirs=[];diagnostics=[];peak_sites=[];fun=compiled()
    for i,t in enumerate(times):
        dx,diag,pks=repair(mix(ts,t,K)/DEN,t,f,c,ix,u,q,H,Astar,BA,r,grid,HB,goal,qg,fun,anchors if t==0 or t==1 else [])
        peak_sites.extend(pks)
        dirs.append(dx);diagnostics.append(diag)
        if i%12==0:print('full Cartesian net constraint exchange',i,len(times),diag[:8],flush=True)
    dirs=np.array(dirs)
    increment=np.asarray([np.rint(DEN*mix(times,t,dirs)).astype(np.int64) for t in ts])
    # Endpoint locks constrain the differential. All final signed witnesses use actual positions.
    qh=points((49,55),.619);HH=reference(K0,f,tau,kt,mc,qh,root,Astar,BA)[0]
    raw=np.unique(np.vstack((points((49,55),.771),x,local,np.asarray(peak_sites).reshape(-1,2).round(6))),axis=0)
    # A single representative per fine spatial bin avoids ill-conditioned duplicate chords.
    _,ord0=np.unique(np.rint(raw*36000).astype(np.int64),axis=0,return_index=True);raw=raw[np.sort(ord0)];BB=Basis(raw,*SH,2)
    test=np.unique(np.r_[times,ts[::5],(np.arange(68)+.43)/68,1.]);part=np.unique(np.r_[hit[::3],np.linspace(0,1,32),ts[[0,139,140,141,-1]],tau])
    hg=(43,47);bh=Basis(points(hg),*SH,1);target=invariants(Pstar,hg,bh);gs=gauss10();frozen=moments(I(K0[0]/DEN),gs,2)
    rec=[];allp=[];curves=[];gains=[]
    def evaluate(hstep,gain):
        cand=K+(gain[:,None,None,None]*increment+128)//256;dn,dd=true_cap(cand[0]);D=arb(int(dn))/int(dd)
        rr=dn/(10*dd)*np.sqrt(Astar/area_and_gradient(cand[0]/DEN,BA));vv=[]
        for t in test:
            P=mix(ts,t,cand)/DEN;s=np.sqrt(Astar/area_and_gradient(P,BA));y,J=mapped(qh,t,f,c,ix,u)
            T=s*(J@Basis(y,*SH,1).jets(P)[:,1:3])
            W=s*BB.jets(P);G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
            st=Stage(W,None,raw,raw,G,np.zeros((*TARGET,3)),rr,fun)
            vv.append([*range0(T@T.swapaxes(1,2),HH),*st.price[2:]])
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
    amplitudes=(0,96,176,224,256,320,400)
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
        return z['metric']+35*max(0.,max(z['geometry'])-.997)+.8*max(np.array(z['intrinsic'])*[1,1,2,2,2,1])+.85*z['intrinsic'][-1]
    ok=[i for i,z in enumerate(rec) if i and min(z['signed'])>.303 and arb(z['image_motion_lower'])>0 and
        max(z['geometry'])<.9999 and z['metric']<.39861 and z['intrinsic'][-1]<.1762 and z['class_pair_log_span']<.1797]
    sel=min(ok,key=lambda i:merit(rec[i])) if ok else 0;kind='simultaneous' if sel else 'parent'
    if not sel and (geo.get('strict_obstruction') or max(base['geometry'])>=1.):
        repair_candidates=[i for i,z in enumerate(rec[1:],1) if min(z['signed'])>.301 and arb(z['image_motion_lower'])>0
                and max(z['geometry'])<max(base['geometry'])-.00003 and z['metric']<base['metric']+.012
                and z['intrinsic'][2]<base['intrinsic'][2]+.001]
        if repair_candidates:
            sel=min(repair_candidates,key=lambda i:max(rec[i]['geometry']));kind='geometry-first'
    step=rec[sel]['step'];inc=(gains[sel][:,None,None,None]*increment+128)//256
    pos=positive_area_every_time(dict(controls=K+inc,denominator=DEN))
    np.savez_compressed(o/'off_grid_curvature_repair_of_the_large_fifty_six_over_256_true_spectral_cone_world.npz',
                        increment=inc,unit_control_update=increment,work=times,held=test,tested_steps=[z['step'] for z in rec],prices=allp,
                        diagnoses=diagnostics,selected=sel,gains=gains,harmonic_times=part,
                        class_histories=curves,clock_layers=u['layers'],clock_nodes=u['nodes'],weights=wts,denominator=int(u['denominator']))
    report(o,'true_geometry_repair_of_the_larger_period_improving_quintic_torus_world.json',
           dict(world_variables=3*N,material_torus_shape=SH,time_controls=len(times),target_time=tau,
                actual_diameter_certificates=cap_cache,class_vector=[11,12],clock="actual returned positive layers",two_endpoint_baseline=sg,parent_strict_obstruction=geo.get('strict_obstruction'),selection=kind,positive_area=str(pos),trials=rec,selected=sel))
if __name__=='__main__':main()
