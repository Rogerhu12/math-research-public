"""Transport the genuine changed initial tangent frame onto every raw torus.

At every material label the original relative section Gram is exponentiated
by gamma. Conjugation by the new initial Cholesky factor and either one of
two oriented transported frames prescribes two complete new tangent rows.
A periodic quintic Fourier projection determines actual Cartesian position
updates. All subsequent prices use these positions and their true jets.
"""
from pathlib import Path
import numpy as np
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from joint_true_area_material_torus import area_and_gradient
from all_world_modes_at_released_start import symbols,solve_rows
from verify_changed_exact_area_prefix import rebuilt
from reprice_specific_failed_trial_contacts_and_area import known
from both_positive_material_shears_and_shared_tensor import lift,representation
from rebuild_world_with_finite_focal_exchange import invert_shear
from all_released_actual_normalized_physical_worlds import physical_section
from joint_after_post_parallel import compiled
from certify_complete_areas_and_material_motion import moments,gauss10,positive_area_every_time
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from forward_bounds import I
from constant_area_parallel_repair import report

def frame(T):
    G=T@T.swapaxes(1,2);L=np.linalg.cholesky(G);E=np.linalg.solve(L,T)
    return L,np.concatenate((E,np.cross(E[:,0],E[:,1])[:,None]),axis=1)
def power(A,e):
    z,v=np.linalg.eigh(A)
    if np.min(z)<=0:raise ArithmeticError('unreal relative metric')
    return (v*(z**e)[:,None,:])@v.swapaxes(1,2)

