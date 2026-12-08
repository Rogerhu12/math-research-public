"""Fit one radial target to the accepted twentieth world under sufficient weak-seat, full-orbit, and antipodal constraints."""
import json
import sys
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog,minimize,LinearConstraint
from flint import arb,ctx
from joined_material import member
from curvature_radial_weight import CurvatureMetric,controls,exact_double,diff_controls
from closed_rational_ritz import Grid
from physical_saddle_shoulder import TrueShoulderMetric,ShoulderPrimitive,intrinsic_controls,SERIES,RECIPROCAL
from global_refined_green_loads import evaluated,compute
from frozen_shape_step import save_report
from true_radial_curvature import exact,interval,low,high


def objective(g,levels,u):
    grid=Grid(levels[1],2,3);f=g.free;G=np.zeros((len(f),len(f)));L=np.zeros(len(f))
    for lv in levels:
        for ids,B,dB,w,ar,iv,v,dv,gv,speed,sl in evaluated(grid,u,Grid(lv,2,3)):
            t=np.exp(-2*np.maximum(abs(v)-g.v0,0));tc=np.clip(t,g.t0,1.)
            mat=g.basis(tc)[:,f];old=g.fields(v)[0]-2*np.logaddexp(v,-v)+2*np.log(2.)+np.log(speed)
            weight=w*ar/210.
            G+=mat.T@(weight[:,None]*mat);L+=mat.T@(weight*old)
    return G,L


def select(g,G,L,area_goal,klim,r):
    # Unknowns are increments of the retained true coefficients.
    f=g.free;t=np.unique(np.r_[np.linspace(g.t0,1,1601),g.edges,
                          np.concatenate([np.linspace(a,b,15) for a,b in zip(g.edges[:-1],g.edges[1:])])])
    B=g.basis(t);Q=g.basis(t,1)+t[:,None]*g.basis(t,2);x=np.sqrt(t)
    aa=np.log(g.b)+2*np.log1p(g.g*t)+B@g.coeff
    qq=2*g.g/(1+g.g*t)**2+Q@g.coeff
    ref=np.log(g.sc)+2*np.log(2/(1+g.sc*t));A=B[:,f];D=Q[:,f];gain=np.exp(ref)*(1+aa-ref)
    rho=np.exp(ref/2);l0=g.width+2*g.R*(np.arctan(np.sqrt(g.sc))-np.arctan(np.sqrt(g.sc)*x))
    budget=np.minimum(r/g.R, r/300+(1-r*r*klim)*l0/6.44)
    # Keep strict room for the independent whole-cell proof. Protect the double zero at t=1.
    ratio=.955
    rows=[-A];rhs=[aa-ref-.015*(1-t)**2]
    permitted=np.where(t>=.945,.00335,klim)
    for sign in (-1,1):
        rows.append((sign*2/g.R**2)*D-ratio*(permitted*np.exp(ref))[:,None]*A)
        rhs.append(ratio*permitted*gain-sign*2*qq/g.R**2)
    p=-2*r*r*x/g.R**2;z=ratio*budget*rho
    rows.append(p[:,None]*D-.5*z[:,None]*A);rhs.append(z*(1+.5*(aa-ref))-p*qq)
    mat=np.vstack(rows);b=np.concatenate(rhs)
    scales=np.maximum(np.linalg.norm(mat,axis=1),1e-6);mat=mat/scales[:,None];b=b/scales
    anchor=np.max(abs(mat),axis=1)<1e-12
    if np.any(b[anchor]<-1e-7):return None,dict(status='fixed endpoint contradiction')
    mat=mat[~anchor];b=b[~anchor]
    feas=linprog(np.zeros(len(f)),A_ub=mat,b_ub=b,bounds=[(-5.,5.)]*len(f),method='highs')
    if not feas.success:return None,dict(status=feas.message,klim=klim)
    # Integrate exp(a) on its actual knot pieces, with a separate constant-spline polar piece.
    ga,gw=np.polynomial.legendre.leggauss(12);edge=np.r_[0,g.edges]
    zt=np.concatenate([(a+b)/2+(b-a)/2*ga for a,b in zip(edge[:-1],edge[1:])])
    zw=np.concatenate([(b-a)/2*gw for a,b in zip(edge[:-1],edge[1:])])*np.pi*g.R*g.R
    bb=g.basis(np.clip(zt,g.t0,1.));h=np.log(g.b)+2*np.log1p(g.g*zt)+bb@g.coeff
    def cost(d):
        vals=zw*np.exp(h+bb[:,f]@d)
        area=2*np.pi*g.R*(1.08+g.collar_area)+sum(vals);dev=(area-area_goal)/area_goal
        return (.5*d@G@d+L@d+4*dev**2+1e-11*(d@d),
                G@d+L+8*dev*(vals@bb[:,f])/area_goal+2e-11*d)
    opt=minimize(cost,feas.x,jac=True,constraints=[LinearConstraint(mat,-np.inf,b)],
                 bounds=[(-5.,5.)]*len(f),method='SLSQP',options=dict(ftol=1.5e-12,maxiter=420))
    d=opt.x if np.max(mat@opt.x-b)<5e-8 and cost(opt.x)[0]<cost(feas.x)[0] else feas.x
    return d,dict(status=opt.message,klim=klim,cost=cost(d)[0],finite_max_linear_defect=float(np.max(mat@d-b)))


