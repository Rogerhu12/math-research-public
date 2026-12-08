"""Select the released material map only when its independent actual tensor is improved."""
import json
import numpy as np
from fixed_mark_charts import Anchors
from local_metric_shear import LocalCoordinates


def positive_chart(path,world,start_material="accepted_archived"):
    if start_material not in ("accepted_archived","canonical_identity"):
        raise ValueError("An explicit starting material map is required")
    def identity(t,z):return z,np.broadcast_to(np.eye(2),(len(z),2,2))
    if world.source=='three-corrections-and-time-windows':
        carried=np.load(path/'held-hazard-localized-physical-world-and-harmonic-table.npz')
        tested=np.load(path/'new-compact-support-physical-audit.npz')
        Q=np.linalg.inv(np.linalg.cholesky(carried['common']));z=carried['site']
        ids=np.unique(np.r_[np.linspace(0,len(tested['time'])-1,5,dtype=int),np.argmax(tested['metric'])])
        errors=[]
        for j in ids:
            F=world.jets(tested['time'][j],z);T=F[:,1:3]
            a=np.linalg.eigvalsh(Q@(T@T.swapaxes(1,2))@Q.swapaxes(1,2))
            e=max(1-a.min(),a.max()-1);errors.append(abs(e-tested['metric'][j]))
        if max(errors)>1.5e-7:raise ArithmeticError(('same physical field and its original tested tensor',errors))
        print('actual compact physical field against independently archived all-site tensor prices',len(ids),len(z),max(errors),flush=True)
    if start_material=='canonical_identity':
        print('Starting the simultaneous material/physical optimization in the registered canonical coordinates',flush=True)
        return identity
    data=json.loads((path/'independent-complete-canonical-torus-local-spline-metric.json').read_text())
    if data['source']!=world.source:raise ValueError('the world and material map refer to different physical fields')
    if data['accepted']==0 or data['independent_new']['whole_table_primal_epsilon']>=data['independent_old']['whole_table_primal_epsilon']:
        print('Using the canonical material of the selected physical torus',data['accepted'],flush=True)
        return identity
    a=np.load(path/'canonical-actual-anchored-local-coordinate-layers.npz')
    if len(a['steps'])!=data['accepted'] or np.max(abs(a['anchors']-world.labels))>1e-10:
        raise ValueError('material layers and endpoint labels disagree with the retained physical report')
    ac=Anchors(world.labels)
    q=LocalCoordinates(world.jets,identity,ac,tuple(a['shape']),int(a['knots']))
    q.layers=[(s,c,tuple(o)) for s,c,o in zip(a['steps'],a['controls'],a['order'])]
    for t in (0.,1.):
        z,J=q.chart(t,world.labels)
        if np.max(abs((z-world.labels+.5)%1-.5))>2e-9 or np.linalg.det(J).min()<=0:
            raise ArithmeticError('physical endpoint identities of the accepted material map')
    print('Restored independently improved full positive material map',len(q.layers),data['independent_new'],flush=True)
    return q.chart
