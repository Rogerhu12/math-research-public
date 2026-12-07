"""Search distinct polar donors; test arbitrary geodesic extensions of registered marks first."""
import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np
from numba import njit

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
base=module("r940_build_the_large_positive_exit_polar_disk_and_bound_its_radial_field")
CS=[.10,.14,.18,.22,.26,.31,.37,.44,.52,.62,.73,.86,1.00,1.16,1.34,1.55]
DS=[.027,.042,.065,.088,.115,.142,.169,.198,.23,.27,.32,.38,.46,.58,.76,1.02]
def cov(a,j):
    b=np.roll(a,-j,axis=0);m=a.mean(axis=0);n=b.mean(axis=0)
    p=a-m;q=b-n
    return math.sqrt(max(0.,np.mean(np.sum(p*p+q*q,axis=1))-2*np.linalg.svd(p.T@q,compute_uv=False).sum()/len(p)))
@njit
def required_r(x,n):
    worst=0.
    for i in range(len(x)):
        for j in range(i):
            d=x[i]-x[j];m=n[i]-n[j];aa=d@d
            if aa==0:continue
            a=d@m;v=aa/(math.sqrt(a*a+(64-m@m)*aa)+a)
            worst=max(worst,v)
    return worst
@njit
def pursuit(x,n,ids,r,offsets):
    # Positions and tangent planes of the initial disk. For each material
    # pair use the terminal or an intermediate chord as a genuine lower
    # price; minimize the initial flight upper by two independent lengths.
    # Return the worst signed excess. Negative means an actual witness.
    pi=math.pi;delta=1e3;witness=np.zeros(5);nang=x.shape[1];nn=len(ids)
    widths=np.array([0.,.32,.63,.94,1.22])
    for I in range(nn*nang):
        i=ids[I//nang];u=I%nang
        for J in range(I):
            j=ids[J//nang];v=J%nang
            if i==0 and j==0:continue
            d=x[i,u]-x[j,v];dd=math.sqrt(d@d)
            if dd<1e-12 or dd>3.8*r:continue
            future=dd
            for shift in offsets:
                d1=x[i,(u+shift)%nang]-x[j,(v+shift)%nang]
                future=max(future,math.sqrt(d1@d1))
            if future<1.9*r:continue
            # At p aim towards q, at q aim towards p. Zero projection can
            # use length zero. Other trial tangent planes may strengthen it.
            a=-d+(d@n[i,u])*n[i,u];b=d-(d@n[j,v])*n[j,v]
            an=math.sqrt(a@a);bn=math.sqrt(b@b)
            if an>1e-12:a/=an
            if bn>1e-12:b/=bn
            for la in widths:
                if an<1e-12 and la>0:continue
                for lb in widths:
                    if bn<1e-12 and lb>0:continue
                    need=future/r-la-lb
                    if need<=0:continue
                    y=d+r*la*a-r*lb*b
                    upper=math.sqrt(y@y)+.5*r*(la*la+lb*lb)
                    lim=2*r*math.sin(min(pi/2,.999998*need/2))
                    # A normal near-diagonal equality is not a negative gate.
                    if need<2.8 and upper>lim:continue
                    q=upper-lim
                    if q<delta:
                        delta=q;witness=np.array([I,J,la,lb,future])
    return delta,witness
def main(out,group):
    group=int(group);survivors=[];tested=0;plains=0;skips=0
    for ci in range(group,len(CS),4):
        C=CS[ci]
        for d in DS:
            pe=min(3.3,.959/math.sqrt(d));nang=32;nr=105
            try:a=base.transport(nang,32,nr,(C,d,pe))
            except (ArithmeticError,ValueError,ZeroDivisionError):skips+=1;continue
            x=a['six'][:,:,0];norm=a['normal'];p=a['P'];s=a['s'];G=a['K']
            peak=np.maximum.accumulate(C*a['w']**3+a['c']*a['w'])
            for h in range(14,nr,1):
                if G[h]<.008 or a['shape'][h,:,1,1].min()<.012:continue
                # Do not include a later shape class and call it an earlier cut.
                rms=cov(x[h],4)
                if rms<.42:continue
                ids=np.unique(np.rint(np.linspace(0,h,7)).astype(int))
                X=x[ids,::2].reshape(-1,3);N=norm[ids,::2].reshape(-1,3)
                for sign in [-1,1]:
                    tested+=1
                    rmin=required_r(X,sign*N)
                    if 3*rmin>=rms or peak[h]*rmin>=1:continue
                    # Leave geometric room beyond the compulsory inward balls.
                    upper=min(1/peak[h],rms/3)
                    r=rmin+.32*(upper-rmin)
                    if r-rmin<.006:continue
                    plains+=1
                    w,wi=pursuit(x[:h+1],norm[:h+1],ids,r,np.arange(5,dtype=np.int64))
                    if w<-1e-7:continue
                    # Also enforce double normal separation of the actual
                    # signed centers for all nonlocal independently sampled feet.
                    dv=X[:,None]-X[None,:];nn=(N[:,None]+N[None,:]);di=N[:,None]-N[None,:]
                    ds=np.sum(dv**2,axis=-1)
                    v=ds-r*r*np.sum(di**2,axis=-1)-2*r*np.abs(np.sum(dv*nn,axis=-1))
                    mask=ds>(.4*r)**2
                    ball=float(np.min(v[mask]/np.maximum(ds[mask],1.e-12)))
                    if ball<-.002:continue
                    # The dedicated weak diametric material pair has a genuine
                    # full-rim margin even if unrelated near pairs touch.
                    wy=x[h,nang//4,1];ty=a['six'][h,nang//4,1,1]
                    wg=2*abs(wy)-r*(2+min(0,np.sign(wy)*ty)**2)
                    if wg<.016:continue
                    score=min((rms-3*r)/3,1/peak[h]-r,r-rmin,.25*wg,.15*ball)
                    survivors.append(dict(score=float(score),C=C,d=d,P=float(p[h]),s=float(s[h]),K=float(G[h]),
                       kmin=float(a['shape'][h,:,1,1].min()),B=float(peak[h]),sign=sign,rmin=float(rmin),r=float(r),
                       rms=float(rms),pursuit=float(w),worst_flight=wi.tolist(),weak_margin=float(wg),ball_sq_scaled=ball))
    # One strongest distinct cut per (C,d,orientation). Subsequent strict
    # computations must recheck all material pairs, actual receivers and reach.
    winners={}
    for row in sorted(survivors,key=lambda r:-r['score']):
        key=(row['C'],row['d'],row['sign'])
        if key not in winners:winners[key]=row
    chosen=list(winners.values())[:30]
    dest=Path(out);dest.mkdir(exist_ok=True,parents=True)
    rr=dict(group=group,tested=tested,after_diameter_and_amplitude=plains,positive_rows=len(survivors),
            unique_donor_orientations=len(winners),unreached_parameter_extents=skips,chosen=chosen)
    (dest/"new-donor-pursuit-first-search.json").write_text(json.dumps(rr,indent=2)+"\n")
    if chosen:
        b=chosen[0];field=base.transport(256,90,97,(b['C'],b['d'],b['P']))
        np.savez_compressed(dest/"new-donor-with-real-weak-flight-clearance.npz",**field,selected_outward_sign=b['sign'],work_radius=b['r'])
    print("PURSUIT_FIRST_DONOR",json.dumps({**rr,'chosen':chosen[:3]}),flush=True)
if __name__=='__main__':main(*sys.argv[1:])
