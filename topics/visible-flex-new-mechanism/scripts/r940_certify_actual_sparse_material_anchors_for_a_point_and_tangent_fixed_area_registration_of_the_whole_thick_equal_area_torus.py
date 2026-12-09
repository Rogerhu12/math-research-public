"""Find small measured sets of actual anchors for a relative area transport.

The directed evaluation uses the fifth released initial world section and
the exact area scale range of its physical terminal section. All pairs
first have a translation-free, orientation-independent distance test.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.distance import cdist
from fractions import Fraction as F
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points
from direct_positive_harmonic_torus import SH,DEN,sparse_weights,direct_diameter
from certify_complete_areas_and_material_motion import gauss10,moments,at,quadratic
from forward_bounds import I
from constant_area_parallel_repair import report

def residual(X,Y,w,sg):
    w=np.maximum(w,0.);w=w/max(1.e-15,w.sum());x=X-w@X;y=Y-w@Y
    U,S,V=np.linalg.svd(x.T@(w[:,None]*y))
    U[:,-1]*=sg*np.sign(np.linalg.det(U@V))
    cost=np.sum((x@U@V-y)**2,axis=1);return float(w@cost),cost

def optimized(X,Y,w,sg):
    a=minimize(lambda v:-residual(X,Y,v,sg)[0],w,
            jac=lambda v:-residual(X,Y,v,sg)[1],method='SLSQP',bounds=[(0.,1.)]*len(w),
            constraints={'type':'eq','fun':lambda v:v.sum()-1.,'jac':lambda v:np.ones(len(w))},
            options={'ftol':2e-12,'maxiter':100})
    u=np.maximum(a.x,0.);u/=u.sum()
    if residual(X,Y,u,sg)[0]<residual(X,Y,w,sg)[0]:u=w/w.sum()
    return u,residual(X,Y,u,sg)[0]
def signed_lower(K0,K1,z,b,ids,w,lo,hi,D,sg):
    q=z[ids];y=q+b
    x=[at(K0,k,DEN) for k in q];t=[at(K1,k,DEN) for k in y]
    a,g,c=quadratic(x,t,dict(labels=list(range(len(w))),weights=w.tolist(),sign=sg))
    if c/g<lo:v=a+g*lo**2-2*c*lo
    elif c/g>hi:v=a+g*hi**2-2*c*hi
    else:v=a-c*c/g
    ee=max(sum(abs(F(float(q[i,j]))+F(float(b[j]))-F(float(y[i,j]))) for j in range(2)) for i in range(len(ids)))
    lip=3*sum(SH[j]*int(abs(np.roll(K1,-1,axis=j)-K1).max()) for j in range(2))
    return ((v.sqrt()-hi*lip*ee.numerator/(ee.denominator*DEN))/D).lower()
def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    bank=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    K0=bank['initial'][5];K1=f['world'][-1]+v['world_increment'][-1];n,d=direct_diameter(K0)
    D=arb(n)/d;gs=gauss10();A=moments(I(K0/DEN),gs,2);Ae=moments(I(K1/DEN),gs,2)
    lo=(A[0]/Ae[1]).sqrt().lower();hi=(A[1]/Ae[0]).sqrt().upper();b=f['registered_shift'][-1];z=points((25,29))
    x=Basis(z,*SH,0).jets(K0/DEN)[:,0];Yraw=Basis(z+b,*SH,0).jets(K1/DEN)[:,0]
    Y=float(((lo+hi)/2).mid())*Yraw;dd=abs(cdist(x,x)-cdist(Y,Y))
    i,j=np.unravel_index(dd.argmax(),dd.shape);pestimate=dd[i,j]/(2*n/d)
    out=[];weights=[];inds=[]
    for sg,ww in zip((1,-1),old['motion_weights']):
        w=sparse_weights(x,Y,ww);ids=np.flatnonzero(w>1.e-13);w=w[ids];w/=w.sum()
        w,val=optimized(x[ids],Y[ids],w,sg)
        while len(ids)>3:
            cand=[]
            for k in range(len(ids)):
                keep=np.arange(len(ids))!=k
                warm=w[keep].copy()
                if warm.sum()<1.e-8:warm=np.ones_like(warm)
                warm/=warm.sum();wt,vv=optimized(x[ids[keep]],Y[ids[keep]],warm,sg)
                cand.append((vv,k,wt,ids[keep]))
            vv,k,wt,ii=max(cand,key=lambda q:q[0])
            if np.sqrt(vv)<.3175*n/d:break
            w=wt;ids=ii
        try:lb=signed_lower(K0,K1,z,b,ids,w,lo,hi,D,sg)
        except ArithmeticError:
            w=sparse_weights(x,Y,ww);ids=np.flatnonzero(w>1.e-13);w=w[ids];w/=w.sum();lb=signed_lower(K0,K1,z,b,ids,w,lo,hi,D,sg)
        if not lb>arb('.301'):raise ArithmeticError('insufficient real marked motion')
        out.append(str(lb));weights.append(w);inds.append(ids)
        print('directed sparse complete material witness',sg,len(ids),ids.tolist(),str(lb),flush=True)
    labels=np.unique(np.concatenate(inds));sites=z[labels];periodic=(sites[:,None]-sites[None,:]+.5)%1.-.5
    dist=np.max(abs(periodic),axis=2);np.fill_diagonal(dist,np.inf)
    rad=np.floor(2**20*np.minimum(.115,.37*dist.min(axis=1))).astype(np.int64)
    r=rad/2**20
    if (dist<=r[:,None]+r[None,:]).any() or min(r)<=0:raise ArithmeticError('nondisjoint supports')
    np.savez_compressed(o/'true_material_points_for_area_and_complete_tangent_matching_on_the_equal_area_movie.npz',
       original_labels=labels,points=sites,radii=rad,radius_denominator=2**20,positive_ids=inds[0],
       negative_ids=inds[1],positive_weights=weights[0],negative_weights=weights[1])
    report(o,'sparse_signed_material_witnesses_and_pointwise_area_transport_targets_on_the_certified_torus.json',
      dict(diameter=[int(n),int(d)],motion=out,lower_scale=str(lo),upper_scale=str(hi),labels=labels.tolist(),
           number=len(labels),minimum_support_radius=min(r),sampled_best_two_point=pestimate,pair=[int(i),int(j)]))
if __name__=='__main__':main()
