"""Recover the selected initial graph mixture before choosing new material chord centers."""
import hashlib
import json
from types import SimpleNamespace
import numpy as np
from flint import arb
import actual_moving_initial_torus_inside_its_old_convex_hull as last
import returned_coordinate_hull_torus as before
from selected_actual_moving_initial_hull import ID,ZIP


class Source:
    def __init__(self,path):
        bound=json.loads((path/'bound_complete_physical_parent.json').read_text())
        data=json.loads((path/last.OUTPUT).read_text())
        if bound['run']!=ID or bound['sha256']!=ZIP or data['parent']!=before.ID:
            raise ArithmeticError('unexpected selected graph world')
        class Prior:
            def __truediv__(self,k):
                if k=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps(dict(run=before.ID,sha256=before.ZIP)))
                return path/k
            def __getattr__(self,k):return getattr(path,k)
            def __fspath__(self):return str(path)
        self.old=before.Source(Prior())
        self.__dict__.update(self.old.__dict__)
        if self.world!=data['source']:raise ArithmeticError('wrong coordinate world before graph mixture')
        j,i=data['selection']
        self.graph=i>0
        with np.load(path/last.COEFF) as z:
            if not np.array_equal(z['selected'],[j,i]) or int(z['denominator'])!=last.DEN:
                raise ArithmeticError('different graph mixture selections')
            self.graphclock=z['clock'].copy()
            self.width=float(z['widths'][j])
            self.graphbank=z['bank'+str(j)][i].copy()
            self.center=z['anchor'].copy()
        self.graphworld=last.World(self.old) if self.graph else None
        if self.graph:
            if not np.array_equal(self.center,self.graphworld.p):raise ArithmeticError('wrong graph origin')
            self.world=hashlib.sha256(self.world.encode()+self.center.tobytes()+np.asarray([self.width]).tobytes()+
                self.graphclock.tobytes()+self.graphbank.tobytes()).hexdigest()
            record=data['retained'][j]
            pos=record['ids'].index(i)
            values=record['values'][pos]
            row=np.array(record['sites'][pos])
            self.peak=row[np.argmax(values[:2]),1:]
            self.hot=last.unique_rows(np.vstack((self.hot,row[:,1:])))
            self.hot_times=np.unique(np.r_[self.hot_times,row[:,0]])
        if data['new_world']!=self.world:raise ArithmeticError('graph field hash mismatch')
        self.mark=list(map(arb,data['marks']))
        self.image=arb(data['absolute_image_lower'])
        self.clock=np.unique(np.r_[self.clock,self.graphclock])
        self.audit_feet=self.old.A.A.g['BG'].x[::4]

    def frame(self,t,q,registered):
        if not self.graph:return self.old.frame(t,q,registered)
        a=last.blend(self.graphclock,self.graphbank,t)
        return self.graphworld.field(t,q,self.width,registered).shape(a)
