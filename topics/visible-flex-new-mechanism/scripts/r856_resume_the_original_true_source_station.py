"""Resume the first R856 station using its full, previously saved R811 source geometry."""
from hashlib import sha256
from pathlib import Path

import numpy as np
import r811_full_original_material_ring_operands as operands
import r856_actual_return_on_retained_R850_fields as original
import r856_complete_true_angular_gradient_and_energy as energy
import r856_closed_rational_radial_primitive as radial
import r856_return_on_two_actual_R850_halves as frozen


class RecoveredRings(frozen.Rings):
    def original_geometry(self, phase, ell, grid):
        folded, _, _ = operands.folded(grid)
        key = [phase, self.raw.level, float(ell).hex(), self.raw.array_id(folded)]
        kind = 'r811_exact_folded_material_input_row'
        if not self.raw.p.filename(kind, key).is_file():
            raise ValueError('Missing original material row used to construct this physical half')
        src = self.raw.p.get(kind, key, None)['source']
        if (not np.array_equal(src['ell'], [ell]) or not np.array_equal(src['sigma'], folded)
                or src['source'].shape != (6, 1, len(folded), 3)):
            raise ValueError('Different original metric six-jet identity at the R856 station')
        return src

    def station(self,ph,d,b,j,cols=None):
        ref = 2
        g = self.mat.rings.grid(ref)
        full = g['sigma']
        if full[0]!=0. or full[-1]!=2*self.parent.half or not np.any(full==self.parent.half):
            raise ValueError('Incomplete original angular integration circle')
        e = float(radial.KNOTS[j])
        key = self.key(ph,d,ref,b)+[int(radial.NUMERATORS[j]),radial.DENOMINATOR,
                                     self.parent.array_id(full)]
        name = 'r856_shared_material_station_true_R850_six_and_area_derivative'
        def gather(span):
            width = () if span is None else (span[1]-span[0],)
            ans = np.empty((6,1,len(full),3)+width)
            if span is None:
                h = np.empty((1,len(full)))
                hu = np.empty_like(h)
            source_row = None
            for side,mask,rev,sm,spec,ex in self.mat.rings.native_args(ph,d,ref,g,e):
                if not np.any(mask):
                    continue
                sk = key+[side,None if span is None else list(span)]
                def physical():
                    if span is None:
                        return self.half_six(ph,d,ref,b,side,sm,spec,ex)
                    raw=self.mat.rings.columns(ph,d,ref,b,sm,spec,ex,side,*span,True)
                    return dict(jets=raw)
                loc = self.p.get('r856_actual_station_native_half_six_or_control_interval',sk,physical)['jets']
                pos = loc[:,:,rev].copy()
                if side==-1:
                    ax = np.array([1.,-1.,-1.]).reshape((1,1,1,3)+(1,)*len(width))
                    pos *= ax
                    if span is None:
                        pos[0,:,:,1:] += 2*self.build.target(ph).origin
                ans[:,:,mask] = pos
                if span is not None:
                    continue
                source = sm['source']
                if source_row is None:
                    source_row = self.original_geometry(ph, e, g)
                source_sigma = source_row['sigma']
                our_sigma = source['sigma']
                label = np.searchsorted(source_sigma, our_sigma)
                if np.any(label >= len(source_sigma)) or not np.array_equal(source_sigma[label], our_sigma):
                    raise ValueError('The folded source and the retained material half have different labels')
                if not np.array_equal(source_row['h'][:, label], source['h']):
                    raise ValueError('The retained material half has a different fixed source speed')
                sj = source_row['source'][:, :, label, :]
                h[:,mask] = source['h'][:,rev]
                hu[:,mask] = (np.sum(sj[2]*sj[4],axis=-1)/source['h'])[:,rev]
            return dict(jets=ans,h=h,hu=hu) if span is None else dict(jets=ans)
        if self.p.filename(name,key).is_file():
            data=self.p.get(name,key,None)
        else:
            assembled=gather(None)
            data=self.p.get(name,key,lambda:assembled)
        tag='r856_true_full_material_D_and_Du_at_shared_rational_knot'
        ck=key+[None if cols is None else list(cols)]
        if self.p.filename(tag,ck).is_file():
            return self.p.get(tag,ck,None)
        direction=gather(cols)['jets'] if cols is not None else None
        def moment():
            if cols is None:
                z=energy.moments(full,data['jets'],data['h'],data['hu'])
                return dict(D=z['D'][0],Du=z['Du'][0])
            # Every column differentiates the same finite parent and same angular form.
            z=[energy.moments(full,data['jets'],data['h'],data['hu'],direction[...,i])
               for i in range(direction.shape[-1])]
            return dict(D=np.stack([v['D'][0] for v in z],axis=-1),
                        Du=np.stack([v['Du'][0] for v in z],axis=-1))
        return self.p.get(tag,ck,moment)


if __name__ == '__main__':
    if sha256(Path(frozen.__file__).read_bytes()).hexdigest() != '6fe7df8abe3cfcd7f363237d04a0d19f5f48dc10ab67dfa03ff0bbefb6c03e89':
        raise ValueError('Different original R856 station source')
    original.step.Rings = RecoveredRings
    original.main()
