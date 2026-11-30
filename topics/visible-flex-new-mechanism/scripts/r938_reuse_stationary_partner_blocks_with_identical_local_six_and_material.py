"""Share the pure stationary-partner operations only for identical registered input blocks and fixed target."""
from contextlib import contextmanager
from unittest.mock import patch
import numpy as np
from r851_native_paid_book import aid
import r938_complete_insertion_and_identical_physical_operands as observation


class LocalPhysicalInputs(observation.PhysicalUnits):
    def __init__(self,book,t,phi,phase,order,tau,six,target_key):
        super().__init__(book,t,phi,phase,order,tau,aid(np.asarray(six)),target_key)
        self.six=np.asarray(six);self.phi=np.asarray(phi);self.t=np.asarray(t)
        self.fixed_key=[observation.BODY,observation.ID,target_key,aid(self.t),aid(self.phi),float(phase),int(order),float(tau)]
    def unit(self,kind,key,fn):
        supported=('R910_full_angle_stationary_disks_and_shoulder_rings','R910_all_stationary_partner_lower_bounds_at_moving_labels')
        if self.mesh is not None and kind in supported:
            size=128 if kind==supported[1] else 384
            start=int(key[-1]);ids=self.bare[start:start+size]
            p,n,k,label,faces=self.mesh;active=ids[label[ids]==1];first=int(np.flatnonzero(label==1)[0])
            ri,pi=np.divmod(active-first,len(self.phi))
            # Each routine sees exactly the ordered P and N of this block. The same full t/phi grid,
            # target, marks, mesh roles and actual local six are also kept in the persisted key.
            exact=[self.fixed_key,aid(ids),aid(label[ids]),aid(self.six[:,ri,pi]),aid(p[ids]),aid(n[ids]),
                   [256,6] if kind==supported[1] else [self.n_t,self.order]]
            return self.book.unit('R938_identical_source_block_'+kind,exact,fn)
        return super().unit(kind,key,fn)


@contextmanager
def identical_stationary_blocks():
    def whole(book,source,t,phi,six,phase,order,tau,target_key):
        units=LocalPhysicalInputs(book,t,phi,phase,order,tau,six,target_key)
        key=[observation.CONFIG,observation.ID,observation.BODY,target_key]
        return observation.ORIGINAL_SHELL(units,key,t,phi,six,phase,order,tau)
    with patch.object(observation,'whole_shell',whole):yield
