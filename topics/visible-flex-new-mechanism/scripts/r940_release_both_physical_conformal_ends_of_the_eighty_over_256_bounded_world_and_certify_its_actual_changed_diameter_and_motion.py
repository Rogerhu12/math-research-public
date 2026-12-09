"""Use actual end shape variables after the 80/256 feasible-cone pressure step, then certify their new physical diameter and motions."""
from end_fixed_conformal import *
from endpoint_conformal_proof import end_proof
from scipy.optimize import linprog
from time_dependent_material_clocks_of_frozen_section import world_nodes
from section_bending import procrustes

def multiplier(st,b):
    u,d=coordinates(b,st.Xi);w=st.mu/u**2;w/=w.sum()
    return 1./np.sqrt((st.mu/u**2).sum()),w@(d/u[:,None])

def endpoint_diameter_rows(st,b):
    u,du=coordinates(b,st.Xi);s,ds=multiplier(st,b)
    Y=(st.Xi-np.sum(st.Xi**2,axis=1)[:,None]*b)/u[:,None]
    pairs=set()
    for i in np.linspace(0,len(Y)-1,29,dtype=int):
        for _ in range(3):
            j=int(np.argmax(np.sum((Y-Y[i])**2,axis=1)));pairs.add(tuple(sorted((i,j))));i=j
    ix=np.array(sorted(pairs));i,j=ix.T
    d=s*st.s*np.linalg.norm(Y[i]-Y[j],axis=1)
    grad=d[:,None]*(ds-.5*(du[i]/u[i,None]+du[j]/u[j,None]))
    return d,grad

def fit_endpoint(st,initial):
    b=np.zeros(3);history=[];d0=endpoint_diameter_rows(st,b)[0].max()
    def objective(b):
        p=st.state(b);k=endpoint_diameter_rows(st,b)[0].max()/d0 if initial else 1.
        e=max(1-p[0],p[1]-1);g=k*max(p[2:4])
        return e+12*max(0.,g-.9985)+.55*(k-1),[e,g,k]
    old,bas=objective(b)
    for _ in range(10):
        p,e,dl,g,dg=st.state(b,True);d,dd=endpoint_diameter_rows(st,b)
        k=d.max()/d0 if initial else 1.
        rows=[];rhs=[]
        for x,v in zip(e,dl):rows.append([*v,-1.,0.,0.]);rhs.append(-x)
        for x,v in zip(g,dg):rows.append([*(k*v),0.,-1.,x if initial else 0.]);rhs.append(.9985-k*x)
        if initial:
            for x,v in zip(d,dd):rows.append([*(v/d0),0.,0.,-1.]);rhs.append(k-x/d0)
        trust=.018
        fit=linprog([0,0,0,1.,12.,.55 if initial else 0.],A_ub=rows,b_ub=rhs,
                     bounds=[(max(-trust,-.055-b[j]),min(trust,.055-b[j])) for j in range(3)]+
                            [(0,None),(0,None),(-.025,.025) if initial else (0,0)],method='highs')
        if not fit.success:break
        step=fit.x[:3];ans=None
        for a in (1.,.5,.25,.125,.0625):
            y=np.rint(BDEN*(b+a*step))/BDEN;score,v=objective(y)
            if score<old-1.e-7 and (ans is None or score<ans[0]):ans=(score,y,v)
        if ans is None:break
        old,b,val=ans;history.append([*b,*val])
    return b,bas,history

