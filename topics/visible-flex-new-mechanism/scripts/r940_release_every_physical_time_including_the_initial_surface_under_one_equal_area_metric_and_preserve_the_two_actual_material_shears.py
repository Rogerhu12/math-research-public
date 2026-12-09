"""Joint nonlinear world step with the initial raw surface released.

Area-normalize the physical candidate by sqrt(A_new(0)/A_new(t)).
Scale the fixed comparison tensor by A_new(0)/A_parent(0). These factors
cancel exactly in its three Gram ratios, even at the initial time.
The new D0/sqrt(A0), both rolling signs and endpoint witnesses are
independent physical prices and are recomputed for each returned field.
"""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import linprog
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from verify_changed_exact_area_prefix import rebuilt
from both_positive_material_shears_and_shared_tensor import lift,representation
from joint_true_area_material_torus import area_and_gradient
from eight_actual_world_and_one_full_tensor import Stage,TARGET
from full_physical_mixture_simplex import AXES
from world_covector_harmonic_torus import covectors
from release_initial_efficiency import extreme_pairs
from joint_after_post_parallel import compiled
from certify_complete_areas_and_material_motion import moments,gauss10,positive_area_every_time
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from forward_bounds import I
from constant_area_parallel_repair import report

def physical_section(P,t,f,q,H,kt,mc,BA,area0,r,fun):
    y,M=lift(q,mix(kt,t,mc));y=y+mix(f['shift_time'],t,f['registered_shift'])
    V=np.linalg.inv(M);G=V@H@V.swapaxes(1,2)
    B=Basis(y,*SH,2);s=np.sqrt(area0/area_and_gradient(P,BA))
    W=s*B.jets(P)
    return Stage(W,None,y,q,G,np.zeros((*TARGET,3)),r,fun),B,s
def union_modes(R,typ,P):
    R=R.reshape(-1,*SH,3);fields=[]
    for what,b,n in ((0,1.8,13),(0,4.3,13),(1,2.2,7),(2,2.6,8)):
        x=gaussian_filter(R[typ==what],(0.,b,b,0.),mode='wrap',truncate=3.4)
        d=x.reshape(len(x),-1)
        l=np.linalg.norm(d,axis=1);d=d[l>1.e-10]/l[l>1.e-10,None]
        if not len(d):continue
        ev,u=np.linalg.eigh(d@d.T)
        for j in np.argsort(-ev)[:n]:
            if ev[j]<1.e-7:continue
            v=(u[:,j]@d).reshape(*SH,3);fields.append(v/np.max(np.linalg.norm(v,axis=2)))
    for A in AXES:
        v=P@A.T;fields.append(v/np.max(np.linalg.norm(v,axis=2)))
    return np.stack(fields)
def propose(P,t,f,q,H,kt,mc,BA,Aref,r,fun,fd):
    st,B,s=physical_section(P,t,f,q,H,kt,mc,BA,Aref,r,fun)
    R,y,typ,g,loc=covectors(st,B,18)
    ar,da=area_and_gradient(P,BA,True)
    z=R.reshape(len(R),-1);Q=s*(z-(.5*z@P.reshape(-1))[:,None]*da.reshape(1,-1))
    U=union_modes(Q,typ,P);flat=U.reshape(len(U),-1);J=Q@flat.T;count=len(U)
    rows=[];rhs=[]
    def add(row,e,g,cap):
        rows.append(np.r_[row,-row,e,g]);rhs.append(cap)
    for r0,val,k in zip(J,y,typ):
        if k==0:add(r0,-1.,0.,-val)
        else:add(r0,0.,-1.,.995-val)
    # A first-order floor on the previous initial diameter efficiency.
    # All nonlinear trials additionally price the entire control hull.
    if t==0.:
        X=P.reshape(-1,3);T=U.reshape(count,-1,3);i,j,D=extreme_pairs(X,65)
        dal=flat@da.reshape(-1)
        for k,l in zip(i,j):
            dif=X[k]-X[l];n=dif/np.linalg.norm(dif)
            add((T[:,k]-T[:,l])@n-.5*D*dal,0.,0.,D-n@dif+.0003)
    rows.append(np.r_[np.ones(2*count),0.,0.]);rhs.append(.16)
    obj=np.r_[np.full(2*count,.08),1.,25.]
    sol=linprog(obj,A_ub=np.array(rows),b_ub=np.array(rhs),
                bounds=[(0,.032)]*(2*count)+[(0,None),(0,None)],method='highs-ipm')
    if not sol.success:raise ArithmeticError('per-time material pullback and world solve '+sol.message)
    coeff=sol.x[:count]-sol.x[count:2*count];V=np.tensordot(coeff,U,axes=1)
    if fd:
        i=np.flatnonzero(typ==0)[0];idx,col=loc[i];sg=1. if col else -1.
        dz=U[0]+.27*U[-1];h=2.e-7;df=[]
        for a in (h,-h):
            sw,_,_=physical_section(P+a*dz,t,f,q,H,kt,mc,BA,Aref,r,fun)
            df.append(sg*(sw.e[idx,col]-1))
        error=abs((df[0]-df[1])/(2*h)-Q[i]@dz.ravel())
        if error>3.e-5:raise ArithmeticError('area-released three-Gram derivative '+str(error))
    else:error=0.
    return V,st.price,sol.x[-2:],error,count
