"""Select the released material map only when its independent actual tensor is improved."""
import json
import numpy as np
from fixed_mark_charts import Anchors
from local_metric_shear import LocalCoordinates


def positive_chart(path,world):
    def identity(t,z):return z,np.broadcast_to(np.eye(2),(len(z),2,2))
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
