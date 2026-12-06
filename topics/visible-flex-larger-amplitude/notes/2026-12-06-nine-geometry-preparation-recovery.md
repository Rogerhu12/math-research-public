# Recovery of the completed M32 nine-control source preparation

2026-12-06, Astra-larger-199e704e-20261206. This retires only
`notes/2026-11-13-strong-current-m32-nine-geometry-interface-r1-preparation.json`:
25,722 bytes, Git blob `50c9a323cac1853eb7adaa04b6cf7f18f80d5505`, SHA256
`fc9d5634e6ea5add5da920dca81178b31da11622b77d17d5028dd106de954e21`.
It records 18 completed source/API checks, zero generated geometry fields,
zero fabricated accepted inputs, and zero new ODE/Node/Jacobian calls.

Permanent recovery is `.github/workflows/larger-199e704e-nine-geometry-source-replay.yml`
at commit `1f69c340b7` (full workflow SHA256
`cc1d7f19ce594e0692c455630450228bf00a94f5965f0eebbf4ce9e9a28055e4`).
It uses commit `60321451c058c6a51da58c37ae5ec6f2d1145f74`, Python 3.12,
NumPy 2.1.3 and SciPy 1.14.1. It restores the 21 unique sources at their
original paths, authenticating both the 16 direct and 8 overlapping physical
source hashes. In `/workspace/scratch/d1aa462cfc02/geometry-work` run:

```sh
python -u computations/root_geometry_anchor_current_interface_prepare.py --out current-m32-nine-interface-r1/preparation.json --response-source /workspace/scratch/d1aa462cfc02/strong-work/full-tangent-runtime/topics/visible-flex-larger-amplitude/computations/strong_actual_fixed_control_response.py
```

The retained `-resource.json` confirms this exact command and successful
wait4 completion. All 18 checks and all non-resource fields must agree.
Keep the fresh result as `new-measurement.json`; only to reconstruct the
historical archive set `seconds=1.2374937099957606` and `peak_rss_kib=63344`,
then encode `json.dumps(record,indent=2)+'\n'`. Those two original observations
are preserved data, not predictions or claims about the replay's resource use.
The original resource wrapper, manifest, sources, and later q126 complete
19-field calculation, proof, plans and independent inputs are retained.

Actual public run `47585390685`, job `145879106593`, checked every source,
all gates and byte-identical reconstructed archive. Its new internal
observations were `seconds=0.26635312999999883`, `peak_rss_kib=86108`.
Artifact `15959992744` contains fresh and archived records separately, stdout
and checks. Its 15,056-byte ZIP SHA256 is
`457653e855a2360be536ca0df853a01ac777b1cd733423346a50adee6fe618ed`.
The executable recovery does not depend on retention of that artifact.

Root read the whole original and the actual execution. Consumer checking
covered 17,539 native text objects plus 142 previously missing complete UTF-8
source files at `5605d4d2686ad6e85574c5dc19cbff0c790eedda`, and 31 retention
notes. The original manifest inventories the report and the resource entry
names its producer output; neither makes it an independent numerical input.
The later 19-field computation uses its own real inputs and plan. No active,
unknown, canonical, final, source or independent-input object is removed.
