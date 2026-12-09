"""Define a new world family by dyadic periodic quintic controls, linear
in time. The fitted physical family is an input, not a geometric certificate.
Every reported new surface value uses the saved coefficients and one
material coordinate, with its own area normalization."""
from pathlib import Path
import numpy as np
from scipy.ndimage import spline_filter
from scipy.spatial import cKDTree
from actual_coupled_area_physics import chart,mix,spatial,material,time_pair,lift_inverse,frame,report,RADIUS
from joint_gauged_physical_area_and_harmonic_invariants import Physical,directional_jet,SPEC
from current_embedded_initial_torus_and_registered_grams import Actual
from curvature_controlled_registered_area_torus import modes
from geometry import Basis
from physical_ridge_work import signed

DEN=2**32
SHAPE=(79,89)

def inverse_cubic(p,shape,c):
    z=p.copy()
    for _ in range(14):z=p-spatial(z,shape,False)@c
    if abs(z+spatial(z,shape,False)@c-p).max()>2e-13:raise ArithmeticError('inverse cubic root')
    return z

def registered(f,t,q):
    z,J=chart(q,mix(t,f.w.f.tp,f.w.f.R));z=(z-mix(t,f.w.f.tp,f.w.f.offset))%1
    for shape,c in ((f.cs.shape,mix(t,f.cs.tem,f.C)),(f.gshape,mix(t,f.knots,f.gauge))):
        V,Vx,Vy=spatial(z,shape)
        J=(np.eye(2)+np.stack((Vx@c,Vy@c),axis=-1))@J;z=(z+V@c)%1
    return z,J

def pull(world,t,z):
    f=world.f;p=inverse_cubic(z,f.gshape,mix(t,f.knots,f.gauge))
    p=inverse_cubic(p,f.cs.shape,mix(t,f.cs.tem,f.C))
    q=lift_inverse(p+mix(t,f.w.f.tp,f.w.f.offset),mix(t,f.w.f.tp,f.w.f.R))[0]
    loc,J=registered(f,t,q)
    if np.max(abs((loc-z+.5)%1-.5))>5e-8:raise ArithmeticError('material chart composition')
    W=world.world(t,q);T=np.linalg.solve(J.transpose(0,2,1),W[:,1:3])
    return W[:,0],T

def h_metric(f,q):
    v=np.exp(f.logval(q)+modes(q)[0]@f.density)*(f.A0/f.Ah)
    return f.B*v[:,None,None]

