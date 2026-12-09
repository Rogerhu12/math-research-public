"""Fixed-material rational world interpolation with true interior position data.

The five spatial fields on each segment are independently defined quintic
torus splines. The positive denominator is a material field. Every raw
endpoint and every raw interior defining slice is recovered identically.
The physical surface is scaled by its true total parametrized area.
"""
from pathlib import Path
import numpy as np
from scipy.ndimage import spline_filter
from geometry import Basis
from current_embedded_initial_torus_and_registered_grams import Actual
from direct_registered_dyadic_area_torus import pull,raw_stats,h_metric
from canonical_joint_normal import material,report

FILE='full_quantized_registered_cartesian_torus_before_its_exact_area_normalization.npz'
OUTFILE='five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz'
V=np.arange(5)/4
FV=4*V*(1-V)

def lagrange(v):
    out=np.ones(5)
    for j in range(5):
        for k in range(5):
            if j!=k:out[j]*=(v-V[k])/(V[j]-V[k])
    return out

def interpolate_jet(section,d,v):
    # Products and quotient are computed through all six material jets.
    weights=lagrange(v);f=4*v*(1-v)
    W=np.tensordot(weights,section,axes=1)
    U=np.tensordot(weights*FV,section,axes=1)-f*W
    b=1/(1+f*d[:,0])
    h=d[:,0]*b
    hx=b*b*d[:,1];hy=b*b*d[:,2]
    hxx=b*b*d[:,3]-2*f*b**3*d[:,1]**2
    hxy=b*b*d[:,4]-2*f*b**3*d[:,1]*d[:,2]
    hyy=b*b*d[:,5]-2*f*b**3*d[:,2]**2
    W+=h[:,None,None]*U
    W[:,1]+=hx[:,None]*U[:,0];W[:,2]+=hy[:,None]*U[:,0]
    W[:,3]+=2*hx[:,None]*U[:,1]+hxx[:,None]*U[:,0]
    W[:,4]+=hx[:,None]*U[:,2]+hy[:,None]*U[:,1]+hxy[:,None]*U[:,0]
    W[:,5]+=2*hy[:,None]*U[:,2]+hyy[:,None]*U[:,0]
    return W

def shapeweight():
    x,y=np.indices((7,9))/np.array([7,9])[:,None,None]
    z=.31*np.cos(2*np.pi*(x-y))+.19*np.sin(2*np.pi*(2*x+y))
    return np.rint(2**20*z).astype(np.int64)

def weightjets(points,C):
    return Basis(points,*C.shape,2).jets((C.astype(float)/2**20)[:,:,None])[:,:,0]

