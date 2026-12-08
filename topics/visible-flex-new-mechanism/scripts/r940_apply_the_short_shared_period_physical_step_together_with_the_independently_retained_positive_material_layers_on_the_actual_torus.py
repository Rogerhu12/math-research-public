"""Apply the independent physical and material changes in one true torus and inspect its full tensor."""
from pathlib import Path
import json
import numpy as np
from material_parent import RetainedFamily
from local_world import PhysicalBumpStation,PeriodicBumps
from released_rows import ReleasedStation
from return_jets import Retract
from covector_world import material
from local_metric_shear import LocalCoordinates
from complete_primal import price_all
from shared_covector import signed


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    model=json.loads((p/'shortened-released-period-physical-line-search.json').read_text())
    chart_report=json.loads((p/'independent-full-metric-after-one-sided-material-spline-maps.json').read_text())
    if chart_report['certified_steps']<=0 or chart_report['independent']['whole_table_primal_epsilon']>=chart_report['independent_parent']['whole_table_primal_epsilon']:
        raise ArithmeticError('the independent material chart did not improve')
    parent=model['parent_record']
    choices=[(r['parent_grid_tensor']['whole_table_primal_epsilon'],i)
             for i,r in enumerate(model['held'])
             if max(r['focal'],r['ball'])<1 and min(r['signed'])>.3 and r['physical_diameters'][0]<=r['D0_cap']
             and r['parent_grid_tensor']['whole_table_primal_epsilon']<parent['tensor']['pairwise_or_crossing_lower_epsilon']
             and r['calibrated_endpoint']<=parent['calibrated_endpoint']
             and max(np.array(r['endpoint_amplitude'])-parent['endpoint_amplitude'])<=2e-6]
    if not choices:raise ArithmeticError('no independent world has all requested improvements')
    _,ind=min(choices);r=model['held'][ind];h=r['step']
    candidate=np.load(p/f'shortened-free-period-physical-candidate-{ind}.npz')
    change=np.load(p/'accepted-linear-model-of-released-periods-and-diameter.npz')
    C,beta,centers,concentrations,reference=(change[k] for k in ('C','beta','centers','rates','reference'))
    layer=np.load(p/'accepted-one-sided-periodic-material-layers.npz')
    family=RetainedFamily(p,chart_report['source'])
    def original(t,z):return family.station(t).chart(z)
    new=LocalCoordinates(None,original,family.anchor,tuple(layer['shape']),int(layer['knots']))
    new.layers=[(a,v,tuple(o)) for a,v,o in zip(layer['steps'],layer['controls'],layer['order'])]
    ts,sites=candidate['time'],candidate['sites'];Q=np.linalg.inv(np.linalg.cholesky(candidate['tensor']))
    times=np.unique(np.r_[ts,(np.arange(37)+.717)/37]);points=np.vstack([sites,material((31,37),.919),family.anchor.extra_points(.379,4)])
    meshshape=(75,83);mesh=material(meshshape,0.)
    grams=[[],[]];end=[];worst=0.;same_mark=0.;return_error=0.
    for jt,t in enumerate(times):
        base=family.station(t);xy,_=base.chart(centers);basis=PeriodicBumps(xy,concentrations)
        st=ReleasedStation(PhysicalBumpStation(base,t,basis,family.anchor,len(C),lambda z,unused:base.chart(z),meshshape),reference)
        W,V=st.shared.direction(mesh,C,beta);c,info=st.shared.correction(W,V,beta,h)
        return_error=max(return_error,info['residual'])
        def world(z):
            F,d=st.shared.direction(z,C,beta)
            return Retract(F+h*d,st.shared.b,st.shared.scale).apply(c)
        for G,chart in zip(grams,(original,new.chart)):
            q,J=chart(t,points);F=world(q);T=J.swapaxes(1,2)@F[:,1:3]
            G.append(T@T.swapaxes(1,2))
        if t in ts:
            eig=np.linalg.eigvalsh(Q@grams[0][-1][:len(sites)]@Q.swapaxes(1,2))
            worst=max(worst,eig.max()-1,1-eig.min())
        if t in (0.,1.):
            z,J=new.chart(t,family.fixed);old,_=base.chart(family.fixed)
            same_mark=max(same_mark,abs((z-old+.5)%1-.5).max());end.append(world(z)[:,0])
        if (jt+1)%24==0:print('actual changed physical world in both full material maps',jt+1,len(times),flush=True)
    if abs(worst-r['tensor']['whole_table_primal_epsilon'])>4e-8:raise ArithmeticError(('archived true tensor',worst,r['tensor']))
    prices=[];target=None
    for g in grams:
        v,target=price_all(np.array(g),20);prices.append(v)
    motion=np.array(signed(*end,family.record))/r['D0_cap']
    if max(abs(motion-r['signed']))>4e-8 or same_mark>1e-9:raise ArithmeticError(('retained material endpoints',motion,same_mark))
    result=dict(step=h,physical_member=ind,count=len(new.layers),held=[len(times),len(points)],physical_only=prices[0],combined=prices[1],
                sampled_focal=r['focal'],sampled_signed_ball=r['ball'],initial_diameter_bound=r['D0_cap'],signed=motion.tolist(),
                retained_mark_displacement=same_mark,nonlinear_return=return_error,endpoint_amplitudes=r['endpoint_amplitude'],
                endpoint_calibrated_character=r['calibrated_endpoint'])
    print('complete short physical step with the independently accepted positive material changes',result,flush=True)
    (out/'composed-short-world-and-positive-material-chart.json').write_text(json.dumps(result,default=lambda v:v.item()))
    np.savez_compressed(out/'composed-short-world-and-positive-material-target.npz',time=times,points=points,H=target,step=h,source=ind)


if __name__=='__main__':main()