def raw_stats(W,Hy,r,A0):
    X=W[:,0];T=W[:,1:3];N,rho,G,k,_=frame(W)
    flat=rho.mean();s=np.sqrt(A0/flat)
    Q=np.linalg.inv(np.linalg.cholesky(Hy));S=s*(Q@T)
    E=np.linalg.eigvalsh(S@S.transpose(0,2,1));foc=abs(k).max()*r/s;tree=cKDTree(X)
    ball=0.
    for side in (-1,1):
        _,ix=tree.query(X+side*r/s*N,k=21)
        d=X[ix]-X[:,None];d2=(d*d).sum(axis=2);v=2*side*r/s*(d*N[:,None]).sum(axis=2)/np.maximum(1e-20,d2)
        v[d2<1e-11]=-np.inf;ball=max(ball,v.max())
    return [flat,s,E[:,0].min(),E[:,1].max(),foc,ball]

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);world=Actual(p);f=world.f
    times=np.unique(np.r_[np.linspace(0,1,29),world.tk,f.oldtime,f.knots]);q=np.indices(SHAPE).reshape(2,-1).T/np.array(SHAPE)
    controls=[]
    for i,t in enumerate(times):
        raw=np.vstack([pull(world,float(t),q[j:j+1400])[0] for j in range(0,len(q),1400)]).reshape(*SHAPE,3)
        c=np.stack([spline_filter(raw[:,:,j],order=5,mode='grid-wrap') for j in range(3)],axis=-1)
        controls.append(np.rint(c*DEN).astype(np.int64))
    controls=np.array(controls)
    zz=material((27,37),.427);basis=Basis(zz,*SHAPE,1);diff=[]
    for t,c in zip(times[::4],controls[::4]):
        val,T=pull(world,float(t),zz);W=basis.jets(c.astype(float)/DEN)
        diff.append([t,np.linalg.norm(W[:,0]-val,axis=-1).max(),np.linalg.norm(W[:,1:3]-T,axis=-1).max()])
    marks=f.w.at['anchors'];anchors=(marks+spatial(marks,f.gshape,False)@f.gauge[0])%1
    sim=np.load(p/'explicit_whole_torus_similarity_and_common_scale_after_all_measured_raw_metric_and_tube_constraints.npz')
    chord=registered(f,1.,sim['terminal_raw_chord_pair'])[0]
    # Each saved binary label is literal in the new parameter torus.
    mb=Basis(anchors,*SHAPE,0);cb=Basis(chord,*SHAPE,0)
    A0grid=material((139,151),.356);T=Basis(A0grid,*SHAPE,1).jets(controls[0].astype(float)/DEN)[:,1:3]
    A0=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()
    fine=material((73,83),.759);bb=Basis(fine,*SHAPE,2);tar=h_metric(f,fine)*(A0/f.A0);stats=[]
    # D support from all control points, using exact round-to-finer-than-
    # necessary auxiliary integer coordinates and a Euclidean residual.
    z=controls[0].reshape(-1,3);small=(z+128)//256
    if abs(small).max()>2**27:raise ArithmeticError('integer diameter range')
    d2=0;best=None
    for j in range(0,len(small),32):
        delta=small[j:j+32,None,:]-small[None];ss=(delta*delta).sum(axis=2);idx=np.unravel_index(np.argmax(ss),ss.shape)
        if int(ss[idx])>d2:d2=int(ss[idx]);best=(j+idx[0],idx[1])
    # sqrt3/2 rounding per point; 2/2^24 is larger than their summed error.
    from math import isqrt
    Dnum=isqrt(d2)+(isqrt(d2)**2<d2)+2;Dcap=Dnum/2**24
    for t in np.unique(np.r_[times,(times[:-1]+times[1:])*.5,(np.arange(39)+.371)/39]):
        c=mix(t,times,controls.astype(float)/DEN)
        stats.append([t,*raw_stats(bb.jets(c),tar,Dcap/10,A0)])
    st=np.array(stats);A1=st[-1,1];m0=mb.jets(controls[0].astype(float)/DEN)[:,0];m1=mb.jets(controls[-1].astype(float)/DEN)[:,0]
    s=np.sqrt(A0/A1);signs=[signed(m0,s*m1,r)[0]/Dcap for r in f.w.f.sign];v=cb.jets(controls[-1].astype(float)/DEN)[:,0]
    np.savez_compressed(out/'full_quantized_registered_cartesian_torus_before_its_exact_area_normalization.npz',controls=controls,denominator=DEN,time=times,anchors=anchors,raw_chord_labels=chord,dnum=Dnum,dden=2**24,base_tensor=f.B,log_coefficients=f.log,log_increment=f.density,frequency=modes.__globals__['FREQ'],sampled=st,source_approximation=diff)
    rr=dict(time_knots=len(times),spatial_shape=SHAPE,coordinate_denominator=DEN,full_initial_diameter_upper_rational=[Dnum,2**24],Dcap=Dcap,max_integer_control_distance_squared=d2,
        original_world_position_and_tangent_sample_errors=np.max(np.array(diff)[:,1:],axis=0).tolist(),raw_endpoint_areas=[A0,A1],
        sampled_terminal_area_scale=s,sampled_terminal_signed_motion_ratios=signs,sampled_unmarked_motion_lower=(s*np.linalg.norm(v[1]-v[0])-Dcap)/2,
        measured_whole_spectrum=[st[:,3].min(),st[:,4].max()],measured_focal_ball=[st[:,5].max(),st[:,6].max()],independent_times=len(st),spatial_sites=len(fine),
        material_rule='The fixed reference is (A_new,0/area(h_raw))*exp(logdensity) B; every knot is an exact dyadic spline with continuous affine time blending before exact area re-scaling.')
    report(out,'one-complete-dyadic-cartesian-area-normalized-torus-and-its-own-finite-geometry.json',rr)
    print('new-dyadic-physical-torus',rr,flush=True)
if __name__=='__main__':main()
