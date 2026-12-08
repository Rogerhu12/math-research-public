"""Change the full material chart of one specifically retained physical candidate. Validate each accepted step with its true returned jets."""
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import spline_filter
import geometry as E
from coupled_quotient import Real
from wave_width import Improved
from new_coordinate import ModeWorld,Family,World,interp,Fourier,Anchors,increment
from projected_station import ProjectedStation
from local_metric_shear import LocalCoordinates
from covector_world import material
from complete_primal import price_all
from shared_covector import signed


def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    choice=json.loads(Path('selected_primal_parent.json').read_text());h=float(choice['physical_step']);member=choice['member']
    parent_report=json.loads((prev/'actual-projective-primal-material-and-world-cone-harmonic-trials.json').read_text())
    r=next(v for v in parent_report['held'] if v['step']==h)
    if max(r['focus'],r['ball'])>=1 or min(r['signed'])<=.3:
        raise ValueError('the selected physical candidate did not pass its independent finite geometric and marked gates')
    f=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev);cap=float(f['diameter_cap'])
    oc=np.load(prev/'strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz')
    ac=Anchors(oc['anchors']);old=list(zip(oc['steps'],oc['coefficients']));b=Fourier(4);b5=Fourier(5)
    p0=np.load(prev/'joint-normal-and-anchored-two-coordinate-control-on-the-thick-quartic.npz')['coefficients']
    p1=np.load(prev/'quartic-world-step-against-the-three-physical-endpoint-obstructions.npz')['coefficients']
    lc=np.load(prev/'positive-material-map-after-the-returned-three-mode-physical-step.npz')
    middle=list(zip(lc['steps'],lc['controls']));xyz=np.load(prev/'coupled-real-cartesian-and-positive-material-torus-controls.npz')['coefficients']
    C=np.load(prev/'actual-primal-cone-and-harmonic-character-world-direction.npz')['direction']
    prior=np.load(prev/member);ht=prior['time'];hp=prior['points'];H=prior['H']
    lab=np.load(prev/'retained-canonical-witness-labels.npz')['labels']
    rec=json.loads((prev/'independent-canonical-reserve-tube-and-physical-marks.json').read_text())[-1]
    ref=None;cache={}
    def get(t):
        nonlocal ref
        if t not in cache:
            w=World(fam,t,interp(t,f['times'],f['coeff']),*(ref if ref is not None else [None,None]))
            if ref is None:ref=[w.ref_H,w.ref_area]
            mid=Real(ModeWorld(w,t,b,ac,old,p0,p1),t,b5,ac,middle);base=Improved(mid,t,xyz,b,ac)
            def chart(z,t):return base.chart(z)
            st=ProjectedStation(base,t,b,ac,len(C),chart);at,err=st.returned(C,h)
            sh=(105,119);cloud=at(material(sh,0.))[:,0].reshape(*sh,3)
            coeff=np.stack([spline_filter(cloud[:,:,j],order=5,mode='grid-wrap') for j in range(3)],axis=2).reshape(-1,3)
            cache[t]=(base,at,sh,coeff,err)
        return cache[t]
    get(0.)
    def actual(t,z):return get(t)[1](z)
    def smooth(t,z):
        _,_,sh,cf,_=get(t)
        return E.Basis(z,*sh,2).jets(cf)
    def chart(t,z):
        q,J=get(t)[0].chart(z)
        return increment(q,J,t,C[:,3:],b,ac,h)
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
        parent_focus=r['focus'],parent_ball=r['ball'],maximum_return_error=max(q[-1] for q in cache.values()))
    print('complete physical torus under the certified monotone coordinate composition',rep,flush=True)
    (out/'independent-full-metric-after-one-sided-material-spline-maps.json').write_text(json.dumps(rep,default=lambda x:x.item()))
    np.savez_compressed(out/'held-tensor-of-the-actual-registered-physical-candidate.npz',time=fresh,z=z,H=Hn,reference_points=hp,reference_H=H0)
if __name__=='__main__':main()
