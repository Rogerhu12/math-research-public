"""Directed endpoint areas and the mandatory area-normalizing shape scale.

The true uniformly scaled endpoints and the equal-area endpoints use the
same exact integer physical nets. Their scale factors, signed motion
measures, image gap and geometric conditions are accounted separately.
"""
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.spatial import ConvexHull,distance
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points
from direct_positive_harmonic_torus import SH,DEN,direct_diameter,sparse_weights
from certify_complete_areas_and_material_motion import at,quadratic,gauss10,moments,positive_area_every_time
from forward_bounds import I
from constant_area_parallel_repair import report
from actual_between_site_two_contacts import dlower,foc,pair,directed
from joint_after_post_parallel import compiled
from scipy.optimize import minimize

def endpoint_contacts(K):
    # Material directions are merely proposed here; the endpoint
    # normal-curvature and distinct-chord values use directed evaluation.
    p=np.stack((K,K));q=points((75,83),.397);B=Basis(q,*SH,2);w=B.jets(K.astype(float)/DEN)
    t=w[:,1:3];n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    g=t@t.swapaxes(1,2);A=np.linalg.inv(np.linalg.cholesky(g))
    h=(w[:,3:]@n[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    k=np.linalg.eigvalsh(A@h@A.swapaxes(1,2));E=np.empty_like(k);ix=np.empty(k.shape,np.int32)
    compiled()(len(q),np.ascontiguousarray(w[:,0]),np.ascontiguousarray(n),E,ix)
    out=[]
    for typ in (0,1):
        state=abs(k if typ==0 else E);chosen=[]
        for j in np.argsort(-state.max(1)):
            if all(np.linalg.norm((q[j]-q[u]+.5)%1-.5)>.055 for u in chosen):chosen.append(j)
            if len(chosen)==10:break
        best=arb(0);label=None
        for j in chosen:
            x=q[j] if typ==0 else np.r_[q[j],q[ix[j,int(state[j].argmax())]]]
            fun=foc if typ==0 else pair
            res=minimize(lambda z:-fun(p,0,np.r_[0.,z]),x,method='L-BFGS-B',
                         bounds=list(zip(x-.047,x+.047)),options={'maxiter':48,'ftol':2.e-13})
            if typ==1 and np.linalg.norm((res.x[:2]-res.x[2:]+.5)%1-.5)<.00015:continue
            val,loc=directed(p,0,np.r_[0.,res.x],typ)
            if val>best:best=val;label=loc
        out.append((best,label))
    return out

def motion_interval(K,wts,shift,sl,su,D):
    z=points((25,29));Y0=Basis(z,*SH,0).jets(K[0].astype(float)/DEN)[:,0]
    Y1=Basis(z+shift,*SH,0).jets(K[-1].astype(float)/DEN)[:,0];v=[]
    for sg,w in zip((1,-1),wts):
        wt=sparse_weights(Y0,float(((sl+su)/2).mid())*Y1,w);ids=np.flatnonzero(wt>1.e-13)
        q=z[ids];y=q+shift;X=[at(K[0],pt,DEN) for pt in q];Y=[at(K[-1],pt,DEN) for pt in y]
        a,b,c=quadratic(X,Y,dict(labels=list(range(len(ids))),weights=wt[ids].tolist(),sign=sg))
        # c is an upper bound on the maximal trace. Using the unconditional
        # quadratic minimum is valid if the interval comparisons overlap.
        if c/b<sl:val=a+b*sl**2-2*c*sl
        elif c/b>su:val=a+b*su**2-2*c*su
        else:val=a-c*c/b
        err=max(sum(abs(F(float(y[i,j]))-F(float(q[i,j]))-F(float(shift[j]))) for j in range(2)) for i in range(len(ids)))
        L=3*sum(SH[i]*int(abs(np.roll(K[-1],-1,axis=i)-K[-1]).max()) for i in range(2))
        v.append(((val.sqrt()-su*L*err.numerator/(err.denominator*DEN))/D).lower())
    q=points((57,67),.213);x=Basis(q,*SH,0).jets(K[-1].astype(float)/DEN)[:,0]
    h=ConvexHull(x).vertices;e=distance.cdist(x[h],x[h]);i,j=np.unravel_index(e.argmax(),e.shape)
    a,b=(at(K[-1],q[h[k]],DEN) for k in (i,j))
    gap=((sl*sum((z-y)**2 for z,y in zip(a,b)).sqrt()-D)/2).lower()
    return [str(z) for z in [*v,gap]]

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    c=np.load(p/'actual_world_scale_path_and_complete_shared_positive_torus_tensor.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    K=f['world']+v['world_increment'];dn,dd=direct_diameter(K[0]);D=arb(dn)/dd
    if [dn,dd]!=v['D'].tolist():raise ArithmeticError('world diameter mismatch')
    s2=arb(int(c['squared_scale'][-1]))*131**2/(2**32*128**2)
    DL,dc=dlower(K[0]);kt=endpoint_contacts(K[-1])
    ap=positive_area_every_time(dict(controls=K,denominator=DEN));gs=gauss10()
    out=[]
    for sub in (1,2,4):
        a0,a1=[moments(I(P.astype(float)/DEN),gs,sub) for P in (K[0],K[-1])]
        source=[(s2*a1[0]).lower(),(s2*a1[1]).upper()]
        lo=max(arb(0),(source[0]-a0[1])/(source[0]+a0[1]),(a0[0]-source[1])/(a0[0]+source[1])).lower()
        sl=(a0[0]/a1[1]).sqrt().lower();su=(a0[1]/a1[0]).sqrt().upper()
        norm=motion_interval(K,old['motion_weights'],f['registered_shift'][-1],sl,su,D)
        ratios=[(DL*b/(10*su)).lower() for b,_ in kt]
        row=dict(sub=sub,initial=[str(x) for x in a0],terminal_raw=[str(x) for x in a1],terminal_physical=[str(x) for x in source],
                 necessary_unregistered_error=str(lo),equal_area_end_scale=[str(sl),str(su)],
                 equal_area_motion=norm,directed_terminal_focal_and_ball=[str(x) for x in ratios],true_contacts=[p for _,p in kt])
        out.append(row);print('actual full-step physical area and normalized endpoint geometry',row,flush=True)
        if lo>arb(1)/10**6 and all(arb(x)>.30 for x in norm[:2]) and arb(norm[2])>0 and max(ratios)>1:break
        if sub>=2 and su-sl<arb(1)/2000:break
    report(o,'directed_reference_and_equal_area_endpoint_for_the_actual_full_step_harmonic_torus.json',
           dict(records=out,scale_positive_every_time=str(ap),initial_diameter_upper=[dn,dd],
                true_initial_chord=str(DL),material_chord_labels=dc))
if __name__=='__main__':main()
