"""Change the full material chart of one specifically retained physical candidate. Validate each accepted step with its true returned jets."""
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import spline_filter
import geometry as E
from material_parent import RetainedFamily
from local_metric_shear import LocalCoordinates
from covector_world import material
from complete_primal import price_all
from shared_covector import signed


def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    choice=json.loads(Path('selected_primal_parent.json').read_text())
    parent=RetainedFamily(prev,choice);ac=parent.anchor;cap=parent.cap;lab=parent.fixed;rec=parent.record
    if choice['source']=='retained-projected-step':
        h=float(choice['physical_step'])
        report=json.loads((prev/'actual-projective-primal-material-and-world-cone-harmonic-trials.json').read_text())
        r=next(row for row in report['held'] if row['step']==h)
    else:
        h=.125
        report=json.loads((prev/'coupled-cartesian-three-complex-modes-material-motion-and-tube.json').read_text())
        x=next(row for row in report['trials'] if row['step']==h)
        r=dict(focus=x['focal'],ball=x['ball'],signed=x['motion'],whole={'whole_table_primal_epsilon':x['whole_table_primal_epsilon']})
    if max(r['focus'],r['ball'])>=1 or min(r['signed'])<=.3:
        raise ValueError('the previous actual shape misses a geometric or marked threshold')
    ht,hp,H=parent.times,parent.sites,parent.tensor;cache={}
    def actual(t,z):return parent.station(t).actual(z)
    def smooth(t,z):
        sh=(105,119)
        if t not in cache:
            cloud=actual(t,material(sh,0.))[:,0].reshape(*sh,3)
            cache[t]=np.stack([spline_filter(cloud[:,:,j],order=5,mode='grid-wrap') for j in range(3)],axis=2).reshape(-1,3)
        return E.Basis(z,*sh,2).jets(cache[t])
    def chart(t,z):return parent.station(t).chart(z)
    ct=LocalCoordinates(actual,chart,ac,(17,19),11)
    # The validation compares the exact same matrix with the retained reference; two independently approximated tensor upper bounds need not agree.
    G=np.array([ct.prices(t,hp) for t in ht]);Q=np.linalg.inv(np.linalg.cholesky(H));eig=np.linalg.eigvalsh(Q@G@Q.swapaxes(1,2))
    replay=max(eig.max()-1,1-eig.min())
    if abs(replay-r['whole']['whole_table_primal_epsilon'])>4e-8:raise ArithmeticError(('retained physical/mapped metric and tensor',replay,r['whole']))
    val=np.maximum(1-eig[:,:,0],eig[:,:,1]-1);ids=np.argsort(-val.max(0))[:330];tt=np.argsort(-val.max(1))[:17]
    times=np.unique(np.r_[np.linspace(0,1,29),ht[tt]])
    sites=np.unique(np.vstack([hp[ids],material((43,51),.581),ac.extra_points(.273,6)]),axis=0)
    hist=[];trust=.009;del G,eig
    def table(ts,z):
        return np.array([ct.prices(t,z) for t in ts])
    before,_=price_all(table(times,sites),20)
    for i in range(8):
        ct.world=smooth
        fit=ct.step(times,sites,i,trust,.018)
        ct.world=actual
        rec0=dict(iteration=i,surrogate=fit)
        if fit['accepted']:
            after,_=price_all(table(times,sites),20);rec0['actual']=after
            accept=after['whole_table_primal_epsilon']<before['pairwise_or_crossing_lower_epsilon']-2e-6
            if accept:before=after
            else:ct.layers.pop()
        else:accept=False
        rec0['accepted_actual']=accept;hist.append(rec0)
        ct.save(out/'accepted-one-sided-periodic-material-layers.npz')
        (out/'one-sided-material-trials-and-their-true-prices.json').write_text(json.dumps(hist,default=lambda x:x.item()))
        print('true priced local monotone material layer',i,accept,fit.get('step'),before['whole_table_primal_epsilon'],len(ct.layers),flush=True)
        trust=min(.012,trust*1.2) if accept else .5*trust
        if trust<.00024:break
    exact,H0=price_all(table(ht,hp),20)
    fresh=np.unique(np.r_[ht,(np.arange(55)+.416)/55]);z=np.vstack([material((61,71),.491),ac.extra_points(.257,7)])
    after,Hn=price_all(table(fresh,z),20);saved=ct.layers;ct.layers=[];prior_new,_=price_all(table(fresh,z),20);ct.layers=saved
    ends=[];displacement=0.
    for t in [0.,1.]:
        q,J=ct.chart(t,lab);q0,_=chart(t,lab);displacement=max(displacement,float(abs((q-q0+.5)%1-.5).max()))
        ends.append(actual(t,q)[:,0])
    two=np.array(signed(*ends,rec))/cap
    if abs(two-r['signed']).max()>1e-8:raise ArithmeticError('actual marked motion changed')
    rep=dict(physical=h,degree_bounds=[l['surrogate'].get('certificate') for l in hist if l['accepted_actual']],
        certified_steps=len(ct.layers),old_table=exact,old_parent=r['whole'],independent=after,independent_parent=prior_new,
        held=[len(fresh),len(z)],signed=two.tolist(),maximum_endpoint_displacement=displacement,
        parent_focus=r['focus'],parent_ball=r['ball'],source=choice)
    print('complete physical torus under the certified monotone coordinate composition',rep,flush=True)
    (out/'independent-full-metric-after-one-sided-material-spline-maps.json').write_text(json.dumps(rep,default=lambda x:x.item()))
    np.savez_compressed(out/'held-tensor-of-the-actual-registered-physical-candidate.npz',time=fresh,z=z,H=Hn,reference_points=hp,reference_H=H0)
if __name__=='__main__':main()
