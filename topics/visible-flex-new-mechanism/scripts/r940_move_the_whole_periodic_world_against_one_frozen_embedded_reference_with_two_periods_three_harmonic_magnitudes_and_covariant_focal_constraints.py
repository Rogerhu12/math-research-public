"""World motion with one truly embedded comparison metric of fixed area.

The same reference surface, material registration and global area are
kept for every line-search candidate, including its released first time.
Two Hodge periods, three translation-independent density characters,
both metric eigenvalues and real curvature/chord contacts determine the
physical directions. The invariants are differentiated on the raw torus.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.ndimage import gaussian_filter
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from reprice_specific_failed_trial_contacts_and_area import known
from one_embedded_registered_section_as_reference import reference
from all_released_actual_normalized_physical_worlds import physical_section,union_modes
from finite_covariant_torus_design import Reserve
from world_covector_harmonic_torus import covectors
from release_initial_efficiency import extreme_pairs
from joint_true_area_material_torus import area_and_gradient
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from r940_differentiate_all_marked_harmonic_torus_area_moments_with_two_periodic_poisson_solutions_on_the_actual_closed_shape import Periods,gradient
from certify_complete_areas_and_material_motion import moments,gauss10,positive_area_every_time
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from joint_after_post_parallel import compiled
from forward_bounds import I
from constant_area_parallel_repair import report

MODES=np.array([(1,-1),(1,0),(0,1)])
def features(T,derivative=False):
    p=Periods(T);h=p.H;rho=p.density;iv=p.inverse;D=p.D;v=np.sqrt(np.linalg.det(h));area=rho.mean()
    f=[np.log(h[0,0]/v),h[0,1]/v];out=[]
    if derivative:
        def work(Z,volume):
            w=np.einsum('...ij,...ij->...',Z,p.C)+volume
            stress=.5*w[...,None,None]*iv-rho[...,None,None]*(iv@Z@iv)
            return 2*(stress@T)/rho.size
        for M in (np.array([[1./h[0,0],0.],[0.,0.]])-.5*np.linalg.inv(h),
                  np.array([[0.,.5/v],[.5/v,0.]])-.5*(h[0,1]/v)*np.linalg.inv(h)):
            out.append(work(D@M@D.swapaxes(-1,-2),0.))
    for mode in MODES:
        k=2*np.pi*mode;z=np.exp(1j*(p.U@k));m=(z*rho).mean()/area
        e=np.sqrt(abs(m)**2+1.e-10);f.append(float(e))
        if derivative:
            j=-np.imag(np.conj(m)*z)*rho/(area*e)
            dpsi=gradient(p.solve(j),p.k,p.l)
            Z=-dpsi[...,None]*(D@k)[...,None,:];Z=.5*(Z+Z.swapaxes(-1,-2))
            volume=np.real(np.conj(m)*(z-m))*rho/(e*area)
            out.append(work(Z,volume))
    return np.array(f),np.array(out)
def invariants(P,grid,B,loads=False):
    W=B.jets(P)[:,1:3].reshape(*grid,2,3)
    vals,T=features(W,loads)
    if not loads:return vals
    rows=[]
    for z in T.reshape(5,-1,2,3):
        rows.append((B.b[1].T@z[:,0]+B.b[2].T@z[:,1]).reshape(*SH,3))
    return vals,np.stack(rows)
def design(P,t,f,q,H,kt,mc,BA,Astar,r,fun,goal,grid,HB,fd):
    st,B,s=physical_section(P,t,f,q,H,kt,mc,BA,Astar,r,fun)
    R,y,typ,_,_=covectors(st,B,13);_,da=area_and_gradient(P,BA,True)
    flatR=R.reshape(len(R),-1)
    R=s*(flatR-(.5*flatR@P.reshape(-1))[:,None]*da.reshape(1,-1))
    fval,grads=invariants(P,grid,HB,True)
    regular=union_modes(R,typ,P)
    modes=list(regular)
    for width in (2.4,5.1):
        for g in gaussian_filter(grads,(0.,width,width,0.),mode='wrap'):
            mag=np.linalg.norm(g,axis=2).max()
            if mag>1.e-10:modes.append(g/mag)
    U=np.array(modes);n=len(U);loggrad=U.reshape(n,-1)@da.ravel()
    U-=.5*loggrad[:,None,None,None]*P
    flat=U.reshape(n,-1);J=R@flat.T;A=grads.reshape(5,-1)@flat.T
    fdval=0.
    if fd:
        probe=U[-2];delta=.000003
        plus=invariants(P+delta*probe,grid,HB);minus=invariants(P-delta*probe,grid,HB)
        v=(plus-minus)/(2*delta)
        fdval=float(abs(v-A[:,-2]).max()/max(1.,abs(v).max()))
        if fdval>2.e-5:raise ArithmeticError('actual shape response of periods/characters '+str(fdval))
    zone=Reserve(st,B,U,s,r);resid=fval-goal
    rows=[];rhs=[]
    def add(vec,ep,eg,eh,b):
        rows.append(np.r_[vec,-vec,ep,eg,eh]);rhs.append(b)
    for j,kind,old in zip(J,typ,y):
        if kind==0:add(j,-1.,0.,0.,-old)
        else:add(j,0.,-1.,0.,.994-old)
    for g,err,weight in zip(A,resid,(1.,1.,2.,2.,2.)):
        for sg in (-1,1):add(sg*weight*g,0.,0.,-1.,-sg*weight*err)
    if t==0.:
        X=P.reshape(-1,3);fields=U.reshape(n,-1,3);i,j,D=extreme_pairs(X,70)
        for a,b in zip(i,j):
            d=X[a]-X[b];d=d/np.linalg.norm(d)
            add((fields[:,a]-fields[:,b])@d,0.,0.,0.,D-(X[a]-X[b])@d+.00005)
    rows.append(np.r_[np.ones(2*n),0.,0.,0.]);rhs.append(.13)
    ans=None
    for iteration in range(10):
        fit=linprog(np.r_[np.full(2*n,.075),1.,36.,1.1],A_ub=rows,b_ub=rhs,
                    bounds=[(0,.025)]*(2*n)+[(0,None)]*3,method='highs-ipm')
        if not fit.success:raise ArithmeticError('joint finite world cone '+fit.message)
        w=fit.x[:n]-fit.x[n:2*n];ep,eg,eh=fit.x[-3:]
        cuts,op,slack=zone.cuts(w,eg);score=ep+36*max(eg,slack)+1.1*eh+20*max(0.,op-zone.a)
        if ans is None or score<ans[0]:ans=(score,w.copy(),ep,eg,eh,op,slack)
        if not cuts:break
        for row,gx,b in cuts:add(row,0.,gx,0.,b)
    step=np.tensordot(ans[1],U,axes=1)
    return step,[*st.price,*fval,*ans[2:],fdval]
def main():
    ctx.prec=170;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:np.load(p/n)
    f=read('all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=read('full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=read('released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=read('all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    k=read('finite_covariant_repaired_torus_world_on_true_between_cell_material_contact_coordinates.npz')
    z=read('actual_world_integrated_from_contracted_initial_relative_grams_and_oriented_frames.npz')
    d=read('shared_full_log_cholesky_field_and_selected_clipped_physical_coframe_increment.npz')
    g=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    old=read('whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    K0,stage=known(f,v,b,a,h);hs=int(k['steps'][int(k['selected'])]);K1=K0+(hs*k['increments']+128)//256+z['increment']
    code=int(d['selected_parent']);K=(K0,K1)[code]+d['increment']
    if int(g['parent'])!=code or int(g['physical_increment_index'])!=int(d['selected']):raise ArithmeticError('different physical parent')
    ts=f['time'];ix=int(h['shear_parent']);kt=c['time'];mc=c['chart'][ix]/int(c['chart_denominator'])
    BA=Basis(points((79,85),.307),*SH,1);Astar=area_and_gradient(K0[0]/DEN,BA);fun=compiled()
    tau=float(g['section']);layers=g['layers']/int(g['denominator']);Pstar=mix(ts,tau,K0)/DEN
    nu,de=direct_diameter(K[0]);area0=area_and_gradient(K[0]/DEN,BA);r=nu/(10*de)*np.sqrt(Astar/area0)
    grid=(35,39);HB=Basis(points(grid),*SH,1);goal=invariants(Pstar,grid,HB);q=points((29,33),.529)
    H=reference(K0,f,tau,kt,mc,q,layers,Astar,BA)[0]
    hot=d['checks'];cut=d['prices'][int(d['selected'])]
    hot_id=np.unique(np.r_[np.argsort(cut[:,0])[:6],np.argsort(-cut[:,1])[:6],np.argsort(-cut[:,2])[:8],np.argsort(-cut[:,3])[:8]])
    work=np.unique(np.r_[np.linspace(0,1,39),ts[:6],hot[hot_id],tau]);updates=[];summary=[]
    for i,t in enumerate(work):
        dx,row=design(mix(ts,t,K)/DEN,t,f,q,H,kt,mc,BA,Astar,r,fun,goal,grid,HB,i in (0,len(work)//2,len(work)-1))
        updates.append(dx);summary.append(row)
    data=np.array(updates);changes=np.array([np.rint(DEN*mix(work,t,data)).astype(np.int64) for t in ts])
    fine=(45,49);RB=Basis(points(fine,.0),*SH,1);refvals=invariants(Pstar,fine,RB)
    test=np.unique(np.r_[work,(np.arange(96)+.277)/96,1.]);part=np.unique(np.r_[work[::4],(np.arange(23)+.263)/23,0.,1.]);qh=points((47,53),.233)
    HH=reference(K0,f,tau,kt,mc,qh,layers,Astar,BA)[0]
    gs=gauss10();frozen=moments(I(K0[0]/DEN),gs,2);records=[];arrays=[];harms=[]
    for cp in (0,12,32,64,128,224):
        P=K+(cp*changes+128)//256;dn,dd=direct_diameter(P[0]);s0=np.sqrt(Astar/area_and_gradient(P[0]/DEN,BA))
        rr=dn/(10*dd)*s0;val=[]
        for t in test:val.append(physical_section(mix(ts,t,P)/DEN,t,f,qh,HH,kt,mc,BA,Astar,rr,fun)[0].price)
        vv=np.array(val);curve=np.stack([invariants(mix(ts,t,P)/DEN,fine,RB) for t in part])
        debt=abs(curve-refvals).max(0);lo,hi=vv[:,0].min(),vv[:,1].max();geo=vv[:,2:].max(0)
        first=moments(I(P[0]/DEN),gs,2);last=moments(I(P[-1]/DEN),gs,1)
        scale0=(frozen[0]/first[1]).sqrt().lower();scale1=(frozen[1]/first[0]).sqrt().upper()
        sl=(first[0]/last[1]).sqrt().lower();su=(first[1]/last[0]).sqrt().upper();D=arb(int(dn))/int(dd)
        mm=motion_interval(P,old['motion_weights'],f['registered_shift'][-1],sl,su,D)
        dr=sum(su*3*SH[j]*int(abs(np.roll(P[-1],-1,axis=j)-P[-1]).max())/DEN*
              int(abs(c['chart'][ix,-1,...,j]).max())/int(c['chart_denominator']) for j in (0,1))/D
        macro=[float((arb(mm[j])-dr if j<2 else arb(mm[j])*scale0).lower())-1.e-12 for j in range(3)]
        er=max(1-lo,hi-1);score=er+36*max(0.,max(geo)-.998)+1.1*max(debt*np.array([1,1,2,2,2]))+35*max(0.,.302-min(macro[:2]))
        arms=dict(step=cp,spectrum=[lo,hi],metric=er,geometry=geo.tolist(),features=debt.tolist(),macro=macro,
                  raw_D=[int(dn),int(dd)],physical_D_upper=str((D*scale1).upper()),frozen_initial_scale=[str(scale0),str(scale1)],merit=score)
        records.append(arms);arrays.append(vv);harms.append(curve)
        print('single frozen embedded target and two periods three characters physical world',arms,flush=True)
    which=int(np.argmin([r['merit'] for r in records]));cp=records[which]['step'];delta=(cp*changes+128)//256
    pos=positive_area_every_time(dict(controls=K+delta,denominator=DEN))
    np.savez_compressed(o/'one_frozen_physical_target_and_actual_world_increment_with_two_periods_and_harmonic_character_pressures.npz',
         increment=delta,selected=which,step=cp,work=work,field_summary=summary,checked=test,prices=arrays,character_times=part,
         features=harms,target_features=refvals,reference_time=tau,parent=code)
    report(o,'joint_full_spectral_and_intrinsic_period_response_on_the_same_frozen_embedded_torus_target.json',
          dict(selected=which,section=tau,reference_area=[str(t) for t in frozen],target_features=refvals.tolist(),
               fd_error=float(np.max(np.asarray(summary)[:,-1])),positive_area=str(pos),trials=records))
if __name__=='__main__':main()
