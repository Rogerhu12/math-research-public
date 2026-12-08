"""Select physical deformations on the actual returned torus with common marked periods and true initial diameter free."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from material_parent import RetainedFamily
from local_world import PhysicalBumpStation,PeriodicBumps,select_centers
from released_rows import ReleasedStation,signed_witness,check_physical_return
from projected_world_cones import finite_support,potential_pairs
from primal_cones import MaterialCones
from covector_world import material
from complete_primal import price_all
from return_jets import invariants,Retract
from shared_covector import signed,prices
from scaled_waves import scale_at,relative,unit_hodge
from strip_minimax import price
from mode_quotient import FREQUENCIES
from transverse_symbol import audit as symbol_audit


def dump(path,data):
    path.write_text(json.dumps(data,default=lambda x:x.item() if np.ndim(x)==0 else x.tolist()))


def moments(o,freq):
    return np.einsum('ij,ijk->k',o.density/o.density.sum(),np.exp(2j*np.pi*(o.U@freq.T)))


def main():
    out=Path('world');out.mkdir(exist_ok=True);sel=json.loads(Path('selected_primal_parent.json').read_text())
    family=RetainedFamily(Path('previous'),sel);severity,time_severity=family.verify()
    centers,rates=select_centers(family.sites,severity,(7,9),(3.,10.))
    ray_time=np.linspace(0.,1.,21);ray_sites=material((29,33),.391)
    weak,metadata=symbol_audit(family,ray_time,ray_sites,family.cap/10)
    extra,sharp=select_centers(ray_sites,weak,(2,4),(3.,10.))
    centers=np.vstack([centers,extra]);rates=np.r_[rates,sharp]
    np.savez_compressed(out/'actual-transverse-metric-and-normal-symbol-witnesses.npz',time=ray_time,sites=ray_sites,
                        score=weak,actual=metadata,selected=extra)
    print('highest observed material metric jump at nearly annihilated normal directions',weak.max(),
          metadata[np.argmax(weak)],ray_sites[np.argmax(weak)],flush=True)
    nt=11;k=len(rates);shape=(75,83);mesh=material(shape,0.)
    reference,o0=invariants(family.station(0.).actual(mesh),shape)
    H=unit_hodge(o0.H);freq=family.freq;scales=scale_at(freq,H,H,0.)
    pairs=potential_pairs(family.moments,freq,scales,8)
    times=np.unique(np.r_[np.linspace(0,1,23),family.times[np.argsort(-time_severity)[:9]],
                          np.ravel([[family.times[i],family.times[j]] for i,j in pairs])])
    grid=np.unique(np.vstack([family.sites[np.argsort(-severity)[:330]],material((33,39),.337),
                              family.anchor.extra_points(.391,4)]),axis=0)
    def station(t):
        base=family.station(t);q,_=base.chart(centers);basis=PeriodicBumps(q,rates)
        def chart(z,t):return base.chart(z)
        return ReleasedStation(PhysicalBumpStation(base,t,basis,family.anchor,nt,chart,shape),reference)
    work=[station(t) for t in times]
    G=np.array([family.gram(t,grid) for t in times])
    cones=MaterialCones(G,.025,20,all_sites=True);n=nt*5*k+3;ns=3*len(cones.ids)
    blocks=[];rhs=[];elastic=[]
    def add(A,y,c):
        y=np.atleast_1d(y);blocks.append(csr_matrix(A));rhs.extend(y);elastic.extend(np.broadcast_to(c,y.shape))
    feet=material((131,147),.491)
    for w in work:
        v,A=w.contacts(feet,family.cap,-1 if w.t==0 else 1 if w.t==1 else 0)
        add(A,np.maximum(-v,0.),0.)
    for rec in family.record:
        v,A=signed_witness(work[0],work[-1],family.fixed,rec,family.cap,.316)
        add(A,v-.316,0.)
    waves=np.array([moments(w.source.harm,freq) for w in work]);support=[]
    for ia,ja in pairs:
        i=np.flatnonzero(times==family.times[ia])[0];j=np.flatnonzero(times==family.times[ja])[0]
        d,g,h=finite_support(freq,waves[i],waves[j],scales)
        support.append((i,j,d['upper'],g,h))
    limit=max(v[2] for v in support)
    for i,j,z,g,h in support:
        goal=z if (i,j)==(len(times)-1,0) else limit
        add(work[i].moment_load(freq,g)+work[j].moment_load(freq,h),goal-z,-.15*goal/cones.e)
    old3=np.array([np.flatnonzero((freq==v).all(1))[0] for v in FREQUENCIES])
    for l in old3:
        d=abs(waves[-1,l])-abs(waves[0,l]);f=np.zeros(len(freq),complex);h=f.copy()
        if min(abs(waves[-1,l]),abs(waves[0,l]))<1e-10:continue
        f[l]=np.sign(d)*waves[-1,l]/abs(waves[-1,l]);h[l]=-np.sign(d)*waves[0,l]/abs(waves[0,l])
        add(work[-1].moment_load(freq,f)+work[0].moment_load(freq,h),0.,-.12*abs(d)/cones.e)
    A0=vstack(blocks,format='csr');A0=hstack([A0,csr_matrix((len(rhs),ns)),np.asarray(elastic)[:,None]],format='csr')
    def ray(i,ids,d):return work[i].ray_rows(grid[ids],d)
    sections=cones.initial();matrix=[];bounds=[];history=[];released=np.zeros(len(cones.ids),bool)
    reg=np.tile(np.r_[np.tile(.011/np.sqrt(rates),3),np.zeros(2*k)],nt)
    for it in range(6):
        for _,_,site,_ in sections:released[cones.local[site]]=True
        A,y=cones.generate(sections,ray,n);matrix.append(A);bounds.append(y)
        bd=np.r_[reg,[.025,.025,.003],np.repeat(.038*released,3)]
        sol=linprog(np.r_[np.zeros(n+ns),1.],A_ub=vstack([A0,*matrix],format='csr'),
                    b_ub=np.r_[rhs,np.concatenate(bounds)],bounds=[(-v,v) for v in bd]+[(-.045,.008)],method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        C=sol.x[:nt*5*k].reshape(nt,5,k);beta=sol.x[n-3:n-1];dl=sol.x[n-1]
        predicted=np.array([w.directional_gram(grid[cones.ids],C,beta) for w in work])
        exc,sections=cones.separate(predicted,sol.x[n:-1],sol.x[-1],max_each=65)
        history.append([it,A.shape[0],sol.fun,exc,beta.copy(),dl])
        np.savez_compressed(out/'accepted-linear-model-of-released-periods-and-diameter.npz',C=C,beta=beta,dl=dl,
                           centers=centers,rates=rates,reference=reference,work_times=times,work_sites=grid)
        dump(out/'released-period-physical-cone-iterations.json',history)
        print('linear full spectra and physical constraints with variable periods and actual initial diameter',history[-1],flush=True)
        if not sections:break
    check=[]
    for i in [0,len(work)//2,len(work)-1]:
        w=work[i];z=grid[::max(1,len(grid)//13)][:13];v=np.column_stack([np.cos(1+np.arange(len(z))),np.sin(1+np.arange(len(z)))])
        check.append(check_physical_return(w,C,beta,z,v,lambda z,h:w.source.chart(z)))
    if np.max(check)>6e-5:raise ArithmeticError(('joint world and common-period differential',check))
    sample=np.unique(np.r_[family.times,(np.arange(23)+.311)/23])
    pts=np.vstack([family.sites,material((23,29),.617)]);gx=material((151,167),.521)
    independent_shape=(89,97);im=material(independent_shape,0.)
    source={w.t:w for w in work};trials=(0.,.125,.375,.75)
    end=[[] for _ in trials];grams=[[] for _ in trials];geom=[[] for _ in trials];meas=[[] for _ in trials];alls=[[] for _ in trials]
    for t in sample:
        w=source.get(t)
        if w is None:w=station(t)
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
            print('independent physical world and all four returned shape targets',len(alls[0]),len(sample),flush=True)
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
        result.append(row);dump(out/'true-released-shape-diameter-and-full-primal-results.json',dict(held=result,fd=check,
                    base_e=cones.e,common_reference=reference,selection=sel))
        np.savez_compressed(out/f'free-common-period-physical-candidate-{j}.npz',time=sample,sites=pts,tensor=target,
                           k=freq,m=mm,geometry=gg,invariants=data)
        print('complete physical comparison at released common shape and initial diameter',row,flush=True)


if __name__=='__main__':
    main()
