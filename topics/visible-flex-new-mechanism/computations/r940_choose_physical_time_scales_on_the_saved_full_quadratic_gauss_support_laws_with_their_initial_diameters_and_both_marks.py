"""Use the returned extrema and actual normal-support laws to move the entire physical torus at every time."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json
import numpy as np
from scipy.optimize import linprog
import completed_quadratic_support as body
from returned_physical_quadratic_supports import RUN,HASH,PRICE,PARAMETER
pp=body.pp
OUT='physical_time_scales_on_returned_quadratic_gauss_supports_with_exact_relative_rolling_geometry.json'
PAR='actual_quadratic_support_choice_and_positive_time_scale_with_equal_endpoint_scale.npz'
UNIT=1<<26
def balance(l,h):
    s=int(round(2*UNIT/(l+h)));return s,max(1-s*l/UNIT,s*h/UNIT-1)
def root_bounds(s):
    z=F(s,UNIT);n=1<<45;a=isqrt(z.numerator*n*n//z.denominator)
    return F(a,n),F(a+int(a*a*z.denominator!=z.numerator*n*n),n)
def setup(p):
    source=json.loads((p/PRICE).read_text());orig=json.loads((p/pp.OUT).read_text());a=pp.World(p);pick=source['physical_parallel_choice']
    if not source['finished'] or source['source']!=body.RUN or source['source_zip']!=body.HASH or source['selected'] is not None or source['grid']!=[1181,15156] or len(source['ends'])!=11 or pick!=5 or not orig['endpoint'][pick]['valid']:raise ValueError('different complete physical support study')
    with np.load(p/pp.PAR,allow_pickle=False) as pre,np.load(p/PARAMETER,allow_pickle=False) as z:
        base=pre['exact_uv'][pick];bt=pre['nodes'];kn=z['nodes'];laws=z['quadratic_support'];unit=int(z['denominator']);bounds=z['complete_extreme_eigen_bounds']
        if int(z['source'])!=body.RUN or str(z['sha256'])!=body.HASH or int(z['parallel_choice'])!=pick or int(pre['denominator'])!=a.unit or unit!=int(base[-1,0]) or bounds.shape!=(*laws.shape[:2],2) or any(not np.array_equal(z[0],np.r_[unit,np.zeros(6,dtype=int)]) for z in laws):raise ValueError('different physical support parameters')
    for j,law in enumerate(laws):
        if np.any(2*(law[:,0]-unit)<np.maximum(2*bounds[j,:,1]-bounds[j,:,0],bounds[j,:,1]-2*bounds[j,:,0])):raise ValueError('lost exact whole-sphere rolling inequality')
    return a,source,base,bt,kn,laws,unit
def prices(a,base,bt,kn,laws,unit,ids,q,ts):
    W=a.white(q);r=float(a.radius);data=np.empty((len(ids),len(ts),2))
    for n,t in enumerate(ts):
        _,T,N,DN=a.jet(t,q);i,u=pp.parent.at(t,bt);m,d=((1-u)*base[i]+u*base[i+1])/a.unit
        Z=W@(m*T+r*d*DN);columns=r*(W@body.directions(N,DN));k,u=pp.parent.at(t,kn)
        for p,j in enumerate(ids):
            v=((1-u)*laws[j,k]+u*laws[j,k+1])/unit;V=v[0]*Z+np.tensordot(v[1:],columns,axes=1);g=V@V.swapaxes(1,2);mid=(g[:,0,0]+g[:,1,1])/2;rad=np.hypot((g[:,0,0]-g[:,1,1])/2,g[:,0,1]);data[p,n]=[(mid-rad).min(),(mid+rad).max()]
    return data
def time_law(nodes,ts,ev):
    l,h=ev.T;B=np.zeros((len(ts),len(nodes)))
    for i,t in enumerate(ts):
        k,u=pp.parent.at(t,nodes);B[i,k]=1-u;B[i,k+1]=u
    # Squared scales interpolate linearly. Any constant is allowed; all new scales exceed or equal the common endpoint scale.
    A=np.vstack([np.c_[-l[:,None]*B,-np.ones(len(ts))],np.c_[h[:,None]*B,-np.ones(len(ts))]])
    C=np.zeros((len(nodes)-2,len(nodes)+1));C[:,0]=1;C[:,1:-2]-=np.eye(len(nodes)-2)
    eq=np.zeros((1,len(nodes)+1));eq[0,0]=1;eq[0,-2]=-1
    sol=linprog(np.r_[np.zeros(len(nodes)),1.],A_ub=np.vstack([A,C]),b_ub=np.r_[-np.ones(len(ts)),np.ones(len(ts)),np.zeros(len(C))],
        A_eq=eq,b_eq=[0.],bounds=[(.5,2.)]*len(nodes)+[(0.,1.)],method='highs')
    if not sol.success:raise ArithmeticError('unexpected infeasibility of the constant scale')
    z=np.rint(UNIT*sol.x[:-1]).astype(np.int64);z=np.maximum(z,z[0]);z[-1]=z[0]
    if z.min()!=z[0] or z[0]<=0:raise ArithmeticError('endpoint radius normalization failed')
    return z
def evaluate(s,ts,ev,nodes):
    z=np.interp(ts,nodes,s)/UNIT;l=z*ev[:,0];h=z*ev[:,1]
    return dict(lower=float(l.min()),upper=float(h.max()),peak=float(max(1-l.min(),h.max()-1)),lower_time=float(ts[l.argmin()]),upper_time=float(ts[h.argmax()]))
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);a,src,base,bt,kn,laws,unit=setup(p)
    fixed=[balance(l,h) for l,h in zip(src['lower'],src['upper'])];ok=[i for i in range(2,len(laws)) if np.any(laws[i,:,1:]) and src['ends'][i]['valid']]
    if not ok:
        rejected=dict(finished=True,source=RUN,archive=HASH,certified_physical_choice=None,all_scalar_balance=fixed,original_diameter=src['true_D0'],original_radius=src['true_radius'],marked_bounds=src['ends'])
        (o/OUT).write_text(json.dumps(rejected))
        print('all nonzero saved support tensors fail one true endpoint bound',[(i,row['valid']) for i,row in enumerate(src['ends'])],flush=True)
        return
    chosen=min(ok,key=lambda i:fixed[i][1]);cap=F(*src['true_D0']);R=F(*src['true_radius']);ends=src['ends'][chosen]
    if not ends['valid'] or min(F(n,d) for _,n,d in ends['signed'])<=F(3,10) or F(*ends['image'])<=0 or 10*R<cap:raise ValueError('true geometry or macro failed')
    result=dict(finished=False,source=RUN,archive=HASH,certified_physical_choice=chosen,returned_grid=src['grid'],all_scalar_balance=fixed,selected_nonzero_coefficients=int(np.count_nonzero(laws[chosen,:,1:])),
        fixed_metric=src['reference'],original_diameter=src['true_D0'],original_radius=src['true_radius'],unaltered_normalized_marks=ends['signed'],old_absolute_image=ends['image'])
    def save():(o/OUT).write_text(json.dumps(result))
    z0=fixed[chosen][0];lo,hi=root_bounds(z0);result.update(first_diameter_upper=float(hi*cap),first_rolling_lower=float(lo*R),first_unmarked_lower=float(lo*F(*ends['image'])),
        beats_both_constant_comparators=fixed[chosen][1]<min(x[1] for x in fixed[:2]));save()
    print('new complete constant physical scales on the saved true spectra',chosen,fixed[:3],fixed[chosen],float(hi*cap),float(lo*R),flush=True)
    qfn=pp.parent.core.parent.points
    qt=np.unique(np.vstack([qfn((41,47),.444),qfn((37,43),.237),*(np.asarray(src['worst'][j])[:,1:] for j in (0,1,chosen))]),axis=0)
    nodes=np.unique(np.r_[0.,1.,np.linspace(0,1,24),np.asarray(src['worst'][chosen])[:,0],a.tk[::27],kn[::3]])
    ts=np.unique(np.r_[nodes,(nodes[:-1]+nodes[1:])/2,a.tk[::4],bt[::5]])
    tr=prices(a,base,bt,kn,laws,unit,[chosen],qt,ts)[0]
    laws2=[np.full(len(nodes),z0,dtype=np.int64),time_law(nodes,ts,tr)]
    for k in (1,2):
        z=np.rint((k*laws2[0]+laws2[1])/(k+1)).astype(np.int64);z=np.maximum(z,z[0]);z[-1]=z[0];laws2.append(z)
    q=np.unique(np.vstack([qfn((67,73),.434),qfn((59,61),.258),qfn((53,57),.812),*(np.asarray(src['worst'][j])[:,1:] for j in (0,1,chosen))]),axis=0)
    times=np.unique(np.r_[a.tk,bt,kn,nodes,(a.tk[:-1]+a.tk[1:])/2,(np.arange(163)+.373)/163,(np.arange(137)+.817)/137,1.,0.])
    IDs=[0,1,chosen];ind=prices(a,base,bt,kn,laws,unit,IDs,q,times)
    out=[evaluate(z,times,ind[-1],nodes) for z in laws2]
    other=[balance(np.min(e[:,0]),np.max(e[:,1])) for e in ind]
    best=min(range(len(out)),key=lambda i:out[i]['peak']);z=laws2[best];lo,hi=root_bounds(int(z[0]))
    result.update(finished=True,grid=[len(times),len(q)],controls=nodes.tolist(),selected_time_law=best,changed_scale_at=int(np.count_nonzero(z!=z[0])),
        independent=out,independent_constant_comparators=other,independent_unconstrained_time_scale_lower=[float(np.max((e[:,1]-e[:,0])/(e[:,1]+e[:,0]))) for e in ind],
        D_upper_rational=[(hi*cap).numerator,(hi*cap).denominator],reach_lower_rational=[(lo*R).numerator,(lo*R).denominator],
        exact_scale_first_last=int(z[0]),beats_original_support_on_fresh_grid=out[best]['peak']<min(x[1] for x in other[:2]));save()
    np.savez_compressed(o/PAR,physical_support_choice=chosen,time_scale_choice=best,knots=nodes,squared_scale=z,denominator=UNIT,source=RUN,source_archive=HASH)
    print('actual positive scale with equal endpoints on an independent material and time net',result['grid'],chosen,best,out,other,result['independent_unconstrained_time_scale_lower'],flush=True)
if __name__=='__main__':main()
