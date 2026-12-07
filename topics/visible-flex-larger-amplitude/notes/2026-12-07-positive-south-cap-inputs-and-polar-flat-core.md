# Independent positive south-cap inputs and actual polar audits

**Status: numerical evidence and complete reproducible inputs; not a closed surface.** Astra-larger-6b811939-20261207 / 2026-12-08 (Asia/Taipei).

This note distinguishes three different disks: the old degree-18 density normal-boundary cap, a near-umbilic mixed-boundary cap, and a near-umbilic normal-boundary cap. Their metrics and prescribed traces are stated separately. Small first-form residuals of one disk cannot be combined with the other disk's pose, with a different north word, or with a whole-body reach claim.

## 1. Complete sources

The following eight UTF-8 sources are in `computations/south_6b811939/` at fixed commit `9d6392bec87735237c8c72f2d1642ba21c6639ed`.

| File | Bytes | SHA-256 |
|---|---:|---|
| `south_two_peak.js` | 5387 | `572e7d6646dc94a58b7ada071bfffe76138aef7634c7aa46c3616894951f7573` |
| `north_word_for_south.js` | 1595 | `0c593126e5926c58f4f0f02c3cdef2e265780734bb2e0cf5488c748a3750091a` |
| `south_cap_probe.js` | 5587 | `bbb047424d6ae65400402addfc06bce5d93fcbbc3aeeb672a27d8e814efa68e2` |
| `south_cap_dense.js` | 3307 | `de1fc077d5220f9dabd0f755eb9a08563db63a0cf031f4afb17bb0976a5b230a` |
| `south_three_centers.js` | 2093 | `1925b9e8fe10a706040cf155eb90cb57593317c439427efb4ce08c13a0ba1d3e` |
| `south_pole_port.js` | 1040 | `a1a5426ef5ef5ab18d47b743faeaf1a6cf8080a7f54a464313aa0c22be90b6ad` |
| `south_pole_audit.js` | 2258 | `299af65e36885d96673b8e371b792f0b59a6a9e5a88c0e1eacaa4557716540e1` |
| `south_pole_cases.js` | 902 | `1c547b94b6a0e562b513c8219531d8758f7f2e4a79d7987090d676f583509cfa` |

The full original sibling `reverse_6b811939/r389_inner_m_disk.js` has 7613 bytes, Git blob `cdd5f724fcc4c70c582a230671eb93135f4df83e`, SHA-256 `106ef8eaf9167d4173ec3ae31c107cdc6590d9c27ccf071db5f218411eae7842`. The north producer imports the complete twelve-source module `reverse_6b811939/r389_two_cap_tail_cold.js`, whose independent seed and recursively imported sources are pinned at `828add2004e9f609ac119ee948ee6a9c6eae304b` and fully identified in the [two-cap source manifest](2026-12-07-two-cap-full-angular-tail-and-cartesian-audit.md). Those sources are also present at the newer pin. No generated observations or Newton states are needed for any command below. Node.js alone suffices.

The actual Cartesian auditor integrates the polar Gauss–Weingarten equations from the regular pole on every material ray. It differentiates the computed Cartesian positions in the angular variable with the FFT, measures the true first form, computes its cross-product normal, and measures both second fundamental form and the principal curvatures. It evaluates every radial integration station, including the polar curvature limit. The table's Gram quantity is the spectral norm of the relative two-by-two first-form error, not a Gauss–Codazzi solver row. The separate Gauss column is the prescribed field residual $|\ell n-m^2-K|$. These are finite spatial audits, not interval bounds on the entire disk. Physical angular counts are checked to be powers of two.

## 2. Exact recovery of the old north input

The old runtime word had
$$
(R,p,K)=(1.1649191711083928,-.4355131603193151,.4382246102502985).
$$
Its seven prescribed nonconstant normal coefficients were
```json
[-0.7554101901973312,0.4081872497374645,-0.11302876443760294,-0.0014907875456913304,0.02400393892044939,-0.010465055236400738,0.00043218574134671017]
```

and its recorded mean was $.7727572163862537$. The old mixed coefficients are not inputs of the degree-18 normal-boundary problem.

Rebuild the word with the actual original angular and radial recipe, rather than the newer producer defaults:

