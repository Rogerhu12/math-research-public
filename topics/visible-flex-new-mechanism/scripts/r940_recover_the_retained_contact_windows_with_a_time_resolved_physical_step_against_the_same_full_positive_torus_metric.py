"""Apply a scalar time-dependent line search to the ten-step *physical*
field. The positive common tensor, both terminal witness balls, and the
area normalization retain their definitions. Search signed true focal and
two-point ratios on the material feedback set and compare on a larger set.
"""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from joint_positive_cut_movie import Movie, Tensor
from wave_area_tube import basis, actual, waves, MODES
from endpoint_hodge_geometry_world import getq, KNOTS
from constant_area_parallel_repair import frame, material, report
from compact_world_parallel_repair import R
from harm_world import Periods

def price_geometry(W,n,area0,need_feet=False):
    N,rho,G,k,_=frame(W)
    scale=np.sqrt(area0/rho[:n].mean())
    X=W[:,0];tree=cKDTree(X);witness=[];sides=[]
    for sign,col in ((-1,0),(1,1)):
        curv=sign*k[:,col]*R/scale
        _,j=tree.query(X+sign*R/scale*N,k=min(28,len(X)))
        dv=X[j]-X[:,None];l2=np.einsum('nki,nki->nk',dv,dv)
        y=2*sign*R/scale*np.einsum('nki,ni->nk',dv,N)/np.maximum(l2,1e-24)
        y[l2<1e-14]=-np.inf
        ip,jp=np.unravel_index(y.argmax(),y.shape)
        sides.extend([curv.max(),y[ip,jp]])
        witness.extend([curv.argmax(),ip,j[ip,jp]])
    return np.array(sides),np.asarray(witness),scale

