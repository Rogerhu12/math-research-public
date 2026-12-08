"""Re-evaluate only new positive line-search fractions of the previously computed physical direction."""
from released_world import (np,json,Path,RetainedFamily,PeriodicBumps,PhysicalBumpStation,ReleasedStation,
                           material,invariants,unit_hodge,scale_at,FREQUENCIES,Retract,moments,prices,
                           potential_pairs,price,relative,price_all,signed,dump)


def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    sel=json.loads(Path('selected_primal_parent.json').read_text());family=RetainedFamily(prev,sel)
    archived=np.load(prev/'accepted-linear-model-of-released-periods-and-diameter.npz')
    C,beta,dl=archived['C'],archived['beta'],float(archived['dl'])
    centers,rates,reference=archived['centers'],archived['rates'],archived['reference']
    initial=np.load(prev/'free-common-period-physical-candidate-0.npz')
    oversized=np.load(prev/'free-common-period-physical-candidate-1.npz')
    parent_record=json.loads((prev/'true-released-shape-diameter-and-full-primal-results.json').read_text())['held'][0]
    base=initial['time'];parent_sites=initial['sites'];freq=initial['k']
    risk=oversized['geometry'][:,:2].max(1)
    hot=base[np.argsort(-risk)[:11]]
    sample=np.unique(np.r_[base,(np.arange(21)+.577)/21,np.clip(hot[:,None]+[-.0023,.0023],0,1).ravel()])
    indices=np.searchsorted(sample,base)
    pts=np.vstack([parent_sites,material((27,31),.817)])
    shape=(75,83);mesh=material(shape,0.);gx=material((163,177),.439)
    independent_shape=(89,97);im=material(independent_shape,0.)
    old3=np.array([np.flatnonzero((freq==v).all(1))[0] for v in FREQUENCIES])
    _,o0=invariants(family.station(0.).actual(mesh),shape);H=unit_hodge(o0.H);scales=scale_at(freq,H,H,0.)
    def station(t):
        raw=family.station(t);q,_=raw.chart(centers);basis=PeriodicBumps(q,rates)
        def chart(z,time):return raw.chart(z)
        return ReleasedStation(PhysicalBumpStation(raw,t,basis,family.anchor,len(C),chart,shape),reference)
    trials=(.0078125,.015625,.03125,.0625)
    end=[[] for _ in trials];grams=[[] for _ in trials];geom=[[] for _ in trials];meas=[[] for _ in trials];alls=[[] for _ in trials]
    for t in sample:
        w=station(t)
        q,J=w.source.chart(pts)
        WM,VM=w.shared.direction(mesh,C,beta);WX,VX=w.shared.direction(gx,C,beta)
        WH,VH=w.shared.direction(im,C,beta)
        WQ,VQ=w.shared.direction(q,C,beta)
        if t in (0.,1.):
            xm=w.source.chart(family.fixed)[0];WP,VP=w.shared.direction(xm,C,beta)
        for j,h in enumerate(trials):
            correction,info=w.shared.correction(WM,VM,beta,h)
            def at(W,V):return Retract(W+h*V,w.shared.b,w.shared.scale).apply(correction)
            X=at(WQ,VQ);T=J.swapaxes(1,2)@X[:,1:3];g=T@T.swapaxes(1,2)
            if t in (0.,1.):end[j].append(at(WP,VP)[:,0])
            geom[j].append(prices(at(WX,VX),family.cap*(1+h*dl)/10,t in (0.,1.)))
            fine,oo=invariants(at(WH,VH),independent_shape);meas[j].append(moments(oo,freq));grams[j].append(g)
            alls[j].append([info['residual'],info['min_jacobian_singular_value'],fine[0],fine[1],oo.H[1,1],fine[2],
                            w.shared.smallest_initial_response])
        if len(alls[0])%20==0:
            print('independent shorter physical moves, new time-local and original held points',len(alls[0]),len(sample),flush=True)
    result=[]
    for j,h in enumerate(trials):
        G=np.asarray(grams[j]);mm=np.asarray(meas[j]);gg=np.asarray(geom[j]);data=np.asarray(alls[j])
        pr,target=price_all(G,20);c=family.cap*(1+h*dl)
        def measured_H(j):return unit_hodge(np.array([[data[j,2],data[j,3]],[data[j,3],data[j,4]]]))
        gH=measured_H(0);h1=measured_H(-1)
        own=scale_at(freq,gH,h1,0.);pp=potential_pairs(mm,freq,own,12)
        marks=np.array(signed(*end[j],family.record))/c
        fixed=[price(freq,mm[i],mm[l],scales)['upper'] for i,l in pp]
        recal=[price(freq,mm[i],mm[l],scale_at(freq,measured_H(l),measured_H(i),0.))['upper'] for i,l in pp]
        row=dict(step=h,beta=h*beta,D0_cap=c,physical_diameters=gg[gg[:,2]>0,2],signed=marks,
                 focal=gg[:,0].max(),ball=gg[:,1].max(),tensor=pr,
                 fixed_wave_endpoint=fixed[0],fixed_wave_max=max(fixed),class_wave_endpoint=recal[0],class_wave_max=max(recal),
                 calibrated_endpoint=relative(freq,mm[-1],mm[0],gH,h1)['upper'],
                 endpoint_amplitude=abs(abs(mm[-1,old3])-abs(mm[0,old3])),initial_measured_H=gH,fine_log_area=data[0,5],
                 independent_H_and_logarea_ranges=np.ptp(data[:,2:6],axis=0),min_initial_response=data[:,6].min(),
                 max_return=data[:,0].max(),min_measured_J=data[:,1].min())
        subset,unused=price_all(G[indices,:len(parent_sites)],20)
        gcore=gg[indices]
        row.update(parent_grid_tensor=subset,parent_grid_focal=float(gcore[:,0].max()),parent_grid_ball=float(gcore[:,1].max()),
                   focal_time=float(sample[np.argmax(gg[:,0])]),ball_time=float(sample[np.argmax(gg[:,1])]))
        result.append(row);dump(out/'shortened-released-period-physical-line-search.json',dict(held=result,
                    source_run=48149106576,common_reference=reference,parent_record=parent_record))
        np.savez_compressed(out/f'shortened-free-period-physical-candidate-{j}.npz',time=sample,sites=pts,tensor=target,
                           k=freq,m=mm,geometry=gg,invariants=data)
        print('new shorter true physical step on the saved released-period direction',row,flush=True)



if __name__=='__main__':main()
