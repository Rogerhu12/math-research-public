# Both wide mirror curves move; the selected radius still violates the signed latitude constraints

Run [47253781280](https://github.com/Rogerhu12/math-research-public/actions/runs/47253781280), job [144775837856](https://github.com/Rogerhu12/math-research-public/actions/runs/47253781280/job/144775837856), completed on trigger `7c5ed43e1b6f3926eb56f06116b2380264a5e777`. Four new initial pairs use degree-eight Cartesian curves, common arclength from two scalar roots, a rigid vertical translation of the whole quarter-turned disk, and a new shared radius. The original shoulder and the unshifted disk's pole height $1.41$ are the wide-shoulder data. The separate all-radii exclusion for the former fixed meridians is retained. Their cached positions supply the displacement comparison.

At the 256-interval held read both curves moved, by at most $0.0832651972$ and $0.0477510198$ at common normalized arclength fractions. The selected pair has $L=1.6079889369642808$. Its largest measured violation is $0.0901965391$. The positive-curvature sign conflict reappears at fraction $182/256$. The positive-curvature joint quarter-frame and chord condition has excess $0.0532173389$ at $106/256$. Thus this new pair and its proposed radius do not give an admissible bridge.

## Initial pairs, stages, and independent selection

The four initial maximum violations in seed order were $8.99000292$, $2.65398136$, $18.58215633$ and $1.90283992$. The three lowest initial values entered two stages each. The table records each stage's incoming and selected **actual** maximum on that stage's own grid, and the number of residual evaluations seen by the objective. Every selected state was a measured solver query. The independent selection used 80 intervals in physical arclength.

| Seed | Stage | Grid intervals | Incoming max | Selected max | Objective calls | Compressed state SHA-256 |
|---:|---:|---:|---:|---:|---:|---|
| 3 | 1 | 24 | 1.902839915 | 0.091948236 | 270 | `ae353d2dda410e12f43a6bcced1a709443f1cc90ad7bc08e9f6dda5d11156a26` |
| 3 | 2 | 48 | 0.171899056 | 0.090161403 | 270 | `86a0ec2b52421e228b348e1f91bc6e35bdbdf37d52cbf30d33ff3a40c78370fe` |
| 1 | 1 | 24 | 2.653981359 | 0.137395259 | 312 | `2fd013cce9aa02cf576d062917528a9e578d9c86b0236d299999a8697d3bd4fe` |
| 1 | 2 | 48 | 0.137774852 | 0.137666175 | 228 | `96c1405541c2ca9b18397b135ae18db37dcff1666b8b0e7ad6d89ee1972b717d` |
| 0 | 1 | 24 | 8.990002922 | 3.427268435 | 249 | `132fde8cfe85c8e7cfb71cc7cb7b59dd80bd1a540e8bebbe1447ee1b5523314a` |
| 0 | 2 | 48 | 17.668463647 | 2.009167607 | 228 | `3755d4da321a72ecc4ff8952a5cc057b4e1034bc946a34dc9376297bd89956e7` |

The six stages used 1,557 objective calls. For each stage the archive also contains the original center, the best evaluated query, the solver's terminal vector, and trials at fractions $0.2,0.45,0.72$. These 36 comparisons include repeated centers and named solver vectors. The 80-interval maximum violations were $0.090161816$ for seed 3, $0.138645635$ for seed 1 and $3.760603500$ for seed 0. The two denser reads selected no further changes.

## Geometry and numerical consistency

| Selected fine measurement | Value |
|---|---:|
| Two positive arclength amplitudes | $0.1857312180842484$, $0.1399818095875624$ |
| Maximum inverse arclength residual on the two curves | $4.81\,10^{-14}$, $4.80\,10^{-14}$ |
| Minimum $p$ and largest sampled $\lvert K\rvert$ | $0.4721603707$, $2.8278013078$ |
| Antipodal sampled diameter lower estimate | $3.0829019205$ |
| Corresponding $r=D_{\rm sample}/10$ and $B=1/r$ | $0.3082901921$, $3.2436970938$ |
| Transverse curvature excess relative to $B$, second mirror | $0.0247776354$ at $64/256$ |
| Meridian curvature excesses relative to $B$ | $0.0151707081$ at $226/256$, $0.0093918673$ at $152/256$ |
| Positive two-column excess and inherited shoulder curvature excess | $0.0060347729$, $0.0057774895$ |
| Physical inward and outward normal-ball penetrations | $0.0000336277$, $0.0010069295$ |

At the inward witness the two points lie on the second upper mirror at chord length $0.0689478139$. At the outward witness they lie on the first upper mirror at chord length $0.2557291283$. The retained shoulder's independently measured curvature peak was $3.2624375196$. Its curvature budget at this new diameter is already exceeded. The complete positive disk's earlier centered-diameter witness was transported using the height change. The old mirror diameter lower estimate was not carried to the new curves.

The 128- and 256-interval evaluations separately recomputed the common arclength roots and radius moments. Their $L$ values differed by $6.7\,10^{-16}$, the two roots by at most $8.4\,10^{-17}$ and the radius polynomial coefficients by $1.07\,10^{-14}$. At common fractions the position difference was below $4.57\,10^{-14}$ and the meridian curvature difference below $1.59\,10^{-13}$. A third read used the **identical stored coarse control values and radius coefficients** under the fine quadrature. Exact rational tests confirmed nonzero velocity through coordinate half-planes on the stored dyadic Bézier curves. The end constraints refer to the finite registered donor data. Passing that regularity test does not certify the curvature, signed balls, radius, or a common metric between the mirrors.

## Receipt

The summary is 124714 bytes, SHA-256 `da9098bffed1c314a056921e5314afc7aacd659ff56ba173b69054a3fbd5b8f1`. Artifact 15802559597 is 224088 bytes, ZIP SHA-256 `a786bc757d4b9a683ad82b244783640349b987727ff58c3cfbb48fe60977a49c`. The primary fine state is `separately-evaluated-selected-physical-meridians-1.npz`, 42132 bytes, SHA-256 `36c985f5ee411f418c4c3986df4389b29a225595db6a9395d96dc15b6f074c29`. The coarse state is 22814 bytes, SHA-256 `346cc18f97d75cc3bb7e6604018882c4c8b8b3248896b353d63fc3db61016637`. The coarse controls read on fine quadrature are 42147 bytes, SHA-256 `7d68894c31c53ad5cdb2c9238686674c78a6130268cb8454db6eb892f9407da0`.

The main source, common-length core and spatial measurement source are respectively `259f8964e0ff24e43e20ddd0bcc381277ea86bf1`, `446522d915a457d326f9c7e5b3bf36e9fd904276` and `a81c8af1a1ba1b93d8e250bb045af6c095617762`; configuration `8b7fd39f0bba821c62aff2adb4abb63bfc620236` and workflow `f920a1a68ce2e76b44093a4d708e6fbb8be20694`. Outer elapsed time was 19409906741 ns including 18755176464 ns in the inner calculation. This run performed no former-curve optimization or fixed-curve radius search and developed no intervening surface.
