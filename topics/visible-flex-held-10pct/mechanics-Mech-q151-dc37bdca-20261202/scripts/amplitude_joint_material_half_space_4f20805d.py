"""Join measured legacy and canonical displacement columns on the same H150 material surface."""
from copy import copy
import numpy as np
from scipy.linalg import qr
from free_shell_4f20805d import FreeShell
import amplitude_local_angular_order_4f20805d as angular
from amplitude_multithickness_source_geometry_4f20805d import require


def same_bulk(old,new):
    require(old.basis.shape==new.basis.shape==(11,90,3) and old.basis.size==new.basis.size==2970,
            'Different separable bulk dimensions')
    for left,right in ((old.basis.B,new.basis.B),(old.basis.H,new.basis.H)):
        require(len(left)==len(right) and all(np.array_equal(a,b) for a,b in zip(left,right,strict=True)),
                'Different physical bulk factors at these material nodes')


def pack(columns):
    return np.stack(columns,axis=-1)


def register(original,canonical):
    """Retain all 15 legacy coefficients, revealing only resolvable canonical extras by QR."""
    same_bulk(original,canonical)
    require(len(original.basis.extra)==15 and len(canonical.basis.extra)==39,'Wrong source dictionaries')
    g=original.grid
    previous=None
    for start in range(0,len(g.q),8):
        sl=slice(start,start+8)
        all_fields=pack([v[:,sl] for v in original.basis.extra+canonical.basis.extra])
        weights=np.sqrt(original.registration_weights[sl])[None,:,:,None,None]
        rows=(all_fields*weights).reshape(-1,54)
        previous=qr(rows if previous is None else np.vstack((previous,rows)),mode='economic',
                    check_finite=True)[1]
    # First fix the complete old coordinate family and only pivot its orthogonal complement.
    Q,R=qr(previous[:,:15],mode='full',check_finite=True)
    floor=1e-11*max(1.,float(np.linalg.norm(previous,2)))
    require(np.min(abs(np.diag(R[:15])))>floor,'Legacy 15-column physical registration has lost rank')
    residual=Q[:,15:].T@previous[:,15:]
    _,Rc,pivots=qr(residual,mode='economic',pivoting=True,check_finite=True)
    rank=int(np.count_nonzero(abs(np.diag(Rc))>floor))
    require(rank>0,'No independent canonical direction was identified')
    chosen=np.sort(pivots[:rank])
    old_and_chosen=np.c_[previous[:,:15],previous[:,15+chosen]]
    mapping,_,identified,_=np.linalg.lstsq(old_and_chosen,previous[:,15:],rcond=floor/np.linalg.norm(old_and_chosen,2))
    require(identified==15+rank,'Chosen complete physical columns lost rank')
    for j,p in enumerate(chosen):
        mapping[:,p]=0.;mapping[15+j,p]=1.
    return chosen,mapping,dict(held_legacy_extra=15,canonical_extra=39,additional_rank=rank,
             rank_diagnostic_floor=floor,canonical_residual_pivots=abs(np.diag(Rc)).tolist(),
             selected_indices=chosen.tolist(),canonical_columns_replayed=39)


def replay(old,new,selected,transform):
    same_bulk(old,new)
    # Verify all six physical jets at every input node. Only omitted canonical
    # directions need a reconstruction; selected columns are passed unchanged.
    omit=np.setdiff1d(np.arange(39),selected)
    if not len(omit):return np.zeros((39,6))
    kept=pack(old.basis.extra+[new.basis.extra[i] for i in selected])
    right=transform[:,omit]
    errors=np.zeros((39,6))
    for j in range(6):
        direct=pack([new.basis.extra[i][j] for i in omit])
        recovered=(kept[j].reshape(-1,kept.shape[-1])@right).reshape(direct.shape)
        scale=np.maximum(1.,np.max(abs(direct),axis=(0,1,2)))
        errors[omit,j]=np.max(abs(recovered-direct),axis=(0,1,2))/scale
    require(np.max(errors)<1e-7,'Old and selected columns do not reconstruct the omitted physical material jets')
    return errors


