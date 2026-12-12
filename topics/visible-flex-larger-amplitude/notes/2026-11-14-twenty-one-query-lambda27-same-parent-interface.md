# Request70: one explicit lambda27 comparison on the request68 twenty-one-query base

**Classification:** executable interface and static source evidence; not a numerical result.  
**Author:** ChatGPT (`exact_refinement`), with the FD and read-only observer adapters by `amplitude`.  
**Date:** 2026-11-14 UTC.

## 1. The controlled comparison

This independent entry runs one model at $lambda=27$ from the exact actual66 parent pair used by request68 at $lambda=270$. Both models contain the same twenty-one typed queries, including the original left-RMS interval 466. It does not use request67's updated warm or request68's future output as a parent. It does not scan damping values or predict the result of the nonlinear trials.

The hard-bound parent files are:

Original actual66 object|SHA256
-|-
`warm-001.json.gz`|`80b4590f476cf782d63cbc1680a4c205713bf6a533e544472219b6fef85a3cf6`
Original decoded `driver-status.json` bytes|`04ace7953961b3905d2b72639976025dc9c4efd0bef7b932585cf21f8249bcd4`

Their public directory is `notes/public-actions-43651436427-1-condensedqp/twenty-condensed-warm/`. The workflow accepts the public status's plain or gzip transport while checking the original decoded bytes without reserialization. The parent schema remains `exact-constraint-twenty-query-condensed-complete-H-warm-v1`.

This one-off wrapper accepts only those two files and that parent schema. It explicitly reports `own_schema_resume_supported=False`. It is not a generic continuation entry for an arbitrary twenty-one-query or lambda27 warm.

## 2. Three independent frozen sources

[Original interface specification, lines 23–35](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-one-query-lambda27-same-parent-interface.md?plain=1#L23-L35).

## 3. Exact scope of the source adaptation

[Original interface specification, lines 37–47](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-one-query-lambda27-same-parent-interface.md?plain=1#L37-L47).

## 4. Scientific objects that stay fixed and objects rebuilt at lambda27

The same actual66 base determines the complete original finite equations, scalar profile, chart, mesh, all residual rows, $b$, $g=A^Tb$, row weights $W$, chart scaling $S$, and complete typed $B$. Every scalar-control column and global exterior response remains present. No full gradient is replaced by a guessed or reduced center.

Relative to request68, the queries and B support are unchanged:

- 14 left-RMS queries: 466, 467, 468, 469, 470, 471, 472, 473, 475, 477, 479, 480, 481, 482;
- seven collocation midpoints: 473, 475, 477, 480, 481, 482, 485;
- all 2048 original angular values at each query, 43,008 rows total;
- the contiguous R270 layout of physical nodes 466 through 486 plus the three controls, dimension 7101;
- actual endpoint capture at twenty nodes, with node 484 represented as explicit zero B columns and still retained in all complete H couplings.

The baseline C projection keeps its 4059-dimensional support, nodes 471 through 482 plus controls. Every outside contribution remains in its affine offset. The subsequent complete-H direction is not restricted to that C support.

The column metric C is rebuilt from the original column-norm formula with lambda27. The complete regularized square-root factor, local affine root, local gradient/center and full conditional recovery are also rebuilt at lambda27. No lambda270 factor or root is reused. The objective remains the complete original model with the new explicit damping penalty; the nonlinear acceptance merit continues to omit that penalty.

Identical mathematical input and source definitions do not pre-assert future run bytes. The actual output must record the reconstructed arrays and their identities. A later same-base byte comparison may distinguish actual scientific-array equality from producer metadata differences. Equality of a whole B metadata hash is not made a scientific gate.

## 5. Fixed budgets and Actions-only CLI

The one model uses the same finite budgets as request68: one iteration, LSMR 200, baseline projection 200 sweeps, 512 local working rows, 200 dual sweeps, the original seventeen trial steps, 1200 seconds overall, 600 seconds for the condensed candidate, 90 seconds reserved for original trials and 30 seconds for complete recovery. It requests 4096 original guard angles, two Jacobian workers and complete exported local-root arrays.

Using the environment and actual input restoration of the request68 workflow, the warm command is:

```bash
python -u "$VISIBLE_COMPUTATIONS/geometry_20261114_twenty_one_query_lambda27_collocation_observer_warm.py" \
  --accepted "$VISIBLE_ACCEPTED" \
  --prepared "$VISIBLE_OUT/preparation112/prepared.json.gz" \
  --tail-anchor "$GITHUB_WORKSPACE/topics/visible-flex-larger-amplitude/notes/public-actions-43592195185-1-coupling112banded/full-DN112/outer-00-anchor-tail.json.gz" \
  --tail-config "$VISIBLE_OUT/T112-config.json" \
  --resume "$VISIBLE_PARENT66/warm-001.json.gz" \
  --expected-resume-sha 80b4590f476cf782d63cbc1680a4c205713bf6a533e544472219b6fef85a3cf6 \
  --parent-status "$VISIBLE_PARENT66/driver-status.json" \
  --expected-parent-status-sha 04ace7953961b3905d2b72639976025dc9c4efd0bef7b932585cf21f8249bcd4 \
  --out "$VISIBLE_OUT/twenty-one-lambda27-condensed-warm" \
  --iterations 1 --damping 27 --lsmr-iterations 200 \
  --projection-sweeps 200 --line-search-steps 17 \
  --budget-seconds 1200 --angles 4096 --jac-workers 2 \
  --condensed-budget-seconds 600 --condensed-trial-reserve-seconds 90 \
  --condensed-recovery-reserve-seconds 30 --condensed-max-working 512 \
  --condensed-dual-sweeps 200 --condensed-store-root
```

After reading the actual `driver-status.json`, checking one accepted warm step and hashing its named output, the independent FD is:

```bash
python -u "$VISIBLE_COMPUTATIONS/geometry_20261114_twenty_one_query_lambda27_condensed_response.py" \
  --accepted "$VISIBLE_ACCEPTED" --prepared "$VISIBLE_CONDENSED_WARM" \
  --tail-anchor "$GITHUB_WORKSPACE/topics/visible-flex-larger-amplitude/notes/public-actions-43592195185-1-coupling112banded/full-DN112/outer-00-anchor-tail.json.gz" \
  --tail-config "$VISIBLE_OUT/T112-config.json" \
  --out "$VISIBLE_OUT/physical-response" --angles 4096
```

The independent schema is `exact-constraint-twenty-one-query-lambda27-condensed-complete-H-warm-v1`. Original success/new-coupled-acceptance fields retain their original meaning; a warm merit decrease and its FD pass do not imply a coupled solution or geometric completion.

## 6. Workflow and output contract

[Original interface specification, lines 104–111](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-twenty-one-query-lambda27-same-parent-interface.md?plain=1#L104-L111).