def directed_shoulder(V):
    # Exact finite rational series and a residual bound for the reciprocal.
    a,b=SERIES,RECIPROCAL;N=len(a);z=V**4
    term=a[-1]*Fraction(9,625)*z**N/((4*N)*(4*N-1))
    rem=2*term
    lower=sum(x*z**i for i,x in enumerate(a))
    der=sum(4*i*x*z**i/V for i,x in enumerate(a))
    aj=sum(x*z**i*V/(4*i+1) for i,x in enumerate(a))
    w0=sum(x*z**i*V/(4*i+1) for i,x in enumerate(b))
    residual=sum(z**j*abs(sum(a[k]*b[j-k] for k in range(max(0,j-N+1),min(N,j+1)))) for j in range(N,2*N-1))
    residual+=rem*sum(abs(x)*z**i for i,x in enumerate(b))
    return (interval(lower,lower+rem),interval(der,der+8*N*term/V),
            interval(w0-V*residual,w0+V*residual),interval(aj,aj+V*rem))


def prove(g,klim,radius):
    R=(arb.pi()-arb(31)/1500-arb(3)/25*(1+arb(1)/300)+arb(31)/5+arb(6)/25)/arb.pi()
    width=Fraction(43,100)
    J,Jp,w,shoulder_area=directed_shoulder(width)
    sc=(-2*w/R).exp();polar_b=5*sc;gh=arb(144)/10000*polar_b*R**2
    K=list(map(exact_double,g.knots));C=list(map(exact_double,g.coeff))
    C[-3:]=intrinsic_controls(K,R,(J,Jp,-(arb(3)/25*exact(width))**2),polar_b,lambda z:arb(z).log());Cp=diff_controls(C,K,3);Cpp=diff_controls(Cp,K[1:-1],2)
    r=arb(24)/25;KL=exact(klim);count=0;maxk=0.;reserve=100.;area=arb(0)
    def fields(s,j):
        if j<0:c=cp=cpp=arb(0)
        else:
            c=controls(C,K,3,j,s);cp=controls(Cp,K[1:-1],2,j-1,s)
            cpp=controls(Cpp,K[2:-2],1,j-2,s)
        den=1+gh*s
        a=polar_b.log()+2*den.log()+c;ap=2*gh/den+cp;app=-2*gh**2/den**2+cpp
        return a,ap,app
    spans=[(Fraction(0),Fraction(float(g.t0)),-1)]+[(Fraction(float(g.knots[j])),Fraction(float(g.knots[j+1])),j)
            for j in range(3,len(C)) if g.knots[j+1]>g.knots[j]]
    cells=[]
    for l,h,j in spans:
        nn=max(10,int(np.ceil(float(h-l)*8192)))
        cells.extend((l+(h-l)*k/nn,l+(h-l)*(k+1)/nn,j,0) for k in range(nn))
    while cells:
        l,h,j,depth=cells.pop();s=interval(l,h);a,ap,app=fields(s,j)
        # sqrt from nonnegative endpoints avoids an outward ball straddling the true pole.
        rlo=exact(l).sqrt();rhi=exact(h).sqrt();rr=(rlo+rhi)/2+arb(0,1)*(rhi-rlo)/2
        cur=-2*(-a).exp()*(ap+s*app)/R**2;J=rr*(a/2).exp()
        dl=exact(width)+2*R*(sc.sqrt().atan()-(sc.sqrt()*rr).atan())
        arc_budget=r/300+(1-r*r*KL)*dl/(arb(161)/25)
        m=(l+h)/2;am,_,_=fields(exact(m),j)
        refm=sc.log()+2*(2/(1+sc*exact(m))).log();use=am-refm-abs(ap+2*sc/(1+sc*s))*exact(h-l)/2
        slack1=r/R-r*r*J*cur;slack2=arc_budget-r*r*J*cur
        if use>0 and abs(cur)<(KL if h<=Fraction(945,1000) else arb(335)/100000) and slack1>0 and slack2>0:
            count+=1;maxk=max(maxk,high(abs(cur)));reserve=min(reserve,low(slack1),low(slack2))
            area+=exact(h-l)*a.exp()
        else:
            if depth>=20 or count+len(cells)>350000:
                return dict(ok=False,interval=[str(l),str(h)],compare=low(use),K=high(abs(cur)),
                            full=low(slack1),weak=low(slack2),cells=count)
            cells.extend([(l,m,j,depth+1),(m,h,j,depth+1)])
    area=2*arb.pi()*R*(exact(Fraction(27,25))+shoulder_area)+arb.pi()*R**2*area
    return dict(ok=True,cells=count,max_abs_K=maxk,directed_flux_reserve=reserve,shoulder_exit_conformal_radius_squared=[low(sc),high(sc)],target_half_area=[low(area),high(area)])


