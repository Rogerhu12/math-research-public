"""Load a complete Fourier/Hermite waist and one clamped return-field archive with explicit identity."""
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location('returns',Path(__file__).with_name('3f95_strong_waist_rich_cauchy_return_continuation.py'))
F=importlib.util.module_from_spec(spec);spec.loader.exec_module(F)


class Family(F.Field):
    def __init__(self,position,reference,overlay,band_folder,returns,*,band_modes=36,inward=.03,outward=.025,
                 inner_return=.15,outer_return=.36,expected_coefficient=None,expected_archive=None):
        position,reference,overlay,band_folder,returns=map(Path,(position,reference,overlay,band_folder,returns))
        archive=F.C.F.sha(returns)
        if expected_archive is not None and archive!=expected_archive:raise ValueError('wrong physical archive')
        physical=F.P.Family(position,reference,band_folder,band_modes,inward,outward,inner_return,outer_return,overlay)
        with np.load(returns,allow_pickle=False) as z:
            basis=F.Basis(int(z['spans']),int(z['modes']))
            coeff=z['c']
            if str(z['parent'])!=physical.physical or coeff.shape!=(4,)+basis.shape:
                raise ValueError('the return tensor has a different underlying surface')
            if coeff.dtype!=np.float64 or not np.isfinite(coeff).all():raise ValueError('invalid physical coefficients')
        identity=hashlib.sha256(coeff.tobytes()).hexdigest()
        if expected_coefficient is not None and identity!=expected_coefficient:raise ValueError('different coefficient tensor')
        super().__init__(physical,basis,coeff)
        self.identity=dict(parent=physical.physical,position=F.C.F.sha(position),reference=F.C.F.sha(reference),
            metric=self.original.metric_id,previous_overlay=F.C.F.sha(overlay),returns_archive=archive,
            coefficient=identity,spans=basis.spans,modes=basis.modes,parent_sources=physical.inputs,
            returns_source=F.C.F.sha(Path(F.__file__)),adapter_source=F.C.F.sha(Path(__file__)))
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True).encode()).hexdigest()