def fill(q,t,sh,movie,fs,c):
    base=movie.field(float(t),q)
    diff=actual(basis(base,q,float(t),sh,None,fs),c)-base
    return base,diff

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    movie=Movie(p)
    v=np.load(p/'endpoint_safe_actual_world_and_area_normalized_positive_common_tensor.npz')
    fs=[(int(z[0]),z[1:4],z[4:7],z[7]) for z in v['world_spec']]
    c=v['world_control'];vc=v['target_control'];hn=float(v['target_norm'])
    u=v['held_times'];p0=v['feet'];bad=np.maximum(v['metrics'][:,1,3],v['metrics'][:,1,4])
    # Restore both feet from *all* independent contacts and the original
    # offset checks, not only their times. Keep each material point unique.
    basefeet=np.unique(np.vstack((p0.reshape(-1,2),movie.m['feet'][::4].reshape(-1,2))),axis=0)
    hot=np.flatnonzero(bad>.9975)
    extra=np.unique(np.r_[u[hot],u[np.maximum(0,hot-1)],u[np.minimum(len(u)-1,hot+1)]])
    ts=np.unique(np.r_[0.,1.,KNOTS,extra,u[::5],np.arange(81)/80])
    sh=(37,45);n=int(np.prod(sh));q=np.vstack((material(sh,.3719),basefeet))
    area0=frame(movie.field(0.,q[:n]))[1].mean()
    heights=[];feet=[];old=[];corr=[];scale=[];unsat=[]
    for t in ts:
        W,D=fill(q,t,sh,movie,fs,c)
        def pp(h):return price_geometry(W+h*D,n,area0)
        orig,i,s0=pp(1);chosen=1.;lim=.99885
        if orig.max()>lim:
            z,ii,ss=pp(0)
            # Even an active point of the older field is retained when a
            # change cannot reduce it; report that situation explicitly.
            lim=max(lim,z.max()+.00003)
            if z.max()>=1:unsat.append([float(t),float(z.max())])
            passed=0.
            for h in (.875,.75,.625,.5,.375,.25,.125,.0625):
                y,_,_=pp(h)
                if y.max()<=lim:passed=h;break
            lo=passed;hi=min(1.,lo+.125)
            for j in range(6):
                h=(lo+hi)/2
                if pp(h)[0].max()<=lim:lo=h
                else:hi=h
            chosen=lo
        z,j,s1=pp(chosen)
        old.append(orig);corr.append(z);heights.append(chosen)
        feet.extend(q[np.r_[i,j]]);scale.append([s0,s1])
    heights=np.array(heights)
    # The minimum with both adjacent values on each node builds a genuine
    # nonuniform attenuation buffer before smooth monotone interpolation.
    cap=np.minimum(heights,np.minimum(np.r_[heights[0],heights[:-1]],np.r_[heights[1:],heights[-1]]))
    cap=np.floor(cap*2**16)/2**16
    hh=PchipInterpolator(ts,cap)
    if np.any(cap<0) or np.any(cap>1):raise ArithmeticError('physical attenuation')
    extraq=np.unique(np.vstack((basefeet,np.array(feet))),axis=0)
    sh=(41,53);n=int(np.prod(sh));q=np.vstack((material(sh,.8737),extraq));Q=getq(movie.s,q)
    J=Tensor(q).point(vc,hn)@Q;modes=MODES[[0,3,4]]
    W0=movie.field(0.,q);ar=frame(W0[:n])[1].mean()
    hm0=Periods(W0[:n,1:3].reshape(*sh,2,3)).H
    inv=np.linalg.inv(np.linalg.cholesky(hm0))
    am0=waves(W0,sh,modes)[0]
    held=np.unique(np.r_[u,ts,(np.arange(297)+.4163)/297,(ts[:-1]+ts[1:])/2])
    fk=[];gg=[];period=[];wv=[];wa=[];fsave=[];ss=[]
    for t in held:
        W,D=fill(q,t,sh,movie,fs,c)
        z=W+float(hh(t))*D
        g,ii,s=price_geometry(z,n,ar);G=z[:,1:3]@z[:,1:3].transpose(0,2,1)
        ev=np.linalg.eigvalsh(J@G@J.transpose(0,2,1))*s*s
        lo,hi=np.unravel_index(ev.argmin(),ev.shape)[0],np.unravel_index(ev.argmax(),ev.shape)[0]
        H=Periods(z[:n,1:3].reshape(*sh,2,3)).H
        Amp=waves(z,sh,modes)[0]
        fk.append(g);gg.append([ev[lo,0],ev[hi,1]])
        period.append(max(abs(np.linalg.eigvalsh(inv@H@inv.T)-1)))
        wv.append(Amp);wa.append(np.max(abs(Amp-am0)));fsave.append(q[np.r_[ii,lo,hi]]);ss.append(s)
    gg=np.array(gg);fk=np.array(fk)
    z=dict(times=len(ts),retained_failed_times=int((bad>=1).sum()),attenuated=int((cap<1).sum()),
       uncorrectable_parent=unsat,work_geometry_before=np.max(old,axis=0).tolist(),
       work_geometry_after=np.max(corr,axis=0).tolist(),held=len(held),material_sites=len(q),
       held_signed_geometry=fk.max(axis=0).tolist(),held_relative_gram=float(max(1-gg.min(),gg.max()-1)),
       held_generalized_minmax=[gg.min(),gg.max()],held_period_error=max(period),held_wave_defect=max(wa),
       harmonic_wave_ranges=np.ptp(wv,axis=0).tolist(),terminal_attenuation=float(hh(1)),
       terminal_area_scale=ss[-1],most_reduced=float(cap.min()),target_sha='0f080a9c01805c6a2eb613dc1c5a251796494afd81689e0a0bb868eb84cf7add')
    np.savez_compressed(o/'area_restored_contact_recovery_on_the_same_positive_metric.npz',time=ts,attenuation=cap,
        held_times=held,geometry=fk,eigenvalues=gg,periods=period,amplitudes=wv,area_scale=ss,feet=fsave)
    report(o,'actual-phase-contact-recovery-and-full-registered-common-metric.json',z)
    print('repaired-physical-contact-window',z,flush=True)
if __name__=='__main__':main()
