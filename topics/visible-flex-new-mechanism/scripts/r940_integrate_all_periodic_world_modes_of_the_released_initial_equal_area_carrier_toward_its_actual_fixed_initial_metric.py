"""Full periodic world-field proposals toward the actual initial metric.

Each true current tangent pair is mapped to the prescribed initial Gram.
The two requested row corrections are then integrated in all periodic
Cartesian control modes by the exact sampled quintic symbol. The target
is the fixed initial metric in the existing material coordinates.
"""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from verify_changed_exact_area_prefix import rebuilt
from joint_true_area_material_torus import area_and_gradient
from eight_actual_world_and_one_full_tensor import Stage,TARGET
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from certify_complete_areas_and_material_motion import moments,gauss10,positive_area_every_time
from joint_after_post_parallel import compiled
from forward_bounds import I
from constant_area_parallel_repair import report

def symbols(B):
    impulse=np.zeros((*SH,1));impulse[0,0,0]=1.;j=B.jets(impulse).reshape(*SH,6)
    return np.fft.fft2(j,axes=(0,1))

def solve_rows(request,H,sigma):
    V=np.fft.fft2(request.reshape(*SH,2,3),axes=(0,1))
    d=H[:,:,1:3];k2=(abs(d)**2).sum(axis=2)
    k4=abs(H[:,:,3])**2+2*abs(H[:,:,4])**2+abs(H[:,:,5])**2
    denom=k2+sigma**2*k4+1e-22
    coeff=(d.conj()[:,:,:,None]*V).sum(2)/denom[:,:,None];coeff[0,0]=0.
    return np.fft.ifft2(coeff,axes=(0,1)).real

def invroot(a):
    v,u=np.linalg.eigh(a);return (u/np.sqrt(v)[...,None,:])@u.swapaxes(-1,-2)

def target_rows(T,G):
    Q=np.linalg.inv(np.linalg.cholesky(G));W=Q@T
    P=invroot(W@W.swapaxes(1,2))@W
    return np.linalg.solve(Q,P)

def eval_metric_jets(K,t,ts,f,B,points0,BA,A0,fun,r):
    P=mix(ts,t,K)/DEN;s=np.sqrt(A0/area_and_gradient(P,BA))
    raw=points0-mix(f['shift_time'],t,f['registered_shift'])+f['registered_shift'][0]
    I0=Basis(raw,*SH,1).jets(K[0]/DEN)[:,1:3];G=I0@I0.swapaxes(1,2)
    S=Stage(s*B.jets(P),None,points0,points0,G,np.zeros((*TARGET,3)),r,fun)
    return S,s

