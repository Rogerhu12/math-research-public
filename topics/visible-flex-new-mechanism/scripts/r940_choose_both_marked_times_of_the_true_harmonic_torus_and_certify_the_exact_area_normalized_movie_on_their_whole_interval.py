"""Compare real ordered endpoint knots on the certified embedded movie.

Every accepted submovie uses a single true starting area and diameter.
Motion witnesses are evaluated at the original exact material labels at
both new times. The old raw rolling radii and the time-area Bernstein
polynomials bound the full interval between them in either direction.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.spatial import ConvexHull,distance
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points
from direct_positive_harmonic_torus import DEN,SH,direct_diameter,sparse_weights
from actual_between_site_two_contacts import dlower
from certify_complete_areas_and_material_motion import moments,gauss10,at,quadratic
from certify_dynamic_full_step import scale_lower
from release_initial_efficiency import deterministic_upper,arb_F
from forward_bounds import I
from constant_area_parallel_repair import report

def exact_phase(times,shifts,t):
    i=np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2)
    a=F(float(times[i]));b=F(float(times[i+1]));x=(F(float(t))-a)/(b-a)
    h=x*x*(3-2*x)
    return [(1-h)*F(float(v))+h*F(float(w)) for v,w in zip(shifts[i],shifts[i+1])]

def relative_motion(x,w,am):
    w=np.maximum(0.,w);w/=w.sum();mu=np.einsum('tni,n->ti',x,w)
    v=x-mu[:,None];v=v*np.sqrt(w[None,:,None])
    A=np.sum(v*v,axis=(1,2));n=len(x)
    R=np.empty((n,n,3,3))
    for i in range(3):
        for j in range(3):R[:,:,i,j]=v[:,:,i]@v[:,:,j].T
    s=np.linalg.svd(R,compute_uv=False);return A,R,s
def lower_motion(K0,K1,z,b0,b1,weights,scaleD0,scaleD1,L,U,D):
    q0=z+np.array([float(x) for x in b0]);q1=z+np.array([float(x) for x in b1])
    X=Basis(q0,*SH,0).jets(K0/DEN)[:,0];Y=Basis(q1,*SH,0).jets(K1/DEN)[:,0]
    out=[]
    for sg,w in zip((1,-1),weights):
        pw=sparse_weights(X,float(((L+U)/2).mid())*Y,w);ind=np.flatnonzero(pw>1e-13)
        u=[at(K0,k,DEN) for k in q0[ind]];v=[at(K1,k,DEN) for k in q1[ind]]
        a,b,c=quadratic(u,v,dict(labels=list(range(len(ind))),weights=pw[ind].tolist(),sign=sg))
        if c/b<L:y=a+b*L**2-2*c*L
        elif c/b>U:y=a+b*U**2-2*c*U
        else:y=a-c*c/b
        def account(q,shift,lip):
            err=max(sum(abs(F(float(q[i,j]))-F(float(z[i,j]))-shift[j]) for j in range(2)) for i in ind)
            return lip*arb_F(err)
        e=account(q0,b0,scaleD0)+U*account(q1,b1,scaleD1)
        out.append((y.sqrt()-e)/D)
    return out

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    c=np.load(p/'actual_world_scale_path_and_complete_shared_positive_torus_tensor.npz')
    ar=np.load(p/'equal_area_continuous_time_scalings_from_true_material_area_vectors.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    item=json.loads((p/'actual_common_initial_torus_diameter_within_one_micro_unit.json').read_text())
    K=f['world']+v['world_increment'];ts=f['time'];n=len(ts)
    A=ar['area'];z=points((25,29));x=[];phase=[];dq=[];samples=points((37,43),.417);bb=Basis(samples,*SH,0)
    for i in range(n):
        b=exact_phase(f['shift_time'],f['registered_shift'],ts[i]);phase.append(b)
        x.append(Basis(z+np.array([float(u) for u in b]),*SH,0).jets(K[i]/DEN)[:,0])
        pts=bb.jets(K[i]/DEN)[:,0];ch=ConvexHull(pts).vertices;dq.append(distance.pdist(pts[ch]).max())
    x=np.array(x);dq=np.array(dq)
    L=np.r_[A[0,1],A[:,5]];U=np.r_[A[0,2],A[:,6]]
    L[:-1]=np.maximum(L[:-1],A[:,1]);U[:-1]=np.minimum(U[:-1],A[:,2])
    mid=(L+U)/2;sc=np.sqrt(mid[:,None]/mid[None,:])
    bounds=[]
    for sg,wt in zip((1,-1),old['motion_weights']):
        H,R,S=relative_motion(x,wt,mid);sign=np.linalg.slogdet(R)[0]*sg
        tr=S[:,:,0]+S[:,:,1]+sign*S[:,:,2]
        bounds.append(np.sqrt(np.maximum(0.,H[:,None]+H[None,:]*sc*sc-2*sc*tr))/dq[:,None])
    macro=np.minimum(*bounds);sn,sd=map(int,f['D']);Dold=sn/sd
    sraw=np.array([scale_lower(ts[i],ts[i+1],c['scale_time'],c['squared_scale']) for i in range(n-1)])
    area_cap=[deterministic_upper(*row[2::2]) for row in A]
    beta=sraw.astype(float)/2**32*np.sqrt(np.array([float(y) for y in area_cap]))/Dold
    peak=np.ones((n,n))*10
    for i in range(n):
        if i<n-1:peak[i,i+1:]=np.maximum.accumulate(beta[i:])*dq[i]/np.sqrt(L[i])
        if i:peak[i,:i]=np.maximum.accumulate(beta[:i][::-1])[::-1]*dq[i]/np.sqrt(L[i])
    rank=macro-12*np.maximum(0.,peak-.999)
    chosen=[]
    for score in (rank, np.where(macro>.298,-peak,-10+macro), np.where(peak<1.008,macro,-10+macro)):
        add=0
        for k in np.argsort(-score.ravel()):
            i,j=np.unravel_index(k,score.shape)
            if i==j or any(abs(i-ii)+abs(j-jj)<17 for ii,jj in chosen):continue
            chosen.append((int(i),int(j)));add+=1
            if add>=5:break
    gs=gauss10();cache={}
    def section(i):
        if i in cache:return cache[i]
        Dn,Dd=direct_diameter(K[i]) if i else item['upper']
        lo,where=dlower(K[i]);al,ah=moments(I(K[i]/DEN),gs,2)
        lip=arb(3*sum(SH[k]*int(abs(np.roll(K[i],-1,axis=k)-K[i]).max()) for k in range(2)))/DEN
        cache[i]=(int(Dn),int(Dd),lo,al,ah,lip,where);return cache[i]
    rows=[]
    for i,j in chosen:
        di,ei,li,ai,bi,ci,w0=section(i);dj,ej,lj,aj,bj,cj,w1=section(j)
        Du=arb(di)/ei;De=arb(dj)/ej
        lo=(ai/bj).sqrt().lower();hi=(bi/aj).sqrt().upper()
        mot=lower_motion(K[i],K[j],z,phase[i],phase[j],old['motion_weights'],ci,cj,lo,hi,Du)
        img=max(arb(0),(lo*lj-Du)/2,(li-hi*De)/2).lower()
        a,b=sorted((i,j));remaining=[];worst=arb(0)
        for h in range(a,b):
            rat=(arb(di)*sd*int(sraw[h])/(ei*sn*2**32))**2*arb_F(area_cap[h])/ai
            if not rat<1:remaining.append(h)
            if rat>worst:worst=rat.upper()
        good=not remaining and all(x>.3 for x in mot) and img>0
        rec=dict(knots=[i,j],actual_times=[float(ts[i]),float(ts[j])],D=[di,ei],
            area0=[str(ai),str(bi)],area1=[str(aj),str(bj)],scale=[str(lo),str(hi)],
            motion=[str(x.lower()) for x in mot],image=str(img),intervals=b-a,
            remaining=remaining,old_reach_usage=str(worst.sqrt().upper()),complete_geometry_and_motion=bool(good))
        rows.append(rec)
        print('new actual anchor and terminal of the exactly equal-area torus',i,j,len(remaining),b-a,float(worst.sqrt().upper()),
              [float(x.lower()) for x in mot],float(img),good,flush=True)
    np.savez_compressed(o/'screen_all_ordered_material_knot_pairs_on_the_true_exact_area_torus.npz',
       time=ts,material_motion_estimate=bounds,transfer_requirement_estimate=peak,chosen=np.array(chosen))
    report(o,'complete_area_normalized_submovie_radius_and_original_material_motion_checks.json',
      dict(knot_pairs=n*(n-1),tested=rows))
if __name__=='__main__':main()
