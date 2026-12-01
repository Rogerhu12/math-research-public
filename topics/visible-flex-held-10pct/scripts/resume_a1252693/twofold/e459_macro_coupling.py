"""Design finite e459 shoulder/annulus corrections from the same full physical height and genuine deep endpoint."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from math import comb
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from shoulder_dirichlet import R,W,digest,read_tail,write


def mul(p,q):
    out=[Q(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):out[i+j]+=x*y
    return out


def scaled(p,x):
    return [c*x for c in p]


def add(*ps):
    return [sum((p[i] for p in ps if i<len(p)),Q(0)) for i in range(max(map(len,ps)))]


def bernstein(p,n=11):
    return [sum((p[j]*Q(comb(k,j),comb(n,j)) for j in range(min(k+1,len(p)))),Q(0)) for k in range(n+1)]


def collar(windows):
    """Exact rational degree-11 collar coefficients for an additive change to the common regular w."""
    radii=sorted({Q(str(v)) for _,lo,hi in windows for v in (lo,hi)})
    if not Q(1,100000)<radii[0]<radii[-1]<Q(R):raise ValueError('Macro support is outside the regular collar')
    K=15*Q(W)/(8*Q(R));results=[]
    for left,right in zip(radii,radii[1:]):
        for j in range(4):
            a=left+(right-left)*j/4;b=left+(right-left)*(j+1)/4
            r=[a,b-a];rr=scaled(mul(r,r),1/Q(R)**2)
            w=scaled(mul(r,add([Q(1)],scaled(rr,Q(-2,3)),scaled(mul(rr,rr),Q(1,5)))),K)
            modes=[]
            for kind,low,high in windows:
                lo,hi=Q(str(low)),Q(str(high))
                if not lo<=a<b<=hi:
                    modes.append([Q(0)]*12);continue
                v=[(a-lo)/(hi-lo),(b-a)/(hi-lo)]
                u=mul(v,add([Q(1)],scaled(v,-1)))
                bump=scaled(mul(mul(u,u),u),64)
                if kind=='relative':bump=scaled(mul(w,bump),-1)
                elif kind!='absolute':raise ValueError('Unknown macro sign convention')
                modes.append(bernstein(bump))
            wb=bernstein(w)
            if min(wb)<=0:raise ArithmeticError('The base regular collar lacks a positive Bernstein enclosure')
            results.append((a,b,wb,list(zip(*modes))))
    return results


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('shoulder','tangent','tail','macros','geometry','out'):
        parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--min-gap',type=float,default=.29918)
    parser.add_argument('--maximum-step',type=float,default=1.,help='Fraction of the original slope defect to cancel at the largest proposed step.')
    parser.add_argument('--free-peak-gap',type=float,help='Use the verified outer peak column and an equality for G.')
    parser.add_argument('--min-s',type=float,default=.04)
    parser.add_argument('--max-k',type=float,default=3.32)
    parser.add_argument('--positive-fraction',type=float,default=.20)
    parser.add_argument('--height-cost-scale',type=float,default=.08)
    parser.add_argument('--metric-cost-scale',type=float,default=.25)
    parser.add_argument('--peak-cost-scale',type=float,default=.002)
    parser.add_argument('--derivative-budget',type=float,default=.55)
    parser.add_argument('--fractions',default='.1,.2,.4,1')
    a=parser.parse_args()
    fractions=[float(v) for v in a.fractions.split(',')]
    if not(0<a.maximum_step<=1 and 0<a.positive_fraction<1 and min(a.height_cost_scale,a.metric_cost_scale,a.peak_cost_scale,a.derivative_budget)>0
           and all(0<f<=1 for f in fractions)):raise ValueError('Invalid design controls')
    sh=json.loads((a.shoulder/'summary.json').read_text())
    tang=a.tangent/'shoulder-dn.npz';tr=json.loads(tang.with_suffix('.json').read_text())
    tail=read_tail(a.tail,allow_linear=False);H=tail['physical_H'];n=len(H)
    mrec=json.loads(a.macros.with_suffix('.json').read_text());geometry=json.loads(a.geometry.read_text())
    gkey=hashlib.sha256(json.dumps(geometry['geometry'],separators=(',',':')).encode()).hexdigest()
    if not (n==32 and gkey==tail['metric'].item()==sh['annular_metric'] and tr['packet']==digest(tang)
            and tr['tangent_backward']<2e-12 and sh['fixed'] and sh['solver_success'] and np.array_equal(H,sh['imposed_height'])
            and digest(a.shoulder/'state.npz')==sh['raw_sha256']==tr['state'] and digest(a.shoulder/'physical.npz')==sh['quintic_sha256']==tr['physical']
            and mrec['packet']==digest(a.macros) and mrec['verified_nonlinear_deep']):
        raise ValueError('Unbound height, physical field, true deep endpoint or complete shoulder tangent')
    with np.load(a.macros) as z:
        windows=json.loads(z['windows'].item());columns=z['columns'];d=len(windows)
        if not (d==13 and tuple(columns.shape)==(3*n+2,d) and z['nonlinear_deep'].item() and z['metric']==gkey
                and z['field']==tail['field'] and z['inner_boundary']==tail['inner_boundary'] and np.array_equal(H,z['physical_H'])
                and np.array_equal(columns[:n],z['slopes'][1:]) and not np.any(columns[-n:]) and z['radius']==R and z['background_slope']==W):
            raise ValueError('The physical macro columns belong to a different boundary problem')
        guard,MS,MK,HS,HK=[z[k] for k in ('guard_samples','guard_dS','guard_dK','guard_dSH','guard_dKH')]
        discrepancy=np.max(abs(z['Jphysical']-tail['J']))
        if discrepancy>1e-8*max(1.,np.max(abs(tail['J']))):raise ArithmeticError('Reconstructed complete height DN differs from the true original')
    if not (guard.ndim==2 and guard.shape[1]==4 and MS.shape==MK.shape==(len(guard),d)
            and HS.shape==HK.shape==(len(guard),n) and np.isfinite(guard).all() and np.isfinite(MS).all() and np.isfinite(HS).all()):
        raise ValueError('Incomplete near-characteristic guard derivatives')
    with np.load(tang) as z:
        if not(np.array_equal(z['H'],H) and z['shoulder']==sh['raw_sha256'] and z['physical']==sh['quintic_sha256'] and z['annular_metric']==gkey):
            raise ValueError('The original shoulder fields and boundary columns differ')
        S=z['J'][:n]-tail['J'][:n];gap=z['value'][:n]-tail['value'][:n]
        support=z['support_gap_height_jacobian'];pg=z['profile_G'].item();pjet=z['profile_jets'][:n]
    G=sh['axis_support_gap'];free=a.free_peak_gap is not None
    base_matrix=S;rhs=-gap;forcing=columns[:n]
    if free:
        if a.free_peak_gap<a.min_gap:raise ValueError('The material equality lies below its lower bound')
        base_matrix=np.block([[S,pjet[:,None]],[support[None,:],np.array([[pg]])]])
        rhs=np.r_[-gap,a.free_peak_gap-G];forcing=np.vstack((forcing,np.zeros((1,d))))
    rhs=a.maximum_step*rhs
    x0=np.linalg.solve(base_matrix,rhs);B=np.linalg.solve(base_matrix,forcing)
    h0=x0[:n];BH=B[:n];b0=x0[-1] if free else 0.;BB=B[-1] if free else np.zeros(d)
    g0=G+support@h0+pg*b0;BG=support@BH+pg*BB
    cells=collar(windows)
    ratios=[];radial_derivatives=[]
    for lo,hi,wb,modes in cells:
        ratios.extend([[float(v/u) for v in row] for u,row in zip(wb,modes)])
        radial_derivatives.extend([[float(11*(v-u)/(hi-lo)) for u,v in zip(left,right)] for left,right in zip(modes,modes[1:])])
    ratios=np.array(ratios);radial_derivatives=np.array(radial_derivatives)
    inequalities=[];bounds=[]
    def constraint(A,bound,time=0.):
        A=np.atleast_2d(A);inequalities.append(np.c_[A,np.full(len(A),time)])
        bounds.append(np.broadcast_to(bound,(len(A),)))
    constraint(ratios,0.,-a.metric_cost_scale);constraint(-ratios,0.,-a.metric_cost_scale)
    constraint(-ratios,1-a.positive_fraction-1e-9)
    constraint(radial_derivatives,a.derivative_budget);constraint(-radial_derivatives,a.derivative_budget)
    theta=np.arange(257)*np.pi/512
    mode=2*np.arange(1,n+1);T=-(mode[:,None]**2*np.cos(mode[:,None]*theta)).T/(R*W)
    constraint(T@BH,-T@h0,-a.height_cost_scale);constraint(-T@BH,T@h0,-a.height_cost_scale)
    if free:
        constraint(BB,-b0,-a.peak_cost_scale);constraint(-BB,b0,-a.peak_cost_scale)
    constraint(-BG,g0-a.min_gap)
    s0=guard[:,2]+HS@h0;dS=MS+HS@BH
    differentiable=np.all(np.isfinite(MK),axis=1)&np.all(np.isfinite(HK),axis=1)
    if not any(differentiable):raise ArithmeticError('No differentiable curvature guard is available')
    k0=guard[differentiable,3]+HK[differentiable]@h0;dK=MK[differentiable]+HK[differentiable]@BH
    constraint(-dS,s0-a.min_s);constraint(dK,a.max_k-k0)
    attempts=[];control=None
    for anchors in (2,1,0):
        Aeq=beq=None
        if anchors:
            scale=np.max(abs(BH[:anchors]),axis=1)
            if np.any(scale==0):continue
            Aeq=np.c_[BH[:anchors]/scale[:,None],np.zeros(anchors)];beq=-h0[:anchors]/scale
        sol=linprog(np.r_[np.zeros(d),1.],A_ub=np.vstack(inequalities),b_ub=np.concatenate(bounds),
                    A_eq=Aeq,b_eq=beq,bounds=[(None,None)]*d+[(0,None)],method='highs',
                    options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        attempts.append(dict(anchors=anchors,status=sol.message))
        if sol.success:
            control=sol.x[:-1];break
    a.out.mkdir(parents=True,exist_ok=False)
    if control is None:
        write(a.out/'unavailable.json',dict(attempts=attempts,scope='No admissible finite linear step within the specified trust and sampled guards.'))
        raise ArithmeticError('No acceptable full linear step; preserve the three optimization receipts')
    dx=x0+B@control;dH=dx[:n].copy();dH[:anchors]=0.;db=dx[-1] if free else 0.
    predicted=G+support@dH+pg*db
    slope_error=float(max(abs(S@dH+pjet*db-columns[:n]@control+a.maximum_step*gap)))
    if not (slope_error<5e-10 and predicted>=a.min_gap-1e-9 and (not free or abs(predicted-(G+a.maximum_step*(a.free_peak_gap-G)))<1e-9)):
        raise ArithmeticError('The direction failed the original physical slope and material equations')
    cq=list(map(Q,map(float,control)));min_ratio=Q(1000);max_change=Q(0);max_prime=Q(0)
    for lo,hi,wb,modes in cells:
        change=[sum((v*c for v,c in zip(row,cq)),Q(0)) for row in modes]
        min_ratio=min(min_ratio,min(1+v/u for v,u in zip(change,wb)))
        max_change=max(max_change,max(abs(v/u) for v,u in zip(change,wb)))
        max_prime=max(max_prime,max(11*abs(b-a0)/(hi-lo) for a0,b in zip(change,change[1:])))
    if min_ratio<Q(a.positive_fraction):raise ArithmeticError('The actual rounded coefficients violate continuous positivity')
    vector_s=guard[:,2]+HS@dH+MS@control
    vector_k=guard[differentiable,3]+HK[differentiable]@dH+MK[differentiable]@control
    if min(vector_s)<a.min_s-2e-8 or max(vector_k)>a.max_k+2e-8:
        raise ArithmeticError('The stored direction failed the explicitly differentiable sampled guards')
    source=dict(source_shoulder=sh['raw_sha256'],source_tangent=digest(tang),source_tail=digest(a.tail),source_macro_columns=digest(a.macros))
    summary=dict(**source,metric=gkey,maximum_step=a.maximum_step,actual_G=G,target_lower_G=a.min_gap,predicted_full_G=float(predicted),fixed_peak=not free,
                 attempts=attempts,retained_height_anchors=anchors,linear_slope_error=slope_error,
                 sampled_guard_minS=float(min(vector_s)),sampled_guard_maxK_differentiable=float(max(vector_k)),
                 guard_points=len(guard),nondifferentiable_curvature_points=int(np.count_nonzero(~differentiable)),
                 continuous_min_new_w_over_old=float(min_ratio),continuous_max_relative_change=float(max_change),continuous_max_slope_change=float(max_prime),
                 true_outer_J_readback=float(discrepancy),macro_windows=windows,targets=[],
                 scope='Finite design only. Each step requires a newly solved annulus, shoulder and material gap. Nondifferentiable K guards need direct nonlinear checks.')
    for i,f in enumerate(fractions):
        out=a.out/f'target-{i:03d}.npz';Hnew=H+f*dH;beta=sh['peak']+f*db;macro=f*control
        np.savez_compressed(out,Hphysical=Hnew,angles=tail['angles'],radius=R,background_slope=W,peak=beta,
                            turn_caps=sh['turn_caps'],metric=gkey,base_H=H,base_peak=sh['peak'],fraction=f,**source,
                            macro_windows=json.dumps(windows),macro_coefficients=macro)
        report=dict(packet=digest(out),fraction=f,original_slope_fraction=f*a.maximum_step,base_field_sha256=tail['field'].item(),
                    base_metric=gkey,target_height_hex=[float(v).hex() for v in Hnew],coefficients_hex=[float(v).hex() for v in macro],peak_hex=float(beta).hex(),peak=float(beta),predicted_G=float(G+f*(predicted-G)),source_geometry=gkey,
                    H_sha256=hashlib.sha256(Hnew.astype('<f8').tobytes()).hexdigest(),Hphysical=Hnew.tolist(),
                    macro_coefficients=macro.tolist(),macro_windows=windows,**source)
        write(out.with_suffix('.json'),report);summary['targets'].append(report)
    write(a.out/'summary.json',summary)
    print(json.dumps({k:summary[k] for k in ('retained_height_anchors','linear_slope_error','predicted_full_G','sampled_guard_minS','sampled_guard_maxK_differentiable','continuous_min_new_w_over_old')}),flush=True)


if __name__=='__main__':
    main()
