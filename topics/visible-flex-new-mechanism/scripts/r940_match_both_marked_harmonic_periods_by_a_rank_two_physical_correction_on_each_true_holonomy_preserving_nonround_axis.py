"""Physical correction of both intrinsic torus periods with the normal holonomy and area imposed during evaluation."""
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog, minimize

import axis
import harm_world
import mass
from sections import signed_witness

TAU = 2*np.pi
GUARD_RADIUS = .267
BASE = np.array([.008,.54,.8,.075,.04,.3])
SCALE = np.r_[np.full(12,.016),np.full(12,.0045),.012,.3,.3,.035,.065,.4]
WORK = (37,43)
SHAPE = (71,79)
GEO = mass.grid(41,49,.23)


class World:
    def __init__(self, m, t, controls, n, dims, section, shape_grid, guard):
        scaled=controls*SCALE
        body,_,_=m.axis(float(t),scaled[:24],n)
        self.at=mass.MassAtlas(body,BASE+scaled[24:],m.tar,*section)
        u,v=np.moveaxis(mass.grid(*dims),-1,0)
        _,tu,tv,_,_=self.at.s.raw(u,v)
        self.chart=harm_world.Periods(TAU*np.stack([tu,tv],-2))
        self.period=axis.inv2(self.chart.H)
        self.geo,self.k=self.at.geometry(shape_grid,guard)


def world(m,t,c,held=False):
    return World(m,t,c,257 if held else 175,(61,71) if held else WORK,
                 (103,109) if held else SHAPE,
                 mass.grid(71,83,.31) if held else GEO,GUARD_RADIUS)


def true_response(m,t,c,w):
    indices=np.argsort(w.k.ravel())[-14:]
    dp=[];dk=[];dd=[]
    for direct in np.eye(len(c)):
        h=.0003
        plus=world(m,t,c+h*direct)
        minus=world(m,t,c-h*direct)
        dp.append((plus.period-minus.period)/(2*h))
        dk.append((plus.k.ravel()[indices]-minus.k.ravel()[indices])/(2*h))
        dd.append((plus.geo['D']-minus.geo['D'])/(2*h))
    return np.stack(dp,axis=1),GUARD_RADIUS*np.stack(dk,axis=1),np.array(dd),w.k.ravel()[indices]*GUARD_RADIUS


def feasible_step(c,response,goal,w,t):
    a,k,d,value=response
    rhs=goal-w.period
    g=np.c_[k,np.zeros(len(k))]
    lim=.987-value
    if t==0:
        g=np.vstack([g,np.r_[d,0.]])
        lim=np.r_[lim,10*GUARD_RADIUS-w.geo['D']]
    bounds=[(max(-.38,-2.7-e),min(.38,2.7-e)) for e in c]+[(0.,1.)]
    eq=np.c_[a,-rhs]
    solution=linprog(np.r_[np.zeros(len(c)),-1.],A_ub=g,b_ub=lim,A_eq=eq,b_eq=[0.,0.],
                     bounds=bounds,method='highs')
    if not solution.success:return np.zeros_like(c),0.
    scale=.999*solution.x[-1]
    lowhigh=bounds[:-1]
    if scale<1e-6:return np.zeros_like(c),0.
    # A minimum-norm solution at the attainable fraction avoids the saturated
    # vertex returned by the feasibility LP.
    eqc=dict(type='eq',fun=lambda z:(a@z-scale*rhs)*200,jac=lambda z:a*200)
    inc=dict(type='ineq',fun=lambda z:lim-g[:,:-1]@z,jac=lambda z:-g[:,:-1])
    opt=minimize(lambda z:(.5*z@z,z),solution.x[:-1]*.999,jac=True,
                 bounds=lowhigh,constraints=[eqc,inc],method='SLSQP',
                 options=dict(ftol=2e-11,maxiter=100))
    if opt.success:return opt.x,scale
    return solution.x[:-1],solution.x[-1]


def summary(worlds):
    ip=np.array([o.period for o in worlds])
    return dict(ranges=np.ptp(ip,axis=0).tolist(),periods=ip.tolist(),
                guard_focal=max(o.geo['focal'] for o in worlds),
                min_ball=min(o.geo['ball'] for o in worlds),
                final_D=worlds[-1].geo['D'],initial_D=worlds[0].geo['D'],
                max_hol_error=max(o.at.s.nuerr for o in worlds),
                max_area_error=max(abs(o.geo['area_root_error']) for o in worlds))


