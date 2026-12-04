# A new independent radial length on the saved complete smaller-core image

Status: a selected new target and finite necessary tests; the complete thick isometric carrier is still missing. Session Astra-new-mechanism-4fe8b2c7-20261202, 2026-12-04.

## What is new and what is retained

[Run 47280432575](https://github.com/Rogerhu12/math-research-public/actions/runs/47280432575), job 144864428996, used the complete actual image saved by [47275456356](2026-12-04-47275456356-the-full-angular-small-core-position-is-thicker-but-its-common-metric-is-still-far-off.md). It restored its final four-coefficient outer density \(q\), the original registered 512-label shoulder rim and the entire analytic core with \(a=.46,b=.77,c=.075,H=1.14,h=.95,\psi=0\). No old shoulder PDE, core pose, spatial direction, spatial trial, or original-\(q\) diagonal was repeated.

The new freedom is
\[
 g_h={h(r^2)\over q(r^2)^2}\,dr^2+{r^2\over q(r^2)^2}\,du^2,\qquad h=\lambda^2.
\]
There are six free clamped cubic-spline coefficients for \(h-1\); the first and last three full coefficients vanish. Thus both hard ends keep the value and first two derivatives of \(h=1\). The coefficient box \(|c_i|\le .3\) proves \(h\ge .7\) by positivity and partition of unity. The actual normalized interior knots are .07, .17, .29, .42, .56, .69, .82, .93 on \(x=r^2\in[c,1]\). All actual arrays and original coefficients are in the pinned configuration and state.

The physical map \(X(r,u)\), its principal curvatures, Euclidean diameter, normals and ordered normal balls are unchanged. This experiment chooses a different target metric; its error reduction is not fixed-metric refinement or physical thickening.

## Eliminating the finite Gram inequalities

Write the saved normalized Gram as \(\left(\begin{smallmatrix}E&F\\F&G\end{smallmatrix}\right)\), with \(h=1\) for this incoming \(q\). For \(0<\varepsilon<1\), and strict \(1-\varepsilon<G<1+\varepsilon\), the two Loewner inequalities for \(g_h\) reduce to
\[
 {E+F^2/(1+\varepsilon-G)\over1+\varepsilon}
 \le h\le
 {E-F^2/(G-1+\varepsilon)\over1-\varepsilon}.
\]
At each saved radius the code intersects these intervals over every original angular label; it then imposes both independent held layouts on one shared six-coefficient spline. Twelve finite LP feasibility bisections gave the bracket [.6933286559455902, .6933520259676789]. Floating solver infeasibility is not an interval-arithmetic lower-bound proof.

The full proposal [.3,.3,.3,.3,.29843898707155636,-.3] gives sampled error .693352026 but sampled \(|K|=18.43350\), above the design \(B^2=(1/.242)^2\). Its half-step also fails this curvature guard. Four additional constant positive-coefficient profiles were read. For \(x=r^2\), \(v=1-2xq_x/q\), the independently evaluated intrinsic curvature is
\[
 K_h={K_q+q^2v\,h_x/h\over h},\qquad
 K_q=4\{q(q_x+xq_{xx})-xq_x^2\}.
\]

| New target | Largest of two held Gram errors | Sampled max \(|K|\) | Annular meridian length | Largest tested diagonal excess |
|---|---:|---:|---:|---:|
| Current four-coefficient \(q\), \(h=1\) | .776712895 | 16.4870911 | .9634249160 | -.00440849327 |
| Full LP proposal | .693352026 | 18.4334978 | 1.0345156493 | -.0629001639 |
| Half proposal | .725919640 | 17.4123905 | 1.0000992848 | -.0352072697 |
| Quarter proposal | .748503900 | 16.9385738 | .9820702137 | -.0200497634 |
| Tenth proposal | .764638306 | 16.6650997 | .9709608088 | -.0107250212 |
| Six coefficients all .04 | .760858517 | 16.2438035 | .9754542754 | -.0144923328 |
| Six coefficients all .08 | .746840818 | 16.0067320 | .9872772873 | -.0244205946 |
| Six coefficients all .16 | .723295396 | 15.5503678 | 1.0103463561 | -.0438316534 |
| **Selected: all .24** | **.704905485** | **15.1163547** | **1.0327077437** | **-.0614873551** |

The selected two held errors are .7049054845278291 and .7045200698568634. Its scalar angular error floor is .6809892842727552 on the second layout. The previously measured phase-common lower bound .5529781432026999 is unchanged on this identical actual image. Pure radial target selection cannot remove that obstruction to a much more accurate common metric on the same fixed map.

## New tilted endpoint tests

For each of the nine distinct targets, four new monotone radial Clairaut branches were solved, with offsets \(+24,-48,+80,-112\) among 512 original shoulder labels. Each target has 512 original starting frames and eight tested support directions per start, including seven gradient updates after the chord direction. These are necessary finite endpoint comparisons, not a global maximization over every support direction or every geodesic.

At the selected target, \(B=1/.242\), the new branches are:

| Offset | Clairaut constant | Length | Largest tested support excess | Starting label |
|---|---:|---:|---:|---:|
| +24 | .15281676217046772 | 1.0554796619690976 | -.0945800906729160 | 2 |
| -48 | -.28606686422670324 | 1.1207681415285364 | -.0803040562540788 | 508 |
| +80 | .41700761237737470 | 1.2606403915798390 | -.0627108470096855 | 260 |
| -112 | -.49531485217539784 | 1.4413681364534603 | -.0614873550682393 | 511 |

Independent order-256 quadrature agrees with the selected order-128 constants and lengths to approximately \(10^{-15}\). Only the constants and lengths were repeated at order 256; no claim of a new independent full directional maximization is made. The left-frame orthonormal corrections were \(7.201\,10^{-11}\) and \(4.005\,10^{-10}\). These finite checks still require a continuous error transfer and all-direction coverage before they can become certificates.

The original-\(q\) +80 margin -.0000512747 in [47278363736](2026-12-04-47278363736-the-saved-smaller-core-keeps-a-narrow-diagonal-turning-window.md) belongs to a different target. The current four-coefficient \(q\) already gives -.00440849327 with \(h=1\); the new selected length widens all four tested margins further.

## Unchanged physical limitations and the next actual object

The retained whole image still has held principal curvature about 7.482, measured ordered normal radius .1417036388, diameter lower bound 2.4317567541, and maximum enclosing radius 1.2188048642. In particular, .242 would not yet be ten percent of this image's diameter. Both actual thickness and Gram accuracy remain insufficient.

The saved selected \(q,h\) now define one frozen finite target for subsequent actual Cartesian field changes. The existing 390 spatial controls and all hard six-jets are retained. The next program must change that actual whole image, measure the same frozen target, and include both directed normal-ball inequalities and physical second-derivative control. Changing \(q,h\) again would be another target search and must be identified separately.

## Exact replay identities and work paid

- Trigger: 3cab58428be881e0e4dd686bd597b3c6461b798a.
- Entry blob: e9c2401a3b103d3d2adbc50550b2bd140e99d068.
- Config blob: 2d9547c7c059a348000703894255740d4ac218fe; config SHA256 9f8ab43b772594199208b039ae6f854cfbd172db1465f628a32f0a9f0deea5e8.
- Workflow blob: 2fe73afb6511a0125bffd768d796ef8fa4c904b4.
- Selected state: selected-independent-radial-length-and-full-position.npz, 4648 bytes, SHA256 26920cefa94fde0aa301fb2a2ac835b3aa26fe862fd7bce67e1f753b9862e359. It contains the incoming position controls and \(q\), plus the selected \(h\) knots and coefficients.
- Summary: 172119 bytes, SHA256 3d59cde258df61eb1cae1a0a7242007c187aea0290658f389b15db488e745f59.
- Artifact: 15814634967, 38230 bytes, SHA256 29b2cbeb10d9158cdb44a85171cb8691705246af744ef3547a5426ba3887439f.
- Actual outer time 1312006892 ns **includes** inner science time 713788986 ns; do not add them. Paid new work: 12 LP bisections, nine distinct targets, 36 new offset branches, and four independent higher-order selected branch reads. All old science counters are zero.

Root independently read the official job, receipt and artifact metadata. This note records the one result and prevents repeating its target search.