def full_main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda n:np.load(p/n)
    f,source,parent,_,_,_=receiver(read)
    u=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    rec=json.loads((p/'feasible_jet_actual_masked_full_coframe_and_two_period_response_with_spatially_fixed_tight_spline_patches.json').read_text())
    jj=np.flatnonzero(u['tested_steps']==80)
    if len(jj)!=1:raise ArithmeticError('wrong finite physical trial bank')
    j=int(jj[0]);row=rec['trials'][j];K=parent+(u['gains'][j,:,None,None,None]*u['unit_control_update']+128)//256
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    gs=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    ts=f['time'];ix=int(h['shear_parent']);tau=float(gs['section'])
    BA=Basis(points((79,87),.452),*SH,1);astar=area_and_gradient(source[0]/DEN,BA)
    QH=points((49,55),.619);H=reference(source,f,tau,c['time'],c['chart'][ix]/int(c['chart_denominator']),QH,
                                         gs['layers']/int(gs['denominator']),astar,BA)[0]
    chart=dict(layers=u['clock_layers'],nodes=u['clock_nodes'],denominator=int(u['denominator']))
    raw=np.vstack((points((51,57),.771),u['protected_focal_sites'],u['objective_peak_coordinates'].reshape(-1,2)))
    _,nidx=np.unique(np.rint((raw%1)*1.e7).astype(int),axis=0,return_index=True);raw=raw[np.sort(nidx)]
    fun=compiled();nd,dd=row['raw_D'];Dprior=nd/dd*np.sqrt(astar/area_and_gradient(K[0]/DEN,BA))
    old=u['prices'][j];idx=np.unique(np.r_[np.argsort(-np.maximum(1-old[:,0],old[:,1]-1))[:12],np.argsort(-old[:,2:4].max(1))[:10]])
    nodes=np.unique(np.r_[np.linspace(0,1,34),ts[:7],tau,ts[137:144],u['held'][idx]])
    times=np.unique(np.r_[nodes,u['held'][::3],(np.arange(74)+.313)/74,1.])
    data=[Station(mix(ts,t,K)/DEN,t,QH,H,raw,BA,Dprior/10,f,c,ix,chart,astar,fun) for t in times]
    st0,st1=data[0],data[-1];e0,b0,l0=fit_endpoint(st0,True);e1,b1,l1=fit_endpoint(st1,False)
    print('independently free endpoint responses, and their raw Mobius parameters',b0,l0[-1:] or b0,b1,l1[-1:] or b1,flush=True)
    q=points((25,29));xs=[]
    for k in (0,-1):
        cs=[m[k]/int(u['denominator']) for m in u['clock_layers']]+[c['chart'][ix][k]/int(c['chart_denominator'])]
        xs.append(world_nodes(K[k],q,cs,f['registered_shift'][k]))
    w=u['weights']
    def approx(B):
        rr,h=price(data,nodes,B);d0=endpoint_diameter_rows(st0,np.zeros(3))[0].max()
        k=endpoint_diameter_rows(st0,B[0])[0].max()/d0
        rr['geometry']=(k*np.array(rr['geometry'])).tolist();rr['initial_diameter_factor']=k
        ends=[]
        for st,x,b in ((st0,xs[0],B[0]),(st1,xs[1],B[-1])):
            sf,_=multiplier(st,b);den,_=coordinates(b,x)
            ends.append(st.s*sf*(x-np.sum(x*x,axis=1)[:,None]*b)/den[:,None])
        signs=[procrustes(ends[0],ends[1],m/m.sum())[j]/(Dprior*k) for j,m in enumerate(w)]
        rr['sampled_signed']=signs
        score=merit(rr)+9*max(0.,.303-min(signs))
        return score,rr,h
    zero=np.zeros((len(nodes),3));base_score,base,baseh=approx(zero)
    # A release at either end has its own new initial radius, even for middle phases.
    B=zero;score=base_score;head=None
    for width in (.18,.37,.62):
        u0=np.maximum(0,1-nodes/width);u1=np.maximum(0,1-(1-nodes)/width)
        zone=u0[:,None]**2*(3-2*u0[:,None])*e0+u1[:,None]**2*(3-2*u1[:,None])*e1
        for gain in (1.,.5,.25,.125):
            cand=np.rint(BDEN*gain*zone)/BDEN;val,rr,hh=approx(cand)
            if val<score-1.e-7:score=val;B=cand.copy();head=[width,gain]
    work=[st for i,st in enumerate(data) if st.t in nodes or i%4==1]
    steps=[]
    for it in range(6):
        k=endpoint_diameter_rows(st0,B[0])[0].max()/endpoint_diameter_rows(st0,np.zeros(3))[0].max()
        direction=model(work,nodes,B,.018,.9988/k)
        alt=None
        for gain in (1.,.5,.25,.125):
            y=np.rint(BDEN*(B+gain*direction))/BDEN;v,rr,hh=approx(y)
            if v<score-2.e-6 and (alt is None or v<alt[0]):alt=(v,y,rr,hh,gain)
        if alt is None:break
        score,B,changed,hist,gain=alt;steps.append([it,gain,changed])
    _,changed,hist=approx(B);integer=np.rint(BDEN*B).astype(np.int64);pole=exact_pole_margin(K,integer)
    proof=end_proof(K,source,f,c,ix,chart,integer[[0,-1]],w)
    # The exact diameter upper is used here to reprice all finite geometry sites.
    ratio=float(arb(proof['initial_physical_diameter']).upper())/Dprior
    truegeom=(ratio*np.max(hist[:,2:4],axis=0)).tolist()
    note=dict(physical_parent='actual finite 80/256 jet-bounded nonzero update',index=j,old_record=row,
              base=base,selected=changed,geometric_ratios_at_own_directed_diameter= truegeom,
              selected_endpoint_start=head,endpoint_histories=[l0,l1],interior_steps=steps,
              exact_endpoint_proof=proof,global_pole_margin=pole,
              peak_times=[float(times[np.argmax(np.maximum(1-v[:,0],v[:,1]-1))]) for v in (baseh,hist)],
              geometric_peak_times=times[np.argmax(hist[:,2:4],axis=0)].tolist())
    print('true new released-start and released-end conformal world',head,base,changed,truegeom,
          proof['initial_physical_diameter'],[s['lower'] for s in proof['signed']],proof['image_motion'],note['peak_times'],flush=True)
    np.savez_compressed(o/'released_physical_endpoint_and_intermediate_conformal_maps_on_the_actual_eighty_over_256_supported_world.npz',
                        knots=nodes,centers=integer,denominator=BDEN,held=times,prices=hist,parent_index=j)
    report(o,'the_changed_torus_after_two_released_physical_conformal_endpoints_and_their_full_directed_motion_bounds.json',note)
if __name__=='__main__':full_main()