def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    old=json.loads((root/'released-spatial-axes-and-both-true-periods.json').read_text())
    previous=json.loads((root/'constant-normal-holonomy-physical-axes-and-nonround-fields.json').read_text())
    model=mass.Complete(old,next(b for b in previous['branches'] if b['target']==1.))
    times=np.linspace(0.,1.,9)
    controls=np.zeros((len(times),len(SCALE)))
    latest=[world(model,t,c) for t,c in zip(times,controls)]
    report=dict(initial=summary(latest),shape=BASE.tolist(),scales=SCALE.tolist(),rounds=[])
    dest=out/'physical-two-period-corrections-on-the-complete-nonround-torus.json'
    save=lambda:dest.write_text(json.dumps(report,indent=1))
    save();print('physical rank-two initial',report['initial'],flush=True)
    for it in range(5):
        responses=[true_response(model,t,c,w) for t,c,w in zip(times,controls,latest)]
        sv=[np.linalg.svd(q[0],compute_uv=False) for q in responses]
        if it==0:
            gram=np.array([np.linalg.inv(q[0]@q[0].T+1e-10*np.eye(2)) for q in responses])
            target=np.linalg.solve(gram.sum(0),np.einsum('nij,nj->i',gram,np.array([w.period for w in latest])))
            report['frozen_target']=target.tolist()
        changed=0;steps=[]
        for i,(t,c,w,response) in enumerate(zip(times,controls,latest,responses)):
            err=np.linalg.norm(target-w.period)
            if err<1e-8:steps.append([0.,0.]);continue
            d,pred=feasible_step(c,response,target,w,t);fac=0.
            for factor in (1.,.5,.25,.125,.0625):
                if pred<1e-6:break
                try:v=world(model,t,c+factor*d)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                if v.geo['focal']>.995 or v.geo['ball']<-2e-8 or (t==0 and v.geo['D']>=10*GUARD_RADIUS):continue
                if np.linalg.norm(v.period-target) >= err*(1-.20*factor*pred):continue
                controls[i]+=factor*d;latest[i]=v;changed+=1;fac=factor;break
            steps.append([float(fac),float(pred)])
        now=summary(latest)
        report.update(controls=controls.tolist())
        report['rounds'].append(dict(singular_values=np.array(sv).tolist(),steps=steps,
                                      error=np.linalg.norm(np.array([w.period for w in latest])-target,axis=1).tolist(),**now))
        save();print('physical two-period true Newton',it,changed,np.min(sv,axis=0),now['ranges'],now['guard_focal'],flush=True)
        if not changed or max(np.linalg.norm(w.period-target) for w in latest)<1e-8:break
    curve=PchipInterpolator(times,controls,axis=0)
    # Price the retained knots and their actual interpolation separately.
    check=np.linspace(0,1,49);held=[world(model,t,curve(t),True) for t in check]
    final=summary(held);material=mass.grid(63,79,.27);coords=[];metrics=[];areas=[]
    for i,o in enumerate(held):
        X,D,N,G,_=o.at.material(material,np.zeros(18));metrics.append(G);areas.append(o.at.A)
        if i in (0,48):coords.append(X.reshape(-1,3))
    final.update(guard_radius=GUARD_RADIUS,required_radius=final['initial_D']/10,
                 actual_focal=final['guard_focal']*final['initial_D']/(10*GUARD_RADIUS),
                 material_pair_log=mass.alt(metrics),uniform_area_variation=np.ptp(areas),
                 macro=[signed_witness(*coords,s)['lower']/final['initial_D'] for s in (1,-1)],
                 unmarked_sample=(final['final_D']-final['initial_D'])/2)
    report['final']=final;save()
    np.savez_compressed(out/'all-retained-two-period-world-metrics.npz',metric=np.array(metrics),material_grid=material,
                        time=check,controls=controls,control_time=times,scales=SCALE,shape=BASE)
    compact={k:v for k,v in final.items() if k!='periods'}
    print('true physical two-period checkpoint at 49 held times',compact,flush=True)


if __name__=='__main__':
    main()
