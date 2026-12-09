"""Independent positive material clocks with actual transported witnesses.

The world and its fixed embedded comparison metric retain their physical
units and positions. The new clocks are composed before both inherited
shears. Directed point evaluation follows all shears at both endpoints.
"""
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from one_embedded_registered_section_as_reference import reference,ordered_shear,det_bound,SZ,Q
from reprice_specific_failed_trial_contacts_and_area import known
from joint_true_area_material_torus import area_and_gradient
from direct_positive_harmonic_torus import SH,DEN,direct_diameter,sparse_weights
from certify_complete_areas_and_material_motion import at,quadratic,gauss10,moments,fr
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from forward_bounds import I
from constant_area_parallel_repair import report

def arbfloat(y):return fr(Fraction(float(y)))
def mapped_endpoint(P,q,integer_charts,denoms,beta):
    y=np.array(q,dtype=float);err=[arb(0),arb(0)]
    for C,den in zip(integer_charts,denoms):
        for k in range(2):
            # at() evaluates the periodic quintic at the exact binary64 center.
            V=np.zeros((*C.shape[:2],3),dtype=np.int64);V[:,:,0]=C[:,:,k]
            v=at(V,y,int(den))[0];exact=arbfloat(y[k])+v
            center=float(exact.mid())
            L=[arb(C.shape[d])*int(abs(np.roll(C[:,:,k],-1,axis=d)-C[:,:,k]).max())/int(den) for d in (0,1)]
            bound=(err[k]+sum(g*e for g,e in zip(L,err))+abs(exact-arbfloat(center))).upper()
            y[k]=center;err[k]=bound
    for k in range(2):
        v=arbfloat(y[k])+arbfloat(beta[k]);y[k]=float(v.mid())
        err[k]=(err[k]+abs(v-arbfloat(y[k]))).upper()
    xyz=at(P,y,DEN);out=[]
    for k in range(3):
        radius=sum(err[d]*SH[d]*int(abs(np.roll(P[:,:,k],-1,axis=d)-P[:,:,k]).max())/DEN for d in (0,1))
        out.append(xyz[k]+arb(0,radius.upper()))
    return out
def world_nodes(P,q,cs,beta):
    z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();U=np.zeros((len(q),2,2,2))
    for c in cs:ordered_shear(z,J,U,c)
    return Basis(z+beta,*SH,0).jets(P/DEN)[:,0]
def signed(K,f,C,ix,added,sl,su,diam,wts):
    q=points((25,29));old=C['chart'][ix];base_den=int(C['chart_denominator'])
    xc=[c[0] for c in added]+[old[0]];yc=[c[-1] for c in added]+[old[-1]];den=[Q]*len(added)+[base_den]
    b0=f['registered_shift'][0];b1=f['registered_shift'][-1]
    X0=world_nodes(K[0],q,[c/d for c,d in zip(xc,den)],b0)
    X1=world_nodes(K[-1],q,[c/d for c,d in zip(yc,den)],b1);res=[];support=[]
    for sg,oldw in zip((1,-1),wts):
        ww=sparse_weights(X0,X1*float(((sl+su)/2).mid()),oldw)
        ids=np.flatnonzero(ww>1.e-13);A=[mapped_endpoint(K[0],q[i],xc,den,b0) for i in ids]
        B=[mapped_endpoint(K[-1],q[i],yc,den,b1) for i in ids]
        a,b,c=quadratic(A,B,dict(labels=list(range(len(ids))),weights=ww[ids].tolist(),sign=sg))
        if c/b<sl:val=a+b*sl**2-2*c*sl
        elif c/b>su:val=a+b*su**2-2*c*su
        else:val=a-c*c/b
        if val<=0:ml=0.
        else:ml=float((val.sqrt()/diam).lower())-1.e-12
        res.append(ml);support.append(ids.tolist())
    return res,support
def range0(A,H):
    h=np.linalg.inv(np.linalg.cholesky(H));v=np.linalg.eigvalsh(h@A@h.swapaxes(1,2))
    return [v[:,0].min(),v[:,1].max()]
def movable(A,dA,H,q,basis):
    W=np.linalg.inv(np.linalg.cholesky(H));lam,v=np.linalg.eigh(W@A@W.swapaxes(1,2));v=W.swapaxes(1,2)@v
    J=[];rhs=[]
    for j,sg in ((0,-1.),(1,1.)):
        V=v[:,:,j];direction=np.einsum('pi,pkij,pj->pk',V,dA,V)
        cov=(A@V[:,:,None])[:,:,0]
        dd=basis.b[1].multiply(V[:,0,None])+basis.b[2].multiply(V[:,1,None])
        cols=[(basis.b[0].multiply(direction[:,k,None])+dd.multiply(2*cov[:,k,None])).toarray() for k in range(2)]
        J.append(np.column_stack((sg*np.concatenate(cols,axis=1),-np.ones(len(q)))));rhs.append(-sg*(lam[:,j]-1))
    n=np.prod(SZ);ed=np.arange(n).reshape(SZ)
    for k in (0,1):
        for d in (0,1):
            m=np.zeros((n,2*n+1));i=ed.ravel();m[i,k*n+i]=1;m[i,k*n+np.roll(ed,-1,axis=d).ravel()]=-1
            J.extend((m,-m));rhs.extend((np.full(n,.009),np.full(n,.009)))
    a=linprog(np.r_[np.zeros(2*n),1.],A_ub=np.vstack(J),b_ub=np.concatenate(rhs),
              bounds=[(-.013,.013)]*(2*n)+[(0,None)],method='highs')
    if not a.success:raise ArithmeticError('monotone material clock LP '+a.message)
    return a.x[:-1].reshape(2,*SZ).transpose(1,2,0)
