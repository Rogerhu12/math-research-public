"""Install a literal C2 planar polar disk on the actual tall lid and bound its full diameter with the independent low opposite cap."""
import hashlib
import json
import sys
from itertools import product
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from r940_raise_actual_convex_ridges_on_the_whole_flux_closed_chiral_cap_by_marked_disk_energy_and_directed_spatial_support import check_gap
from r940_locate_two_complete_marked_spatial_meshes_on_the_corrected_positive_chiral_cap_by_primal_and_dual_ray_witnesses import ar

def verify_arrays(f,sha):
    if hashlib.sha256(f.read_bytes()).hexdigest()!=sha:
        raise ValueError('wrong source member')
    return np.load(f)

def polygon_radius(C):
    points=[[ar(x),ar(y)] for x,y in C[:,:2]]
    out=arb(10)
    for A,B in zip(points,points[1:]+points[:1]):
        dx,dy=B[0]-A[0],B[1]-A[1]
        for Z in points:
            if Z is not A and Z is not B:
                assert dx*(Z[1]-A[1])-dy*(Z[0]-A[0])>0
        d=(A[0]*B[1]-A[1]*B[0])/(dx*dx+dy*dy).sqrt()
        assert d>0
        out=min(out,d.lower())
    return out

def main():
    ctx.prec=180
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    flat=verify_arrays(next(inp.rglob('actual-taller-physical-ridge-with-an-independent-low-opposite-disk-diameter-budget.npz')),cfg['tall'])
    poly=verify_arrays(next(inp.rglob('flux-closed-chiral-cap-directed-polygon-and-normal-lanes.npz')),cfg['polygon'])
    C,C0=flat['centers'],flat['old_centers'];e=float(flat['epsilon']);tau=float(flat['tau'])
    H=float(C[0,2]); assert np.all(C[:,2]==H) and np.max(C0[:,2])<H and H>1.29
    rim=poly['lanes'];Y=poly['Y']
    a,q,b,dz=[2.0**-k for k in cfg['exponents']]
    zc=H+dz; assert np.max(np.abs(Y))<3
    r=ar(.30);rr=ar(.286);Ae,B,E,W,Z,HH=map(ar,[a+q,b,e,tau,zc,H])
    inrad=polygon_radius(C);assert inrad>arb('.26')
    # The old tall log-sum has support at least r+H*nz+inrad*|nh|-tau log8-e.
    sigma=W*arb(8).log()+E
    # For z<=0 the gap is at least min(inrad-a-q,zc-H-b)-sigma by |nh|+|z|>=1.
    neg=min((inrad-Ae).lower(),(Z-HH-B).lower())-sigma
    # Through z=.1 the same gap stays positive, with v>=sqrt(.99).
    eq=(inrad-Ae)*arb('.99').sqrt()-(Z-HH+B)/10-sigma
    assert neg>0 and eq>0
    # Use a small north cone |nh|<=1/1024 and old supports <=max(1.41,r+H*nz+M*|nh|).
    cone=arb(1)/1024;zmin=(1-cone**2).sqrt()
    M=max((ar(x)**2+ar(y)**2).sqrt().upper() for x,y in np.vstack((C,C0))[:,:2])
    north=min(((Z+B-HH)*zmin-M*cone-E).lower(),(r+(Z+B)*zmin-arb('1.41')-E).lower())
    assert north>0
    corners=np.array([(sx*(a+q),sy*(a+q),zc+sz*b) for sx,sy,sz in product((-1,1),repeat=3)])
    gap=check_gap(rim,corners);assert gap>2*e
    # Every donor center lies in the binary box corners above. The old/reflected directed center curves are in the convex hull of the endpoints plus their true rolling upper radii.
    Yboth=np.concatenate((Y,np.sort(Y*np.array([1,1,-1])[None,:,None],axis=2)))
    D=0.
    for z in corners:
        far=np.max(abs(Yboth-z[None,:,None]),axis=2)
        D=max(D,float(np.sqrt(np.max((far*far).sum(axis=1)))+poly['rho_outer']+.30),
              float(np.linalg.norm(np.vstack((C0,C,corners))-z,axis=1).max()+.60))
    D+=1e-11
    assert D<2.86
    P=(r-rr)*arb('.01')-E
    rolling=arb('.29996533')-E
    assert P>arb('.00012') and rolling>arb('.29995')
    h=zc+b+.30-e/2
    # Material rim arclength s/P and the true polar center give a marking independent of the disk interpolation.
    # A continuous rotation carrying these specified marks gives a lower bound for its O(3) displacement.
    S=poly['arclength'];period=poly['period'];X=poly['X']
    fractions=np.arange(24)/24
    def marks(fracs):
        idx=np.abs(S.mean(axis=1)[None,:]-fracs[:,None]*period.mean()).argmin(axis=1)
        ed=np.maximum(abs(S[idx,0]-fracs*period[1]),abs(S[idx,1]-fracs*period[0]))
        err=ed+np.linalg.norm(.5*(X[idx,:,1]-X[idx,:,0]),axis=1)+1e-12
        return np.vstack((X[idx].mean(axis=2),[0.,0.,h])),max(float(err.max()),1e-12)
    A,ea=marks(fractions)
    def rms(B,weights):
        w=weights/weights.sum();AA=A-w@A;BB=B-w@B
        sv=np.linalg.svd((w[:,None]*AA).T@BB,compute_uv=False)
        return np.sqrt(max(0,float(w@(AA*AA+BB*BB).sum(axis=1)-2*sv.sum())))
    rows=[]
    for phase in [1/8,1/6,1/4,1/3,5/12,1/2]:
        Bm,eb=marks((fractions+phase)%1)
        # These finite optimizations select weights. Values use ordinary floating SVD; they are numerical.
        ans=minimize(lambda w:-rms(Bm,w),np.ones(len(A))/len(A),bounds=[(0,1)]*len(A),constraints=[dict(type='eq',fun=lambda w:w.sum()-1)],method='SLSQP',options=dict(maxiter=100,ftol=1e-10))
        ww=np.clip(ans.x,0,None);rows.append(dict(phase=phase,marked_best_fit_rms=rms(Bm,ww),mark_error=ea+eb,weights=ww.tolist()))
    dst=out/'actual-flat-polar-disk-on-the-tall-zero-period-upper-cap.npz'
    np.savez_compressed(dst,flat_radius=a,ell3_radial=q,ell3_axial=b,center_height=zc,rolling_radius=.30,switch=e,parent=cfg['tall'],polygon=cfg['polygon'],marked_positions=A)
    res=dict(top_height=h,flat_radius=a,donor_maximum_D=D,whole_two_cap_D=max(2.859981550435,D),inradius=float(inrad.lower())-1e-12,
             north_excess=float(north.lower())-1e-12,south_gap=float(neg.lower())-1e-12,equator_gap=float(eq.lower())-1e-12,
             rim_gap=gap,donor_P_lower=float(P.lower())-1e-12,rolling_lower=float(rolling.lower())-1e-12,mark_scores=[{k:v for k,v in row.items() if k!='weights'} for row in rows],member=hashlib.sha256(dst.read_bytes()).hexdigest())
    (out/'marked-polar-seat-prices.json').write_text(json.dumps(rows));(out/'whole-flat-seat-geometry.json').write_text(json.dumps(res))
    print(json.dumps(res),flush=True)
if __name__=='__main__':main()
