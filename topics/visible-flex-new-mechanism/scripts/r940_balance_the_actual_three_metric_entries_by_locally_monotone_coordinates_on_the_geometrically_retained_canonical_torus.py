"""Use positive local coordinate changes on an actual nearly conformal torus. Preserve its two independent physical motion witnesses."""
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import spline_filter
import geometry as E
from canonical_family import CanonicalWorld
from fixed_mark_charts import Anchors
from local_metric_shear import LocalCoordinates
from covector_world import material
from complete_primal import price_all
from shared_covector import signed


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    choice=json.loads(Path('canonical_world_selection.json').read_text())
    obj=CanonicalWorld(p,choice['source']);ac=Anchors(obj.labels)
    if choice['source']=='four-restoration-steps':
        old=np.load(p/'held-signed-measure-repaired-curvature-and-full-registered-tensors.npz')
        times=old['times'];sites=old['z'];H=old['common'];S=old['full_G']
        Q=np.linalg.inv(np.linalg.cholesky(H));e=np.linalg.eigvalsh(Q@S@Q.swapaxes(1,2))
        loss=np.maximum(e[...,1]-1,1-e[...,0])
        a=np.argsort(-loss.max(0))[:240];b=np.argsort(-loss.max(1))[:18]
        samples=sites[a];peaks=times[b]
        errs=[]
        for i in (0,len(times)//2,len(times)-1):
            iz=np.r_[a[:8],np.arange(0,len(sites),max(1,len(sites)//11))]
            w=obj.jets(times[i],sites[iz]);A=w[:,1:3];g=A@A.swapaxes(1,2)
            errs.append(abs(g-S[i,iz]).max())
        if max(errs)>1.5e-7:raise ArithmeticError(('exact parent canonical tensor convention',errs))
    else:
        old=np.load(p/'held-hazard-localized-physical-world-and-harmonic-table.npz')
        new=np.load(p/'new-compact-support-physical-audit.npz');times=old['times'];sites=old['site'];H=old['common']
        peaks=new['time'][np.argsort(-new['metric'])[:17]];Q=np.linalg.inv(np.linalg.cholesky(H));risk=0.;errs=[]
        for t in np.unique(np.r_[np.linspace(0,1,17),peaks]):
            w=obj.jets(t,sites);A=w[:,1:3];e=np.linalg.eigvalsh(Q@(A@A.swapaxes(1,2))@Q.swapaxes(1,2))
            risk=np.maximum(risk,np.maximum(1-e[...,0],e[...,1]-1))
        samples=sites[np.argsort(-risk)[:240]]
    fd=[obj.check(t,material((3,5),.381)) for t in (0.,.417,1.)]
    if max(fd)>3e-4:raise ArithmeticError(('two derivatives of the real inverse harmonic chart',fd))
    def identity(t,z):return z,np.broadcast_to(np.eye(2),(len(z),2,2))
    ct=LocalCoordinates(obj.jets,identity,ac,(15,17),11)
    interp_cache={};shape=(105,119)
    def smooth(t,z):
        if t not in interp_cache:
            X=obj.jets(t,material(shape,0.))[:,0].reshape(*shape,3)
            interp_cache[t]=np.stack([spline_filter(X[:,:,i],order=5,mode='grid-wrap') for i in range(3)],axis=2).reshape(-1,3)
        return E.Basis(z,*shape,2).jets(interp_cache[t])
    work_t=np.unique(np.r_[np.linspace(0,1,29),peaks]);work_z=np.unique(np.vstack([material((35,41),.419),samples,ac.extra_points(.371,5)]),axis=0)
    alt_t=np.unique(np.r_[0.,1.,(np.arange(24)+.471)/24]);alt_z=np.vstack([material((27,33),.713),ac.extra_points(.791,3)])
    def val(T,Z):
        return price_all(np.array([ct.prices(t,Z) for t in T]),20)
    base,_=val(work_t,work_z);sentinel,_=val(alt_t,alt_z);origin=base.copy();budget=.008;history=[]
    for i in range(8):
        ct.world=smooth;res=ct.step(work_t,work_z,i,budget,.017);ct.world=obj.jets
        d=dict(iteration=i,model=res,accepted=False)
        if res['accepted']:
            true,_=val(work_t,work_z);other,_=val(alt_t,alt_z);d.update(work=true,sentinel=other)
            improve=true['whole_table_primal_epsilon']<base['pairwise_or_crossing_lower_epsilon']-1e-6
            stable=other['whole_table_primal_epsilon']<sentinel['whole_table_primal_epsilon']+.0004
            if improve and stable:
                d['accepted']=True;base=true;sentinel=other
            else:ct.layers.pop()
        history.append(d);ct.save(out/'canonical-actual-anchored-local-coordinate-layers.npz')
        (out/'actual-tensor-and-sentinel-of-the-canonical-material-coordinate-updates.json').write_text(json.dumps(history,default=lambda x:x.item()))
        print('genuine canonical three-Gram correction with a separate acceptance grid',i,d['accepted'],base,sentinel,flush=True)
        budget=min(.012,1.25*budget) if d['accepted'] else .50*budget
        if budget<.00024:break
    test=np.unique(np.r_[work_t,alt_t,(np.arange(61)+.637)/61])
    pts=np.unique(np.vstack([sites[::2],material((47,55),.781),ac.extra_points(.431,6)]),axis=0)
    after,Hout=val(test,pts);keep=ct.layers;ct.layers=[];before,_=val(test,pts);ct.layers=keep
    x=[];error=0.
    for t in [0.,1.]:
        z,_=ct.chart(t,obj.labels);error=max(error,float(abs((z-obj.labels+.5)%1-.5).max()))
        x.append(obj.jets(t,z)[:,0])
    m=np.asarray(signed(*x,obj.rec))/(obj.lam*obj.cap)
    if np.max(abs(m-obj.motions))>2e-5:raise ArithmeticError(('same physical signed labels',m,obj.motions))
    rep=dict(source=choice['source'],fd=fd,source_trace=errs,initial_work=origin,final_work=base,
             independent_old=before,independent_new=after,held=[len(test),len(pts)],accepted=len(ct.layers),
             chart_at_end_labels=error,both_signed=m.tolist(),unchanged_focal=obj.focal,unchanged_ball=obj.ball)
    print('complete actual canonical torus, independent metrics and identical physical images',rep,flush=True)
    (out/'independent-complete-canonical-torus-local-spline-metric.json').write_text(json.dumps(rep,default=lambda x:x.item()))
    np.savez_compressed(out/'independent-common-tensor-at-the-new-canonical-material-coordinates.npz',time=test,sites=pts,H=Hout)


if __name__=='__main__':
    main()
