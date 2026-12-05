"""Joint trust steps in physical polar support, with the actual initial metric and the retained boundary data."""
import numpy as np
from scipy.optimize import linprog
import r939_evaluate_both_curvature_signs_the_common_material_metric_and_the_two_optimized_boundary_ratios_after_a_real_polar_section_change as full

phys=full.phys


def metrics(work,band,c,g0,hard,op):
    W=work.geometry(c);B=band.geometry(c)
    measure=full.compare(W,g0);cl=phys.cloud(W['X'],W['N'],hard,op['radius_tube'])
    kb=abs(B['K']).max(axis=1);j=kb.argmax()
    measure.update(whole_and_bands_curvature=max(measure['curvature'],float(kb[j])),
                   band_peak=float(kb[j]),band_location=[band.z[j],band.beta[j]],
                   min_polar_density=min(measure['min_polar_density'],float(B['polar_density'].min())),
                   min_q=min(measure['min_q'],float(B['q'].min())),
                   D_cloud=cl['D'],balls=[d['depth'] for d in cl['ordered']])
    return measure,W,B,cl


def merit(m,ratio,op):
    return (m['gram']+op['energy_weight']*max(ratio-1.,0.)+
            op['curvature_weight']*max(m['whole_and_bands_curvature']-op['curvature_target'],0.)+
            op['ball_weight']*sum(max(v,0.) for v in m['balls']))


def active_ball_directions(W,c,cloud,hard,r,work,eps):
    n=len(W['X']);nc=n+len(hard[0])
    points=[]
    for sg,p in zip((-1,1),cloud['ordered']):
        i,j=p['source'],p['target']
        def get_world(index,key):
            k=index%nc
            a=(W[key][k] if k<n else hard[0 if key=='X' else 1][k-n]).copy()
            if index>=nc:a[-1]*=-1
            return a
        vec=get_world(i,'X')+sg*r*get_world(i,'N')-get_world(j,'X')
        points.append((i,j,sg,vec/np.linalg.norm(vec)))
    ids=sorted({k%nc for i,j,sg,v in points for k in (i,j) if k%nc<n})
    if not ids:return np.zeros((2,c.size))
    where={k:v for v,k in enumerate(ids)};small=work.subset(ids);grad=[]
    for k in range(c.size):
        e=np.zeros_like(c);e.flat[k]=eps
        A, B=small.geometry(c+e),small.geometry(c-e)
        def derivative(i,key):
            k0=i%nc
            if k0>=n:return np.zeros(3)
            v=(A[key][where[k0]]-B[key][where[k0]])/(2*eps)
            return v if i<nc else v*np.array([1.,1.,-1.])
        grad.append([-v@(derivative(i,'X')+sg*r*derivative(i,'N')-derivative(j,'X')) for i,j,sg,v in points])
    return np.asarray(grad).T


