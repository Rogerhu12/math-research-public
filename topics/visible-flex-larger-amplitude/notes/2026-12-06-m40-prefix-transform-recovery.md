# Earlier M40 preflight source transform

The completed source-only prefix at `notes/2026-11-13-strong-q126-m40-sameg-live-preflight-r1-m40-initial-law-source-transform.json` is recoverable from revision `60321451c058c6a51da58c37ae5ec6f2d1145f74`. Its old and current 14668 bytes have blob `dd91cea12905bbfc1353aa08f31c211559f9ea53` and SHA256 `a706f670930aa690455bff90d19c97398da5714a55ca5164fb074cb6e14b151c`. The r2 sibling with `preflight-r2` in the same name retains those exact bytes.

Rebuild with that revision’s `computations/strong_sameg_m40_initial_laws_fullflow_refinement.py` as module `m`. The retained r2 report pins the five outer sources and `original_M32_transform.original_file`. The pinned `strong_sameg_m32_fullflow_refinement_v2.py` pins its five additional `EXTRA` sources. Verified all eleven before executing the producer prefix:

```python
b=m.base_module()
source,r=m.build(b)
r.update(dimension_function_transforms=[m.dimension_function(b,k)[1] for k in
    ('spectral_tail_warm','live_tail_metric_identity')],
    stage_cache_directory='/workspace/scratch/d1aa462cfc02/strong-work/full-tangent-stage-cache',
    live_prefix_preflight_only=True)
b.write_same(out,r)
```

This reproduced historical and published bytes exactly. The authentic solver invocation remains in the r1 `-resource.json`. After emitting the transform it rejected a 32-column port with owned exit 1. The failure manifest, wait4, plan and all sources stay in place, together with r2’s owned exit 0, data and preparation manifest. At `328a0d5ff08c06000792b53b05bf588dd3fe90f5`, all 17747 unique topic/workflow text blobs were checked for basename and SHA. Only the r1 failure manifest catalogs its path. The r2 preparation manifest catalogs its own sibling with the same SHA. The original driver writes this prefix and builds the live namespace from its in-memory transform.
