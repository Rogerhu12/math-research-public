"""Check the zero contact contribution of the native outer band at each loaded field and probe."""
import numpy as np


class InactiveNativeBand:
    """Keep the original integration nodes, weights and candidate method; measure separation before it runs."""
    def __init__(self,band,outer_rows,minimum_margin_mm=1.e-7,on_failure=None):
        self.band=band
        self.outer=np.asarray(outer_rows,dtype=bool)
        self.margin=minimum_margin_mm
        self.on_failure=on_failure
        self.observed_hashes={}
        support=np.broadcast_to(self.outer[:,None],band.weights.shape)
        if not self.outer.any() or not np.isfinite(band.weights).all() or np.any(band.weights<0) or np.any(band.weights[~support]!=0):
            raise ValueError('A positive native weight occurs outside the original material partition')
        self.original=band.candidates
        self.calls=0
        self.smallest=None
        self.field=None
        self.positions=None

    def __call__(self,x,body_centers,reach,h):
        # Both the production energy/gradient and the analytic contact tangent query this same method.
        # Reach includes any diagnostic widening requested by the tangent or its finite-difference probes.
        if self.field is None or not np.array_equal(x,self.field):
            b=self.band
            z=x[:b.nbase].reshape(b.coeff_shape)
            meridian=np.einsum('rmk,mkc->rmc',b.B[0][self.outer],z)
            displacement=np.einsum('rmc,um->ruc',meridian,b.H[0],optimize=True)
            self.positions=b.ref[0][self.outer]+displacement+b.extra[0][self.outer]@x[b.nbase:]
            self.field=x.copy()
        centers=np.asarray(body_centers)
        if centers.shape!=(2,3) or not np.isfinite(centers).all() or not (reach>0 and h>0):
            raise ValueError('Invalid two-finger separation probe')
        # A physical surface point lies within h/2 of its midsurface point, regardless of its normal.
        lower=min(float(np.linalg.norm(self.positions-center,axis=-1).min()) for center in centers)-h/2-reach
        self.calls+=1
        if not np.isfinite(lower) or lower<=self.margin:
            if self.on_failure is not None:
                from hashlib import sha256
                self.on_failure(dict(x_sha256=sha256(np.ascontiguousarray(x).tobytes()).hexdigest(),
                                     body_centers_mm=centers.tolist(),reach_mm=reach,h_mm=h,
                                     lower_clearance_mm=lower if np.isfinite(lower) else None,
                                     previous_accepted_probes=self.record()))
            raise ValueError('The unmatched native weight band could contact a fingertip at this trial: '+str(lower)+' mm')
        self.smallest=lower if self.smallest is None else min(self.smallest,lower)
        return self.original(x,body_centers,reach,h)

    def record(self):
        return dict(guarded_calls=self.calls,minimum_lower_clearance_mm=self.smallest,
                    material_nodes=int(self.outer.sum()*self.band.weights.shape[1]),
                    additional_margin_mm=self.margin,old_weights_recovered=False,weight_identities=self.observed_hashes,
                    scope='All native outer-band material indices, including any zero current weight, are checked at the current shell and the two actual probe centers. A definite gap makes this band contribute zero to that contact energy, force and local tangent.')


def install(contact,returned_current,expected_signed,current_hashes,signed_hashes,raw,on_failure):
    from q151_ritz import L,R,D,DC,partitions
    if len(current_hashes)!=25 or len(signed_hashes)!=25 or current_hashes[1:]!=signed_hashes[1:]:
        raise ValueError('A refined waist integration band differs')
    if signed_hashes[0]!=expected_signed or current_hashes!=[raw(b.weights) for b in contact.bands]:
        raise ValueError('The signed native weight or the current physical band arrays differ')
    shell=contact.shell;g=shell.grid
    qmax=min(L,np.ceil(.30*g.nr/L)*L/g.nr)
    if (g.nr,g.nt)!=(16,128) or not np.isclose(g.width,.05*D):
        raise ValueError('Different original native radial/angular surface quadrature')
    shoulder_q,_=partitions(0,L,16,[L+DC-.1*D,L+DC-.1*D-g.width])
    cap_q,_=partitions(0,R,max(2,(16+5)//6),[])
    expected_q=np.tile(np.r_[shoulder_q,cap_q],2)
    expected_shoulder=np.tile(np.r_[np.ones(len(shoulder_q),dtype=bool),np.zeros(len(cap_q),dtype=bool)],2)
    per_side=len(shoulder_q)+len(cap_q)
    expected_side=np.r_[np.ones(per_side),-np.ones(per_side)]
    u=np.arange(128)*2*np.pi/128
    if not (np.allclose(g.q,expected_q,atol=1.e-14,rtol=0) and np.array_equal(g.dq<0,expected_shoulder)
            and np.array_equal(g.side,expected_side) and np.array_equal(g.u,u)
            and min(abs(shoulder_q-qmax))>1.e-10):
        raise ValueError('The stored native material indices or their waist partition differ')
    mask=~(expected_shoulder&(expected_q<qmax))
    if not np.array_equal(mask,~((g.dq<0)&(g.q<qmax))):
        raise ValueError('The native outer-band index set changed')
    guard=InactiveNativeBand(contact.bands[0],mask,on_failure=on_failure)
    guard.observed_hashes=dict(original=expected_signed,first_failed_runner=returned_current,current=current_hashes[0])
    guard.observed_hashes.update(native_parameter_q=raw(g.q),registered_original_parameter_q=raw(expected_q),
                                 max_q_error=float(np.max(abs(g.q-expected_q))),common_u=raw(u),
                                 registered_outer_row_mask=raw(mask),total_outer_indices=int(mask.sum()*g.nt),
                                 nearest_interface_source_units=float(min(abs(shoulder_q-qmax))))
    contact.bands[0].candidates=guard
    return guard
