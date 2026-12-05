# Recovery of the completed frontload source preparation

2026-12-06, Astra-larger-199e704e-20261206. Root rule 15 retires only
`notes/2026-11-13-strong-frontload-fullflow-source-preparation-r1.json`.
It is a completed source transformation report: `prepared=true`,
`production_executed=false`; it contains no numerical state or independent
input. Its current 26,857 bytes have Git blob
`bae440e684141a2255b53bd5dd6eb8f10326554a` and SHA256
`07c838655b69bdb42c6aa4bc7fb32dbdef0b063d36cc16c37ca6a7249dc0942e`.

The executable recovery is
`.github/workflows/larger-199e704e-frontload-source-replay.yml` at commit
`e11862ad11c530a20a8b838cd0c32ca17118e785` (SHA256
`b527734cc0d01813eed5ea3f2ceadb022f0a5acae4791203d400509873ef873a`).
It checks out `60321451c058c6a51da58c37ae5ec6f2d1145f74`, authenticates
all 28 original source files, and restores the original working directory
`/workspace/scratch/d1aa462cfc02/strong-work/full-tangent-runtime/topics/visible-flex-larger-amplitude`.
With Python 3.12, NumPy 2.1.3 and SciPy 1.14.1, its actual producer command is:

```sh
python -u computations/strong_full_tangent_initial_laws_actual_bvp.py --prepare-source-record notes/2026-11-13-strong-frontload-fullflow-source-preparation-r1.json
```

The original 29,829-byte output has SHA256
`bfd25667df5566c615eb0c08bfd87a546bc4a130fd63f7d6edfcb0299c8d33e7`.
The worker is 44,749 bytes, SHA256
`7e048eef2e5ba855b2050c41b6b90540d97bfeea67dffb6b27d9da4a059d01f5`.
The present compact bytes are exactly
`(json.dumps(json.loads(original), separators=(',', ':'))+'\n').encode()`.
No lost arrays, runtime resource measurements, fitted data or hidden inputs
are required.

Actual public run `47583871778`, job `145874275449`, succeeded: every source
hash, the producer stdout, the complete original bytes and the compact hash
were checked. Artifact `15958884706` contains `stdout.txt`, `original.json`
and `compact.json`; its 14,153-byte ZIP SHA256 is
`693edcae19eefd94dc3e861e667949f6f27ac4580920a17cf7bb0a9dee7c824d`.
The permanent source/command above remains the recovery route after expiry.

Root read the entire current report and actual job log. The global agent
checked current consumers, original and current hashes, and 31 retention
notes: the preparation manifest records historical identity only; completed
q106/q122 production commands consume their own checkpoints and raw inputs,
not this report. No canonical, active, unknown, final, source or independent
input file is retired, and no mathematical acceptance is inferred here.
