"""Compare every true harmonic phase with one complex target and a single torus translation path."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from strip_minimax import price
from scaled_waves import scale_at,unit_hodge


def cross(a,b):
    return a.real*b.imag-a.imag*b.real


def circle_three(p,q,r):
    u=q-p;v=r-p
    d=2*cross(u,v)
    if abs(d)<=1e-22:return None
    c=p+complex((abs(u)**2*v.imag-abs(v)**2*u.imag)/d,
                (u.real*abs(v)**2-v.real*abs(u)**2)/d)
    return c,abs(c-p)


def circle_two(points,p,q):
    c=(p+q)/2;radius=abs(p-q)/2
    left=None;right=None
    for r in points:
        if abs(r-c)<=radius+1e-14:continue
        result=circle_three(p,q,r)
        if result is None:continue
        side=cross(q-p,r-p);offset=cross(q-p,result[0]-p)
        if side>0 and (left is None or offset>left[0]):left=offset,result
        if side<0 and (right is None or offset<right[0]):right=offset,result
    choices=[v[1] for v in (left,right) if v is not None]
    return min(choices,key=lambda v:v[1]) if choices else (c,radius)


def circle(points):
    # The final explicit covering cost is recomputed over the entire point set.
    z=points[np.random.default_rng(743).permutation(len(points))]
    c=z[0];radius=0.
    for i,p in enumerate(z):
        if abs(p-c)<=radius+1e-14:continue
        c=p;radius=0.
        for j,q in enumerate(z[:i]):
            if abs(q-c)<=radius+1e-14:continue
            c,radius=circle_two(z[:j+1],p,q)
    return c,float(np.max(abs(points-c)))


def recenter(A,k,shift):
    Z=np.exp(2j*np.pi*(shift@k.T))*A
    c=np.array([circle(v)[0] for v in Z.T])
    residual=Z-c
    return float(np.max(abs(residual))),c,Z,residual


def initial(A,k,reference):
    one=np.ones(len(k));beta=np.zeros((len(A),2));warm=None
    for i,m in enumerate(A):
        z=price(k,m,A[reference],one,warm)
        beta[i]=z['translation'];warm=beta[i]
    return (beta-beta[0])%1.


def joint_step(A,k,beta,trust):
    R,c,Z,error=recenter(A,k,beta);N,M=error.shape
    # Two real components per shared mode and two translation coordinates per
    # non-initial time. Fixing beta[0]=0 removes the common torus gauge.
    cols=2*(N-1)+2*M+1;rid=[];cid=[];data=[];rhs=[]
    for i,j in zip(*np.where(abs(error)>=.55*R)):
        e=error[i,j]/R;v=Z[i,j]/R
        angles=[e/abs(e),1.,-1.,1j,-1j]
        for d in angles:
            ids=[2*(N-1)+2*j,2*(N-1)+2*j+1,cols-1]
            val=[-d.real,-d.imag,-1.]
            if i:
                ids.extend([2*(i-1),2*(i-1)+1])
                val.extend((np.real(np.conj(d)*2j*np.pi*v)*k[j]).tolist())
            rid.extend([len(rhs)]*len(ids));cid.extend(ids);data.extend(val)
            rhs.append(1.-np.real(np.conj(d)*e))
    matrix=coo_matrix((data,(rid,cid)),shape=(len(rhs),cols)).tocsr()
    objective=np.zeros(cols);objective[-1]=1.
    bound=[(-trust,trust)]*(2*(N-1))+[(-.32,.32)]*(2*M)+[(-.35,.01)]
    opt=linprog(objective,A_ub=matrix,b_ub=rhs,bounds=bound,method='highs')
    if not opt.success:return beta,dict(radius=R,status=opt.message)
    d=np.zeros_like(beta);d[1:]=opt.x[:2*(N-1)].reshape(N-1,2)
    winning=R;out=beta
    for a in (1.,.5,.25,.125,.0625,.03125,.015625):
        attempt=(beta+a*d)%1.;obj=recenter(A,k,attempt)[0]
        if obj<winning-1e-14:winning=obj;out=attempt
    return out,dict(radius_before=R,radius_after=winning,delta_linear=opt.fun,
                    trust=trust,linear_rows=len(rhs),true_improvement=R-winning)


def positive_mixture(Z):
    # One simplex vector applies to every mode. Thus the center has a genuine
    # positive representing probability measure. Finite site quadrature also
    # supplies such a measure before passing to the continuous surface.
    N,M=Z.shape;start=np.mean(Z,axis=0)
    unit=max(1e-12,float(np.max(abs(Z-start))))
    warm=np.exp(2j*np.pi*np.arange(12)/12)
    rays=[list(warm) for _ in range(M)]
    best=unit;weights=np.ones(N)/N;dual=0.
    for iteration in range(18):
        rows=[];rhs=[]
        for j,directions in enumerate(rays):
            d=np.array(directions)
            # The maximum over every material time is the support function
            # of that mode's measured complex point cloud.
            support=np.real(np.conj(d[:,None])*Z[None,:,j])/unit
            rows.append(np.c_[-support,-np.ones(len(d))])
            rhs.append(-np.max(support,axis=1))
        optimize=linprog(np.r_[np.zeros(N),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                         A_eq=np.r_[np.ones(N),0.][None],b_eq=[1.],
                         bounds=[(0.,1.)]*N+[(0.,None)],method='highs')
        if not optimize.success:raise ArithmeticError(('common probability mixture',optimize.message))
        # Cleaning the small solver residual preserves positivity and the exact
        # convex-sum interpretation of the displayed center.
        w=np.maximum(0.,optimize.x[:N]);w/=sum(w)
        c=w@Z;errors=Z-c;actual=float(np.max(abs(errors)))
        dual=max(dual,unit*optimize.fun)
        if actual<best:best=actual;weights=w
        if actual-dual<max(1e-11,3e-7*unit):break
        for j in range(M):
            i=int(np.argmax(abs(errors[:,j])));v=errors[i,j]
            if abs(v)>dual+3e-8*unit:rays[j].append(v/abs(v))
    c=weights@Z
    return weights,c,float(np.max(abs(Z-c))),float(dual)


def bank(m,H,k,shared_scale=None):
    norms=scale_at(k,H,H,0.) if shared_scale is None else np.asarray(shared_scale,float)
    if norms.shape!=(len(k),) or np.min(norms)<=0:raise ValueError("the comparison requires one positive weight per character")
    A=m/norms
    one=np.ones(len(k));N=len(A);single=np.ptp(abs(A),axis=0)/2
    # A certified optimizer for the continuous physical measurements would
    # additionally require outward moment/phase intervals.
    pairs={(0,N-1)}
    for j in range(len(k)):
        a=int(np.argmin(abs(A[:,j])));b=int(np.argmax(abs(A[:,j])))
        if a!=b:pairs.add(tuple(sorted((a,b))))
    trials=[]
    for ref in (0,N//2):
        beta=initial(A,k,ref);seed=recenter(A,k,beta)[0];history=[]
        for trust in (.04,.025,.015,.008,.004,.002,.001,.0005):
            beta,desc=joint_step(A,k,beta,trust);history.append(desc)
        cost,center,Z,err=recenter(A,k,beta)
        trials.append((cost,beta,center,Z,err,ref,seed,history))
    R,beta,center,Z,err,ref,seed,history=min(trials,key=lambda z:z[0])
    # Add actual widely separated residual times; each lower bound is valid
    # against all common centers even when the three translations are unrelated.
    for j in range(len(k)):
        d=abs(Z[:,j,None]-Z[None,:,j]);a,b=np.unravel_index(np.argmax(d),d.shape)
        if a!=b:pairs.add(tuple(sorted((int(a),int(b)))))
    prev=single.max();worst=None
    for i,j in sorted(pairs):
        delta=(beta[j]-beta[i])%1
        answer=price(k,A[j],A[i],one,delta)
        low=.5*answer['lower']
        if low>=prev:
            prev=low;worst=[i,j,low,answer['upper']/2]
    lift=np.vstack([beta[0],beta[0]+np.cumsum((np.diff(beta,axis=0)+.5)%1-.5,axis=0)])
    explicit=float(np.max(abs(np.exp(2j*np.pi*(lift@k.T))*A-center)))
    if abs(explicit-R)>1e-12:raise ArithmeticError('actual sampled lift changed the common complex center')
    ii,jj=np.unravel_index(np.argmax(abs(err)),err.shape)
    weights,mix,mixture_upper,mixture_lower=positive_mixture(Z)
    active=np.flatnonzero(weights>1e-9)
    return dict(positive_mixture_upper=mixture_upper,positive_mixture_fixed_path_lower=mixture_lower,
                positive_mixture_support=active.tolist(),positive_mixture_weights=weights[active].tolist(),time_count=N,characters=len(k),shared_weight=norms.tolist(),lower=float(prev),upper=explicit,
                worst_true_pair=worst,reference_time=ref,initial_radius=seed,exchange=history,
                tested_pair_lower_bounds=len(pairs),one_mode_lower=float(single.max()),maximum_residual_site=[int(ii),k[jj].tolist()],
                largest_neighbor_translation=float(np.max(np.linalg.norm(np.diff(lift,axis=0),axis=1)))),lift,center,mix,weights


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    job=json.loads((p/'canonical-normal-response-physical-fields-and-complete-held-tensors.json').read_text())
    rows=job['held'];selected=[0,next(i for i,r in enumerate(rows) if r['step']==1/16)]
    full={};banks=[]
    for i in selected:
        a=np.load(p/f'canonical-true-normal-world-candidate-{i}.npz')
        k=a['k'];m=a['physical_moments'];h=a['invariants'][0]
        if not banks:H=unit_hodge(np.array([[h[0],h[1]],[h[1],h[3]]]))
        banks.append((str(i),a['time'],m,rows[i]['step'],[rows[i]['curvature'],rows[i]['ordered_ball']],rows[i]['signed']))
    fixed=json.loads((p/'whole-physical-and-registered-metric-after-compact-transverse-endpoint-correction.json').read_text())
    if not fixed['complete_sampled_pass']:raise ArithmeticError('the compact corrected physical endpoint input failed its original held check')
    a=np.load(p/'actual-whole-compact-endpoint-corrected-torus-samples.npz')
    banks.append(('physical-endpoint-compensation',a['time'],a['moments'],None,
                  [fixed['curvature'],fixed['ordered_ball']],fixed['signed']))
    for name,times,m,step,geometry,marks in banks:
        result,lift,center,mix,weights=bank(m,H,k)
        result.update(step=step,inherited_geometry=geometry,
                      actual_given_material_motion=marks,time_points=times.tolist())
        full[name]=result
        np.savez_compressed(out/f'one-shared-complex-center-and-continuous-shift-for-physical-bank-{name}.npz',
                            time=times,shift=lift,center=center,positive_center=mix,probability_weights=weights,k=k)
        print('same center and one simultaneous time path for the whole measured physical character bank',name,
              result['lower'],result['upper'],result['positive_mixture_upper'],result['maximum_residual_site'],result['worst_true_pair'],flush=True)
        (out/'entire-harmonic-bank-one-common-center-and-time-path.json').write_text(json.dumps(full))


if __name__=='__main__':main()
