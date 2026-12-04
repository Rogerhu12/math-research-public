"""Use the signed native material arrays while retaining production long-precision phase spectra."""
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import amplitude_H010_W1_from_actual_native_grid_4f20805d as previous
import phase_density_extended_production_4f20805d as production

radial, require = production.radial, previous.require
OriginalTable = production.MaterialTable


def signed_table_class(archive, output):
    checks = {}

    class MeasuredTable(OriginalTable):
        def _block(self, key, u, spectrum):
            chart, side, group=key
            if not spectrum or group != 0:
                return super()._block(key,u,spectrum)
            tag=f'{chart}/{side}'
            path=self.root/f'{chart}_{side}_0_long-spectrum.npy'
            if tag in self.native_proof and path.exists():
                require(tag in checks and radial.sha(path)==checks[tag]['local_long_spectrum_file_sha256'],
                        'Registered long-spectrum cache changed')
                return np.load(path,mmap_mode='r',allow_pickle=False)
            s=archive['charts'][tag]
            rows=self.native[chart,side]
            q=self.batches[key]
            stored=self.old.grid.samples[:,rows]
            require(s['q_exact'] and s['material_exact'] and s['rows']==len(rows) and
                    np.array_equal(self.old.grid.q[rows],q) and radial.digest(q)==s['q'] and
                    radial.digest(stored)==s['material'],'Changed archived material table or its ordered native latitudes')
            # Keep an independent measurement of the current runner's binary64 re-evaluation.
            ordinary=production.registered.source(self.old,chart,q,production.ANGLES,side)
            rebuilt=production.components(ordinary,production.ANGLES)
            # Identical to the original FFT producer. The archived binary64 table is never its argument.
            physical=production.geometry.material(self.old,chart,q,production.ANGLES,side)
            body=production.components(physical,np.asarray(production.ANGLES,dtype=production.LD))
            def errors(v):
                diff=np.max(abs(np.asarray(v,dtype=np.longdouble)-stored),axis=(1,2,3))
                scale=np.maximum(1.,np.max(abs(stored),axis=(1,2,3)))
                return np.asarray(diff,float).tolist(),np.asarray(diff/scale,float).tolist()
            abs64,rel64=errors(rebuilt)
            abs_long,rel_long=errors(body)
            row=dict(original_sha256=s['material'],official_material_source='verified original numerical array',
                recomputed_sha256=radial.digest(rebuilt),same=radial.digest(rebuilt)==s['material'],
                numerically_array_equal=bool(np.array_equal(rebuilt,stored)),
                same_definition='independent binary64 reconstruction is byte-identical to signed table',
                source_q_sha256=s['q'],native_rows=len(q),ordinary_replay_absolute_by_jet=abs64,
                ordinary_replay_relative_by_jet=rel64,extended_source_absolute_by_jet=abs_long,
                extended_source_relative_by_jet=rel_long,long_spectrum_source='production.geometry.material in extended precision')
            checks[tag]=row
            previous.env.persist(output/'W1_native_table_reception.json',dict(source=archive['source_producer'],
                    grid_sha256=archive['cache_sha256'],requested_charts=4,checked=checks))
            require(max(rel64+rel_long)<1e-7,'Independent material evaluator differs beyond original six-jet tolerance')
            vals=production.fft(body,axis=2)/production.LD(256)
            require(np.isfinite(vals).all() and np.iscomplexobj(vals),'Nonfinite physical phase spectrum')
            tmp=path.with_suffix('.tmp')
            with tmp.open('wb') as f:
                np.save(f,vals,allow_pickle=False)
            tmp.replace(path)
            row['local_long_spectrum_file_sha256']=radial.sha(path)
            self.native_proof[tag]=row.copy()
            previous.env.persist(output/'W1_native_table_reception.json',dict(source=archive['source_producer'],
                    grid_sha256=archive['cache_sha256'],requested_charts=4,checked=checks))
            return vals
    return MeasuredTable


def compute(a,p):
    env=json.loads((a.out/'native_material_environment.json').read_bytes())
    require(env['matched'] and env['request_sha256']==a.plan_sha and len(env['charts'])==4,
            'The four historical source tables were not recovered')
    # All other chart groups, direct quadrature samples and production FFT functions remain original.
    # A fresh process creates its own table instance. Always restore the imported class after its run.
    with patch.object(production,'MaterialTable',signed_table_class(env,a.out)):
        previous.correction.bound(previous.correction.compute,__file__=__file__)(a,p)


if __name__=='__main__':
    shim=SimpleNamespace(**dict(vars(previous.correction),compute=compute))
    previous.correction.bound(previous.main,__file__=__file__,correction=shim)()