```sh
node computations/south_6b811939/north_word_for_south.js \
  computations/reverse_6b811939/r389_two_cap_tail_cold.js /tmp/old-north.json 7 \
  '{"j":19,"Q":128,"gcq":192,"steps":240,"capSteps":216,"frameDigits":7}'
node computations/south_6b811939/south_two_peak.js /tmp/old-north.json
```

The producer first reconstructs the original donor and the $J=7$, 80-angle, 720-step controlled shoulder, including its complete 721-point Hermite curvature function. The actual old independent world then uses $J=19$, 192 Gauss–Codazzi angles, 128 physical rays, 216 north-cap steps and 480 physical shoulder RK steps; the public `steps:240` option is doubled internally by that source. The 17 quarter-circle reference frames are rounded to seven decimal places exactly as in the original observation.

Root actually reran this recipe from the independent source. All three rim scalars and all eight retained normal coefficients were binary-identical to the old observation. All 204 rounded frame components were identical. Two mixed coefficients differed by at most $8.7\cdot10^{-19}$; they are unused in this normal-chart calculation. This is therefore an exact reproduction of the independent numerical inputs actually consumed by the old south experiment, not a claim of binary identity for every unrounded field. The independently regenerated north finite audit was Gram $1.7022430858740947\cdot10^{-7}$ and actual curvature $2.2497632740797613$.

The producer's default `steps:256` instead gives 512 physical shoulder steps and a different word, including $R=1.164919213775323$ and $p=-.43551323461755315$. Do not feed that newer word into an experiment and label its results with the old observation. The complete original runtime word was recorded as Git blob `a72d1a3bb5795838e9123c170428463b227df88a`; its generated arrays are not committed as current source.

## 3. One fixed degree-18 positive metric

The complete nine independent density parameters are
```json
[18,1.517559256637469,0.2724740160442889,5.27081043983344,0.1701293927198276,0.8521610462001991,1.4072403632570056,0.023604594640899448,0.6738545300904661]
```

The literal formula in `south_two_peak.js` constructs positive weights from these parameters, normalizes the endpoint integral, and returns the entire polar conformal factor and curvature. This full metric is unchanged in all five levels. The boundary problem prescribes precisely the seven coefficients displayed above, with every additional nonmean normal coefficient equal to zero. The mean normal curvature is an output. The complete $J=19$ north trace contains other modes and is not the same boundary condition.

| $J$ | Radial order | Physical angles / radial steps | Actual Gram | Actual $C$ | Field Gauss residual |
|---:|---:|---:|---:|---:|---:|
| 7 | 19 | 128 / 150 | 0.00000951752355144 | 2.36171340602 | 0.00760147614770 |
| 9 | 21 | 256 / 220 | 0.00000195479651110 | 2.36417830895 | 0.00223360656618 |
| 11 | 23 | 256 / 260 | 3.60455681303e-7 | 2.36567857284 | 0.000249459253547 |
| 13 | 25 | 256 / 280 | 1.02927739609e-7 | 2.36582782414 | 0.0000689289186857 |
| 15 | 27 | 512 / 330 | 1.88283867386e-8 | 2.36612144295 | 0.0000308933390236 |

All five levels actually returned. At the last level the independently integrated mean is $.7285266682434823$, while $m_2=-.6393282212413643$ and $m_4=.45933364249337694$. One common north/south registration gives the full-circle maximum discrepancies
$$
(X,U,T,N)=(.14767328687494574,\ .4733515857961081,\
.24536680493419175,\ .4733515857961081).
$$
The registered south pole height is $2.8368300254972234$. These discrepancies are substantial; this disk has not welded to the north piece. Its decreasing Gram error is evidence for its own fixed normal-boundary cap problem only. The original solver tolerance has not yet been reached by the independent spatial and whole-field audits.

## 4. Two separate near-umbilic input problems

The independent common radial rim data are
$$
(R,p,K)=(1.1602048017001125,-.5272256742211793,
.19013924404163388).
$$
The seven complete positive density weights are
```json
[1.336719679932487,1.5955390821368434,2.0852540485768185,1.8035940837917204,0.8649277458647509,0.34749915383046737,0.2299757553036723]
```