def main():
    cp,root,out=map(Path,sys.argv[1:4]);cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True);ctx.prec=160
    src=root/str(cfg['parent_archive'])
    with np.load(member(src,cfg['parent_member'])) as z:u=z['green'];areas=z['areas'];old=z['norms'];d=float(z['d'])
    lv=[]
    for j in range(2):
        with np.load(member(src,f'accepted-whole-refined-material-frame-bank-{j}.npz')) as z:lv.append({k:z[k] for k in z.files})
    g=TrueShoulderMetric()
    with np.load(member(src,'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz')) as z:
        if not np.array_equal(z['knots'],g.knots):raise ArithmeticError('genuine retained knots')
        g.coeff[g.free]=z['coeff'][g.free]
    base=g.coeff.copy();G,L=objective(g,lv,u);goal=float(np.mean(areas));candidates=[];best=None
    for klim in (.31,.40,.24,.49,.60):
        g.coeff[:]=base
        inc,rec=select(g,G,L,goal,klim,.96)
        if inc is not None:
            g.coeff[g.free]+=inc
            proof=prove(g,klim,.96);rec['proof']=proof
            if proof['ok']:
                _,price,_,_=compute(lv,ShoulderPrimitive(g),u,False)
                rec['physical_prices']=price
                score=sum(q['norms'][0]+q['norms'][1] for q in price)
                if best is None or score<best[0]:
                    best=(score,g.coeff.copy(),rec)
                    g.save(out/'one-physical-saddle-shoulder-and-regular-cap-metric.npz')
        candidates.append(rec);save_report(out,'actual-shoulder-target-proposals-on-the-twenty-seventh-world.json',candidates)
        print('ACTUAL_NEGATIVE_SHOULDER_AND_FITTED_COMPLETE_REGULAR_METRIC',rec,flush=True)
        if best is not None:break
    if best is None:
        print('NO_CERTIFIED_TARGET_IN_THIS_SUFFICIENT_CONE',flush=True);return
    print('SELECTED_WHOLE_METRIC_WITH_THE_EXISTING_GENUINE_NEGATIVE_SHOULDER',d,areas,old,best[2],flush=True)


if __name__=='__main__':main()
