"""Price the finite odd-support movie using its preserved diameter and its physical curvatures."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from actual_integrated_conormal_change import Parent,support
from joint_first_and_later_torus_odd_supports import DEN,curve,points,unique_rows,spectrum,report
from affine_and_odd_support_on_the_true_fullstep import endpoint_loss

MEMO='simultaneous_physical_first_and_later_odd_supports_against_their_single_realized_initial_metric.json'
BANK='shared_initial_and_later_odd_support_controls_on_the_actual_torus.npz'
RUN=48527411227
ZIP='b4ebc0c3ecf4371da204b1b470b0b88df5a3e10ee40fb799341db3d584f449d4'


def series_bound(row,modes):
    return sum((abs(arb(int(c)))/(DEN*int(m[0])) for c,m in zip(row,modes)),arb(0)).upper()


def data(A,t,q,ticks,clock,md):
    _,T,n,N=A.query(t,q)
    coeff=curve(ticks,t,clock)
    _,D=support(n,N,md)
    return T,D@coeff,N


def physical_curvature(T,N):
    # The oriented normal is the old N on the verified regular branch.
    L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    E=L@T
    shape=-(L@N)@E.swapaxes(-1,-2)
    skew=abs(shape-shape.swapaxes(-1,-2)).max()
    if skew>2e-7*(1+abs(shape).max()):
        raise ArithmeticError(('curvature frame asymmetry',float(skew)))
    return np.max(abs(np.linalg.eigvalsh((shape+shape.swapaxes(-1,-2))*.5)),axis=1)


def physical_periods(A,hg,times,ticks,clock,md,gains):
    from joint_first_and_later_torus_odd_supports import Periods,distances,period_record
    q=points(hg);hs=[];areas=[]
    for t in times:
        T,d,_=data(A,t,q,ticks,clock,md)
        row=[Periods((T+h*d).reshape(*hg,2,3)) for h in gains]
        hs.append([b.H for b in row]);areas.append([float(b.density.mean()) for b in row])
    hs=np.asarray(hs);areas=np.asarray(areas)
    return [[float(distances(h,h[0]).max()),*period_record(h,times,A.ts),
             float(abs(np.log(a/a[0])).max())] for h,a in zip(hs.swapaxes(0,1),areas.T)]


def main():
    ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    A=Parent(p,expected=RUN)
    if A.B.bound['sha256']!=ZIP or A.h>=0:
        raise ArithmeticError('wrong certified original surface or wrong selected artifact')
    old=json.loads((p/MEMO).read_text());z=np.load(p/BANK);ticks=z['ticks'];md=z['modes'];clock=z['clock']
    if (old['parent']['run']!=48517547142 or old['selected']!=0 or not np.any(ticks) or
            int(z['denominator'])!=DEN or not np.array_equal(md[:,0]%2,np.ones(len(md)))):
        raise ArithmeticError('the saved minimax bank is not the selected physical direction')
    gains=old['gains'];D=A.D;DL=(arb('2.57145136283960')*arb(A.B.proof['physical_s0'][0]).lower()).lower()
    if not arb('2.58')<DL<D:
        raise ArithmeticError('certified diameter scale')
    uniform=max(series_bound(r,md) for r in ticks);proven={};candidates=[]
    for i,h in enumerate(gains):
        # Convex interpolation of the integer bank and the full angular Hessian bound.
        bound=(arb(h)*uniform).upper()
        if not 10*bound<DL:
            proven[i]=dict(support_hessian=str(bound),regular_branch=False);continue
        prior=arb(old['unconditional_diameter_caps'][i]);prior_lower=prior.lower()
        signs=[str((arb(v).lower()*prior_lower/D).lower()) for v in old['unconditional_signed'][i]]
        image=old['image'][i]
        proven[i]=dict(support_hessian=str(bound),regular_branch=True,unconditional_diameter_upper=str(D),
                       known_reach_lower=str((DL/10-bound).lower()),signed=signs,image=image)
        if i==0 or (min(map(arb,signs))>arb(3)/10 and arb(image)>0):
            candidates.append(i)
    if not candidates or candidates[0]!=0:raise ArithmeticError('baseline motion bounds')
    oldH=old['harmonic_area'];hh={int(k):v for k,v in oldH.items()}
    hg=(43,49);ht=np.unique(np.r_[A.ts[::2],clock,(np.arange(31)+.67)/31])
    missed=[i for i in candidates if i not in hh]
    if missed:
        for i,row in zip(missed,physical_periods(A,hg,ht,ticks,clock,md,[gains[i] for i in missed])):
            hh[i]=row
    active=[i for i in candidates if i==0 or hh[i][0]<=hh[0][0]+2e-7]
    known=np.asarray(old['locations']).reshape(-1,3)
    gq=unique_rows(np.vstack((points((43,49),.581),A.B.g['BG'].x[::4],[[.22961830252913165,.5311241889233471]])))
    qq=unique_rows(np.vstack((A.B.qh,gq,points((57,61),.797),known[:,1:])))
    tt=np.unique(np.r_[A.ts,clock,(np.arange(73)+.611)/73,known[:,0],.0004380943670345601])
    T0,d0,_=data(A,0.,qq,ticks,clock,md)
    initials=[T0+gains[i]*d0 for i in active];H=[y@y.swapaxes(-1,-2) for y in initials]
    peak=np.zeros((len(active),3));loc=np.zeros((len(active),3,3))
    radius=float(np.nextafter(float((D/10).upper()),np.inf))
    for t in tt:
        T,d,N=data(A,t,qq,ticks,clock,md)
        for j,i in enumerate(active):
            U=T+gains[i]*d
            err=spectrum(U,H[j])[0]
            f=physical_curvature(U,N)*radius
            vals=np.column_stack((err,f));arg=np.argmax(vals,axis=0)
            for k in range(3):
                cand=float(vals[arg[k],k])
                if cand>peak[j,k]:
                    peak[j,k]=cand;loc[j,k]=[t,*qq[arg[k]]]
    eligible=[j for j in range(1,len(active)) if max(peak[j,:2])<max(peak[0,:2])-1e-8 and peak[j,2]<1]
    chosen=active[min(eligible,key=lambda j:max(peak[j,:2]))] if eligible else 0
    res=dict(parent=A.B.bound,base_raw=A.rec['source_world'],gains=gains,support=proven,uniform_full_gain_bound=str(uniform),
             diameter_lower=str(DL),diameter_upper=str(D),active_ids=active,marked_period=hh,held_grid=[len(tt),len(qq)],
             peak=peak.tolist(),locations=loc.tolist(),selected=chosen,selected_gain=gains[chosen],
             scope='continuous regular branch, unchanged diameter and all doubly normal chords for every certified gain; curvature and three metric components on this held grid are numerical')
    report(out,'preserved_diameter_and_the_measured_physical_curvatures_of_the_saved_two_endpoint_odd_support_worlds.json',res)
    np.savez_compressed(out/'selected_regular_odd_world_from_the_saved_two_endpoint_quarter_family.npz',
        ticks=ticks,modes=md,clock=clock,denominator=DEN,gain=gains[chosen])
    print('odd-support true diameter and exact shape operator grid',res,flush=True)


if __name__=='__main__':main()