def compare(K,ts,f,xx,bb,BA,q,r,fun):
    a0=area_and_gradient(K[0]/DEN,BA);vals=[];loc=[]
    for t in xx:
        S,s=eval_metric_jets(K,t,ts,f,bb,q,BA,a0,fun,r)
        ij=np.unravel_index(abs(S.edge).argmax(),S.edge.shape)
        loc.append(q[[S.e[:,0].argmin(),S.e[:,1].argmax(),abs(S.k).argmax()//2,ij[0],S.ids[ij]]])
        vals.append([*S.price,s])
    return np.array(vals),np.array(loc)
def stage_score(v,m):
    err=max(1-v[:,0].min(),v[:,1].max()-1)
    geo=v[:,2:4].max()
    return err+24*max(0.,geo-.998)+30*max(0.,.302-min(m[:2]))
def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    pref=json.loads((p/'eight_changed_equal_area_spline_slabs_and_the_remaining_directed_radius_tests.json').read_text())
    if pref['focal_remaining'] or pref['pairs_remaining'] or pref['transferred_tail']!=324:raise ArithmeticError('incomplete mother geometry')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    K=f['world']+v['world_increment'];ix=int(pref['world'])
    K[:int(b['prefix'])+1]=rebuilt(f,v,b,ix)
    n,d=direct_diameter(K[0]);ts=f['time'];r=n/(10*d)
    if pref['diameter']!=[n,d]:raise ArithmeticError('incorrect true initial diameter')
    base=points(SH,.231);B=Basis(base,*SH,2);symbol=symbols(B)
    A0=area_and_gradient(K[0]/DEN,B);grid0=f['registered_shift'][0];vec=[];diagnostics=[]
    for i,t in enumerate(ts):
        P=K[i]/DEN;W=B.jets(P);sc=np.sqrt(A0/area_and_gradient(P,B))
        ref=base-mix(f['shift_time'],t,f['registered_shift'])+grid0
        T0=Basis(ref,*SH,1).jets(K[0]/DEN)[:,1:3];G=T0@T0.swapaxes(1,2)
        T=W[:,1:3]*sc;Y=target_rows(T,G);R=(Y-T)/sc
        a1=solve_rows(R,symbol,.035);a2=solve_rows(R,symbol,.018)
        change=.65*a1+.35*a2
        if i==0:change*=0.
        size=np.max(np.linalg.norm(change,axis=2));change/=max(1.,size/.10)
        vec.append(np.rint(change*DEN).astype(np.int64))
        if i in (0,len(ts)//2,len(ts)-1):
            proj=np.max(abs(Y@Y.swapaxes(1,2)-G))
            F=np.fft.fft2(P,axes=(0,1));tw=np.stack([np.fft.ifft2(symbol[:,:,j,None]*F,axes=(0,1)).real.reshape(-1,3) for j in (1,2)],axis=1)
            err=np.max(abs(tw-W[:,1:3]))
            if max(proj,err)>1e-9:raise ArithmeticError('quintic projection or nearest Gram mismatch')
            diagnostics.append([i,float(proj),float(err),float(size)])
    vec=np.array(vec);H=v['checks'];fv=v['feet'][-1]
    extra=np.unique(fv[::6].reshape(-1,2),axis=0)
    q=np.unique(np.vstack((points((35,41),.413),extra)),axis=0);bb=Basis(q,*SH,2);BA=Basis(points((67,75),.33),*SH,1);fun=compiled()
    times=np.unique(np.r_[0.,1.,H[::6],np.linspace(.002,.998,65)]);gs=gauss10();I0=moments(I(K[0]/DEN),gs,1)
    vals=[];fe=[];mm=[];seq=(0,8,32,96,192,256)
    for z in seq:
        KK=K+(z*vec+128)//256
        V,F=compare(KK,ts,f,times,bb,BA,q,r,fun);A1=moments(I(KK[-1]/DEN),gs,1)
        sl=(I0[0]/A1[1]).sqrt().lower();su=(I0[1]/A1[0]).sqrt().upper()
        m=[float(arb(k).lower()) for k in motion_interval(KK,old['motion_weights'],f['registered_shift'][-1],sl,su,arb(n)/d)]
        vals.append(V);fe.append(F);mm.append(m)
        print('all Fourier position modes against the single actual initial metric',z,
              [V[:,0].min(),V[:,1].max(),V[:,2].max(),V[:,3].max()],m,flush=True)
    select=min(range(len(seq)),key=lambda i:stage_score(vals[i],mm[i]))
    anchor=positive_area_every_time(dict(controls=K+(seq[select]*vec+128)//256,denominator=DEN))
    np.savez_compressed(o/'all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz',
       steps=seq,increment=vec,values=vals,feet=fe,motion=mm,selected=select,time=ts,checks=times,
       initial_world=ix,raw_diameter=[n,d],diagnostics=diagnostics)
    report(o,'all_world_modes_and_whole_material_tangent_spectrum_of_the_released_start_area_normalized_torus.json',
        dict(all_time_positive_area_anchor=str(anchor),scientific_diagnostics=diagnostics,selected=seq[select],score=[stage_score(v,m) for v,m in zip(vals,mm)]))
if __name__=='__main__':main()
