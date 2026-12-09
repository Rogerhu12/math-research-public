"""Select a new complete radial target with its own exact thick reference sphere.

The actual nonround world is only restored, not optimized. The old true area
integral and the genuine quartic shoulder are retained. A whole reference
proves target compatibility; the nonround realization remains a separate task.
"""
import json,sys,time,math,hashlib
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import linprog
from scipy.special import hyp2f1
from flint import arb,ctx
from directed_short_flux_math import ar,hull,positive_part,bounds,Spline,sha
from actual_pole_path_restore import restore_same_pair
ctx.prec=224

def finite_interval(x):
    if not all(math.isfinite(q) for q in bounds(x)):raise ArithmeticError('nonfinite directed reference interval')
    return x

def nonnegative_sqrt(x):
    lo=max(arb(0),arb(x.lower()));hi=max(arb(0),arb(x.upper()))
    return finite_interval(lo.sqrt().union(hi.sqrt()))

def rational_inverse(a):
    n=len(a);v=[list(row)+[F(int(i==j)) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        j=next(j for j in range(i,n) if v[j][i]);v[i],v[j]=v[j],v[i]
        p=v[i][i];v[i]=[q/p for q in v[i]]
        for j in range(n):
            if j!=i:
                p=v[j][i];v[j]=[a-p*b for a,b in zip(v[j],v[i])]
    return [q[n:] for q in v]
NODES=[F(i,5) for i in range(6)]
BERN_INV=rational_inverse([[F(math.comb(5,j))*x**j*(1-x)**(5-j) for j in range(6)] for x in NODES])
def bernstein_values(v):
    return [sum((ar(a)*b for a,b in zip(row,v)),arb(0)) for row in BERN_INV]
def product(a,b):
    return [sum((ar(F(math.comb(5,i)*math.comb(5,j-i),math.comb(10,j)))*a[i]*b[j-i]
                 for i in range(max(0,j-5),min(j,5)+1)),arb(0)) for j in range(11)]
def dej(k,c,p,x,i):
    d=list(c[i-p:i+1])
    for r in range(1,p+1):
        for j in range(p,r-1,-1):
            q=(x-ar(k[i-p+j]))/ar(k[i+1+j-r]-k[i-p+j])
            d[j]=(1-q)*d[j-1]+q*d[j]
    return d[p]

def dependent_controls(binary,knots,L,R,Af,z0,rp,lam,area_index):
    k=[F(float(q)) for q in knots];c=[ar(F(float(q))) for q in binary]
    L=ar(L);z=ar(z0);p=ar(rp);la=ar(lam)
    J=(1+la**2*z**4/6).sqrt()
    c[0]=R*J
    d0=L*R*la**2*z**3/3
    d1=d0+L**2*R*la**2*z*z*J*ar(k[6]-k[2])/4
    c[1]=c[0]+d0*ar(k[6]-k[1])/5
    c[2]=c[1]+d1*ar(k[7]-k[2])/5
    for i in range(len(c)-6,len(c)):
        gamma=sum(k[i+1:i+6],F(0))/5
        c[i]=p+L*(1-ar(gamma))
    w=[ar((k[i+6]-k[i])/6) for i in range(len(c))]
    required=(Af-2*arb.pi()*R*z-arb.pi()*p*p)/(2*arb.pi()*L)
    j=int(area_index)
    if not 3<=j<len(c)-6:raise ArithmeticError('the area dependent control touches an endpoint jet')
    c[j]=(required-sum((w[i]*c[i] for i in range(len(c)) if i!=j),arb(0)))/w[j]
    return k,c

def certify_profile(binary,knots,L,R,Af,cfg,height):
    z0=F(cfg['preserved_negative_area_depth']);rp=F(cfg['flat_polar_radius'])
    lam=F(cfg['exact_lambda']);r=ar(F(cfg['proved_reference_radius']))
    k,c=dependent_controls(binary,knots,L,R,Af,z0,rp,lam,cfg['area_dependent_control'])
    lv=ar(L);v=[5*(b-a)/(ar(k[i+6]-k[i+1])*lv) for i,(a,b) in enumerate(zip(c,c[1:]))]
    h=[4*(b-a)/(ar(k[i+6]-k[i+2])*lv) for i,(a,b) in enumerate(zip(v,v[1:]))]
    worst=arb(-100);angular=arb(100);interior_gap=arb(100);minimum_C=arb(100)
    terminal=None;all_ok=True;last_nonflat=len(k)-8
    for i in range(5,len(k)-6):
        if i==last_nonflat:
            q=1+dej(k[1:-1],v,4,ar(k[i]),i-1);delta=lv*ar(k[i+1]-k[i])
            margin=2-(1+16*r*r/delta**2)*q
            terminal=dict(q=bounds(q),factor_margin=bounds(margin),span=[float(k[i]),float(k[i+1])])
            all_ok &= bool(q.lower()>0 and margin.lower()>0)
        for j in range(8):
            aa=k[i]+(k[i+1]-k[i])*F(j,8);bb=k[i]+(k[i+1]-k[i])*F(j+1,8)
            xx=[ar(aa+(bb-aa)*t) for t in NODES]
            C=bernstein_values([dej(k,c,5,x,i) for x in xx])
            V=bernstein_values([dej(k[1:-1],v,4,x,i-1) for x in xx])
            H=bernstein_values([dej(k[2:-2],h,3,x,i-2) for x in xx])
            minimum_C=min(minimum_C,min(arb(x.lower()) for x in C))
            angular=min(angular,min(arb((ar(F(12,37))*x/r-ar(F(35,37))*y-1).lower()) for x,y in zip(C,V)))
            if i<last_nonflat:
                S=[x+r*r*y-1 for x,y in zip(product(V,V),product(H,H))]
                worst=max(worst,max(arb(x.upper()) for x in S))
                gap=min(min(arb((1-x).lower()) for x in V),min(arb((1+x).lower()) for x in V))
                interior_gap=min(interior_gap,gap)
    all_ok &= bool(worst.upper()<=0 and angular.lower()>0 and interior_gap.lower()>0 and minimum_C.lower()>0)
    if not all_ok:
        return dict(full_profile_certified=False,SOC_excess=bounds(worst),angular_margin=bounds(angular),
                    regular_speed_gap=bounds(interior_gap),minimum_C=bounds(minimum_C),terminal=terminal),None
    # The last six controls are the exact Greville coefficients of one affine
    # function, hence the final complete span and the attached small polar disk are flat.
    z=ar(z0);la=ar(lam);J=(1+la**2*z**4/6).sqrt()
    vmax=R*la**2*z**3/3;hmax=R*la**2*z*z*J
    dY=(z/J*(1-vmax**2).sqrt()).union(z)
    H0=height+dY
    shoulder_support=R*(1-vmax**2).sqrt()-H0*vmax-r
    shoulder_focal=max(arb((r/R).upper()),arb((r*hmax/(1-vmax**2).sqrt()).upper()))
    if not shoulder_support.lower()>0 or not shoulder_focal.upper()<1:
        raise ArithmeticError('the same retained quartic reference shoulder was not bounded')
    # Direct interval height integration and support/point bounds on the full free meridian.
    spl=Spline(knots,c,5);Y=H0;max_radius2=R**2+height**2
    min_support=shoulder_support;count=0
    for i in range(5,len(k)-6):
        for j in range(int(cfg['reference_geometry_subdivisions'])):
            aa=k[i]+(k[i+1]-k[i])*F(j,cfg['reference_geometry_subdivisions'])
            bb=k[i]+(k[i+1]-k[i])*F(j+1,cfg['reference_geometry_subdivisions'])
            x=ar((aa+bb)/2);jet=spl.jets(x);half=lv*ar((bb-aa)/2)
            C=jet[0]+arb(0,half.upper());V=jet[1]/lv+arb(0,(half/r).upper())
            if i==len(k)-7:T=arb(0);V=arb(-1)
            else:T=nonnegative_sqrt(1-V**2)
            step=lv*ar(bb-aa)*T
            spanY=arb(Y.lower()).union(arb((Y+step).upper()))
            for value in (C,V,T,spanY):finite_interval(value)
            max_radius2=max(max_radius2,arb((C*C+spanY*spanY).upper()))
            min_support=min(min_support,arb((C*T-spanY*V-r).lower()))
            Y+=step;count+=1
    # Whole retained shoulder and planar polar disk, not just their endpoint centers.
    max_radius2=max(max_radius2,arb(((R*J)**2+H0**2).upper()),arb((ar(rp)**2+Y**2).upper()))
    min_support=min(min_support,arb((Y-r).lower()),arb((R-r).lower()))
    diameter=2*max_radius2.sqrt()
    whole=bool(min_support.lower()>0)
    rec=dict(full_profile_certified=True,whole_reference_reach_certified=whole,
             SOC_excess=bounds(worst),angular_margin=bounds(angular),regular_speed_gap=bounds(interior_gap),
             minimum_C=bounds(minimum_C),terminal=terminal,
             true_R=bounds(R),true_Af=bounds(Af),free_meridian_length=str(L),
             actual_negative_area_depth=str(z0),reference_radius=str(F(cfg['proved_reference_radius'])),
             shoulder_support=bounds(shoulder_support),shoulder_focal=bounds(shoulder_focal),
             complete_point_diameter_upper=bounds(diameter)[1],
             full_isotropic_inward_offset_support_lower=bounds(min_support)[0],
             polar_height=bounds(Y),geometry_cells=count,
             exact_free_area_definition='Af-2*pi*R*z0-pi*rp^2; one interior control is dependent on the exact integral',
             exact_flat_terminal_span=[float(k[-7]),1.],
             no_nonround_realization_claimed=True)
    return rec,c

def choose(actual,cfg,profile,L):
    # Use the same construction value as its true primitive, not a refitted perimeter.
    R=actual['target'].base.density.model.R
    Af=actual['target'].base.density.Af
    z=float(F(cfg['preserved_negative_area_depth']));rp=float(F(cfg['flat_polar_radius']))
    lam=float(F(cfg['exact_lambda']));length=float(L)
    spans=int(cfg['reference_spline_spans'])
    knots=np.r_[np.zeros(6),np.arange(1,spans)/spans,np.ones(6)]
    n=len(knots)-6;B=BSpline(knots,np.eye(n),5)
    C0=R*np.sqrt(1+lam*lam*z**4/6);v0=R*lam*lam*z**3/3;h0=R*lam*lam*z*z*np.sqrt(1+lam*lam*z**4/6)
    eq=np.vstack([B(0),B(0,1)/length,B(0,2)/length**2,np.eye(n)[-6:]])
    flat=np.array([rp+length*(1-np.mean(knots[i+1:i+6])) for i in range(n-6,n)])
    val=np.r_[C0,v0,h0,flat]
    area=2*np.pi*length*np.array([(knots[i+6]-knots[i])/6 for i in range(n)])
    free_area=Af-2*np.pi*R*z-np.pi*rp*rp
    eq=np.vstack([eq,area]);val=np.r_[val,free_area]
    hor=np.linspace(0,1,6)
    BM=np.array([[math.comb(5,j)*q**j*(1-q)**(5-j) for j in range(6)] for q in hor])
    block=[[],[],[]];cuts=np.unique(knots)
    for a,b in zip(cuts[:-1],cuts[1:]):
        for sub in range(3):
            at=a+(b-a)*(sub+hor)/3
            for order in range(3):block[order].extend(np.linalg.solve(BM,B(at,order))/length**order)
    C,V,H=map(np.array,block);r=float(F(cfg['selection_reference_radius']))
    rows=[];rhs=[];regular=np.arange(len(C))<len(C)-36
    def put(a,limit,slack=3e-6):
        adjustable=np.max(abs(a[:,3:-6]),axis=1)>1e-10
        rows.append(a);rhs.append(np.full(len(a),limit)-slack*adjustable)
    for theta in (np.arange(104)+.5)*2*np.pi/104:
        put(np.cos(theta)*V[regular]+np.sin(theta)*r*H[regular],np.cos(np.pi/104))
    delta=length*(cuts[-2]-cuts[-3]);vstart=B(cuts[-3],1)/length
    limq=2/(1+16*r*r/delta**2)
    rows.extend([vstart[None],-vstart[None]])
    rhs.extend([np.array([-1+.85*limq]),np.array([1-.18*limq])])
    put(-(12/37)*C/r+(35/37)*V,-1)
    put(-C,-rp+.01)
    # Match the previous complete radial profile only as an objective; the
    # actual complete reference and its exact area decide feasibility.
    rr=profile['comparison_radius'];Er=profile['radial_meridian_speed']
    integral=cumulative_trapezoid(Er,rr,initial=0);ell=integral[-1]-integral
    xi=np.unique(np.r_[np.linspace(0,1,401),cuts])
    ell0=z*hyp2f1(.25,.5,1.25,-lam*lam*z**4/6)
    wanted=np.interp(float(actual['target'].base.density.model.e)+ell0+length*xi,
                     ell[::-1],profile['C'][::-1])
    desired=B(xi);nobj=len(xi)
    A=np.vstack([np.c_[np.vstack(rows),np.zeros(sum(len(q) for q in rows))],
                 np.c_[desired,-np.ones(nobj)],np.c_[-desired,-np.ones(nobj)]])
    b=np.r_[np.concatenate(rhs),wanted,-wanted]
    objective=np.r_[np.zeros(n),1.]
    sol=linprog(objective,A_ub=A,b_ub=b,A_eq=np.c_[eq,np.zeros(len(eq))],b_eq=val,
                bounds=[(.25,7.)]*n+[(0,None)],method='highs',options={'time_limit':120})
    info=dict(L=str(L),LP_status=int(sol.status),LP_message=sol.message,
              actual_variables=n,free_area=free_area,selection_radius=r)
    if not sol.success:return None,info
    info.update(maximum_reference_radius_profile_difference=float(sol.x[-1]),
                equality_residual=float(np.max(abs(eq@sol.x[:-1]-val))),
                raw_linear_violation=float(max(0,np.max(A@sol.x-b))))
    return (knots,sol.x[:-1]),info

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);start=time.perf_counter()
    actual=restore_same_pair(cfgpath,root,out);cfg=actual['cfg']
    p=root/'prior-flux'/'actual-returned-complete-radial-target-and-four-flux-profiles.npz'
    if sha(p)!=cfg['retained_flux_profile_sha256']:raise ArithmeticError('the prior actual radial profile changed')
    with np.load(p,allow_pickle=False) as data:profile={k:np.asarray(data[k]) for k in data}
    if not np.array_equal(profile['actual_metric_parameter'],actual['target'].parameter):raise ArithmeticError('the radial objective is not from this exact comparison tensor')
    R=hull([ar(F(s)) for s in cfg['reused_R_interval']]);Af=hull([ar(F(s)) for s in cfg['reused_Af_interval']])
    # The reference central cylinder has exactly the same prescribed Cauchy height.
    height=ar(F(float(actual['height'])))
    attempts=[];chosen=None
    for value in cfg['candidate_free_meridian_lengths']:
        L=F(value);candidate,info=choose(actual,cfg,profile,L);attempts.append(info)
        if candidate is None:
            print('NEW_COMPLETE_REFERENCE_SELECTION_ATTEMPT',json.dumps(info,allow_nan=False),flush=True);continue
        knots,cp=candidate
        proof,true=certify_profile(cp,knots,L,R,Af,cfg,height);info['complete_reference']=proof
        print('NEW_COMPLETE_REFERENCE_SELECTION_ATTEMPT',json.dumps(info,allow_nan=False),flush=True)
        if proof.get('whole_reference_reach_certified',False):
            chosen=(knots,cp,L,proof,true);break
    if chosen is None:
        (out/'new-complete-reference-selection-failed.json').write_text(json.dumps(attempts,allow_nan=False,indent=2))
        raise ArithmeticError('No chosen length has a full directed reference; keep the nonround input unchanged')
    knots,cp,L,proof,true=chosen
    f=out/'new-fixed-radial-target-with-a-whole-root-reference-cap.npz'
    np.savez_compressed(f,radius_controls=cp,knots=knots,degree=5,
        exact_free_length=str(L),negative_area_depth=cfg['preserved_negative_area_depth'],
        flat_polar_radius=cfg['flat_polar_radius'],exact_lambda=cfg['exact_lambda'],
        area_dependent_control=cfg['area_dependent_control'],R_interval=cfg['reused_R_interval'],
        Af_interval=cfg['reused_Af_interval'],construction_target_sha256=cfg['target_sha256'],
        source_returned_world_sha256=cfg['continued_world_sha256'],
        exact_definition='First 3 controls from the quartic shoulder, last 6 affine Greville controls, one interior control from exact area; remaining controls are the saved dyadics.')
    result=dict(status='new_complete_target_has_one_true_thick_reference',
        actual_parent_run=cfg['await_actual_parent']['run'],unchanged_physical_world_sha256=cfg['continued_world_sha256'],
        former_comparison_sha256=cfg['comparison_bundle_sha256'],selected_target_parameters_sha256=sha(f),
        chosen_length=str(L),actual_binary_input_radius_controls=cp.tolist(),actual_binary_knots=knots.tolist(),
        dependent_parameter_definition=dict(area_control=int(cfg['area_dependent_control']),
            negative_depth=cfg['preserved_negative_area_depth'],flat_radius=cfg['flat_polar_radius'],lambda_exact=cfg['exact_lambda']),
        directed_complete_reference=proof,selection_attempts=attempts,
        no_actual_nonround_world_step_taken=True,no_full_new_Gram_or_completion_claimed=True,
        the_new_g_is_to_be_frozen_before_the_next_physical_solve=True,
        no_old_area_integral_PDE_or_full_material_bank_repeated=True,wall_seconds=time.perf_counter()-start)
    (out/'new-complete-reference-selection-summary.json').write_text(json.dumps(result,allow_nan=False,indent=2)+'\n')
    print('NEW_COMPLETE_ROOT_RADIAL_REFERENCE_RESULT',json.dumps(result,allow_nan=False),flush=True)
if __name__=='__main__':main()