class JoinedShell(FreeShell):
    def sample(self,chart,q,u,side):
        cache=getattr(self,'sample_cache',None)
        if cache is not None and cache.model is self:
            return cache.sample(self,chart,q,u,side)
        return self.uncached_sample(chart,q,u,side)

    def uncached_sample(self,chart,q,u,side):
        old=copy(self.legacy.sample(chart,q,u,side))
        full=self.canonical.sample(chart,q,u,side)
        difference=np.max(abs(old.grid.y0-full.grid.y0),axis=(1,2,3))/np.maximum(1.,np.max(abs(old.grid.y0),axis=(1,2,3)))
        require(np.max(difference)<1e-9,'Different natural material surface at source nodes')
        self.max_source_reconstruction=np.maximum(self.max_source_reconstruction,
                    replay(old,full,self.canonical_indices,self.canonical_transform))
        old.basis=copy(old.basis)
        old.basis.extra=[*old.basis.extra,*[full.basis.extra[i] for i in self.canonical_indices]]
        old.size=self.size
        return old

    def whitener(self,gauge=None):
        require(gauge is not None and self.whitening is not None,'Missing qualified full source natural reference')
        self.last_whitened_min=self.whitening_min
        return self.whitening

    def reference_stiffness(self):
        require(self._reference is not None,'Missing joined natural matrix')
        return self._reference


def build(old,canonical):
    native_natural=np.max(abs(old.grid.y0-canonical.grid.y0),axis=(1,2,3))/np.maximum(1.,np.max(abs(old.grid.y0),axis=(1,2,3)))
    require(np.max(native_natural)<1e-9,'Changed native natural shape or derivatives')
    chosen,T,registration=register(old,canonical)
    registration['native_natural_six_jet_relative']=native_natural.tolist()
    joined=copy(old)
    joined.__class__=JoinedShell
    joined.legacy,joined.canonical=old,canonical
    joined.canonical_indices,joined.canonical_transform=chosen,T
    joined.parent_indices=np.arange(old.size)
    joined.basis=copy(old.basis)
    joined.basis.extra=[*old.basis.extra,*[canonical.basis.extra[i] for i in chosen]]
    joined.size=old.size+len(chosen)
    joined.s=copy(old.s)
    joined.s.basis,joined.s.size=joined.basis,joined.size+2
    joined.s.xrest=np.zeros(joined.s.size)
    joined.s._last=joined._reference=joined.whitening=None
    joined.max_source_reconstruction=np.zeros((39,6))
    joined.gauge=joined.pose_rows(joined.registration_weights,joined.grid.yr[0])
    joined.observables=angular.material_rows(joined)
    expected=lambda arg:np.column_stack((getattr(old,arg),getattr(canonical,arg)[:,2970+chosen]))
    require(max(np.max(abs(joined.gauge-expected('gauge'))),np.max(abs(joined.observables-expected('observables'))))<1e-8,
            'Material controls or body-frame rows differ in the selected coordinates')
    native_error=np.zeros((39,6))
    for i in range(0,len(old.grid.q),8):
        sl=slice(i,i+8)
        b=copy(old);c=copy(canonical)
        b.basis=copy(old.basis);c.basis=copy(canonical.basis)
        b.basis.extra=[v[:,sl] for v in old.basis.extra]
        c.basis.extra=[v[:,sl] for v in canonical.basis.extra]
        native_error=np.maximum(native_error,replay(b,c,chosen,T))
    registration.update(native_reconstruction_by_column_and_jet=native_error.tolist(),
                        legacy_dim=old.size,canonical_dim=canonical.size,joined_dim=joined.size,
                        original_bulk_reused_only_after_factor_comparison=True)
    return joined,registration
