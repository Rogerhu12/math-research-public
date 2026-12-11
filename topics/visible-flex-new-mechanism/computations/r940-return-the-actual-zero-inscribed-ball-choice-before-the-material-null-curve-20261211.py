"""Recover the checked zero choice of the 104-control torus and its actual monitored feet."""
import json
from types import SimpleNamespace
import numpy as np
import returned_coordinate_hull_torus as before
from bidirectional_world_ball_torus import OUTPUT,COEFF

ID=48675636744
ZIP='ed4ab6b6ef6cf98c552cdb96a67de5c8cd4354c2a93e44940f55725dba1121ee'


class Source(before.Source):
    def __init__(self,path):
        bound=json.loads((path/'bound_complete_physical_parent.json').read_text())
        r=json.loads((path/OUTPUT).read_text())
        if bound['run']!=ID or bound['sha256']!=ZIP or r['parent']!=before.ID or r['selected']!=0:
            raise ArithmeticError('unexpected inscribed-ball parent or selected world')
        with np.load(path/COEFF) as z:
            if int(z['selected'])!=0 or np.any(z['coef'][0]):raise ArithmeticError('physical parent is not the stored zero control')
        class Prior:
            def __truediv__(self,k):
                if k=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps(dict(run=before.ID,sha256=before.ZIP)))
                return path/k
            def __getattr__(self,k):return getattr(path,k)
            def __fspath__(self):return str(path)
        super().__init__(Prior())
        if r['new_world']!=self.world or r['source']!=self.world:raise ArithmeticError('mismatched physical world after hull audit')
        sites=np.asarray(r['base_sites']).reshape(-1,3)
        self.hot=np.unique(np.vstack((self.hot,sites[:,1:])),axis=0)
        self.hot_times=np.unique(np.r_[self.hot_times,sites[:,0]])
        self.audit_feet=self.A.A.g['BG'].x[::4]
