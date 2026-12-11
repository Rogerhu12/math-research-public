"""Free both real endpoint poles on the saved equal-period torus and price the new diameter."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist,squareform
from class_reserve import interp
from density_mob import Family
from mobius import coordinates
import physically_fit_two_free_amplitudes_on_the_changed_quartic_world as last
import physically_correct_the_obstructing_complex_mode_on_the_equal_period_quartic_torus as first
import directed_initial_diameter_and_two_endpoint_area_scales as charge
from common_scale_signs_on_the_actual_quartic_torus import MarkedEndpoints
from saved_two_free_harmonic_amplitudes_before_moving_the_initial_torus import ID,ZIP

OUT='physical_quartic_tori_with_both_initial_and_terminal_mobius_poles_free.json'
PAR='measured_two_endpoint_world_poles_on_the_complete_equal_area_quartic_torus.npz'


def diameter_rows(s,b):
    w,df=coordinates(b,s.X);dm=s.J/w**2;dm/=dm.sum()
    dl=df/w[:,None];center=dm@dl
    Y=s.positions(b);h=ConvexHull(Y).vertices
    dist=squareform(pdist(Y[h]));values=[]
    for ij in np.argpartition(dist.ravel(),-12)[-12:]:
        i,j=np.unravel_index(ij,dist.shape)
        if i<j:values.append(center-.5*(dl[h[i]]+dl[h[j]]))
    return np.unique(values,axis=0)


def solve(st,times,T,C,trust,weight,hard,include_radius):
    n=3*len(T);A=[];B=[];V=[];rhs=[]
    def add(t,v,v0,extra,cap):
        j=min(np.searchsorted(T,t,side='right')-1,len(T)-2);u=(t-T[j])/(T[j+1]-T[j]);row=len(rhs)
        for h,val in [(j,(1-u)*v),(j+1,u*v),(0,v0)]:
            A.extend([row]*3);B.extend(3*h+np.arange(3));V.extend(val)
        for h,val in extra:A.append(row);B.append(h);V.append(val)
        rhs.append(float(cap))
    b=np.array([interp(t,T,C/first.DEN) for t in times]);zero=np.zeros(3)
    measurements=[last.measurements(s,x,True) for s,x in zip(st,b)]
    O=np.array([v[0] for v in measurements]);spread=np.maximum(np.ptp(O,axis=0),[.0001,.001,.001])
    J0=measurements[0][1];DR=diameter_rows(st[0],b[0]) if include_radius else [zero]
    for i,(t,s,x) in enumerate(zip(times,st,b)):
        get,_,e,L,k,W=s.at(x,True)
        for val,v in zip(e,L):add(t,v,zero,[(n,-1)],-val)
        for val,v in zip(k,W):
            for d in DR:add(t,v,val*d,[],max(.99998,val)-val)
        Oi,J=measurements[i];gap=(Oi-O[0])/spread
        for h in range(3):
            for sg in [1,-1]:
                v=sg*J[h]/spread[h];v0=-sg*J0[h]/spread[h]
                add(t,v,v0,[(n+1+h,-1)],-sg*gap[h])
                if i==len(st)-1:add(t,v,v0,[(n+4+h,-1)],-sg*gap[h])
            if i==len(st)-1 and hard and abs(gap[h])>1e-8:
                sign=np.sign(gap[h]);add(t,sign*J[h]/spread[h],-sign*J0[h]/spread[h],[],-.02*abs(gap[h]))
    obj=np.r_[np.zeros(n),1.,np.full(3,weight),np.full(3,3*weight)]
    lp=linprog(obj,A_ub=coo_matrix((V,(A,B)),shape=(len(rhs),n+7)).tocsr(),b_ub=rhs,
               bounds=[(-trust,trust)]*n+[(0,None)]*7,method='highs')
    info=dict(status=int(lp.status),message=lp.message,rows=len(rhs),hard=hard,radius_response=include_radius,trust=trust,weight=weight)
    if lp.success:info.update(spectral=float(lp.x[n]),predicted_end=(lp.x[n+4:]*spread).tolist())
    return lp.x[:n].reshape(-1,3) if lp.success else None,info


def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    read=lambda s:json.loads((root/s).read_text())
    bound=read('bound_complete_physical_parent.json')
    if (bound['run'],bound['sha256'])!=(ID,ZIP):raise ArithmeticError('unexpected previous physical endpoint estimates')
    rec=read(last.OUT)
    if not rec['finished']:raise ArithmeticError('unfinished physical free-phase clocks')
    with np.load(root/last.PAR,allow_pickle=False) as z:
        T=z['times'].copy();bank=z['coefficients'].copy();den=int(z['denominator'])
    if den!=first.DEN or len(bank)!=len(rec['measurements']):raise ArithmeticError('inconsistent physical pole paths')
    idx=rec['choice']
    if idx is None:
        ids=[i for i in range(1,len(bank)) if np.any(bank[i,-1]!=bank[0,-1])]
        if not ids:ids=[0]
        goal=np.maximum(rec['original']['intrinsic_end'],1e-8)
        idx=min(ids,key=lambda i:max(np.asarray(rec['measurements'][i]['intrinsic_end'])/goal))
    base=bank[idx];fam=Family(root);old=np.load(root/'geometry-reserved-canonical-conformal-controls.npz')
    whole=first.bounds_for_old_parent();ep=MarkedEndpoints(root)
    times=np.unique(np.r_[T,(T[:-1]+T[1:])/2]);st=first.make_phases(fam,old,times,(47,55))
    pool=[base];labels=[['previous',int(idx)]];seen={base.tobytes()};lps=[]
    def put(x,name):
        for a in (1.,.5,.25,.125,.0625):
            C=base+np.rint(a*den*x).astype(np.int64)
            if C.tobytes() in seen:continue
            seen.add(C.tobytes());pool.append(C);labels.append([name,a])
    for trust,w,hard,rr in [(.014,.14,True,True),(.030,.5,True,True),(.030,.15,False,True),(.024,.6,False,True),(.020,.4,True,False)]:
        x,meta=solve(st,times,T,base,trust,w,hard,rr);lps.append(meta)
        if x is not None:put(x,len(lps)-1)
    # The additional two-ended Newton direction tests the actual combined row space.
    v0,J0=last.measurements(st[0],base[0]/den,True);v1,J1=last.measurements(st[-1],base[-1]/den,True)
    J=np.hstack((-J0,J1));sv=np.linalg.svd(J,compute_uv=False)
    x=np.linalg.lstsq(J,v0-v1,rcond=1e-12)[0];x*=min(1.,.035/max(abs(x).max(),1e-14))
    put((1-T[:,None])*x[:3]+T[:,None]*x[3:],'two_end_direct')
    del st
    np.savez_compressed(out/PAR,times=T,denominator=den,coefficients=pool)
    # Pay the new initial surface for every candidate before using its radius in any comparison.
    sizes=charge.bound(root,out,pool,den)
    if len(sizes)!=len(pool):raise ArithmeticError('missing true endpoint area/diameter window')
    fine=np.unique(np.r_[T,(T[1:]+T[:-1])/2,(3*T[:-1]+T[1:])/4,(np.arange(97)+.437)/97])
    st=first.make_phases(fam,old,fine,(81,89));rows=[];orig=last.price(st,np.zeros((len(fine),3)))
    for j,C in enumerate(pool):
        if sizes[j,0]!=j:raise ArithmeticError('diameter row ordering')
        path=np.array([interp(t,T,C/den) for t in fine]);q=last.price(st,path)
        d=charge.both_marks(ep,C,den,sizes[j],whole[-1][-1])
        ratio=sizes[j,-1]/first.DCAP;required=sizes[j,-1]/10
        full=first.directed_cost(T,C,whole)
        q.update(labels=labels[j],D_upper=float(sizes[j,-1]),raw_D_upper=float(sizes[j,1]),scale_bounds=sizes[j,2:6].tolist(),
                 sampled_required_contacts=(ratio*np.array(q['signed']+[q['focus']])).tolist(),
                 required_radius=required,guaranteed_reach=full['guaranteed_reach'],endpoint_certificate=d)
        rows.append(q)
    base=rows[0];valid=[]
    for i,q in enumerate(rows[1:],1):
        d=q['endpoint_certificate']
        if min(x[1] for x in d['signed'])<=.3 or d['hausdorff']<=0 or max(q['sampled_required_contacts'])>=1:continue
        if max(q['sides'])>=min(max(base['sides']),max(orig['sides']))-1e-10:continue
        if np.any(np.asarray(q['intrinsic_end'])>=np.minimum(base['intrinsic_end'],orig['intrinsic_end'])):continue
        valid.append(i)
    choice=min(valid,key=lambda i:max(rows[i]['sides']),default=None)
    obj=lambda i:max(np.array(rows[i]['intrinsic_end'])/np.maximum(orig['intrinsic_end'],1e-10))
    best=min(range(1,len(pool)),key=obj,default=None)
    report=dict(finished=True,choice=choice,source=ID,source_zip=ZIP,reference='fixed first induced metric of the original 75-segment family',
                subset=int(idx),terminal_pair_singular=sv.tolist(),lps=lps,original=orig,measurements=rows,stations=[len(fine),81,89])
    (out/OUT).write_text(json.dumps(report))
    print('two moving physical poles with new interval initial diameters',len(pool),sv.tolist(),'saved',base,
          'accepted',choice,None if choice is None else rows[choice],'three-row best',best,None if best is None else rows[best],flush=True)

if __name__=='__main__':
    main()
