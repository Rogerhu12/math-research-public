"""One smooth full target per entire torus, followed by true world updates.

Fit all three entries in the genuine fifth starting surface's orthonormal
frame. The physical correction projects the two actual tangent rows onto
a smaller Loewner interval, integrates in every periodic position mode,
then re-evaluates the shape, its area normalization and the endpoint.
"""
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.sparse import eye
from scipy.sparse.linalg import spsolve
from geometry import Basis
import center
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from reprice_specific_failed_trial_contacts_and_area import known
from both_positive_material_shears_and_shared_tensor import lift,representation
from joint_true_area_material_torus import area_and_gradient
from all_world_modes_at_released_start import symbols,solve_rows
from rebuild_world_with_finite_focal_exchange import invert_shear
from all_released_actual_normalized_physical_worlds import physical_section
from certify_complete_areas_and_material_motion import moments,gauss10,positive_area_every_time
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from joint_after_post_parallel import compiled
from forward_bounds import I
from constant_area_parallel_repair import report

GRID=(21,25);Q=2**30
def gram(T):return T@T.swapaxes(-1,-2)
def common(q,reference,coef):
    T=Basis(q,*SH,1).jets(reference/DEN)[:,1:3]
    S=np.linalg.cholesky(gram(T));z=Basis(q,*GRID,0).jets(coef)[:,0]
    L=np.zeros((len(q),2,2));L[:,0,0]=np.exp(z[:,0]);L[:,1,0]=z[:,1];L[:,1,1]=np.exp(z[:,2])
    return gram(S@L)
def fit_field(K,ref,f,kt,mc,times,area,BA):
    q=points(GRID,.173);S=np.linalg.cholesky(gram(Basis(q,*SH,1).jets(ref/DEN)[:,1:3]))
    V=np.linalg.inv(S);obs=[];ts=f['time']
    for t in times:
        P=mix(ts,t,K)/DEN;y,M=lift(q,mix(kt,t,mc));y+=mix(f['shift_time'],t,f['registered_shift'])
        T=V@M@Basis(y,*SH,1).jets(P)[:,1:3]
        obs.append(area/area_and_gradient(P,BA)*gram(T))
    A=np.moveaxis(np.array(obs),0,1);packed=[];lower=[];residual=[]
    for i in range(0,len(q),42):
        data=A[i:i+42];H,m=center.solve(data,stages=((26.,.014),(135.,.003),(750.,.0005)))
        H=np.cosh(m['soft_value'])[:,None,None]*H
        ch=np.linalg.cholesky(H)
        packed.extend(np.stack((np.log(ch[:,0,0]),ch[:,1,0],np.log(ch[:,1,1])),axis=1))
        lower.extend(np.tanh(m['unrestricted_log_lower']));residual.extend(m['grad_norm'])
    B=Basis(q,*GRID,0).b[0].tocsr();alpha=.0008
    raw=spsolve((B.T@B+alpha*eye(len(q))).tocsc(),B.T@np.array(packed)+alpha*np.array(packed))
    qc=np.rint(raw.reshape(*GRID,3)*Q).astype(np.int64)
    return qc,dict(sites=len(q),times=len(times),largest_point_lower=float(max(lower)),
                   largest_center_residual=float(max(residual)),control_abs=float(abs(raw).max()))
def clip_rows(T,H,e):
    L=np.linalg.cholesky(H);u=np.linalg.solve(L,T);ev,v=np.linalg.eigh(gram(u))
    if ev.min()<=0:raise ArithmeticError('singular physical tangent')
    c=np.clip(ev,1-e,1+e);ratio=np.sqrt(c/ev)
    out=L@((v*ratio[:,None,:])@v.swapaxes(1,2))@u
    ctrl=np.max(abs(gram(np.linalg.solve(L,out))-(v*c[:,None,:])@v.swapaxes(1,2)))
    if ctrl>1.e-8:raise ArithmeticError('tangent projection error')
    return out
def progress(K,coef,ref,f,kt,mc,BA,Aref):
    raw=points(SH,.271);B=Basis(raw,*SH,2);D=symbols(B)
    settings=[(.33,.024,1),(.18,.038,3),(.05,.022,4)]
    ts=f['time'];increments=[[] for _ in settings]
    for i,t in enumerate(ts):
        u=invert_shear(raw,t,f,kt,mc);y,M=lift(u,mix(kt,t,mc))
        by=mix(f['shift_time'],t,f['registered_shift']);err=(y+by-raw+.5)%1.-.5
        if abs(err).max()>1.e-8:raise ArithmeticError('different material labels')
        HH=common(u,ref,coef);P=K[i]/DEN
        for j,(e,reg,n) in enumerate(settings):
            x=P.copy()
            for _ in range(n):
                sc=np.sqrt(Aref/area_and_gradient(x,BA));rawT=B.jets(x)[:,1:3]
                wanted=clip_rows(sc*(M@rawT),HH,e)
                dP=solve_rows(np.linalg.solve(M,wanted)/sc-rawT,D,reg)
                x+=.55*dP
            step=x-P
            step/=max(1.,np.linalg.norm(step,axis=2).max()/.090)
            increments[j].append(np.rint(DEN*step).astype(np.int64))
    return [np.array(v) for v in increments],settings