def main():
    ctx.prec=175;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda n:np.load(p/n)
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
    j=read('one_frozen_physical_target_and_actual_world_increment_with_two_periods_and_harmonic_character_pressures.npz')
    old=read('whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    K0,b0=known(f,v,b,a,h);hs=int(k['steps'][int(k['selected'])]);K1=K0+(hs*k['increments']+128)//256+z['increment']
    code=int(d['selected_parent']);K=(K0,K1)[code]+d['increment']+j['increment']
    ts=f['time'];ix=int(h['shear_parent']);kt=c['time'];mc=c['chart'][ix]/int(c['chart_denominator'])
    BA=Basis(points((77,89),.151),*SH,1);Astar=area_and_gradient(K0[0]/DEN,BA)
    tau=float(g['section']);ref_layers=g['layers']/int(g['denominator'])
    trial=j['prices'][int(j['selected'])];jt=j['checked'];hot=np.unique(np.r_[np.argsort(trial[:,0])[:7],np.argsort(-trial[:,1])[:7]])
    nodes=np.unique(np.r_[np.linspace(0,1,40),ts[:7],jt[hot],tau]);work=points((27,33),.211)
    test=np.unique(np.r_[jt[::3],nodes,(np.arange(84)+.213)/84,1.]);q=points((41,47),.593)
    BW=Basis(work,*SZ,1);HT=reference(K0,f,tau,kt,mc,work,ref_layers,Astar,BA)[0];HH=reference(K0,f,tau,kt,mc,q,ref_layers,Astar,BA)[0]
    dn,dd=direct_diameter(K[0]);D=arb(dn)/dd
    gs=gauss10();s0=moments(I(K[0]/DEN),gs,2);s1=moments(I(K[-1]/DEN),gs,2);frozen=moments(I(K0[0]/DEN),gs,2)
    sl=(s0[0]/s1[1]).sqrt().lower();su=(s0[1]/s1[0]).sqrt().upper()
    # Geometry depends only on these unchanged physical world images.
    absolute=arb(motion_interval(K,old['motion_weights'],f['registered_shift'][-1],sl,su,D)[2])*(frozen[0]/s0[1]).sqrt().lower()
    def evaluate(cs):
        vals=[]
        for time in test:
            stages=[mix(nodes,time,c)/Q for c in cs]
            A=reference(K,f,time,kt,mc,q,stages,Astar,BA)[0];vals.append(range0(A,HH))
        vv=np.array(vals);mm,ids=signed(K,f,c,ix,cs,sl,su,D,old['motion_weights'])
        err=max(1-vv[:,0].min(),vv[:,1].max()-1);return max(0,.307-min(mm))*40+err,vv,mm,ids
    layers=[];best,vals,motion,marks=evaluate(layers);rows=[];samples=[vals];reports=[]
    reports.append(dict(stage=0,metric=max(1-vals[:,0].min(),vals[:,1].max()-1),signed=motion,support=marks,merit=best))
    print('real registered fixed-embedded-metric clock baseline',reports[-1],flush=True)
    for it in range(5):
        proposed=[]
        for u in nodes:
            curves=[mix(nodes,u,c)/Q for c in layers]
            A,dA=reference(K,f,u,kt,mc,work,curves,Astar,BA);proposed.append(movable(A,dA,HT,work,BW))
        raw=np.array(proposed);acc=None
        for step in (256,128,64,32):
            P=np.rint(Q*raw*step/256).astype(np.int64)
            lb=np.min([det_bound(m/Q) for m in P],axis=0)
            if min(lb)<=.65:continue
            score,val,sg,ixs=evaluate([P,*layers]);er=max(1-val[:,0].min(),val[:,1].max()-1)
            rows.append(dict(stage=it+1,step=step,metric=er,determinant_factors=lb.tolist(),signed=sg,support=ixs,merit=score))
            if score<best-1.e-7 and (acc is None or score<acc[0]):acc=(score,P,val,rows[-1])
        if acc is None:break
        best,P,vals,re=acc;layers.insert(0,P);samples.append(vals);reports.append(re)
        print('real registered fixed-embedded-metric positive material step',re,flush=True)
    np.savez_compressed(o/'new_time_dependent_positive_material_clocks_of_the_frozen_embedded_metric_world.npz',
        nodes=nodes,layers=np.array(layers,dtype=np.int64).reshape(-1,len(nodes),*SZ,2),denominator=Q,checks=test,prices=samples,section=tau)
    report(o,'the_same_frozen_embedded_torus_metric_and_its_actual_full_world_after_global_positive_clock_steps.json',
           dict(parent=int(j['step']),raw_initial_diameter=[int(dn),int(dd)],physical_D_upper=str((D*(frozen[1]/s0[0]).sqrt()).upper()),
                physical_image_motion_lower=str(absolute.lower()),target_time=tau,work_times=len(nodes),held_times=len(test),accepted=reports,trials=rows))
if __name__=='__main__':main()
