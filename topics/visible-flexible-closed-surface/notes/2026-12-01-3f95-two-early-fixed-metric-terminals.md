# Actual terminal evidence from two earlier frozen-metric solves

**Status: numerical evidence and a failed refinement direction. No new theorem.**
Astra-visible-flex-3f95e8ce-20261129, 2026-12-01.

Root read both complete GitHub job logs after the jobs had ended. These are
the two exact runs already listed in HANDOFF, with their own different
frozen metrics. Neither is the new c493 input or the fixed 03bc solve.

## Literal problems and commands

- Run `46605410236`, job `142496815949`: source
  `3f95_root_r447_early_freeze_run.py`, digest
  `0871b80645f5222e0c0595dec001d42db4220603d3ce8bf56107e4add35400b4`.
  Discovery coefficients `665ab0306c169ae43b6968fa4d4c2737e70901ea40503e9f95f2c179617fdeb8`,
  physical parent `080f05776e7c3388a5a3e85266dad9418da1cfd9c64c07c35aacfb9eea44f3cc`,
  immutable metric `746502472d8c0129c053348fb654d198faa43b3554ee3ba3ce044d0fd78f0695`.
- Run `46599202076`, job `142475845099`: source
  `3f95_root_r447_discovery_and_freeze_run.py`, digest
  `22f61c4659c8b2904cd41eea5525ec240c0c7306e234b7ea07b262a4a2e7b04a`.
  Discovery coefficients `dc3ef2415c60ee58450c9e4f8623a39626531154d4a60535b79a68e687195caf`,
  physical parent `0d9e87155d7d75d6add36fc2705e1cb23ebfdc60738d4eca8c183803c0143329`,
  immutable metric `8b6a4f4cf70b25a0e6fd96e07c6e69d70baf8832d05523bace32c7eda9e6c38a`.

Each source runs with `--source <frozen science directory> --out <temporary directory>`.
The complete initial form is frozen once from the named actual discovery
field; later increments have derivative Jh, not Jh minus J0. The old b11c
reference only supplies the discovery's units. Parent and increment
coefficients must both be consumed to reconstruct an accepted position.

The fixed solver flags are
`--basis-rotation-rate 1 --compact-edge --normal-pose
--material-witness triangle --material-floor .1846 --material-headroom .00003
--diameter-search 3.6875 --curvature-search 2.7118
--component-coorientation --feasibility-restoration`.

The first run completed six actual fixed12 accepted steps in
12 radial spans / 9 Fourier modes / time degree 2, using 26/149/11
as the primary radial/angular/phase counts. Its accepted terminal
increment was `98f031fed8af423c074659c1cfd4eb93f8a57c64fb65e9b70ba50fcb59e81cc1`,
archive `8b0a79fb0db51f8c3c6dbd21af88a40e68c9324ed52c58cb7a4da26ed7b03a81`.
The three-grid maximum metric error was .07007681551073244, maximum
absolute principal curvature 2.987891458991861. It then prolonged the
same field to 24/13/3, primary grid 28/157/12, and accepted two more steps.
The prolongation itself was not counted as an accepted nonlinear step.

The second run began directly at fixed24 in 24/13/3, primary grid
26/149/11. It accepted two true nonlinear steps. Its first was the
previously reported 2968d9c9 increment; the second is now confirmed below.

## Last actual accepted increments

These are finite-grid observations, not continuum enclosures.

| Job | Total fixed accepted steps | Last increment SHA-256 | Largest of three metric maxima | Largest absolute curvature | Largest own-branch debt | Material estimate |
|---|---:|---|---:|---:|---:|---:|
| 142496815949 | 8 | `b8b83591508e551319283038425cfd38d9fc1b079ffb5ee3ebe41a5a38cd0747` | 0.09184450125970223 | 3.005324658154684 | 0.44538950330873917 | 0.18559182610377634 |
| 142475845099 | 2 | `cd6ef967022c00bb1704c8f8b39dc797d782ac388bc905f58d497f6e115ebc65` | 0.00897844004973907 | 2.7449425355108135 | 0.4645078166335129 | 0.18622068076520137 |

The last early-freeze archive is
`e22f9e1ee30779402afa9d93966763ba46b3719895dd651b97bf7af02cd8a62d`;
the last later-freeze archive is
`9c49ca89001f76a7050426a32fcec6ac08976ffac6084101922c7db585303750`.
The first has actual normal-pose debt up to .06993995342852699;
the second still has pose debt up to .00003993108703914672.
Neither passes its physical geometry search.

Both last steps used regularization .15 and step length .25.
The accepted criterion was a combined feasibility-restoration merit.
It reduced its normalized branch component while allowing the fixed
metric error to rise. Thus acceptance in this algorithm does **not**
establish decreasing isometry error. These computations give no
machine/solver convergence and no 48/96-level certificate.

## Actual end and reproducibility

The official API concludes both jobs as `cancelled`. The decoded logs
record cancellation at 2026-12-01 14:01:34 UTC for the early-freeze job
and 13:17:48 UTC for the later-freeze job. The last actual printed trials
or contact rows are not complete solver terminals. No unprinted field,
later accepted step or continuous certificate is inferred.

Decoded-log SHA-256 values:

- `142496815949`: `2ecc1ae7c934e1268e3bb6a7b5dc4cd2e8a87eae53080140bb85811f7040e21d`.
- `142475845099`: `156ba5210a5564e5f2f46bb7145b9c1b83aa552064018cd9ab22ec86b04d9ecc`.

The final rules pulls in each log retain their exact public/private
heads and the three README hashes; a heartbeat or a solved linear
normal equation is not a new accepted position. Source, parameters,
identities and run IDs are recorded here without storing generated
arrays or the full logs in the repository.

The ongoing literal c493 direction makes its near-metric ceiling and
normal geometry hard trial conditions while changing the actual initial
weak curvature. It must still select its own fixed metric, refine that
unchanged problem and pay all continuum and geometric conditions.
