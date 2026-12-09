"""Solve one measured anisotropic world direction and reprice the actual changed integer nets."""
from affine_conformal_rows import *
from time_dependent_material_clocks_of_frozen_section import world_nodes

def controls(ts,knots,cc):
    c=np.stack([np.interp(ts,knots,a) for a in cc.T],axis=1)
    return np.rint(c*Q).astype(np.int64)

def net(K,coef):
    M=np.tensordot(coef,E.astype(np.int64),axes=([1],[0]))
    if int(abs(K).max())*int(np.max(abs(M)))*3+Q>=2**62:raise OverflowError('affine integer product')
    return K+((K@M[:,None].swapaxes(-1,-2)+Q//2)//Q)

def price(K,ts,times,context,with_periods=()):
    hist=[];energy=[]
    for t in times:
        st=Sheet(mix(ts,t,K)/DEN,t,context)
        which=t in with_periods;v=st.shape(np.zeros(5),which,find=True)
        hist.append([v[0][:,0].max(),v[0][:,1].max(),v[1][:,:2].max(),v[1][:,2:].max(),v[2].max()])
        if which:energy.append([t,v[3]])
    return np.array(hist),np.array(energy)

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:np.load(p/n)
    K,ts,origin,proof=actual()
    f,source,_,_,_,_=receiver(read)
    u=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    a=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    gs=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    ix=int(a['shear_parent']);chart=dict(layers=u['clock_layers'],nodes=u['clock_nodes'],denominator=int(u['denominator']))
    tau=float(gs['section']);BA=Basis(points((79,87),.452),*SH,1);astar=area_and_gradient(source[0]/DEN,BA)
    q=points((49,55),.619)
    H=reference(source,f,tau,c['time'],c['chart'][ix]/int(c['chart_denominator']),q,
                gs['layers']/int(gs['denominator']),astar,BA)[0]
    raw=np.vstack([points((51,57),.771),u['protected_focal_sites'],u['objective_peak_coordinates'].reshape(-1,2)])
    _,ids=np.unique(np.rint((raw%1)*1.e7).astype(np.int64),axis=0,return_index=True)
    hgrid=(29,33);D=float(arb(proof['initial_physical_diameter']).upper())
    g=dict(f=f,c=c,ix=ix,chart=chart,q=q,Hinv=np.linalg.inv(np.linalg.cholesky(H)),maps=origin,
           BA=BA,BG=Basis(raw[np.sort(ids)],*SH,2),BH=Basis(points(hgrid),*SH,1),hgrid=hgrid,fun=compiled(),D=D,astar=astar)
    btimes=origin['held'];vals=origin['prices']
    critical=btimes[np.unique(np.r_[np.argsort(-vals[:,2])[:8],np.argsort(-vals[:,3])[:8],
                                     np.argsort(-np.maximum(1-vals[:,0],vals[:,1]-1))[:8]])]
    target=np.r_[np.linspace(0,1,26),critical,ts[[0,1,2,4,139,140,141,150,-1]]]
    kk=np.unique([np.argmin(abs(ts-t)) for t in target]);tn=ts[kk]
    data=[]
    for j in kk:data.append(cuts(Sheet(K[j]/DEN,ts[j],g)))
    delta=propose(data,tn,.012)
    times=np.unique(np.r_[tn,origin['knots'],origin['held'][::3],(np.arange(77)+.273)/77.,1.])
    hcheck=np.unique(np.r_[ts[[0,1,139,140,141,-1]],tn[::4]])
    times=np.unique(np.r_[times,hcheck])
    ref,he=price(K,ts,times,g,hcheck)
    j0=int(np.flatnonzero(he[:,0]==0)[0]);j1=int(np.flatnonzero(he[:,0]==ts[140])[0])
    def score(pr,HH,factor):
        e=pr[:,:2].max();ge=pr[:,2:4].max()*factor
        return [float(e),float(ge),float(HH[j1,1]-HH[j0,1]),float(pr[:,:2].max(1).mean())]
    parent=score(ref,he,1.)
    trials=[];packs={};eligible=[]
    for gain in (1.,.5,.25,.125,.0625,-.125):
        cf=controls(ts,tn,gain*delta);Y=net(K,cf)
        pr,hh=price(Y,ts,times,g,hcheck)
        factor=pr[0,4]/ref[0,4];v=score(pr,hh,factor);j=len(trials)
        packs[f'control_{j}']=cf;packs[f'price_{j}']=pr;packs[f'energy_{j}']=hh
        measure=v[0]+.8*v[2]+.14*v[3]+24*max(0.,v[1]-.9994)
        trials.append(dict(gain=gain,record=v,diameter_ratio_estimate=factor,merit=measure))
        if v[0]<parent[0]-1.e-6 and v[2]<parent[2]-1.e-6 and v[1]<=1.0005:eligible.append(j)
        print('actual nonconformal scaled finite step',gain,v,parent,flush=True)
    order=sorted(eligible or range(len(trials)),key=lambda j:trials[j]['merit'])
    selected=int(order[0]);Y=net(K,packs[f'control_{selected}'])
    bnet=origin['centers'][[0,-1]]
    fresh=end_proof(Y,source,f,c,ix,chart,bnet,u['weights'])
    df=float(arb(fresh['initial_physical_diameter']).upper())/D
    exactcap_sample=score(packs[f'price_{selected}'],packs[f'energy_{selected}'],df)
    signs=[float(arb(x['lower']).lower()) for x in fresh['signed']]
    accepted=(exactcap_sample[0]<parent[0]-1.e-6 and exactcap_sample[1]<1.
              and exactcap_sample[2]<parent[2]-1.e-6 and min(signs)>.3 and arb(fresh['image_motion'])>0)
    # Preserve every gain, the provisional ranking, and the true outcome at the selected object's diameter.
    info=dict(parent_record=parent,training_knots=kk.tolist(),held_count=len(times),hodge_times=hcheck.tolist(),
              finite_trials=trials,selected=selected,accepted=bool(accepted),directed_endpoints=fresh,
              sampled_metrics_and_geometry_with_fresh_actual_diameter=exactcap_sample)
    np.savez_compressed(o/'actual_anisotropic_integer_spline_knots_before_the_released_conformal_motion.npz',
        directions=delta,knots=tn,held=times,hcheck=hcheck,reference=ref,reference_energy=he,
        tested_gains=[x['gain'] for x in trials],denominator=Q,selected=selected,**packs)
    report(o,'joint_anisotropic_physical_period_and_frozen_metric_exchange_with_repriced_released_conformal_endpoints.json',info)
    print('true anisotropic physical world with its own endpoint proof',selected,accepted,parent,exactcap_sample,signs,
          fresh['initial_physical_diameter'],fresh['image_motion'],flush=True)
if __name__=='__main__':main()
