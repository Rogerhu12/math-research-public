"""Fit a full common metric on the accepted physical repair using complete C2 rays."""
from pathlib import Path
from fractions import Fraction as F
import json,time
import numpy as np
from flint import ctx
import r940_repair_the_actual_coupled_torus_proposal_on_its_sharp_principal_contacts_with_joint_adjacent_time_curvature_loads as repair
import r940_measure_one_fixed_C2_parallel_torus_metric_at_all_movie_times_and_release_the_two_witness_tangent_frames as marks
import r940_fit_a_single_smooth_periodic_common_metric_to_the_registered_torus_with_positive_coefficients_and_full_matrix_cuts as fit
from complete_primal import price_all
ray=repair.ray
joint=ray.joint
ph=ray.ph
chart=ray.chart

def registered(film,loc,t,z,world,material,coef):
    basis,der,_=joint.regbasis(z)
    o=ph.linear(material,t).reshape(len(joint.keys),2)
    zj=(z+basis@o)%1.
    jac=np.eye(2)[None]+np.einsum('pak,ki->pai',der,o)
    p,I,_=chart.invert(ph.linear(film.m.co,t),zj+ph.linear(film.m.origins,t))
    W,_=loc.evaluate(p)
    state=ph.state(film.m,t,(W,jac@I,p),world)
    Y,scale=repair.actual(film,t,state['W'],film.area(t),coef)
    T=jac@I@Y[:,1:3]
    return T@T.swapaxes(1,2),Y[:,0],float(scale)

def shape_price(G,z,coef,ref,ofs):
    W=fit.combine_with_frozen_whitener(z,coef,fit.explicit_whitener(z,ref,ofs))
    out=fit.price(W[None]@G@W.swapaxes(1,2)[None])
    return out

def main():
    tic=time.monotonic();ctx.prec=120
    validation=fit.check_exact_examples()
    m=ray.FastMovie();m.s.m.outward=m.s.gauge
    saved=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    if saved['selected_multiplier']!=1:raise ArithmeticError('wrong retained physical field')
    world=saved['coef'];material=saved['material'];corr=saved['repair_proposal']
    m.anchor=saved['world_centers'];m.direction=saved['world_directions']
    film=repair.Movie(m,world,material)
    film.sites=list(zip(saved['focal_centers'],saved['focal_normals'],saved['focal_tangents']))
    old=np.load(next(Path('four-world').rglob('true-harmonic-material-world-torus-with-its-actual-nine-time-shape-coefficients.npz')))
    # This finite world evaluation fixes one smooth reference coframe before the fit.
    refz=chart.grid(61,35,(.271,.519))
    ref,ofs=fit.frame_coefficients(refz,joint.common_metric(m,refz,old['coef']))
    train=np.vstack((marks.marks,chart.grid(23,13,(.383,.627))))
    held=chart.grid(19,11,(.271,.391));z=np.vstack((train,held))
    G=[];sc=[];xp=[]
    for j in range(33):
        t=F(j,32);raw=m.phase(t)
        p,_,_=chart.invert(ph.linear(m.co,t),marks.marks+ph.linear(m.origins,t))
        loc=marks.local.LocalChart(m.s.m,raw,t,p)
        groups,X,c=registered(film,loc,t,z,world,material,corr)
        G.append(groups);xp.append(X[:2]);sc.append(c)
        if j%4==0:print('ACTUAL REPAIRED C2 TABLE',str(t),len(loc.field.samples),c,flush=True)
    G=np.asarray(G);xp=np.asarray(xp);ic=np.arange(0,33,2);io=np.arange(1,32,2);nc=len(train)
    P=G[ic,:nc];V=fit.explicit_whitener(train,ref,ofs)
    Z=V[None]@P@V.swapaxes(1,2)[None]
    site_stats,siteH=price_all(P,16)
    out=[];arrays=dict(train=train,held=held,grams=G,reference_coefficients=ref,reference_origin=ofs,
             sitewise_free_training_target=siteH,marked_world=xp,scales=sc,time=np.arange(33)/32)
    check=chart.grid(181,103,(.439,.733))
    for nx,ny in ((7,5),(13,7)):
        C,trace,loads=fit.fit_positive_common_tensor(train,Z,nx,ny)
        name=f'{nx}x{ny}'
        tdata=[j for j in trace]
        charges=np.asarray([[2*t,i,v[0],v[1],w] for t,i,v,w in loads])
        arrays['common_coefficients_'+name]=C;arrays['positive_or_negative_world_tensor_charges_'+name]=charges
        for amount in (0.,.5,1.):
            if nx!=7 and amount==0:continue
            B=fit.anchor_and_filter(C,amount)
            K,A=fit.curvature_and_area(check,B,ref,ofs)
            data=dict(shape=[nx,ny],blend=amount,training=shape_price(P,train,B,ref,ofs),
                 middle_times=shape_price(G[io,:nc],train,B,ref,ofs),
                 new_sites_all_times=shape_price(G[:,nc:],held,B,ref,ofs),
                 actual_target_curvature=[float(K.min()),float(K.max())],negative_mass=float((A*np.maximum(-K,0)).mean()),
                 target_area=float(A.mean()),GB=float((K*A).mean()))
            out.append(data)
        print('SMOOTH FREE TARGET',name,trace[-1],out[-1],len(charges),flush=True)
        arrays['trace_'+name]=np.asarray([[d['q'],d['largest_negative'],d['rows']] for d in trace])
    macro=abs(np.linalg.norm(xp[-1,0]-xp[-1,1])-np.linalg.norm(xp[0,0]-xp[0,1]))/2
    result=dict(new_registered_points=len(z),phases=33,control_times=17,macro=float(macro),synthetic=validation,
                genuine_spatial_free_lower_and_upper=site_stats,price=out,seconds=time.monotonic()-tic)
    np.savez_compressed('accepted-coupled-physical-torus-true-grams-and-explicit-smooth-common-targets.npz',**arrays)
    Path('smooth-positive-common-tensor-cuts-and-independent-spatial-time-prices.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