def next_shape(work,band,energy,R,c,g0,U0,L0,hard,op):
    measure,W,B,cl=metrics(work,band,c,g0,hard,op)
    ratio,tests=energy.tests(c,R,U0,L0)
    base_merit=merit(measure,ratio,op)
    mu=full.material_eigen(g0,W)
    iw=np.unique(np.r_[np.argsort(-np.max(abs(mu-1),axis=1))[:op['metric_sites']],
               np.argsort(-np.max(abs(W['K']),axis=1))[:op['bend_sites']],
               np.argsort(-np.linalg.norm(W['X'],axis=1))[:24],np.arange(0,len(mu),max(1,len(mu)//110))])
    ib=np.unique(np.r_[np.argsort(-np.max(abs(B['K']),axis=1))[:op['bend_sites']],np.arange(0,len(B['X']),max(1,len(B['X'])//100))])
    sw=work.subset(iw);sb=band.subset(ib);fw=sw.geometry(c);fb=sb.geometry(c)
    mu,kw,rw,dmu,dkw,drw=full.finite_rows(sw,fw,c,g0[iw],op)
    _,kb,rb,_,dkb,drb=full.finite_rows(sb,fb,c,fb['Imat'],op)
    m=c.size;A=[];rhs=[]
    # Three physical epigraphs contain metric error, excess principal curvature and excess energy ratio.
    def add(d,b,j=None):
        d=np.asarray(d).reshape(-1,m);extra=np.zeros((len(d),3))
        if j is not None:extra[:,j]=-1.
        A.append(np.c_[d,extra]);rhs.append(np.broadcast_to(b,np.asarray(d).shape[:1]).ravel())
    for sign in (-1.,1.):
        add(sign*dmu,(sign*(1.-mu)).ravel(),0)
        add(sign*dkw,(op['curvature_target']-sign*kw).ravel(),1)
        add(sign*dkb,(op['curvature_target']-sign*kb).ravel(),1)
    for test in tests:
        add(test['grad'],1.-test['value'],2)
    add(drw,np.maximum(rw,op['origin_ball'])+op['radius_room']-rw)
    add(drb,np.maximum(rb,op['origin_ball'])+op['radius_room']-rb)
    gradient=active_ball_directions(W,c,cl,hard,op['radius_tube'],work,op['differential'])
    add(gradient,np.maximum(0.,np.array(measure['balls']))-measure['balls']+op['ball_room']*.6)
    # Positivity of each row of the polar-curvature mixture is a full-section condition.
    matrix=np.broadcast_to(np.eye(c.shape[0])[:,:,None],(c.shape[0],*c.shape)).reshape(c.shape[0],-1)
    add(matrix,op['maximum_mix']-c.sum(axis=1))
    bounds=[(max(-v,-op['trust']),op['trust']) for v in c.ravel()]+[(0,None)]*3
    cost=np.r_[np.zeros(m),1.,op['curvature_weight'],op['energy_weight']]
    lp=linprog(cost,A_ub=np.vstack(A),b_ub=np.concatenate(rhs),bounds=bounds,method='highs')
    rec=dict(baseline_measure=measure,baseline_ratio=ratio,baseline_merit=base_merit,proposed=bool(lp.success),
             leading_energy=[(t['branch'],t['value']) for t in tests],message=lp.message)
    if not lp.success:return c,R,dict(**rec,rate=0.)
    direction=lp.x[:m].reshape(c.shape);best=(base_merit,0.);trials=[];best_R=R
    for rate in op['rates']:
        candidate=c+rate*direction
        if candidate.min()<-1e-12 or candidate.sum(axis=1).max()>=1:raise ArithmeticError('Polar curvature simplex lost')
        measure1,_,_,_=metrics(work,band,candidate,g0,hard,op);tr=dict(rate=rate,measure=measure1)
        ok=(measure1['min_q']>0 and measure1['min_polar_density']>0
            and measure1['gram']<=measure['gram']+op['metric_room']
            and measure1['whole_and_bands_curvature']<=max(measure['whole_and_bands_curvature'],op['curvature_target'])+op['curvature_room']
            and measure1['D_cloud']<=max(measure['D_cloud'],2*op['origin_ball'])+2*op['radius_room']
            and all(a<=max(b,0.)+op['ball_room'] for a,b in zip(measure1['balls'],measure['balls'])))
        tr['geometry']=bool(ok)
        if ok:
            R1=energy.solve(candidate);ratio1,_=full.step.energy.spectrum(R1,U0,L0)
            score=merit(measure1,ratio1,op);tr.update(ratio=ratio1,merit=score)
            if ratio1<=max(ratio,1.)+op['energy_room'] and score<best[0]-op['strict_improvement']:
                best=(score,rate);best_R=R1
        trials.append(tr)
    rec.update(rate=best[1],selected_merit=best[0],trials=trials,linear_epigraphs=lp.x[m:],direction=direction)
    return c+best[1]*direction,best_R,rec
