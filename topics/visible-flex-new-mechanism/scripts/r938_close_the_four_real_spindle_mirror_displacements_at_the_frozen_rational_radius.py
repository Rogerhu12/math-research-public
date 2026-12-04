"""Freeze a paid rational radius. Correct only mirror turns using true spanwise budgets and four position residuals."""
import hashlib
import json
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

import r938_choose_both_registered_spindle_mirror_turns_using_the_radius_at_the_same_physical_station as radius


def polynomial_rows(T,ref,B):
    bits=lambda x:F.from_float(float(x));x=[bits(u)*bits(T.L) for u in T.x]
    c=[[bits(z) for z in row] for row in T.c];a=list(map(F,ref['a']));w=list(map(bits,T.w))
    p,v=F(ref['p0']),F(ref['v0']);B=F(B);m=T.m;R=[];rhs=[];record=[]
    for j in range(m-1):
        A=a[j:j+2];W=w[j:j+2];h=x[j+1]-x[j]
        acc=radius.product(radius.product(W,c[0][j:j+2]),radius.product(c[1][j:j+2],A))
        vv=radius.primitive(acc,v,h);P=radius.primitive(vv,p,h);p,v=P[-1],vv[-1]
        if min(P)<=0:raise ValueError('Nonpositive archived radius')
        def add(i,j,l,r,b,kind):
            vct=np.zeros(2*m+1);vct[i*m+j]=float(l);vct[i*m+j+1]=float(r)
            R.append(vct);rhs.append(float(b));record.append((i,j,l,r,b,kind))
        for i in range(2):
            wc=radius.product(W,c[i][j:j+2])
            vl=radius.product(wc,[F(1),F(0)]);vr=radius.product(wc,[F(0),F(1)])
            for left,right in zip(vl,vr,strict=True):
                for sign in (-1,1):add(i,j,sign*left,sign*right,B,'meridian')
            ac=radius.product(A,c[1-i][j:j+2]);pl=radius.product(P,[F(1),F(0)]);pr=radius.product(P,[F(0),F(1)])
            ac=radius.product(ac,[F(1)]*(len(pl)-len(ac)+1))
            for l,r,offer in zip(pl,pr,ac,strict=True):add(i,j,-B*l,-B*r,-abs(offer),'parallel')
    if p!=F(ref['p1']) or v!=F(ref['v1']):raise ValueError('The paid rational radius failed exact replay')
    return np.array(R),np.array(rhs),record


def exact_margins(record,b):
    x=[[F.from_float(float(z)) for z in row] for row in b];margin={}
    for i,j,l,r,y,kind in record:
        slack=y-l*x[i][j]-r*x[i][j+1]
        if kind not in margin or slack<margin[kind]:margin[kind]=slack
    return {k:dict(value=str(v),positive=v>0) for k,v in margin.items()}


def solve(archive,op,save):
    # All parameter vectors except the mirror turning amplitudes and one cap height stay fixed.
    cfg=json.loads(str(archive['configuration']));D=json.loads(str(archive['data']));ref=json.loads(str(archive['rational_radius_definition']))
    old=archive['coefficients'].copy();rule=cfg['search']['sign_patterns'][int(archive['option'])]
    T=radius.ArcTable(D,rule,cfg['search'],op['work_order']);H=radius.ArcTable(D,rule,cfg['search'],op['held_order']);m=T.m
    if not np.array_equal(T.x,archive['spans']) or not np.array_equal(T.c,archive['long_short_carriers']) or not np.array_equal(T.w,archive['weights_w']):
        raise ValueError('The old controls lost their physical labels')
    m=T.m;n=2*m+1;z=old[m:].copy();a=np.array([float(F(s)) for s in ref['a']])
    R,h,_=polynomial_rows(T,ref,op['work_B']);_,_,final=polynomial_rows(T,ref,op['final_B'])
    eq=[];rhs=[];D1=D['ports'][1]
    for i in (0,1):
        for row,y in ((T.turn[i],T.th[1,i]-T.th[0,i]),(np.eye(m)[0],D['ports'][0][i]['meridian_curvature']),
                      (np.eye(m)[-1],-T.c[1-i,-1]*a[-1]/(D['p1']*D1[i]['latitude_normal_curvature']))):
            v=np.zeros(n);v[i*m:(i+1)*m]=row;eq.append(v);rhs.append(y)
    eq,rhs=np.array(eq),np.array(rhs)
    lo=np.r_[np.full(2*m,.0001),cfg['search']['height_min']-D['H']]
    hi=np.r_[np.full(2*m,op['amplitude_cap']),cfg['search']['height_max']-D['H']]
    I=np.eye(n);history=[];initial=H.displacement(np.r_[a,z])[0]
    save(z,dict(initial_original_displacements=initial.tolist(),linear_span_rows=len(R)))
    for step in range(op['max_newton']):
        errors,J=T.displacement(np.r_[a,z]);J=J[:,m:]
        start=abs(errors).max();unit=max(float(start),1e-8)
        if start<op['goal']:break
        region=op['trust'][min(step,len(op['trust'])-1)]
        trust=np.r_[np.full(2*m,region),min(.025,region/10)]
        zero=np.zeros((len(R),2));linear=np.c_[R,zero]
        upper=np.vstack((linear,np.c_[J/unit,-np.ones(4),np.zeros(4)],np.c_[-J/unit,-np.ones(4),np.zeros(4)],
            np.c_[I,np.zeros(n),-trust],np.c_[-I,np.zeros(n),-trust]))
        bounds=np.r_[h-R@z,-errors/unit,errors/unit,np.zeros(2*n)]
        result=linprog(np.r_[np.zeros(n),1.,1.e-5],A_ub=upper,b_ub=bounds,A_eq=np.c_[eq,np.zeros((len(rhs),2))],
                  b_eq=rhs-eq@z,bounds=list(zip(lo-z,hi-z,strict=True))+[(0,None),(0,1)],method='highs',
                  options={'time_limit':op['lp_seconds'],'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        row=dict(step=step,initial=errors.tolist(),status=int(result.status),message=result.message,trials=[])
        history.append(row)
        if not result.success:save(z,dict(history=history));break
        d=result.x[:n];row.update(predicted=float(unit*result.x[-2]),used_trust=float(result.x[-1]))
        score=start;winner=None
        for fraction in op['fractions']:
            y=z+fraction*d;err=H.displacement(np.r_[a,y])[0];value=float(abs(err).max())
            row['trials'].append([fraction,value])
            if value<score-1e-14:
                score=value;winner=y
        if winner is None:save(z,dict(history=history));break
        z=winner;save(z,dict(history=history))
    y=np.r_[a,z];res=H.displacement(y)[0];margins=exact_margins(final,z[:2*m].reshape(2,m))
    return y,dict(initial=initial.tolist(),cases=history,held_four_positions=res.tolist(),held_max=float(max(abs(res))),
                  terminal_turn_and_curvature_linear_error=float(max(abs(eq@z-rhs))),same_radius_exact=ref,
                  height=float(D['H']+z[-1]),finite_both_axes_passed=bool(max(abs(res))<op['goal'] and max(abs(eq@z-rhs))<1e-8 and z[:2*m].min()>0 and all(v['positive'] for v in margins.values())),
                  exact_all_span_margins=margins,linear_inequalities_checked=len(final))
