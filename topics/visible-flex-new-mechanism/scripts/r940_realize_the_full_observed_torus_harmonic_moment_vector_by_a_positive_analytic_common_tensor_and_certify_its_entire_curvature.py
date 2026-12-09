"""Realize the prescribed forty complex physical area moments by one positive analytic torus metric."""
from fractions import Fraction
from pathlib import Path
import numpy as np
from canonical_joint_normal import report
from entire_intrinsic_density import (FourierTorus,PI,add,neg,mul,divide,enclose,
    sum_interval,up,down,exp_bound,absolute_bound)
from actual_target_moments import integral_enclosures,align


def feature(z,k):
    x=(2*np.pi)*(z@k.T)
    return np.column_stack((np.cos(x),np.sin(x)))


def packed(c,a):
    u,v=np.split(c,2)
    x,y=np.split(a,2)
    return np.r_[u,x,v,y]


def newton(phi,base,target):
    a=np.zeros(phi.shape[1]);history=[]
    for unused in range(18):
        v=base+phi@a
        q=np.exp(v-v.max());q/=q.sum()
        mu=q@phi
        e=mu-target
        n=float(np.linalg.norm(e));history.append(n)
        if n<4e-15:break
        centered=phi-mu
        h=centered.T@(q[:,None]*centered)
        da=np.linalg.solve(h,e)
        for j in range(16):
            b=a-(2.**-j)*da
            w=base+phi@b
            qq=np.exp(w-w.max());qq/=qq.sum()
            if np.linalg.norm(qq@phi-target)<n:
                a=b;break
        else:break
    return a,history


def norm_up(values):
    x=np.asarray(values,dtype=float)
    s=sum_interval(mul(enclose(x),enclose(x)))[1]
    return float(up(np.sqrt(s)))


def exact_root(k,weights,L,target,H,A,r):
    # Each binary64 datum is regarded as an exact rational number.
    table,Z,quad=integral_enclosures(k,weights,L)
    residual=[]
    n=len(L)
    for j,l in enumerate(L):
        for h in range(2):
            s=add(table[tuple(l)][h],neg(enclose(target[j+h*n])))
            residual.append(absolute_bound(s))
    residual=norm_up(residual)
    model=FourierTorus(k,*np.split(weights,2),H,A)
    for j in range(54,1,-1):
        rad=2.**-j
        e=mul(enclose(up(np.sqrt(float(n)))),enclose(rad))[1]
        exponent=mul(enclose(-2.),add(enclose(model.coeff_bound),enclose(e)))
        eigen=mul(enclose(.5),exp_bound(exponent))[0]
        if residual<mul(enclose(eigen),enclose(rad))[0]:
            break
    else:raise ArithmeticError(('no root ball',residual,model.coeff_bound))
    # At each torus point the paired sine/cosine curvature row has norm sqrt(sum w_k^2).
    dP=mul(enclose(norm_up([q[1] for q in model.weight[-n:]])),enclose(rad))[1]
    inv_scale=divide(mul(mul(enclose(r),enclose(r)),Z),enclose(2*A))
    extra=mul(mul(inv_scale,exp_bound(enclose(model.coeff_bound))),enclose(dP))[1]
    texp=exp_bound(mul(enclose(-2.),enclose(e)))
    threshold=add(texp,neg(enclose(extra)))[0]
    curv=model.curvature(r,Z,threshold=threshold,start=32,last=1024)
    ix,iy=np.indices((40,40));P=model.values(2*ix+1,2*iy+1,80)[1]
    sg=np.sign(.5*(P[0]+P[1])).astype(int)
    mass=model.positive_mass(40,sg,Fraction(1,2),Fraction(1,2))
    lower=add(mass,neg(mul(enclose(.25),enclose(dP))))[0]
    # A failed shrunken acceptance threshold alone is inconclusive. Prove a
    # genuine bad point only if a reverse transfer lower bound exceeds one.
    bad=0.
    if curv.get('counterexample',False):
        L0,U0=curv['directed_scaled_curvature']
        bad=mul(texp,add(enclose(max(0.,L0,-U0)),neg(enclose(extra))))[0]
    return dict(moment_residual=residual,Hessian_min=eigen,ball_radius=rad,
        pointwise_log_exponent_error=e,laplacian_error=dP,Z=Z,curvature=curv,
        true_root_curvature_pass=curv['unresolved']==0,true_root_curvature_bad_point_lower=bad,
        true_root_positive_curvature_mass=lower,true_root_mass_pass=lower>4*PI[1],
        exact_target_integrals=quad)