def price(K,times,ref,coef,c,f,kt,mc,BA,AR,oldD,old,fun,ix,icoef):
    ts=f['time'];qs=points((41,47),.368)
    H=representation(qs,ref,f,icoef) if coef is None else common(qs,ref,coef)
    dn,dd=direct_diameter(K[0]);a0=area_and_gradient(K[0]/DEN,BA)
    eff=dn/dd/oldD*np.sqrt(AR/a0);vals=[];sites=[]
    for t in times:
        st,_,_=physical_section(mix(ts,t,K)/DEN,t,f,qs,H,kt,mc,BA,AR,oldD/10,fun)
        z=st.price.copy();z[2:]*=eff;vals.append(z)
        ij=np.unravel_index(abs(st.edge).argmax(),st.edge.shape)
        sites.append(np.r_[qs[st.e[:,0].argmin()],qs[st.e[:,1].argmax()],st.q[abs(st.k).argmax()//2],st.q[ij[0]],st.q[st.ids[ij]]])
    vals=np.array(vals);lo,hi=vals[:,0].min(),vals[:,1].max();geo=vals[:,2:].max(0)
    gs=gauss10();a=moments(I(K[0]/DEN),gs,1);b=moments(I(K[-1]/DEN),gs,1)
    sl=(a[0]/b[1]).sqrt().lower();su=(a[1]/b[0]).sqrt().upper();dia=arb(dn)/dd
    m=motion_interval(K,old['motion_weights'],f['registered_shift'][-1],sl,su,dia)
    debit=sum(su*3*SH[z]*int(abs(np.roll(K[-1],-1,axis=z)-K[-1]).max())/DEN*
          int(abs(c['chart'][ix,-1,...,z]).max())/int(c['chart_denominator']) for z in (0,1))/dia
    motion=[float((arb(x)-debit if z<2 else arb(x)).lower())-1.e-12 for z,x in enumerate(m)]
    metric=max(1-lo,hi-1);merit=metric+35*max(0.,max(geo)-.997)+40*max(0.,.303-min(motion[:2]))
    return dict(spectrum=[lo,hi],metric=metric,geometry=geo.tolist(),diameter=[int(dn),int(dd)],motion=motion,merit=merit),vals,np.array(sites)
def main():
    ctx.prec=175;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    def read(name):return np.load(p/name)
    f=read('all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=read('full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=read('released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=read('all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    h=read('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    k=read('finite_covariant_repaired_torus_world_on_true_between_cell_material_contact_coordinates.npz')
    c=read('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    z=read('actual_world_integrated_from_contracted_initial_relative_grams_and_oriented_frames.npz')
    old=read('whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    K0,stage=known(f,v,b,a,h);hs=int(k['steps'][int(k['selected'])])
    K1=K0+(hs*k['increments']+128)//256+z['increment']
    ix=int(h['shear_parent']);kt=c['time'];mc=c['chart'][ix]/int(c['chart_denominator']);ic=c['target'][ix]/int(c['target_denominator'])
    reference=b['initial'][5];n,d=direct_diameter(reference);oldD=n/d;ts=f['time']
    BA=Basis(points((73,81),.332),*SH,1);AR=area_and_gradient(reference/DEN,BA)
    train=np.unique(np.r_[ts[::5],z['checks'][::3],1.]);held=np.unique(np.r_[ts[:9],ts[::11],(np.arange(97)+.413)/97,1.])
    scores=[];diags=[];coefs=[];records=[];allv=[];feet=[];which=[];fun=compiled()
    for code,K in enumerate((K0,K1)):
        qc,diag=fit_field(K,reference,f,kt,mc,train,AR,BA);coefs.append(qc);diags.append(diag)
        for fit in (0,1):
            row,val,site=price(K,held,reference,qc/Q if fit else None,c,f,kt,mc,BA,AR,oldD,old,fun,ix,ic)
            row.update(parent=code,new_target=fit,mode=-1,step=0);records.append(row);allv.append(val);feet.append(site);which.append((code,-1,0))
            print('actual globally positive physical target baseline',row,diag,flush=True)
        scores.append(row['merit'])
    chosen=int(np.argmin(scores));base=(K0,K1)[chosen];qc=coefs[chosen]
    directions,settings=progress(base,qc/Q,reference,f,kt,mc,BA,AR)
    for mode,dx in enumerate(directions):
        for step in (16,48,112,224):
            x=base+(step*dx+128)//256
            row,val,site=price(x,held,reference,qc/Q,c,f,kt,mc,BA,AR,oldD,old,fun,ix,ic)
            row.update(parent=chosen,new_target=1,mode=mode,step=step);records.append(row);allv.append(val);feet.append(site);which.append((chosen,mode,step))
            print('actual clipped material coframes integrated to world positions',row,flush=True)
    ids=[i for i,r in enumerate(records) if r['new_target'] and r['parent']==chosen]
    best=min(ids,key=lambda i:records[i]['merit']);_,mode,step=which[best]
    delta=(step*directions[mode]+128)//256 if step else np.zeros_like(base)
    positive=positive_area_every_time(dict(controls=base+delta,denominator=DEN))
    np.savez_compressed(o/'shared_full_log_cholesky_field_and_selected_clipped_physical_coframe_increment.npz',parents=[stage,hs,int(z['mode']),int(z['step'])],
        coefficients=coefs,denominator=Q,selected_parent=chosen,selected=best,increment=delta,
        checks=held,trials=which,prices=allv,feet=feet,fit_times=train)
    report(o,'physical_updates_that_clip_both_gram_eigenvalues_against_one_new_smooth_positive_tensor.json',
           dict(controls=list(GRID),baseline=diags,settings=settings,selected=best,chosen=chosen,positive_area=str(positive),trials=records))
if __name__=='__main__':main()
