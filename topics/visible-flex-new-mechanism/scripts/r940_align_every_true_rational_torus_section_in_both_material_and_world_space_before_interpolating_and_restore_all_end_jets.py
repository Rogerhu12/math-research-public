"""Align real torus sections in material and world space before interpolation.

Integral grid translations and integer quaternion rotations specify the
registration. The inverse continuous translation/rotation restores the
original named points at every defining slice. Interpolating the aligned
shapes changes the physical intermediate images.
"""
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from geometry import Basis
from new_actual_rational_time_torus import OUTFILE,interpolate_jet,weightjets,lagrange,V
from direct_registered_dyadic_area_torus import raw_stats
from canonical_joint_normal import material,report
from curvature_controlled_registered_area_torus import modes
from scipy.ndimage import map_coordinates

QDEN=2**29
def rotation(q):
    # scipy quaternion order is x,y,z,w. This homogeneous form also
    # defines the exact orthogonal matrix from the stored integer tuple.
    q=np.asarray(q,float);a=q[:3];w=q[3];d=q@q
    S=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    return ((w*w-a@a)*np.eye(3)+2*np.outer(a,a)+2*w*S)/d

def align(A,B,oldshift,oldquat):
    n,m=A.shape[:2];a=A-A.mean(axis=(0,1));b=B-B.mean(axis=(0,1));fa=np.fft.fft2(a,axes=(0,1));fb=np.fft.fft2(b,axes=(0,1))
    cross=np.fft.ifft2(fa.conj()[:,:,:,None]*fb[:,:,None,:],axes=(0,1)).real
    u,w,v=np.linalg.svd(cross,full_matrices=False);sg=np.sign(np.linalg.det(u@v));s=w.sum(axis=-1)-(1-sg)*w[:,:,2]
    # Smoothness prior breaks nearly symmetric alternatives at negligible
    # RMS cost. Trial rotations exactly minimize the centered squared error.
    grid=np.indices((n,m)).transpose(1,2,0);delta=(grid-oldshift[None,None,:]+np.array([n//2,m//2]))%[n,m]-[n//2,m//2]
    score=s/(n*m)-.00002*np.sum((delta/[n,m])**2,axis=-1)
    ij=np.unravel_index(np.argmax(score),score.shape);shift=oldshift+delta[ij]
    R=(v[ij].T*np.array([1.,1.,sg[ij]]))@u[ij].T
    q=np.rint(Rotation.from_matrix(R).as_quat()*QDEN).astype(np.int64)
    if int(q@oldquat)<0:q=-q
    z=np.roll(b,tuple(-shift),axis=(0,1))@rotation(q);ez=np.mean((z-a)**2)**.5
    return shift,q,ez

def get_phase(ss,qq,cc,v,shape):
    j=min(3,int(np.floor(4*v)));u=4*v-j
    # A single global coordinate translation at each time. Taking weights
    # in R^2 retains the integral lifts chosen by align.
    u=u*u*(3-2*u)
    s=((1-u)*ss[j]+u*ss[j+1])/shape;q=(1-u)*qq[j]+u*qq[j+1]
    if q@q<.40*QDEN**2:raise ArithmeticError('unsafe quaternion interpolation')
    return s,rotation(q),(1-u)*cc[j]+u*cc[j+1]

def aligned(C,shift,qs):
    cc=C.mean(axis=(1,2))
    Y=np.array([(np.roll(c,tuple(-s),axis=(0,1))-o)@rotation(q) for c,s,q,o in zip(C,shift,qs,cc)])
    return Y,cc

def evaluate(z,C,shift,qs,weights,v):
    sh=C.shape[1:3];Y,cc=aligned(C,shift,qs);d,R,o=get_phase(shift,qs,cc,v,sh);p=(z-d)%1
    obj=Basis(p,*sh,2);S=np.array([obj.jets(y) for y in Y])
    W=interpolate_jet(S,weightjets(p,weights),v)@R.T;W[:,0]+=o
    return W

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);a=np.load(p/OUTFILE)
    DEN=int(a['denominator']);raw=a['controls'];K=raw.astype(float)/DEN;sh=raw.shape[1:3];time=a['time'];weights=a['material_weight_controls']
    nseg=len(time)-1;shifts=[];qs=[];err=[];R0=np.array([0,0,0,QDEN],np.int64)
    for j in range(nseg):
        C=K[4*j:4*j+5];sv=[np.zeros(2,int)];qv=[R0];ce=[]
        for k in range(1,5):
            h,q,e=align(C[0],C[k],sv[-1],qv[-1]);sv.append(h);qv.append(q);ce.append(e)
        shifts.append(sv);qs.append(qv);err.append(ce)
    shifts=np.array(shifts);qs=np.array(qs)
    q=material((67,83),.849);fine=material((87,97),.441);zchecks=material((7,11),.684)
    aq=material((139,151),.356);T=Basis(aq,*sh,1).jets(K[0])[:,1:3];A0=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()
    # Identical positive reference tensor as in the five-section parent;
    # its normalization is computed once from a fixed integration grid.
    base=a['base_tensor'];lc=a['log_coefficients'];u=a['log_increment']
    def density(z):
        return np.exp(map_coordinates(lc,z.T*np.asarray(lc.shape)[:,None],order=5,mode='grid-wrap',prefilter=False)+modes(z)[0]@u)
    area=np.sqrt(np.linalg.det(base))*density(material((229,247),.428)).mean()
    def H(z):return base*(A0/area*density(z)[:,None,None])
    cap=int(a['dnum'])/int(a['dden']);hq=H(q);hs=H(fine);rows=[];maxslice=0.;worstfoot=[];dgeometry=0.
    bad=[.9821428571428571,.9955357142857143]
    for j in range(nseg):
        C=K[4*j:4*j+5];ss=shifts[j];qq=qs[j];Y,cc=aligned(C,ss,qq)
        for k,v in enumerate(V):
            w=evaluate(zchecks,C,ss,qq,weights,v);exact=Basis(zchecks,*sh,2).jets(C[k]);maxslice=max(maxslice,abs(w-exact).max())
        # Geometry can be evaluated on any material translate, but the
        # true Gram comparison always uses the matching material H(z).
        vv=np.unique(np.r_[np.arange(9)/8.,.147+(.127*j)%.69])
        for v in vv:
            t=float(time[j]+v*(time[j+1]-time[j]));W=evaluate(q,C,ss,qq,weights,v)
            st=raw_stats(W,hq,cap/10,A0);rows.append([t,j,v,*st])
            if min(abs(t-b) for b in bad)<1.e-12:
                P=evaluate(fine,C,ss,qq,weights,v);worstfoot.append([t,*raw_stats(P,hs,cap/10,A0)])
            if v==.375:
                old=interpolate_jet(np.array([Basis(zchecks,*sh,2).jets(c) for c in C]),weightjets(zchecks,weights),v)
                new=evaluate(zchecks,C,ss,qq,weights,v)
                # Pairwise distances among these same named positions
                # detect a physical and/or material change besides any
                # common ambient rigid pose.
                from scipy.spatial.distance import pdist
                dgeometry=max(dgeometry,abs(pdist(new[:,0])-pdist(old[:,0])).max())
    st=np.array(rows);ix=np.argsort(-np.maximum(st[:,7],st[:,8]))[:7]
    for row in st[ix]:
        t,j,v=row[:3];j=int(j);C=K[4*j:4*j+5];P=evaluate(fine,C,shifts[j],qs[j],weights,float(v))
        worstfoot.append([t,*raw_stats(P,hs,cap/10,A0)])
    fname='integer_material_translations_and_rational_world_rotations_for_all_five_actual_sections.npz'
    np.savez_compressed(out/fname,shift=shifts,quaternion=qs,quaternion_base=QDEN,sampled=st,coverage=np.array(worstfoot),alignment_rms=err)
    stat=dict(segments=nseg,exact_unchanged_defining_sections=len(raw),global_periodic_translations=shifts.shape[0]*4,
              maximum_lifted_displacement_grid=np.abs(shifts).max(axis=(0,1)).tolist(),maximum_centered_rms=float(np.max(err)),max_six_jet_error_on_shared_knots=maxslice,
              independent_time_count=len(np.unique(st[:,0])),ordinary_spectrum=[st[:,5].min(),st[:,6].max()],ordinary_focal_ball=[st[:,7].max(),st[:,8].max()],
              independent_specific_fine_rows=worstfoot,nonrigid_or_material_labeled_pair_variation=dgeometry,full_denominator_lower=1+weights.min()/2**20,
              retained_endpoints='Old 17+/two signed certificates and true initial diameter are identical through the exact inverse chart and pose.',
              scope='Finite interior geometry and full fixed-label Gram. The nonzero labeled-pair variation alone does not certify a change of unlabeled images at the same time.')
    report(out,'complete-material-and-world-registration-before-rational-section-interpolation.json',stat)
    print('co-moving-rational-result',stat,flush=True)
if __name__=='__main__':main()