def metric_spectrum(k,weights,Z,H,A,atlas,eu):
    def local_spectrum(g,u):
        Li=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(H)))
        e=np.linalg.eigvalsh(Li@g@Li.T)
        s=(.5*sum(Z)/A)*np.exp(-u)
        return np.max(1-e[:,0]*s),np.max(e[:,1]*s-1)
    gs=atlas['canonical_gram'];xs=atlas['canonical_u'];shift=atlas['translation'].copy()
    tr=atlas['endpoint_test']
    tr=tr[np.min(tr[:,2:],axis=1)>.30005]
    if not len(tr):raise ArithmeticError('no valid marked terminal landmark origin')
    eg=gs[-1][:,[0,1,1,2]].reshape(-1,2,2)
    arg=2*np.pi*(xs[-1]@k.T);zbase=np.exp(1j*arg);cc,ss=np.split(weights,2)
    def last(test):
        u=(zbase@((cc-1j*ss)*np.exp(2j*np.pi*k@test[:2]))).real
        return max(local_spectrum(eg,u))
    row=min(tr,key=last);shift[-1]=row[:2]
    lo=hi=0.
    for i,(X,G) in enumerate(zip(xs,gs)):
        gv=G[:,[0,1,1,2]].reshape(-1,2,2)
        a,b=local_spectrum(gv,feature(X+shift[i],k)@weights)
        lo=max(lo,a);hi=max(hi,b)
    return dict(unscaled_test=[lo,hi],root_spectrum_bound_at_test_points=
        max(1.-(1.-lo)*np.exp(-2*eu)*Z[0]/(.5*sum(Z)),(1.+hi)*np.exp(2*eu)*Z[1]/(.5*sum(Z))-1.),
        signed_witness=row[2:].tolist(),terminal_shift=row[:2].tolist())


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    t=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    m=np.load(p/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz')
    d=np.load(p/'actual-selected-torus-density-and-all-measured-phase-moment-responses.npz')
    atlas=np.load(p/'whole-positive-bicubic-harmonic-registration-of-the-physical-returned-torus.npz')
    k0=t['density_frequencies'];L=m['k'];c=t['density_coefficients'];H=t['H'];A=float(t['area'])
    if len({tuple(q) for q in np.vstack((L,-L))})!=2*len(L) or np.any(np.all(L==0,axis=1)):
        raise ArithmeticError('dependent moment coordinates')
    scales=m['scale'];mix=(m['w']@m['Z'])*scales;C=d['target'];P=d['physical']
    _,phase=align(mix,C,L,scales,[np.zeros(2)])
    destination=mix*np.exp(2j*np.pi*(L@phase))
    grid=np.indices((111,111)).reshape(2,-1).T/111
    phi=feature(grid,L);base=feature(grid,k0)@c
    k=np.vstack((k0,L));r=float(up(2.63482161375/10.))
    events=[];stored={}
    for gamma in [1.,.75,.5,.25,.125,.0625,.03125,.015625]:
        cc=C+gamma*(destination-C)
        target=np.r_[cc.real,cc.imag]
        a,hist=newton(phi,base,target);weights=packed(c,a)
        proof=exact_root(k,weights,L,target,H[0],A,r)
        z=proof['Z'];eu=proof['pointwise_log_exponent_error']
        material=metric_spectrum(k,weights,z,H,A,atlas,eu)
        # Compare the exact specified moment vector with the physical measurements.
        # The old mixture origins and the previous target origins are both legal.
        hi=[];sh=[]
        for i,obs in enumerate(P):
            value,v=align(obs,cc,L,scales,[d['translation'][i],m['shift'][i]+phase])
            hi.append(value);sh.append(v)
        lo=float(np.max(abs(abs(P)-abs(cc))/scales))
        event=dict(fraction=gamma,Newton_residuals=hist,root=proof,physical_measured_lower=lo,
            physical_realized_upper=max(hi),material=material)
        events.append(event)
        stored['target_'+str(len(events))]=target;stored['a_'+str(len(events))]=a
        stored['origin_'+str(len(events))]=sh
        print('true exponential-moment shape',gamma,proof['ball_radius'],proof['Hessian_min'],
            proof['true_root_curvature_pass'],proof['true_root_curvature_bad_point_lower'],
            proof['true_root_positive_curvature_mass'],lo,max(hi),material,flush=True)
    np.savez_compressed(out/'actual-common-exponential-moment-roots-with-entire-curvature-and-registered-world-witnesses.npz',
        base_k=k0,base_coefficients=c,matched_k=L,H=H,area=A,reference_phase=phase,**stored)
    report(out,'actual-common-torus-metrics-with-prescribed-physical-harmonic-moments.json',events)


if __name__=='__main__':main()
