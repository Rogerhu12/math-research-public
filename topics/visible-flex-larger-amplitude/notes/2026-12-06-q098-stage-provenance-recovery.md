# Recovery of the q098 startup provenance

Retired file `notes/2026-11-13-strong-q098-m28-newjac-actual-r1-tail-response_exact-stage-adapter.json` is the completed client provenance for startup of the subsequently accepted q098 M28 run. Commit `60321451c058c6a51da58c37ae5ec6f2d1145f74` preserves the identical 14,849 bytes, blob `a58a3417a45ad65cdec3d1269a30b9febd20af5b`, SHA256 `f0016755a6070a76903eac32c156456abd4a3f8a9af21e5a3c15fca21578365f`.

The independent input is `actual_tail.ready` of the historical `notes/2026-11-13-strong-q098-m28-newjac-actual-r1.json.gz` (72,496 bytes, blob `6597178c1543390bc148ffe28786467b959946cb`, SHA256 `88175797998edbbe6d7ed18065fb8786cc58cec5e255b0efb95da9d08c728699`). All fields agree with the separately archived `notes/2026-11-13-strong-q098-accepted-ready-extracted.json` (82,938 bytes, SHA256 `80c71d05a98c8d7b061020a3573e59bdd0afdfaa4bca2379cebee537554eff0b`). Keep the final accepted output, its recovery manifest, raw/full-J evidence, resources and original client/worker sources.

Restore the original 82,938-byte ready input before the recipe below or any future calculation that consumes that path. The independent response remains available at commit 8ef38046e8b04adc6da1093c0730e1fc8747c2c9. Starting at repository root, run

```sh
git fetch --filter=blob:none origin 8ef38046e8b04adc6da1093c0730e1fc8747c2c9
python3 topics/visible-flex-larger-amplitude/scripts/restore_f225_ready.py \\
  --repo . \\
  --manifest topics/visible-flex-larger-amplitude/notes/2026-12-10-q098-ready-recovery.json \\
  --dest .
```

The shared extraction tool recognizes this exact q098 primary in addition to the independent f225 family. Historical startup provenance, accepted geometry evidence and future scientific use retain their original scope. The 2026-12-10 administrative run 48473099488, job 148901955380, confirmed exact Git and SHA-256 identity of this serialization; no scientific solver was run.

Rebuild using the nine historical computation sources. These are the six named in `strong_exact_stage_tail_client.py` under `names`, and its templates `strong_exact_raw_tail_client.py`, `tail_frozen_client.py` and `tail_resumable_client.py`. The following Python replays the producer's original statements after its actual worker handshake:

```python
import ast, json, runpy, types
from pathlib import Path
p = Path('computations/strong_exact_stage_tail_client.py').resolve()
env = runpy.run_path(str(p))
init = next(n for n in ast.walk(ast.parse(p.read_text())) if isinstance(n, ast.FunctionDef) and n.name == '__init__')
assert ast.unparse(init.body[0]) == 'super().__init__(*args, **kwargs)'
ready = json.loads(Path('notes/2026-11-13-strong-q098-accepted-ready-extracted.json').read_bytes())
env['self'] = types.SimpleNamespace(ready=ready, sources={}, record_prefix=Path('restored'))
exec(compile(ast.Module(body=init.body[1:], type_ignores=[]), str(p), 'exec'), env)
```

This checked the original source and backend assertions, reproduced the output without substitutions, and used the saved true startup state. At `7a000d78a009abcbbf8f76eab19e991ce4fdc237`, all 17,776 unique topic/workflow text blobs were checked. The accepted-recovery manifest alone catalogs the exact path or whole digest. The generic client emits the file. The accepted archive, failure archive and retry tools can copy or fingerprint a report for their own original manifests. Subsequent numerical continuation consumes the actual frame, response and ready inputs.
