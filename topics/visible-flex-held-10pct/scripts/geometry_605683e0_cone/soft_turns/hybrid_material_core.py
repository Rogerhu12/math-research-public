"""Keep the original low support controls and add genuine independent material-phase controls on the complement."""
from functools import partial
from types import MethodType

import numpy as np

import broad_protected as broad
from broad_complement_basis import basis
from material_complement import compensate
from physical_gap_protected import get_cell,replace_cell


def supplement(obj,keep,fixed_gap=None):
    native=obj.initial.__func__;factory=get_cell(native,"PlanarSupportCore")
    lam=factory.flattening_settings["homotopy"]
    def core(q,corrections=(),base_mode=2):
        a=np.asarray(corrections,float);total=1+len(a);count=total-keep
        if base_mode!=2 or count<1:raise ValueError("Hybrid tangent core requires physical shape freedoms above its original block")
        original=a.copy();original[keep-1:]=0.
        raw=float(q-np.sum(original[1::2]))
        if raw<0:raise FloatingPointError("Raw low support amplitude left its original positive domain")
        c=factory(raw,original,base_mode);L=c.halfperiod;U=L-c.halfwidth
        orders=np.arange(1,count+1);high=np.arange(keep+1,total+1)
        # Match the physical curvature normalization of local order j, independent
        # of which packed column holds that order in the original BVP array.
        factor=(4*high*high-1.)/(4*orders*orders-1.)
        delta=a[keep-1:]*factor
        old=c._phase_fields
        def phase(t):
            f=old(t);B0,B1,B2,B3=basis(t,L,U,count)
            f["phi"]+=delta@B0;f["kappa"]+=delta@B1
            f["kappa_u"]+=delta@B2;f["kappa_uu"]+=delta@B3
            for key,B in (("phi_p",B0),("kappa_p",B1)):
                f[key][2:keep:2]-=f[key][0]
                f[key][keep:]=factor[:,None]*B
            return f
        c._phase_fields=phase
        freq=orders*np.pi/U;mul=2*orders-1./(2*orders);width=.22*U
        extra=float(abs(delta)@(mul*(39.375/width**2+2*freq*(630/256)/width+freq*freq)))
        old_guard=c._bound_provider
        def guard(shape):
            lo,hi=old_guard(shape)
            return lo+extra,hi
        c._bound_provider=guard;c.additional_gap_breaks=[U-width]
        c._integration_grid=np.unique(np.r_[c._integration_grid,U-width,2*L-U+width])
        c=(compensate(c,broad.target(q,lam),broad.ETA,broad.GROWTH) if fixed_gap is None
           else compensate(c,float(fixed_gap),broad.ETA,0.,0.))
        c.hybrid_low_modes=keep;c.hybrid_delta=delta.copy()
        return c
    obj.initial=MethodType(replace_cell(native,"PlanarSupportCore",core),obj)


def install(keep):
    broad.core_control=partial(supplement,keep=int(keep))
