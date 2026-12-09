# Exact ranks and central values of the five remaining ordinary comparison curves

Let $E_d:y^2=x^3+d$. For all five coefficients in the table below the rational rank is zero, the global root number is $+1$ and the primitive central value is strictly positive. These are the five previously unresolved curves needed for the good-five local comparison and the symmetric ternary projection. They were computed on their original equations, with no transfer of a numerical period from another model.

| $d$ | Conductor | Cremona label | Descent | Torsion order | Terms | Outward bounds for $L(E_d,1)$ |
|---:|---:|---|---|---:|---:|---|
| $-160$ | 43200 | 43200gm1 | $[0,0]$ | 1 | 1664 | $[1.042345551470,1.042345551471]$ |
| $180$ | 24300 | 24300a1 | $[0,0]$ | 1 | 1248 | $[1.770300223572,1.770300223573]$ |
| $25000$ | 43200 | 43200ed1 | $[0,0]$ | 1 | 1664 | $[1.555842638293,1.555842638294]$ |
| $20000$ | 43200 | 43200ch1 | $[0,0]$ | 1 | 1664 | $[0.807397392367,0.807397392368]$ |
| $200$ | 43200 | 43200co1 | $[0,0]$ | 1 | 1664 | $[3.478969901515,3.478969901516]$ |

The [two centered original logarithms](2026-12-08-two-centered-conditional-logarithms-of-the-same-positive-mass-three-division-translate.md) gave the equivalence of nonvanishing for $E_{-160}$ and $E_{180}$ in its symmetric sector. Each now has an independent positive central certificate. For the straight good-five test on the common lift for $E_{-2}$, the additional rank-zero inputs are $E_{-250},E_{250},E_{-25000}$ and $E_{160}$. Their positive primitive values were already proved in the [sixteen-curve certificate](2026-12-08-actions-certificate-for-the-sixteen-curves-in-the-complementary-cubic-sectors.md) and the [two high dyadic rows](2026-12-08-the-four-complete-products-of-the-two-high-dyadic-rows-and-the-even-serre-test.md). Those earlier curves were not rerun.

## The two independent certificates

The input list, in order, was $(-160,180,25000,20000,200)$. For each member PARI initialized the model $[0,0,0,0,d]$, performed Tate reduction, computed the exact global root number and torsion order, and used the rational two-descent with its upper and lower rank bounds. Cremona identification was used for the labels and initial points; every provided point was checked on the input equation before the descent. Each pair of descent bounds is $[0,0]$, independent of any numerical central-value estimate.

For each positive-sign curve of conductor $N$, modularity and the functional equation give
$$
 L(E,1)=2\sum_{n\ge1}(a_n/n)q^n,\qquad
 q=\exp(-2\pi/\sqrt N).
$$
PARI provided the exact $a_n$ up to $T=8(\lfloor\sqrt N\rfloor+1)$. By the local coefficient bounds and multiplicativity, $|a_n|\le d(n)\sqrt n\le2n$. The absolute error of the truncated sum is at most $4q^{T+1}/(1-q)$. The [original integer interval routines](../scripts/certify_a102_actual_conductor.py) enclose $\pi$ by the Machin arctangent formula with alternating tails and enclose $\sqrt N$ by integer square root at fixed scale. Exponential evaluation, the recursion for successive powers of $q$, signed addition of each term, and the upper and lower geometric tails all use outward rounding on the $10^{-80}$ grid. The [sixteen-curve implementation](../scripts/certify_fixed_sixteen_cubic_packet.py) was imported unchanged. Its two signed tail endpoints are included before rounding to the displayed twelve decimals. The exact integer endpoints are printed in the job's JSON certificate. Each lower endpoint is positive.

## Actions receipt and input hashes

The [five-curve script](../scripts/certify_five_ordinary_quaternionic_curves.py) was committed at `f987608154c52fd0cdfd7519dc025060f1289923` (blob `47bfc6d078835b50328a153315b481ef6a4471b8`). The [workflow](../../../.github/workflows/rank2-five-ordinary-quaternionic-curves.yml) ran at head `994e5f4e5703357072c8e6f1abdf274e61bb34a1` (workflow blob `32d9986a9a5166cb9e07f6ab9c2f4864143bcf7f`). GitHub Actions used Ubuntu 24.04, PARI 2.15.4-2.1build1 and pari-elldata 0.20210301-1. [Successful run 48201504787, complete job 147954704077](https://github.com/Rogerhu12/math-research-public/actions/runs/48201504787/job/147954704077).

| Input or output | SHA-256 |
|---|---|
| Five-curve script | `001363abf6a6aacca0bae39b2a3d5e1725c309bd0478d4252d1dae5ab15603cb` |
| Workflow | `6e4cf22e3ae4a7058ff623a7174b2d0067c7587911b87eb8860b6604108a2535` |
| Reused sixteen-curve script | `f1a97aee2fe1741fb8f571336883ef7cd222892a5d8fab17f2f63568a8cb98ab` |
| Reused integer intervals | `7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5` |
| Complete GP input | `2c64980240274b4ea32de24551bce87dc79a048c1d57cd33ff6e019edafa4cd7` |
| Complete JSON output | `1b8efa6e2cf5841c512676a4418c0da1e92af5e5803b5a679d7c98fda9c20318` |

| Coefficient sequence | SHA-256 of the exact integer list |
|---|---|
| $d=-160$ | `773b4c611fc3aceadf83f55a38c61a5cc775ba85782910995571533d3c590d39` |
| $d=180$ | `5ae23d50ff8bed7a9b523bb44e966d6627e03653c26f519a11e39effc0818f37` |
| $d=25000$ | `7238e2799f589b80fd683e107121fc0aa2fde6ba8cab4a96389f3edd194608f6` |
| $d=20000$ | `0f72cbe08fcd2bf9e6e2728e6fe9b08f5b45df8a31416e2f7bfd07b9b0da6e07` |
| $d=200$ | `d71c0150c3940a80c0c2c3856c471f83f00d3b94f4423fb9b332007880069842` |

These data certify the five stated Mordell–Weil ranks and central masses, leaving the varying-prime logarithmic periods as separate arithmetic quantities.
