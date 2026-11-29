# Proposed single public run for both actual R343 sleeve certificates

The root will activate one public job after reviewing this proposal. The two consumers use the same single native reconstruction. All numerical files are confined to the runner temporary directory. The native recorder checks the original full R334 terminal trace, the full 227008784-byte native stream, and the literal two-knot physical jets. If the ZIP's packaging differs it reports the actual file SHA separately. A different physical solver result fails before either certificate. This first attempt uses the runtime pinned in the past successful R262 replay, whose equality with the physical host used for R343 is presently unverified. There are no private source, credential or prior-data inputs.

The driver is `scripts/3f95_strong_long_negative_ci.py`, SHA-256 `f499b4a83af877346a44cc6114397ce51fc110ecdb2fe4d0ac111463d44e1fef`. Its direct recorder is `scripts/3f95_strong_long_negative_standalone.py`, SHA-256 `0a0396988856528101a6704468ff7547bce8dff6b1208a7b1459132f899fed35`. The Gram consumer is the original R343 pilot source `c4aa90f57ac89fc11df3a157f368a3b49ac6e1f36efcd88d0ff9143c26638888`. The new geometry consumer currently has SHA-256 `0783f0f1e1c13a5b6a12a56eebea7ffa202658f0110f8744f85732d489f542b5` and runs sequentially after Gram. Both print their actual source hashes. A failed independent observer allows the other observer to finish before the job returns nonzero. The root records the run and appropriate conclusions after it returns.

If installed as `.github/workflows/3f95-visible-flex-r343.yml`, the following body triggers only on the dedicated request path or an explicit manual dispatch.

```yaml
name: 3f95 full Gram and whole-circle geometry of the actual new R343 sleeve
on:
  push:
    branches: [main]
    paths:
      - topics/visible-flexible-closed-surface/ci-requests/3f95-r343-sleeve.json
  workflow_dispatch:
permissions:
  contents: read
concurrency:
  group: 3f95-visible-flex-r343
  cancel-in-progress: false
jobs:
  sleeve:
    if: github.repository == 'Rogerhu12/math-research-public'
    runs-on: ubuntu-latest
    timeout-minutes: 180
    env:
      OPENBLAS_NUM_THREADS: "1"
      OMP_NUM_THREADS: "1"
      MKL_NUM_THREADS: "1"
      NUMEXPR_NUM_THREADS: "1"
    steps:
      - name: Freeze original topic code from the triggering commit
        shell: bash
        run: |
          set -euo pipefail
          topic=topics/visible-flexible-closed-surface
          git clone --filter=blob:none --no-checkout --single-branch --branch main "https://github.com/$GITHUB_REPOSITORY.git" "$GITHUB_WORKSPACE"
          mkdir "$RUNNER_TEMP/r343-frozen"
          git archive "$GITHUB_SHA" "$topic/scripts" "$topic/ci-requests/3f95-r343-sleeve.json" | tar -xC "$RUNNER_TEMP/r343-frozen"
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12.16"
      - name: Install pinned numerical runtime
        run: python -m pip install numpy==2.3.5 scipy==1.17.0 mpmath==1.3.0
      - name: Reconstruct once, check both consumers, report short results
        run: python -u "$RUNNER_TEMP/r343-frozen/topics/visible-flexible-closed-surface/scripts/3f95_strong_long_negative_ci.py"
```

The proposed sole request at `topics/visible-flexible-closed-surface/ci-requests/3f95-r343-sleeve.json` is:

```json
{
  "scope": "One independent R343 actual long sleeve. One 6144 native initialization and one 512-span reconstruction for both directed consumers.",
  "revision": 1,
  "driver": "3f95_strong_long_negative_ci.py",
  "runtime": {
    "python": "3.12.16",
    "numpy": "2.3.5",
    "scipy": "1.17.0",
    "mpmath": "1.3.0",
    "threads": 1
  },
  "physical": {
    "fullSpectrumSHA256": "03d71995f95903cffdb55feb00fc7301555226466895417ad9c3ed788648c6cc",
    "quarticInitialTraceSHA256": "a12c05c108febef29fae707f90acaa3814424bb01742d892648a5aac654b632d",
    "registeredEndpointNPZ": "ca48686ce49473de177a853ec44e992098760cad1cf74d9c203542c3dc2ee7a0",
    "packaging": "Report the actual endpoint NPZ hash. Accept the mathematical jets only if its two radial rows agree byte-for-byte with the hash-verified full stream."
  },
  "consumers": [
    {
      "scope": "continuous Gram",
      "angularCells": 16384,
      "radialSpans": 512,
      "tangentPanels": 4096
    },
    {
      "scope": "continuous sleeve geometry",
      "angularCells": 8192,
      "radialSpans": 512,
      "positionPanels": 8192,
      "curvatureWall": 8.84
    }
  ],
  "outputs": "Runner temporary files only. Short scalar results, source and receipt SHA-256 in the run log. No data or Actions artifacts are uploaded.",
  "standaloneClosedReachClaim": false
}
```
