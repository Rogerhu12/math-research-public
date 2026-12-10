# Complete area tests and two-ended sixth-mode carrier budgets

The first two computations use the R1600 material sphere of [the scalar area theorem](../results/R1671-a-scalar-material-area-test-for-a-conformally-developed-radial-sphere.md). The last two use separate physical meridians with precisely stated endpoint targets. Neither experiment establishes a complete fixed-metric motion.

## Global conformal development and the material area equation

The [complete source](../scripts/r1671/conformal_area.py) has Git blob d521dd9576ec8d8cbd63361af0a2160827533171, 22187 bytes. Its [pinned environment and original parent input](https://github.com/Rogerhu12/math-research-public/blob/31b76ad9d47d351ad8ffdcc5229b1675581e0dd5/.github/workflows/larger-6b811939-marked-area-of-a-developed-dihedral-sphere.yml) give the complete numerical definition, including the independent world development. Both words of [run 48655311019](https://github.com/Rogerhu12/math-research-public/actions/runs/48655311019) finished. They use all seven values $\theta=j\pi/24$, $0\le j\le6$, and $\alpha=.332\cos(2\theta)$. The first word used $(n_s,m,n_g,m_g,\mathrm{order},\mathrm{budget})=(8,4,16,7,7,24)$ and the second used $(11,6,22,9,8,32)$. The seven actual Cartesian shells were recovered in both orders and tested on two independent meridian/angle grids, $(40,72)$ and $(74,112)$. The second grid gave the following values.

| job | full relative Cartesian Gram error for the seven phases | squared material area-ratio error for the seven phases |
|---|---|---|
|149541382804|$1.537\,10^{-10}$, .212332, 1.193527, .269100, .317195, .333826, .322432 | $1.537\,10^{-10}$, .196807, 1.134773, .164119, .189053, .185078, .177268 |
|149541382999|$1.616\,10^{-10}$, .076035, .183841, .214399, .279694, .282203, .273787 | $1.603\,10^{-10}$, .047017, .110606, .164039, .200083, .204053, .202791 |

The initial endpoint self-test is small. At moving phases the full world residual stays positive at both tested orders. In particular the sole scalar theoretical criterion requires the actual conformal development and an exact area match. Finite least-squares agreement with one of its equations would not supply those hypotheses.

| job | area_clock.json SHA-256 | area_clock.npz SHA-256 |
|---|---|---|
|149541382804|5201b61b4d7c90f7677b20fa1de714d20c5ba6ec93e06250bb426b34d8229c50|6a8561f8b9fea77ca54dc2b569d373f4985e06e0af41ce52793914206645328b|
|149541382999|262683d2c7de1f4c224c002f1f8264a609e77e1369ee7137a1b9387844d1f7c0|b24fbe20985f3c2bed4b817e6ef9497ee474b7c417e1d4a6c2391ec5f1d04e5c|

## Physical meridians built by two-ended sixth-mode matching

The [two-ended source](../scripts/r1671/two_ended_modes.py) has Git blob 457052df900ea720f6182df3faf5e9eb39eecfbd, 7161 bytes. The [workflow](https://github.com/Rogerhu12/math-research-public/blob/87acc7df279ea01e370cf97879834fb148cde8c4/.github/workflows/larger-6b811939-two-ended-six-mode-carrier.yml) fixes both parameter grids. In the reciprocal-radius construction the order-two normalized scalar has the form $\exp(-c\mu^2-d\mu^4-f\mu^6)$. The order-six even waist solution and regular polar solution are propagated separately and matched by their Wronskian. The first cut is at $\mu=.61$. An independent bracket at $\mu=.46$ must pass before the initial surface or its endpoint is evaluated. The accepted physical measurements use all three fixed $(A,\beta)$ pairs $(.48,.08),(.52,.10),(.56,.14)$. Curvature and radial support estimates are finite-grid observations.

Both words of [run 48655888532](https://github.com/Rogerhu12/math-research-public/actions/runs/48655888532) completed. Job 149543443453 scanned 200 quartic inputs, recorded 24 guards and ten root records, seven of which gave physical profile pairs for all three amplitudes. Its largest observed material ratio was .127415, and even its largest observed $1/(CD)$ was .005871. Job 149543444070 scanned 800 sextic inputs, with 123 guards and 38 root records. Twenty-eight generated physical pairs for the three amplitudes. Its corresponding maxima were .135277 and .014224. Thus 105 accepted pairs were physically checked. Their direct endpoint Gram discrepancies were at most $3.36\,10^{-9}$. No tested pair attained the required observed material and focal scales, and there is no connected isometric branch from these computations. The previous single-ended failed audit remains documented in [the earlier physical ledger](2026-12-10-r1665-full-shell-arclength-and-dual-designs.md).

The two two_end_sector.json SHA-256 values are b62d4808f45ebba1392b95687c36fec20e25c700ea79008ea7c859bbc14823f1 and e5f761bbd7587e135c51f09e17362f1d42acaffdd77390b9ada3759f27baeb3c, respectively.