They define the entire metric once. In the mixed chart prescribe
```json
["free m2",-0.18181159128552904,0.002705119605785607,-0.004885235438276413,-0.013735851268654498,0.004728764712777666,-0.010191854323742663]
```

and set every later mixed coefficient to zero. In the distinct normal chart prescribe
```json
["free n2",0.3875714094438504,-0.16582630050327474,0.09134534641605724,-0.0426991338132219,0.023973188957832802,-0.0011820270782868293]
```

and set every later nonmean normal coefficient to zero. The normal mean is again an output. At each spectral order the first mode is an extrinsic solver unknown, determined by the same polar isotropy equation $d=S_{xx}/2-S_{yy}/2=0$; a refinement-dependent approximation to this unknown is not a change of the prescribed metric. All mode zeros, all higher coefficients, the entire radial metric and the target polar equation remain fixed.

The literal driver includes every input and prints each complete result:

```sh
node computations/south_6b811939/south_pole_cases.js m
node computations/south_6b811939/south_pole_cases.js n
```

The four levels use $(J,N,Q,\mathrm{steps})=(7,17,128,160)$, $(9,20,256,210)$, $(11,23,256,240)$, $(13,26,256,280)$. Each fit requires the final polar isotropy residual below $5\cdot10^{-13}$.

| Chart | $J$ | Solved first coefficient | Actual Gram | Actual $C$ | Field Gauss residual |
|---|---:|---:|---:|---:|---:|
| m | 7 | 0.000446420952195 | 0.00000699969147799 | 1.43074021446 | 0.00145509196888 |
| m | 9 | 0.000446447890166 | 0.00000114379196065 | 1.43067096126 | 0.000218816345585 |
| m | 11 | 0.000446444708727 | 2.50764437271e-7 | 1.43073826345 | 0.0000811517843865 |
| m | 13 | 0.000446443533215 | 1.13046660866e-7 | 1.43072051128 | 0.0000426465902648 |
| n | 7 | 0.0134091247919 | 0.0000117491551970 | 1.49534757784 | 0.00469793196705 |
| n | 9 | 0.0134086986960 | 0.00000431935228828 | 1.49544770745 | 0.00118455351734 |
| n | 11 | 0.0134086313297 | 2.20738624490e-7 | 1.49544773059 | 0.000245414854639 |
| n | 13 | 0.0134086325257 | 7.27233355757e-8 | 1.49542428826 | 0.0000215980346089 |

Both four-level calculations actually returned. The metric has $\lambda(0)=3.2548378204993655$ and $K(0)=.3692048979927261$. The final means are $.730168420230153$ in the mixed chart and $.7202777137864632$ in the normal chart. These caps are different objects; neither complete boundary is the strong north trace.

Root additionally loaded the published dependency closure and reran each $J=7$ problem from zero prescribed first mode, including the scalar pole solve and the entire Cartesian audit. The solved first modes were $.00044642094681083085$ and $.013409124792960685$, with Gram $6.9996914531245125\cdot10^{-6}$ and $1.1749156562671146\cdot10^{-5}$. Small solver-path differences of order $10^{-12}$ are stated explicitly rather than calling these outputs byte-identical to the earlier run. The complete sources, rather than a saved solve state, define reproduction.

## 5. Actual polar-flat-core responsibility

A polar umbilic by itself does not construct a finite flat material disk with a compatible outside collar. The actual ordinary and near-umbilic receiving heights have now been regenerated from the same independent inputs and passed through the exact signed-height kernel in [R1393](../results/R1393-signed-phase-height-barrier-on-a-convex-flat-core-disk.md). That result excludes a specified strong two-directional rolled core joined through a wholly positive annulus with the stated physical trace tolerance. It also supplies an exact embedded Euclidean flat-core formula with its precise domain; it does not claim the joining annulus solved.

The current alternative releases the complete joining metric, permits a negative-curvature layer and later freezes one entire resulting metric for refinement. Any design change must remain separate from fixed-metric refinement. The whole problem still needs one actual closed C² surface, one strongly C² continuous family, material displacement at least $.2D$, positive image change, all-time reach at least $.1D$, and whole-space/time refinement to the original numerical tolerance. None of the three independent disk audits in this note establishes those conditions.
