"""Price actual world similarities and analytic density gauges on the saved torus."""
import json
import time

import numpy as np

import r940_advance_the_eleventh_periodic_torus_in_conformal_and_independent_material_directions_with_moving_macroscopic_witnesses as parent
import r940_eliminate_every_phase_similarity_and_a_single_spatial_metric_scale_by_the_cycles_of_a_marked_torus as gauge

old,chart,END,MARK=parent.old,parent.chart,parent.END,parent.MARK


def log_table(surface,H,x,t):
    rows=[]
    for start in range(0,len(x),180):
        u=x[start:start+180]
        ww=old.sample(surface,u,t)
        T=np.linalg.solve(np.linalg.cholesky(H(u))[None],ww[:,:,1:3])
        rows.append(np.log(np.linalg.eigvalsh(T@T.swapaxes(-1,-2))))
    return np.concatenate(rows,axis=1)


def stats(logs,x,t):
    lo=logs.min();hi=logs.max()
    d=np.expm1(logs)
    it,ix,k=np.unravel_index(np.argmax(abs(d)),d.shape)
    return dict(log_peak=float(max(-lo,hi)),relative=float(abs(d[it,ix,k])),
        rms=float(np.sqrt(np.mean(logs**2))),log_range=[float(lo),float(hi)],
        worst=[float(t[it]),*x[ix].tolist(),int(k)])


def fit_density(e,a,shape):
    b=gauge.density(e,a)
    L=e+a[:,None,None]-b[None,:,None]
    c=float(np.logaddexp(L.min(),L.max())-np.log(2))
    return gauge.PeriodicDensity((b+c).reshape(shape)),c


def main():
    start=time.monotonic()
    surface,H,bg,replay=parent.restore()
    shape=(97,49);x=chart.grid(*shape)
    knots=np.unique(np.r_[np.linspace(0,END,53),old.DEFINITION])
    e=log_table(surface,H,x,knots)
    mx=np.vstack([chart.grid(83,35),MARK])
    mark=old.sample(surface,mx,[0,END])[:,:,0]
    ids,weights,_=parent.response.witness(mark[0],mark[1],np.array([len(mx)-2,len(mx)-1]))
    aa,bb=mark[0,ids],mark[1,ids]
    val=parent.response.pose_price(aa,bb,weights,True)[0]
    R=gauge.admissible_terminal(aa,bb,weights,val-1e-6)
    unconstrained=[(-np.inf,np.inf)]*len(knots)
    protected=[(0.,np.inf)]*len(knots)
    lo=max(1.,R[0]);hi=R[1]
    protected[-1]=(2*np.log(lo),2*np.log(hi))
    a0=np.zeros(len(knots))
    au,uncon=gauge.solve(e,unconstrained)
    a,positive=gauge.solve(e,protected)
    base,cbase=fit_density(e,a0,shape)
    gamma,c=fit_density(e,a,shape)
    lognew=e+a[:,None,None]-gamma.evaluate(x)[None,:,None]
    work=stats(lognew,x,knots)
    ix=(chart.grid(131,63)+[.343/131,.471/63])%1
    ih=np.unique(np.r_[np.linspace(0,END,123),.023,.073])
    indep=log_table(surface,H,ix,ih)
    world_a=gauge.clock(knots,a,ih)
    before=stats(indep,ix,ih)
    density_only=stats(indep-base.evaluate(ix)[None,:,None],ix,ih)
    after=stats(indep+world_a[:,None,None]-gamma.evaluate(ix)[None,:,None],ix,ih)
    # Endpoints are material positions, not the values of continuation controls.
    marked=old.sample(surface,MARK,[0,END])
    marked*=np.exp(.5*np.array([a[0],a[-1]]))[:,None,None,None]
    gi=chart.grid(157,65);gt=np.unique(np.r_[np.linspace(0,END,91),knots[::4]])
    gs=np.exp(.5*gauge.clock(knots,a,gt))
    grown=old.sample(surface,gi,gt)*gs[:,None,None,None]
    geom=old.true_geo(grown,marked)
    final_macro=parent.response.pose_price(aa,np.exp(.5*a[-1])*bb,weights,True)[0]
    refs=old.sample(surface,chart.grid(96,32),old.DEFINITION)
    refs*=np.exp(.5*gauge.clock(knots,a,old.DEFINITION))[:,None,None,None]
    cert=positive['exact_binary_cycle']
    aa0=cert['edges']
    cycle_material=[None if item[2] is None else x[item[2]].tolist() for item in aa0]
    result=dict(certificate_object='stored finite logarithmic eigenvalues',
        work_phases=len(knots),held_phases=len(ih),work=work,held_before=before,
        held_common_density_only=density_only,held_scaled_world_and_density=after,
        no_lower_restriction=uncon,nonshrinking=positive,cycle_material=cycle_material,
        scale_range=[float(np.exp(.5*a.min())),float(np.exp(.5*a.max()))],
        finite_initial_support=float(val),finite_terminal_support=float(final_macro),
        permitted_terminal_scale=[float(lo),None if not np.isfinite(hi) else float(hi)],
        whole_spatial_density_shift=c,held_geometry=geom,
        density_only_shift=cbase,elapsed=time.monotonic()-start)
    np.savez_compressed('actual-similarity-and-common-density-on-the-whole-eleventh-torus.npz',
        six=refs.reshape(48,96,32,6,3),phase=old.DEFINITION,knots=knots,
        logarithmic_world_scales=a,unconstrained_scales=au,log_density=gamma.c,
        support_uv=mx[ids],support_weights=weights,work_eigen_logs=e)
    with open('actual-chebyshev-cycles-and-physical-similarities-on-the-complete-torus.json','w') as f:
        json.dump(dict(result=result,replay=replay),f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