def main():
    ctx.prec=170;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=np.load(p/'all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    c=np.load(p/'two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    h=np.load(p/'free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    k=np.load(p/'finite_covariant_repaired_torus_world_on_true_between_cell_material_contact_coordinates.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    orig=f['world']+v['world_increment'];K,first=known(f,v,b,a,h)
    hs=int(k['steps'][int(k['selected'])]);K=K+(hs*k['increments']+128)//256
    ix=int(h['shear_parent']);kt=c['time'];mc=c['chart'][ix]/int(c['chart_denominator']);C=c['target'][ix]/int(c['target_denominator'])
    ts=f['time'];q=points(SH,.271);B=Basis(q,*SH,2);symbol=symbols(B)
    Dn,Dd=direct_diameter(K[0]);dn5,dd5=direct_diameter(b['initial'][5]);oldD=dn5/dd5
    AI=area_and_gradient(K[0]/DEN,B);AO=area_and_gradient(orig[0]/DEN,B)
    # Both ordered frame products are in SO(3). Zero gamma is the fixed
    # actual initial metric and gamma one preserves the original relative Gram.
    modes=[(0.,0),(.5,0),(1.,0),(0.,1),(.5,1),(1.,1)]
    inc=[[] for _ in modes];diagn=[]
    for i,t in enumerate(ts):
        mat=invert_shear(q,t,f,kt,mc);raw,M=lift(mat,mix(kt,t,mc))
        beta=mix(f['shift_time'],t,f['registered_shift'])
        if abs((raw+beta-q+.5)%1.-.5).max()>1.e-8:raise ArithmeticError('whole material clock inversion')
        H0=Basis(mat,*SH,1)
        T0=H0.jets(orig[0]/DEN)[:,1:3];TI=H0.jets(K[0]/DEN)[:,1:3]
        lo,e0=frame(T0);li,ei=frame(TI)
        P=orig[i]/DEN;sec=K[i]/DEN;org=np.sqrt(AO/area_and_gradient(P,B));sr=np.sqrt(AI/area_and_gradient(sec,B))
        T=org*(M@B.jets(P)[:,1:3]);lt,et=frame(T);current=B.jets(sec)[:,1:3]
        F=np.linalg.solve(lo,T);rel=F@F.swapaxes(1,2)
        roots={}
        for j,(g,choose) in enumerate(modes):
            if g not in roots:roots[g]=li@power(rel,.5*g)
            E=(et@e0.swapaxes(1,2)@ei if choose else ei@e0.swapaxes(1,2)@et)[:,:2]
            prescribed=roots[g]@E
            new=np.linalg.solve(M,prescribed)/sr
            change=solve_rows(new-current,symbol,.022)
            if i==0:
                if abs(new-current).max()>1.e-8:raise ArithmeticError('changed starting tangent identity')
                change*=0.
            size=np.linalg.norm(change,axis=2).max()
            # Cap only the complete physical control update of each section.
            change/=max(1.,size/.19)
            if i in (0,len(ts)//2,len(ts)-1):
                integ=current+B.jets(change)[:,1:3]
                wanted=roots[g]@roots[g].swapaxes(1,2)
                clos=np.max(abs(prescribed@prescribed.swapaxes(1,2)-wanted))
                err=np.sqrt(np.mean((integ-new)**2));period=np.linalg.norm((new-current).mean(0),axis=1).max()
                if clos>3e-9:raise ArithmeticError('declared transported metric differs')
                diagn.append([i,j,clos,err,size,period])
            inc[j].append(np.rint(DEN*change).astype(np.int64))
    inc=[np.stack(z) for z in inc];function=compiled()
    qh=points((35,41),.497);gr=representation(qh,b['initial'][5],f,C)
    BA=Basis(points((71,83),.371),*SH,1);AR=area_and_gradient(b['initial'][5]/DEN,BA);eff=Dn/Dd/oldD*np.sqrt(AR/area_and_gradient(K[0]/DEN,BA))
    xx=np.unique(np.r_[ts[:9],k['checks'][::8],np.linspace(0,1,39)]);gs=gauss10();I0=moments(I(K[0]/DEN),gs,1)
    table=[];record=[];best=None
    cases=[(-1,0)]+[(j,l) for j in range(len(modes)) for l in (8,32,96,192)]
    for ii,(j,l) in enumerate(cases):
        Q=K if l==0 else K+(l*inc[j]+128)//256
        data=[]
        for t in xx:
            st,_,_=physical_section(mix(ts,t,Q)/DEN,t,f,qh,gr,kt,mc,BA,AR,oldD/10,function)
            ds=st.price.copy();ds[2:]*=eff;data.append(ds)
        vv=np.array(data);rng=[vv[:,0].min(),vv[:,1].max()];geom=vv[:,2:].max(0)
        Ae=moments(I(Q[-1]/DEN),gs,1);sl=(I0[0]/Ae[1]).sqrt().lower();su=(I0[1]/Ae[0]).sqrt().upper();di=arb(Dn)/Dd
        mm=motion_interval(Q,old['motion_weights'],f['registered_shift'][-1],sl,su,di)
        debit=sum(su*3*SH[z]*int(abs(np.roll(Q[-1],-1,axis=z)-Q[-1]).max())/DEN*
                  int(abs(c['chart'][ix,-1,...,z]).max())/int(c['chart_denominator']) for z in (0,1))/di
        motion=[float((arb(x)-debit if z<2 else arb(x)).lower())-1e-12 for z,x in enumerate(mm)]
        error=max(1-rng[0],rng[1]-1);merit=error+40*max(0.,max(geom)-.998)+30*max(0.,.302-min(motion[:2]))
        if best is None or merit<best[0]:best=(merit,ii)
        table.append(vv);record.append(dict(mode=j,step=l,spectrum=rng,geometry=geom.tolist(),motion=motion,merit=merit))
        print('actual transported compressed initial coframe',j,l,rng,geom.tolist(),motion,merit,flush=True)
    i=best[1];j,l=cases[i];delta=np.zeros_like(K) if not l else (l*inc[j]+128)//256
    positive=positive_area_every_time(dict(controls=K+delta,denominator=DEN))
    np.savez_compressed(o/'actual_world_integrated_from_contracted_initial_relative_grams_and_oriented_frames.npz',
        first_stage=first,finite_stage=hs,selected=i,mode=j,step=l,increment=delta,checks=xx,prices=table,diagnostics=diagn)
    report(o,'actual_periodic_integration_of_changed_initial_coframes_and_transported_relative_material_spectra.json',
        dict(selected=i,modes=modes,diagnostics=diagn,all_time_positive_area=str(positive),trials=record))
if __name__=='__main__':main()