def main():
    ctx.prec=170;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=np.load(p/'all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    c=np.load(p/'two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    summary=__import__('json').loads((p/'true_two_shear_constantly_equal_area_torus_joint_metric_and_registered_motion.json').read_text())
    raw=f['world']+v['world_increment'];raw[:int(b['prefix'])+1]=rebuilt(f,v,b,int(a['initial_world']))
    ref=raw[0].copy();ts=f['time'];kt=c['time'];metrics=[]
    for data in summary['records']:
        z=data['work_and_held'][data['target_choice']]
        metrics.append(max(1-min(w[0] for w in z),max(w[1] for w in z)-1))
    ix=int(np.argmin(metrics));stage=int(c['steps'][ix])
    K=raw+(stage*a['increment']+128)//256;mc=c['chart'][ix]/int(c['chart_denominator'])
    C=c['target'][ix]/int(c['target_denominator'])
    dn,dd=direct_diameter(ref);D=dn/dd;func=compiled()
    q=points((32,39),.569);H=representation(q,ref,f,C)
    BA=Basis(points((69,81),.271),*SH,1);Aref=area_and_gradient(ref/DEN,BA)
    work=np.unique(np.r_[kt,np.linspace(.01,.99,27)])
    updates=[];stats=[];fds=[];counts=[]
    for j,t in enumerate(work):
        P=mix(ts,t,K)/DEN
        u,s,ep,er,nmode=propose(P,t,f,q,H,kt,mc,BA,Aref,D/10,func,j in (0,len(work)//2,len(work)-1))
        updates.append(u);stats.append(np.r_[s,ep]);fds.append(er);counts.append(nmode)
    updates=np.stack(updates)
    dx=np.stack([np.rint(DEN*mix(work,t,updates)).astype(np.int64) for t in ts])
    hh=np.unique(np.r_[work,ts[::3],1.,(np.arange(99)+.371)/99]);qh=points((45,53),.173)
    HG=representation(qh,ref,f,C);BH=Basis(points((79,89),.69),*SH,1);a0=area_and_gradient(ref/DEN,BH)
    gs=gauss10();records=[];val=[];locs=[];seq=(0,16,64,128,192,256)
    for h in seq:
        P=K+(h*dx+128)//256
        if h==0:
            nu,de=dn,dd
        else:nu,de=direct_diameter(P[0])
        Ainit=moments(I(P[0]/DEN),gs,1);Aend=moments(I(P[-1]/DEN),gs,1)
        low=(Ainit[0]/Aend[1]).sqrt().lower();up=(Ainit[1]/Aend[0]).sqrt().upper()
        di=arb(int(nu))/int(de);m=motion_interval(P,old['motion_weights'],f['registered_shift'][-1],low,up,di)
        # The two genuine reparameterizations alter registered endpoint
        # vectors but preserve the unregistered image diameter comparison.
        lip=[arb(3*SH[k]*int(abs(np.roll(P[-1],-1,axis=k)-P[-1]).max()))/DEN*up for k in (0,1)]
        loss=sum(lip[k]*int(abs(c['chart'][ix,-1,...,k]).max())/int(c['chart_denominator']) for k in (0,1))/di
        m=[float((arb(m[k])-loss if k<2 else arb(m[k])).lower())-1.e-12 for k in range(3)]
        ainit=area_and_gradient(P[0]/DEN,BH);eff=nu/de/D*np.sqrt(a0/ainit);v0=[];ll=[]
        for t in hh:
            st,B,s=physical_section(mix(ts,t,P)/DEN,t,f,qh,HG,kt,mc,BH,a0,D/10,func)
            ar=st.price.copy();ar[2:]*=eff;v0.append(ar)
            i,j=np.unravel_index(abs(st.edge).argmax(),st.edge.shape)
            ll.append(np.r_[qh[st.e[:,0].argmin()],qh[st.e[:,1].argmax()],st.q[abs(st.k).argmax()//2],st.q[i],st.q[st.ids[i,j]]])
        vals=np.array(v0);vmin=vals[:,0].min();vmax=vals[:,1].max();gm=vals[:,2:].max(0)
        score=max(1-vmin,vmax-1)+25*max(0.,max(gm)-.998)+30*max(0.,.302-min(m[:2]))
        records.append(dict(step=h,range=[vmin,vmax],geometry=gm.tolist(),diameter=[int(nu),int(de)],
             initial_area=[str(w) for w in Ainit],area_normalization=ainit/a0,registered_and_image=m,merit=score))
        print('full physical update with the initial surface and target area factor released',h,records[-1],flush=True)
        val.append(vals);locs.append(ll)
    selected=int(np.argmin([r['merit'] for r in records]))
    certify=positive_area_every_time(dict(controls=K+(seq[selected]*dx+128)//256,denominator=DEN))
    np.savez_compressed(o/'free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz',
         increments=dx,world_parent=stage,shear_parent=ix,steps=seq,selected=selected,checks=hh,prices=val,feet=locs,
         time=ts,work=work,work_prices=stats)
    report(o,'released_initial_and_terminal_physical_equal_area_fields_and_exact_scale_free_common_tensor_prices.json',
        dict(parent_world=stage,parent_chart=ix,field_degrees=sum(counts),number_of_independent_world_times=len(work),
             derivative_error=max(fds),all_time_positive_area=str(certify),selected=seq[selected],trials=records))
if __name__=='__main__':main()
