"""Lift the resolved finite collar to the exact conical endpoint and bound all first and second derivative changes."""
import argparse,hashlib,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from fixed_cuff_modes import bend_bounds,square_root_up
from rotational_core import deriv,size,upper,lower

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('collar','gram','outer','wiener','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();g=read(a.gram);wi=read(a.wiener)
    assert sha(a.collar)==g['cap']==read(a.outer.with_suffix('.json'))['collar'] and g['raw']==wi['raw'] and sha(a.outer)==wi['port']
    with np.load(a.collar) as z,np.load(a.outer) as outer:
        k=list(map(Q,z['knots']));J=z['jets'];o,e=map(list,(z['odd'],z['even']))
        assert np.array_equal(J[:,:,-1],outer['jets']) and np.array_equal(o,outer['odd']) and np.array_equal(e,outer['even']) and Q(outer['radius'].item())==k[-1]
    o,e=list(map(int,o)),list(map(int,e));freq=o+o+[0]+e;axes=[0]*len(o)+[1]*len(o)+[2]*(len(e)+1)
    width=[Q(1,100),Q(1,500),Q(1,2500)];R=k[-1];b=k[0];assert R-max(width)>b
    H=[list(map(Q,h)) for h in ((0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,Q(1,2),-1,Q(1,2)))]
    D=[list(map(Q,l)) for l in wi['terminal_difference_L1_by_radial_and_angular_order']]
    def bound(i,j):
        val=Q(0)
        for u,h in enumerate(H):
            for _ in range(i):h=deriv(h)
            val+=size(h)*D[u][j]*width[u]**(u-i)
        return val
    pos,dr,dt=bound(0,0),bound(1,0),bound(0,1);l=R-max(width);d1=dr+dt/l
    d2=max(bound(2,0),bound(0,2)/l**2+dr/l)+bound(1,1)/l+dt/l**2
    eps=Q(g['complete_angular_band_Gram']);err=eps+2*(1+eps)*d1+d1**2
    pole=Q(6,5);K=Q(0);sup=Q(2);rad=Q(0);nz=Q(1);eta_all=Q(0);angle=Q(1)
    for idx,(x,y) in enumerate(zip(k,k[1:])):
        box=bend_bounds(x,y-x,J[:,:,idx],J[:,:,idx+1],freq,axes,pole,{})
        eta=sum(box[c][j] for c in (0,1) for j in (1,2))+d1
        h=max(sum(box[c][j] for c in range(3)) for j in (3,5))+sum(box[c][4] for c in range(3))+d2
        assert eta<1
        K=max(K,h/(1-eta)**2)
        shift=box[0][0]+box[1][0]+pos;pxy=y+shift;z=box[2];slope=(z[1]+z[2]+d1)/(1-eta)
        denominator=square_root_up(1+slope**2);sup=min(sup,(pole-z[0]-pos-pxy*slope)/denominator)
        rad=max(rad,square_root_up(pxy**2+(pole+z[0]+pos)**2));nz=min(nz,1/denominator)
        eta_all=max(eta_all,eta);angle=min(angle,x*(1-eta)-shift*(1+eta))
    rec=dict(source=sha(Path(__file__)),collar=g['cap'],finite_inner=g['finite_inner'],outer=wi['port'],wiener=sha(a.wiener),gram=sha(a.gram),raw=g['raw'],
        widths=list(map(str,width)),left_inner=str(b),right_outer=str(R),normalized_first_jet_correction=upper(d1),polar_Cartesian_hessian_correction=upper(d2),
        ambient_displacement=upper(pos),full_collar_spectral_Gram=upper(err),curvature=upper(K),origin_support=lower(sup),origin_radius=upper(rad),normal_z=lower(nz),
        horizontal_derivative_perturbation=upper(eta_all),angle_numerator_over_r_lower=lower(angle),exact_outer='The unprojected R224 arclength/Frenet rim of raw. The three Hermite corrections have zero two-jet at the finite inner circle.')
    a.out.write_text(json.dumps(rec,indent=2)+'\n');print(rec)
if __name__=='__main__':main()
