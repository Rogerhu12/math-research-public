# All-radius endpoint moments and a new fixed spindle profile

[Run 47248765609](https://github.com/Rogerhu12/math-research-public/actions/runs/47248765609), [job 144758734812](https://github.com/Rogerhu12/math-research-public/actions/runs/47248765609/job/144758734812), completed on head `6c292686c5d7d2208f873339f2a6c1d055be913c`. It restored the two unchanged machine-closed physical mirrors and the new radius from the [previous radius search](2026-12-04-47245321427-changing-only-the-middle-radius-retains-the-closed-mirrors-and-shifts-the-certified-frame-obstruction.md). The universal calculation left both endpoint moments feasible in its acceleration enclosure. An independently constructed 103-coefficient radius clears the signed positive-curvature two-column test on every held cell for the curvature budget inferred from the poles. At the stronger budget $B=4$ one held point rigorously excludes it. At the pole-derived budget a small quarter-frame rotation margin remains unresolved.

## All positive radii on the retained physical mirrors

Starting with the radii and slopes at both real ends, 1,224 interval cells bounded all possible $p,p',p''$. Each of 14 passes tightened the two ordinary endpoint transports, integrated the signed endpoint moments and tested the nested positive-curvature frame, whole-turn and quarter-rotation constraints. The unlabelled quarter test allowed either lift of the endpoint rotation. The largest directed two-moment support excess moved from $-.83560749$ to $-.79204761$. These are necessary outer intervals and do not prove existence of a radius, an angular second form, or an embedding. They also give no exclusion of all radii. The two poles give the exact relaxed curvature cap $B=11258999068426240/2715825642649093$.

## A new rational choice and two whole-domain checks

The constructive branch divided each of the 51 original radial intervals at its exact midpoint. Five new curvature-interval linear programs and 30 trial evaluations selected fractions $1,.75,.25,0,0$. At $B=3.995$ the maximum sampled working violation decreased from $.11197149$ to $.03076856$. Two exact rational corrections at new coefficient indices 97 and 39 restored the terminal $p,p'$. The 103-node radius preserves its original end coefficients, both fixed mirror curves, and the polar height. The complete rational object stores the expanded physical knots, turn carriers and acceleration coefficients. At the working value $3.995$ the exact meridian margin is $-3/28147497671065600$ and the exact circumferential Bernstein margin is slightly negative. The working tests do not certify strict shape margins at that cap.

At 2,448 separate cells, the following entries are rounded downward. The quarter-spin margin is the available angle minus the lower of the two lift distances in $S^3$, in radians; the whole-cell computation uses an outward lower bound for the absolute quaternion dot product.

| Whole-cell lower bound | $B=4$ | $B=5/H$ |
| --- | ---: | ---: |
| $B^2-\lvert K\rvert$ | 10.81353 | 12.00037 |
| Quarter circumference minus endpoint chord | .0843209 | .0843209 |
| Sign-independent two-column bound | .6166860 | .6488778 |
| Signed positive-curvature two-column bound | −.0338063 | **.0182978** |
| Unsigned quarter-spin angle | −.0237119 | −.0018976 |
| Full-turn Spin margin | .0451529 | .0774248 |

At $B=4$, middle point 817 gave a strict frame or rotation exclusion for $s=726001080397347586217194371990489/2596148429267413814265248164610048$, $p=.82970562958\ldots$, $p'=.03171745455\ldots$, $K=2.46106486580\ldots$. The combined predicate did not save which one of its constituent tests supplied the witness. For $B=5/H$, no directed midpoint exclusion was found. The negative whole-cell rotation lower bound at cell 2208 certifies no failure. A successful exact sphere from this radius would require $D<2.5$ since $B=4$ is excluded; the actual diameter and reach still depend on a full two-dimensional surface.

## Costs and objects

Operator time was 18,671,539,130 ns including 17,902,608,554 ns in the entry. It executed no old mirror optimization, no former 36-program radius search, and no shoulder PDE, disk solve, or full bridge interpolation. Core `3437a30aa081275bfed5e374102d1eda758ddb5f`, entry `70e315c0490de14fd2b3bac35d30de3e31d2b69c`, config `2dee12bdb4a6c0a10895943b6303c58f8cfffaa7`, workflow `7cd9d855cb201051c5fd1714bea54561bc63333e`. Artifact 15798435124 has 73,733 bytes and SHA-256 `487cc0a4902e3c87c4b011e0410ca394e151434bb70030ee7d8ccbfe19ce7d5f`.

| Member | Bytes | SHA-256 |
| --- | ---: | --- |
| `all-radius-endpoint-boxes.json` | 221537 | `85aa8079f8c60082916ecfa7fa8de143f8beab03786684b06f80ce6107eea86b` |
| `new-physical-length-radius-on-fixed-curves.json` | 11783 | `703f158dff85728b565aca1ce19f0ab513e45ec25e93e7dbcd4493efcc5583ee` |
| `summary.json` | 26048 | `27236995cbb25f6a03e3cb3524e45507a0c45f3359d9fdffeab2fa189dc2cdf2` |
