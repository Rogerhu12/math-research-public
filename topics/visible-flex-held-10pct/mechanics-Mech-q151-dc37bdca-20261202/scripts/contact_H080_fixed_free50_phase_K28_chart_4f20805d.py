"""Retain the measured H080 K24 phase chart and add four radial orders at the same thickness."""
from copy import copy
from types import MethodType

import numpy as np

from contact_F15_30deg_fine_4f20805d import check
from contact_H020_phase_K28_radial_chart_4f20805d import coordinate_map, complete_native_metric, added_work


def enrich_radial_chart(parent):
    """Retain the native and sampled 27 columns and every existing regular coefficient."""
    from q151_ritz import Basis
    check((parent.K,parent.M,parent.h,parent.size)==(24,8,.8,1251) and
          len(parent.enrichment)==len(parent.basis.extra)==27,'Different measured H080 phase field')
    kept,added=coordinate_map()
    def extended(g,current):
        mask=(np.ones_like(g.q),np.zeros_like(g.q),np.zeros_like(g.q))
        basis=Basis(g,mask,28,8)
        for j in range(3):
            check(np.allclose(basis.B[j][:,:,:24],current.B[j],rtol=2e-12,atol=2e-13) and
                  np.allclose(basis.H[j],current.H[j],rtol=2e-12,atol=2e-13),
                  'Different sampled retained radial/angular harmonics')
            basis.B[j][:,:,:24]=current.B[j]
            basis.H[j]=current.H[j]
        basis.extra=list(current.extra)
        return basis
    fine=copy(parent);fine.s=copy(parent.s);fine.K=fine.s.K=28
    fine.basis=extended(parent.grid,parent.basis);fine.s.basis=fine.basis
    fine.size=fine.basis.size+len(fine.basis.extra);fine.s.size=fine.size+2;fine._reference=None
    g=parent.grid
    fine.gauge=fine.pose_rows(parent.registration_weights,g.yr[0])
    er=np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=-1)
    fields=[]
    for trig in (np.cos,np.sin):
        f=np.zeros_like(g.y0[0])
        f[fine.rings]=er*(2*trig(2*g.u)/(len(g.u)*len(fine.rings)))[:,None]
        fields.append(fine.position_adjoint(f))
    fine.observables=np.array(fields)
    for left,right in [(fine.gauge,parent.gauge),(fine.observables,parent.observables)]:
        check(np.allclose(left[:,kept],right,rtol=2e-10,atol=2e-11),'A retained geometric measurement changed')
        left[:,kept]=right
    def sample(this,chart,q,u,side):
        view=parent.sample(chart,q,u,side)
        view.basis=extended(view.grid,view.basis);view.size=this.size
        return view
    fine.sample=MethodType(sample,fine)
    return fine,kept,added
