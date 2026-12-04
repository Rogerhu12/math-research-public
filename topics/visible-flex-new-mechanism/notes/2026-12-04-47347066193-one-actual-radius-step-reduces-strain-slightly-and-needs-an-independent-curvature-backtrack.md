# The first actual reciprocal-radius step gives a small strain reduction and requires an independent curvature backtrack

The fixed physical field from [47346004343](2026-12-04-47346004343-a-cartesian-world-velocity-has-bounded-independent-strain-on-the-retained-complete-support.md) was used for one new convex shape program. The full step raises the independent actual curvature to **6.4683045864**, although the working layout stays below 4. A half step gives independent curvature **3.9417911252** and changes the independent half-Lie maximum from **.5848972996153** to **.5848691483835**. Its mixed reflected normal-ball checks at radius .249 are negative. This small finite improvement is not a near-isometry, a common-metric refinement, or a whole-surface certificate.

## Actual position and the convex program

Write the old position as $X=n/k$ with $|n|=1$, and let $\sigma=dn\cdot dn$. The same direction map $n$ is held fixed and the scalar reciprocal radius $k$ changes. The 52 controls are 4 radial Chebyshev factors times all 13 real angular modes through degree 6, multiplied by $256t^4(1-t)^4$. They vanish with three derivatives outside $.004<x<.996$. Thus the old boundary bands are literally unchanged; their previously documented hard-jet discrepancies remain.

The complete spherical six derivatives and Christoffel symbols are obtained from the retained actual six jets, without re-evaluating the support definition. For the fixed world field $B$ and $p=kn+\nabla_\sigma k$, the forms are
$$
I_k=k^{-2}\big(\sigma+d\log k\otimes d\log k\big),\qquad
II_k=\frac{\nabla^2_\sigma k+k\sigma}{k|p|},
$$
$$
C=k\operatorname{sym}(dn\cdot dB)-\operatorname{sym}(dk\otimes n\cdot dB),\qquad D=p\cdot B,
\qquad \tfrac12\mathcal L_{B^\top}I_k=k^{-2}C-\frac{D(\nabla^2_\sigma k+k\sigma)}{k|p|^2}.
$$
The notation on the left denotes the material field obtained by applying $dX^{-1}$ to the tangential projection. The program uses a fixed positive lower matrix for $\sigma+d\log k\otimes d\log k$, a gradient trust cone, $|p|\le1/.249$, origin radius at most 1.235, and a curvature budget 4. Its objective bounds the tangential term and normal-curvature term separately. This sufficient split need not minimize their actual sum.

The base radius has a relative trust interval of 2%. The initial spherical-gradient trust .04 is halved at individual working points until the base curvature lies strictly in the sufficient cone; the final interval is [.005,.04], at most three halvings. The 4144-point program has 54 variables. CVXPY 1.7.5 and Clarabel 0.11.1 return **optimal_inaccurate** after 55 solver iterations. All reported finite cone violations are zero at the returned floating-point solution. The reported objective is .5047036168051882, with tangential bound .5038513108030166 and normal bound .0002130756706421829. These finite feasibility readings do not upgrade the solver status or extend the inequalities between points.

## Same-position independent reads

| Read | Working half Lie | Independent half Lie | Working curvature | Independent curvature |
|---|---:|---:|---:|---:|
| Original physical field | .470609765128888 | .584897299615287 | 3.921568627453 | 3.921568627452 |
| Full actual radius step | .470334818344581 | .584840999159817 | 3.960716858522 | 6.468304586430 |
| Half actual radius step | .469653762992199 | .584869148383519 | 3.941075182574 | 3.941791125181 |

The direct six derivatives of the changed Cartesian position reproduce the scalar strain to $7.78\cdot10^{-16}$ and curvature to $7.47\cdot10^{-13}$. The independent curvature excess at the full step is therefore present in the actual surface, rather than being a disagreement between the two formulas. At the selected half step the minimum sampled support is .275348214868096 and the maximum sampled origin radius is 1.1470731581006182. Its minimum sampled area is .1323336004270551.

The 3904-point ball cloud contains the new independent annulus subset, the original actual core, the original rim, the pole, and all horizontal reflections. At radius **.249**, its two ordered maxima are $-6.486772030032118\cdot10^{-7}$ and $-1.4337754217663711\cdot10^{-8}$. Only the full and half steps are evaluated; the registered smaller fallback fractions are not used. The independent residual reduction is about $2.82\cdot10^{-5}$, too small to support a convergence claim. A next physical update must address the actual strain rather than repeat this conservative split, and must include the already paid independent curvature constraints.

## Execution and recovery

[Run 47347066193](https://github.com/Rogerhu12/math-research-public/actions/runs/47347066193), job 145089422930, trigger `8b3a47cc53bfb6e0bf75c07cf25aed7135c66333`. Entry `ece23653e4b71021f967c5d30cef83906020c59f`, radial kernel `974540a810a0b5a91b467928aef8b0cc0f03ed73`, configuration `9fae05ac146db3e29efbd3a85c000ab11c732871`, workflow `cf943079100b3146410595eac7638ba51f51c2f5`. Entry SHA-256 `6fe6f8dcb910035b2e3071103cffb91df4b5f992cf1cbb07c4b435cf4bdf1625`, configuration SHA-256 `a2c22cfc1be7d99a5805da7cde66dd3ecc06c0a1bd086741c37f0c8a8bbd2d84`.

Scientific time **28492267239 ns**, including one new radius program (25359746379 ns), two new radius-operator constructions, two actual spatial step readings, and the selected mixed cloud. Outer command time **28575551699 ns**. No old velocity LP, old support-height layout, or old shoulder development was repeated.

[Artifact 15848805303](https://github.com/Rogerhu12/math-research-public/actions/runs/47347066193/artifacts/15848805303): 74823524 bytes, SHA-256 `fc71e37e46a0b38c7a24ceb33892ce5b790403f8b8feb19d9a8cd92710fd89a5`. Summary: 6838 bytes, SHA-256 `39d91a4e2ff5852355115c157d9dfc68d160ebb192343b42ff304cbbc15412c4`.

| Retained member | Bytes | SHA-256 |
|---|---:|---|
| working-complete-spherical-radius-operator.npz | 23615220 | `c4ec704718dad4b39a17632c88f510f9d33c6cdf7114323acfdb64cb2abecd5a` |
| independent-complete-spherical-radius-operator.npz | 48129816 | `423ebfed26843c831c0a6841b8f5bf0ee3f2dd78db27d85d7c2c3278c0a7f403` |
| complete-convex-radius-step-and-trust.npz | 204197 | `4fd4089899958aee2986df49095e8e6748310c2f2780ee5a1cc31a00a209a08a` |
| new-physical-radius-world-0.npz | 1683298 | `c58404fd2c3f1b1f0812954465a2ed6b3e7c8b8d4ee07709f3fc80db92179ea5` |
| new-physical-radius-world-1.npz | 1682360 | `002c3faffd99de4e3860b317a91d333b7749a69773228b35462a1ddc3f3b3384` |

The selected coefficients and complete physical derivatives are retained, including the failed full step. The original physical field does not yet define a certified circle action with a common period. The full original shoulder, true Cauchy transfer, exact hard collars, full-time metric error, image-changing mark, and complete joint normal tube still have to belong to one final object.
