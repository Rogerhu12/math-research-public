"""Move the actual elliptic cap and its material registration at one frozen radial metric."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq, linprog
from scipy.special import hyp2f1
from r940_fit_one_curvature_compatible_rotational_metric_and_two_certifiably_invertible_shears_on_the_real_elliptic_sphere import (
    Bank, Developed, Ellipse, RadialTarget, ShoulderEnd, evaluate, monotone
)
from r940_continue_the_changed_elliptic_meridians_directly_from_the_true_shoulder_with_focal_support_and_full_angular_metric_cuts import surfaces

def fixed_target(d, E):
    t = object.__new__(RadialTarget)
    t.k0 = d['velocity_knots']
    t.vs = d['velocity_coefficients']
    t.vel = BSpline(t.k0, t.vs, 3)
    t.ell = t.vel.antiderivative()
    t.L = float(t.ell(1.) - t.ell(0.))
    t.kt = d['curvature_knots']
    c = d['radius_controls'].copy()
    k = t.kt
    z = brentq(lambda v: v*hyp2f1(.25,.5,1.25,-.12**2*v**4/6)-.08,.08,.081,xtol=3e-16)
    J = np.sqrt(1+.12**2*z**4/6)
    first = t.L*E.R*.12**2*z**3/3
    second = t.L**2*E.R*.12**2*z**2*J
    c[0] = E.R*J
    c[1] = c[0]+first*(k[6]-k[1])/5
    c[2] = c[1]+(first+second*(k[6]-k[2])/4)*(k[7]-k[2])/5
    c[-1] = .30
    c[-2] = c[-1]+t.L*(k[-2]-k[-7])/5
    c[-3] = c[-2]+t.L*(k[-3]-k[-8])/5
    if "flat_final_span" in d and int(d["flat_final_span"]):
        for i in range(len(c)-6,len(c)):
            c[i]=.30+t.L*(1.-np.mean(k[i+1:i+6]))
    return t,c

def strength_screen(t,c,R):
    b=BSpline(t.kt,c,5)
    xi=np.unique(np.r_[np.linspace(0,1,12289),t.kt])
    C=b(xi);Cp=b(xi,nu=1)/t.L;Cpp=b(xi,nu=2)/t.L**2;r=.95
    B=(C**2/r-r*Cp**2)/2
    # In the quartic negative shoulder C grows from R; B grows there too.
    start=R*R/(2*r)
    tv=np.r_[abs(B[0]-start),abs(B[0]-start)+np.cumsum(abs(np.diff(B)))]
    rev=np.r_[np.cumsum(abs(np.diff(B))[::-1])[::-1],0.]
    req=np.maximum(-r*C*Cpp,0.)
    d0=req-R-tv
    d1=req-rev
    count=int(np.count_nonzero(Cpp<0.))
    return dict(waist_sampled_violation=float(max(d0)),polar_sampled_violation=float(max(d1)),
                xi=[float(xi[np.argmax(d0)]),float(xi[np.argmax(d1)])],positiveK_samples=count)


def directed_trace(d,R):
    from r940_screen_the_true_two_ended_gauss_codazzi_flux_and_freeze_a_matched_area_bounded_curvature_target_on_the_elliptic_sphere import I,Q,true_target,exact_inverse,dej
    from math import comb
    rank=Q(19,20);rp=Q(3,10)
    k,cs,L,_=true_target(d,d['radius_controls'],R)
    first=[5*(v-u)/((k[i+6]-k[i+1])*L) for i,(u,v) in enumerate(zip(cs,cs[1:]))]
    second=[4*(v-u)/((k[i+6]-k[i+2])*L) for i,(u,v) in enumerate(zip(first,first[1:]))]
    t=[Q(i,5) for i in range(6)]
    inv=exact_inverse([[Q(comb(5,j))*u**j*(1-u)**(5-j) for j in range(6)] for u in t])
    def bern(z):return [sum(a*b for a,b in zip(row,z)) for row in inv]
    def prod(a,b):
        return [sum(Q(comb(5,i)*comb(5,j-i),comb(10,j))*a[i]*b[j-i] for i in range(max(0,j-5),min(j,5)+1)) for j in range(11)]
    pieces=[]
    B0=R*R/(2*rank);Bg=None
    for i in range(5,len(k)-6):
        for j in range(8):
            a=k[i]+(k[i+1]-k[i])*j/8
            e=a+(k[i+1]-k[i])/8
            at=[a+(e-a)*q for q in t]
            cb=bern([dej(k,cs,q,i) for q in at])
            cp=bern([dej(k[1:-1],first,q,i-1) for q in at])
            d2=dej(k[2:-2],second,a,i-2)
            bc=[(x/rank-rank*y)/2 for x,y in zip(prod(cb,cb),prod(cp,cp))]
            if Bg is None:Bg=bc[0]
            pieces.append((a,(-rank*cb[0]*d2).l,sum((v-u).absmax() for u,v in zip(bc,bc[1:]))))
    total=sum(x[2] for x in pieces);forward=(Bg-B0).absmax();reverse=total
    best=[-100.,-100.];foot=[0.,0.]
    for q,need,tv in pieces:
        if need>0:
            for j,v in enumerate([need-R.h-forward,need-reverse]):
                if v>best[j]:best[j]=v;foot[j]=float(q)
        forward+=tv;reverse-=tv
    return dict(true_violation_lower=[float(v)-1e-12 for v in best],witness_xi=foot)

class Sampling:
    def __init__(self,E,S,P,s,u,cc,mm):
        self.bank=Bank(E,S,P,s,u,cc,mm)
        grid=np.meshgrid(s,u,indexing='ij')
        self.s,self.u=[q.ravel() for q in grid]
        self.n=self.s.size
    def world(self,x):
        return self.bank.eval(x).reshape(-1,6,3)
    def directions(self,ids):
        return [(axis,col.reshape(-1,6)[ids]) for axis,col in self.bank.cols]

def metrics(W,ss,uu,t,c,km,p):
    tangent=W[:,1:3]
    g=tangent@tangent.swapaxes(-1,-2)
    val=evaluate(t,ss,uu,g,km,p,c)
    if val is None:
        raise ValueError('meridian escaped the frozen radial target')
    return np.column_stack(val)

def measurements(W,ss,uu,t,c,km,p,A):
    strains=metrics(W,ss,uu,t,c,km,p)
    plus,minus,rad,sup,area,*_=surfaces(W,9.50,A)
    if area.min()<=1e-7:
        raise ValueError('physical rank loss')
    return np.column_stack((strains,plus,minus,rad,-sup))

def direction(grid,W,values,history,t,c,km,p,x,A,limit,trust):
    ids=[]
    group=np.floor(grid.u/(np.pi/4)).astype(int)%8
    ring=np.minimum(7,(grid.s*8).astype(int))
    for j in range(6):
        v=values[:,j];top=np.argpartition(v,-64)[-64:]
        by_cell=[idx[np.argmax(v[idx])] for i in range(64) if len(idx:=np.flatnonzero(8*ring+group==i))]
        ids.append(np.unique(np.r_[top,by_cell,np.fromiter(history[j],dtype=int)]))
    total=np.unique(np.concatenate(ids));ridx=[np.searchsorted(total,idx) for idx in ids]
    w=W[total];ss,uu=grid.s[total],grid.u[total]
    def gather(v):return np.concatenate([v[idx,j] for j,idx in enumerate(ridx)])
    base=gather(values[total]);nworld=len(x);cols=[]
    h=1e-6
    for axis,col in grid.directions(total):
        wp=w.copy();wp[:,:,axis]+=h*col
        cols.append((gather(measurements(wp,ss,uu,t,c,km,p,A))-base)/h)
    for j in range(len(p)):
        pp=p.copy();pp[j]+=h
        vp=values[total].copy();vp[:,:2]=metrics(w,ss,uu,t,c,km,pp)
        cols.append((gather(vp)-base)/h)
    jac=np.stack(cols,axis=-1)
    nmetric=len(ids[0])+len(ids[1]);neq=len(base)-nmetric
    cone=np.c_[jac,np.r_[-np.ones(nmetric),np.zeros(neq)]]
    rhs=-base+np.r_[np.zeros(nmetric),*[np.full(len(ids[i+2]),v) for i,v in enumerate(limit)]]
    bounds=[(-.032*trust,.032*trust)]*nworld+[(-.033*trust,.033*trust)]*(len(p)//2)+[(-.012*trust,.012*trust)]*(len(p)//2)+[(0,None)]
    fit=linprog(np.r_[np.zeros(jac.shape[1]),1.],A_ub=cone,b_ub=rhs,bounds=bounds,method='highs')
    if not fit.success:raise ValueError('linearized full fixed-target cone: '+fit.message)
    return fit.x[:nworld],fit.x[nworld:-1],float(fit.x[-1])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    sd,wd,td=[np.load(f,allow_pickle=False) for f in sys.argv[2:5]]
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    E=Ellipse(sd['shape']);S=ShoulderEnd(E,Developed(sd['meridian_arclength'],sd['angle'],sd['position_radial_jet']))
    x=wd['physical_coefficients'].copy();P=wd['base_coefficients'];A=wd['A']
    p=td['shear_controls'].copy();km=td['material_knots']
    t,c=fixed_target(td,E)
    from r940_screen_the_true_two_ended_gauss_codazzi_flux_and_freeze_a_matched_area_bounded_curvature_target_on_the_elliptic_sphere import I,Q
    Rbox=I(*[Q(float(q)) for q in Path(sys.argv[6]).read_text().split()]);trace=strength_screen(t,c,E.R)
    trace['directed']=directed_trace(td,Rbox)
    print('SUPPLEMENTARY_TRACE_DIAGNOSTIC',json.dumps(trace),flush=True)
    (out/'two-ended-averaged-trace.json').write_text(json.dumps(trace,indent=2))
    if max(trace['directed']['true_violation_lower'])>0:
        print('A directed obstruction excludes this fixed target. No physical step is charged.',flush=True)
        return
    cc,mm=int(wd['radial_count']),int(wd['modes'])
    knots=np.unique(np.r_[np.arange(cc+5)/(cc+4),.04,.39,.63,.94,np.linspace(0,1,65)])
    grid=Sampling(E,S,P,knots,np.arange(112)*2*np.pi/112,cc,mm)
    fine=Sampling(E,S,P,np.unique(np.r_[np.arange(cc+5)/(cc+4),.04,.39,.63,.94,(.317+np.arange(133))/133]),(.271+np.arange(152))*2*np.pi/152,cc,mm)
    grids=[grid,fine]
    history=[set() for _ in range(6)];records=[];done=0;trust=1.
    def both(xx,pp):
        worlds=[b.world(xx) for b in grids]
        return worlds,[measurements(w,b.s,b.u,t,c,km,pp,A) for b,w in zip(grids,worlds)]
    worlds,prices=both(x,p)
    peaks=np.max([v.max(axis=0) for v in prices],axis=0)
    if max(peaks[2:5])>=1 or peaks[5]>=0:raise ValueError('restored geometry on both banks')
    limit=np.array([max(.977,.5+.5*max(peaks[2:4]))]*2+[max(.99999,.5+.5*peaks[4]),max(-.024,.7*peaks[5])])
    def save(alpha,reason):
        maxima=[v.max(axis=0).tolist() for v in prices]
        record=dict(step=done,alpha=alpha,reason=reason,signed_gram_focals_point_minus_support=maxima,
                    geometrical_limits=limit.tolist(),whole_chart_factors=monotone(km,p,t.vs))
        records.append(record)
        print('FROZEN_TARGET_PHYSICAL_AND_MATERIAL_UPDATE',json.dumps(record),flush=True)
        np.savez_compressed(out/'actual-elliptic-world-and-registration-on-the-frozen-two-ended-target.npz',
           **{**dict(wd),'physical_coefficients':x,'base_coefficients':P,'D':9.50,'A':A,
              'material_knots':km,'shear_controls':p,'evaluated_radius_controls':c,
              'frozen_radius_controls':td['radius_controls'],'curvature_knots':t.kt,
              'velocity_coefficients':t.vs,'velocity_knots':t.k0})
        (out/'summary.json').write_text(json.dumps(records,indent=2))
    save(0.,'restored certified geometry; newly screened fixed target')
    for it in range(cfg['iterations']):
        old=max(float(v[:,:2].max()) for v in prices)
        dx,dp,pred=direction(grid,worlds[0],prices[0],history,t,c,km,p,x,A,limit,trust)
        accepted=False
        for alpha in (1.,.6,.35,.2,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
            pp=p+alpha*dp
            if min(monotone(km,pp,t.vs))<=.10:continue
            ww,vals=both(x+alpha*dx,pp)
            high=np.max([a.max(axis=0) for a in vals],axis=0)
            if np.all(high[2:]<=limit+1e-11) and max(high[:2])<old-1e-6:
                x=x+alpha*dx;p=pp;worlds,prices=ww,vals;done+=1;accepted=True
                save(alpha,'actual XYZ and the triangular material maps; intrinsic metric fixed')
                trust=min(1.,trust*1.22)
                break
            for j in range(6):
                v=vals[0][:,j]
                history[j].update(map(int,np.argpartition(v,-6)[-6:]))
            for j in range(6):
                loc=np.argmax(vals[1][:,j])
                # Carry an independent witness to all nearest neighboring ordinary grid cells.
                rr=fine.s[loc];theta=fine.u[loc]
                neighbors=np.argsort((grid.s-rr)**2+np.angle(np.exp(1j*(grid.u-theta)))**2)[:5]
                history[j].update(map(int,neighbors))
        if not accepted:
            trust*=.5
            print('EXCHANGE_SAME_BASE',it,pred,trust,flush=True)
            if trust<.03:break
if __name__=='__main__':
    main()
