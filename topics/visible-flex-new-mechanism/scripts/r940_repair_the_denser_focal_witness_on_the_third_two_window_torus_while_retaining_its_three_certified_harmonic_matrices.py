"""Continue the changed two-window torus from its exact stored dense focal witness."""
import inspect,json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb
import latest_post_window_world as original
import equal_area_full_parallel_family as solver
from selected_whole_parent import ID,ZIP


class Current:
    def __init__(self,p):
        bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
        key='a_variable_normal_envelope_on_the_actual_post_window_physical_torus_against_the_same_frozen_product_tensor.json'
        data=json.loads((p/key).read_text())
        if bound['run']!=ID or bound['sha256']!=ZIP or data['selected']!=0:raise ArithmeticError('wrong dense post-window parent')
        old="bound=json.loads((p/'bound_complete_physical_parent.json').read_text())"
        code=inspect.getsource(original.Actual)
        if code.count(old)!=1:raise ArithmeticError('unexpected native continuation constructor')
        binding={'run':48547826040,'sha256':'a67cf2c54de6d0472a7aff750e4d999ad457d94ef0471dcbc09cf21ff964626c'}
        env={**original.__dict__,'old_archive':binding}
        exec(compile(code.replace(old,'bound=old_archive'),'actual-unchanged-post-window-body','exec'),env)
        a=env['Actual'](p);self.a=a;self.ts=a.ts;self.qh=a.qh;self.g=a.g;self.ref=a.ref;self.world=a.world
        if a.world!=data['actual_world'] or a.ref.sha!=data['target']:raise ArithmeticError('wrong physical field or tensor')
        self.D,self.r,self.Dlo=a.D,a.r,None;self.phase_one=True
        self.sig=[arb(z).lower() for z in data['signed'][0]];self.img=arb(data['image'][0]).lower()
        self.hot=np.asarray(data['held_sites'][0]);self.clock=np.union1d(self.hot[:,0],np.asarray(data['clock']))
        self.b=data['center_offset']
        if self.hot.shape!=(3,3) or data['held'][0][2]<=1.:raise ArithmeticError('real omitted focal witness needed')
        print('stored registered spectral and focal witnesses',self.hot.tolist(),data['held'][0],flush=True)

    def frame(self,t,q,registered=False):
        F,T,n,N=self.a.query(t,q)
        return F,T,n,N,SimpleNamespace(X=F-self.b*n)


if __name__=='__main__':solver.main(Current)