def fit_midpoint(world,t,coords,shape,den):
    vals=np.vstack([pull(world,t,coords[k:k+1400])[0] for k in range(0,len(coords),1400)]).reshape(*shape,3)
    c=np.stack([spline_filter(vals[:,:,k],order=5,mode='grid-wrap') for k in range(3)],axis=-1)
    return np.rint(c*den).astype(np.int64)

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    parent=np.load(p/FILE);world=Actual(p)
    raw=parent['controls'];time=parent['time'];den=int(parent['denominator']);shape=raw.shape[1:3]
    q=np.indices(shape).reshape(2,-1).T/shape
    K=np.empty((4*(len(time)-1)+1,*shape,3),np.int64);K[::4]=raw
    for j in range(len(time)-1):
        for k in (1,2,3):
            t=float(time[j]+(time[j+1]-time[j])*V[k])
            K[4*j+k]=fit_midpoint(world,t,q,shape,den)
    C=shapeweight();dnum=26326432727;dden=10**10
    if np.max(abs(C))>=2**19 or not np.array_equal(K[::4],raw):raise ArithmeticError('denominator positivity or shared hard endpoints')
    sample=material((67,83),.849)
    extra=np.array([[.7912191780821918,.9970963855421687],[.7912191780821918,.9850481927710844],[.40765753424657536,.9850481927710844]])
    basis=Basis(sample,*shape,2);de=weightjets(sample,C);check=Basis(extra,*shape,2);dc=weightjets(extra,C)
    aq=material((139,151),.356);T0=Basis(aq,*shape,1).jets(raw[0].astype(float)/den)[:,1:3]
    A0=np.linalg.norm(np.cross(T0[:,0],T0[:,1]),axis=1).mean()
    tar=h_metric(world.f,sample)*(A0/world.f.A0)
    rows=[];actual_position=[];nonlinearity=0.;spatial_rational_effect=0.;weight_fd=0.;mid_record=None
    rng=np.random.default_rng(1937);small=sample[rng.choice(len(sample),12,replace=False)]
    for j in range(len(time)-1):
        cc=K[4*j:4*j+5].astype(float)/den
        section=np.asarray([basis.jets(a) for a in cc])
        shifts=np.unique(np.r_[np.arange(0,9)/8.,.113+(.113*j)%.71])
        for v in shifts:
            t=float(time[j]+(time[j+1]-time[j])*v)
            W=interpolate_jet(section,de,v)
            st=raw_stats(W,tar,dnum/dden/10,A0)
            rows.append([t,j,v,*st])
            if abs(t-.9821428571428571)<1e-12:
                E=interpolate_jet(np.asarray([check.jets(a) for a in cc]),dc,v)
                N=np.cross(E[:,1],E[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
                chord=E[1,0]-E[0,0];mid_record=[t,st[0],abs(2*dnum/dden/10/st[1]*N[0]@chord/(chord@chord))]
            if abs(v-.375)<1e-14:
                linear=(1-v)*section[0,:,0]+v*section[-1,:,0]
                nonlinearity=max(nonlinearity,np.linalg.norm(W[:,0]-linear,axis=1).max())
                polynomial=lagrange(v)@section[:,:,0].reshape(5,-1)
                spatial_rational_effect=max(spatial_rational_effect,np.max(abs(W[:,0].ravel()-polynomial)))
        if j%5==0 or j==len(time)-2:
            v=.371;t=float(time[j]+v*(time[j+1]-time[j]))
            B=Basis(small,*shape,2);ws=interpolate_jet(np.array([B.jets(a) for a in cc]),weightjets(small,C),v)
            true,T=pull(world,t,small)
            actual_position.append([t,np.linalg.norm(ws[:,0]-true,axis=1).max(),np.linalg.norm(ws[:,1:3]-T,axis=-1).max()])
            step=1e-6
            for axis in (0,1):
                e=np.eye(2)[axis]*step
                def point(z):
                    bb=Basis(z,*shape,2)
                    return interpolate_jet(np.array([bb.jets(a) for a in cc]),weightjets(z,C),v)
                fd=(point(small+e)-point(small-e))/(2*step)
                for first,second in ((0,1+axis),(1,3+axis),(2,4+axis)):
                    weight_fd=max(weight_fd,float(abs(fd[:,first]-ws[:,second]).max()))
    st=np.array(rows);record=lambda i,fun:st[int(fun(st[:,i]))].tolist()
    D={k:parent[k] for k in ('anchors','raw_chord_labels','base_tensor','log_coefficients','log_increment','frequency')}
    np.savez_compressed(out/OUTFILE,controls=K,denominator=den,time=time,material_weight_controls=C,weight_denominator=2**20,
                        sampled=st,dnum=dnum,dden=dden,source_comparison=actual_position,**D)
    stat=dict(segments=len(time)-1,actual_new_sections=3*(len(time)-1),spatial_shape=shape,
              full_positive_denominator_lower=1+min(0,int(C.min()))/2**20,
              exact_endpoint_and_old_knots=bool(np.array_equal(K[::4],raw)),
              independent_time_coordinates=len(np.unique(st[:,0])),space_sites=len(sample),
              spectrum=[st[:,5].min(),st[:,6].max()],focal=record(7,np.argmax),ball=record(8,np.argmax),
              original_strict_failure_midpoint_repriced=mid_record,
              max_physical_distance_from_old_affine=nonlinearity,max_physical_effect_of_nonconstant_rational_weight=spatial_rational_effect,
              spatial_jet_centered_difference_error=weight_fd,
              independent_original_source_position_and_tangent_error=np.array(actual_position)[:,1:].max(axis=0).tolist(),
              endpoint_certificate='Exactly the two previously enclosed control arrays and the same endpoint total-area scale. Every interior geometry and metric number here is newly evaluated.')
    report(out,'actual-rational-material-time-torus-with-the-same-certified-physical-endpoints.json',stat)
    print('rational-world-result',stat,flush=True)
if __name__=='__main__':main()
