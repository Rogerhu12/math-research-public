# Two completed R48 intermediate domain reports

The two historical files have the topic-relative pathname `notes/2026-11-12-tail-outer-cell{cell}-candidate-domain-r1.json`. Immutable recovery snapshot for both reports, their commands, source and original inputs is `60321451c058c6a51da58c37ae5ec6f2d1145f74`.

|cell|bytes|Git blob|SHA-256|formal domain session|
|---:|---:|---|---|---:|
|0|36699|bf1f652b603a848553d34fec4bac3fceb732395a|8f01d8de0bbc82ccb1b604c694f1b52e2eaaa512d022de8799ae3276e20963f9|28207|
|11|36883|c4cfc451e11fdf9cf71f448135214cd101876922|050ba1222b7ba65fb908d1ca41cb4e20849efd455b9b041539dec1de979c0b30|57646|

The unchanged sibling `-resource.json` files give both exact argument arrays and wait4 exit code 0. Cell 0 had 2165 panels and failed the three domain tests. Cell 11 had 5545 panels and passed all three. Both stopped before evaluating the full mean derivative and Darboux defect. R60 (cell 11) and R66 (cell 0) give the later completed analyses. The later producer `computations/tail_outer_candidate_defect.py` checks and extends the original domain program and recomputes the bounds directly. Neither intermediate JSON is an input. Retain the results, source, resources, and original execution manifests `notes/2026-11-12-tail-outer-cell0-stream-domain-executed-manifest.json` and `notes/2026-11-12-tail-outer-cell11-candidate-executed-manifest.json`.

For exact old bytes use `git show REV:topics/visible-flex-larger-amplitude/PATH` with the snapshot and path above. To recompute the mathematical output, check out the snapshot separately, change to the topic directory, and run `python -c 'import json,subprocess,sys; subprocess.run(json.load(open(sys.argv[1]))["command"],check=True)' RESOURCE` with the respective resource path. Elapsed time and peak RSS are measured anew. Each report records 13 exact input hashes, covering its manifest, all nine compressed segments, port, frozen response and ready input, and six exact source hashes. All 38 SHA-256 comparisons were repeated on the actual Git blob bytes at the one recovery snapshot.
