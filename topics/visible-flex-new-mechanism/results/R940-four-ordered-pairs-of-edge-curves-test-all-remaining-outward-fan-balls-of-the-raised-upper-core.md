# Four ordered pairs of edge curves test all remaining exterior fan balls of the raised upper core

Consider the actual compact upper core bounded by the single-valued Enneper top, the raised radial floor and the vertical curtain, with their two regular closed spatial intersections. The three smooth faces already have exterior radius-\(S=.9996\) balls against the entire upper core, including their continuous limiting face normals on each edge. The two edge cones have angle in \((0,\pi)\), both incident faces are \(C^2\) up to each edge, and on either edge the curvature in every outward cone direction obeys \(N\cdot C''(u)/|C'(u)|^2<1/S\). These facts are established for the original geometry by the [directed full-angle curvature test](R940-the-raised-core-has-a-complete-directed-curvature-cover-and-its-true-rotational-neck-adds-no-new-finite-ball-defect.md), [whole floor and curtain proof](R940-the-entire-raised-core-is-vertically-ordered-and-its-floor-and-curtain-have-global-exterior-ball-certificates.md) and [top graph proof](R940-all-opposite-half-radius-balls-on-the-complete-Enneper-hard-disk-are-separated-by-399-exact-simplex-coefficients.md). The [two complete fans against the lower solid](R940-all-exterior-normal-directions-of-the-raised-lower-fan-clear-the-entire-lower-core.md) are separate.

Under these hypotheses the following test is sufficient and necessary for all upper-fan exterior balls against the upper solid:
\[
 |q-p|^2-2S\max_{n\in\mathcal N(p)}n\cdot(q-p)\ge0
 \quad\text{for \(p,q\) on either of the two edges.}                    \tag{1}
\]
Here \(\mathcal N(p)\) is the unit minor arc of the outward normal cone. Four ordered pairs of one-dimensional curves suffice, and all fan directions are retained.

To prove sufficiency, fix an edge source \(p\) and a unit cone normal \(n\) strictly between the two endpoint normals. For small positive \(s\), \(p\) is a nearest point to \(p+sn\). Locally this follows directly from the two \(C^2\) face defining functions with independent outward gradients \(n_1,n_2\): for any point \(x\) of the solid near \(p\), \(n_i\cdot(x-p)\le C|x-p|^2\), and \(n\) is a finite nonnegative combination of \(n_1,n_2\). The compact portion away from \(p\) cannot violate nearest-point minimality for sufficiently small \(s\).

Suppose the nearest-point property fails at some \(s_1<S\). Since all the inequalities \(|x-p|^2-2s\,n\cdot(x-p)\ge0\) are linear in \(s\), there is a first endpoint \(s_*\in(0,s_1)\) of the interval on which they hold. Take \(s_j\downarrow s_*\) from the failing side and choose a nearest point \(q_j\) of the actual compact solid to \(p+s_j n\). After passing to a subsequence \(q_j\to q\), and \(p,q\) are both nearest at \(s_*\). The centers are outside the solid for all sufficiently large \(j\), since their distance tends to \(s_*>0\).

If \(q\ne p\) and lies on either edge then the tie gives \(n\cdot(q-p)=|q-p|^2/(2s_*)\), contradicting (1) since \(s_*<S\). Otherwise \(q\ne p\) is in a smooth face, with its unit outward normal \(m=(p+s_*n-q)/s_*\). For its exterior ball at \(q+Sm\), the squared distance from \(p\) minus \(S^2\) equals \((1-S/s_*)|q-p|^2<0\), contrary to the proved face ball.

Finally if \(q=p\), smooth-face nearest points \(q_j\) would have outward normals converging to \(n\), whereas the only possible limiting smooth-face normals at \(p\) are the two endpoints of its cone. The remaining subsequence belongs to one of the spatial edges; (1) already gives \(|q_j-p|^2-2s_jn\cdot(q_j-p)\ge0\) since \(s_j<S\), again impossible. This also explains the diagonal handling below: in the limit along a regular edge the divided defect is \(|C'|^2-Sn\cdot C''>0\) on this particular input. Once all radii \(s<S\) are valid the inequalities at \(S\) follow by continuity. Necessity follows by taking target points on the actual two edge curves.

## Actual two-parameter check

The source material angle is reduced by the two coordinate reflections to \(u\in[0,\pi/2]\); the target angle is \(u+h\) for \(-\pi\le h\le\pi\). Both material charts, including the outward cone as an unoriented set, transform by these reflections. The two edge positions are \((P(u),H+q^2\cos2u-RN_z)\) and \((P(u),f(|P(u)|))\). For source tangent \(T\), start normal \(n_0\) and final normal \(n_1\), the source normalization has \(e=T\times n_0,\ n_1=n_0\cos\psi+e\sin\psi,\ 0<\psi<\pi\). The maximum of \(d\cdot(n_0\cos\theta+e\sin\theta)\) on \(0\le\theta\le\psi\) is attained at an endpoint if the initial derivative is nonpositive or the final derivative is nonnegative. Otherwise the positive square root of \((d\cdot n_0)^2+(d\cdot e)^2\) is an upper bound. The actual three-dimensional chord is used before maximizing.

For identical source and target edges the calculation can divide (1) by \(h^2\) without evaluating a singular expression near \(h=0\). Let \(D_P=\Delta P/h,\ E_P=(\Delta P-hP')/h^2\). Trigonometric divided differences with rigorously enclosed Taylor remainders give these vectors and the corresponding top height. At the lower edge set \(\rho_1=|P(u)|,\ \rho_2=|P(u+h)|\). Then
\[
 D_\rho=\frac{2P\cdot D_P+h|D_P|^2}{\rho_1+\rho_2},\qquad
 E_\rho=\frac{2P\cdot E_P+|D_P|^2-\rho'_1D_\rho}{\rho_1+\rho_2}.
\]
The lower vertical divided remainder is \(f'(\rho_1)E_\rho+\tfrac12 f''(\xi)D_\rho^2\) for some \(\xi\) between the two radii. The tangent linear term is perpendicular to the entire source normal arc. The raw, unscaled chord test remains available away from the diagonal.

The absolute raised height uses the actual initial roll and the definite integral of \(y/\sqrt{1-y^2}-y_0/\sqrt{1-y_0^2}\); its signed increment is enclosed on each radial subinterval, and the true primitive is monotone. The original quarter symmetry gives \(g=w_0+d_0+r_s(\cos\gamma_0-\sin\gamma_0)\) for the first ramp position \((w_0,d_0)\) and turn \(\gamma_0\). Its very small vertical ramp value satisfies \(0\le d_0\le\tau\sin\gamma_0\). Thus the enclosure uses the actual height and its genuine one-sided smooth extension. It never compares a stored curvature sample to an edge chord in place of the height.

[Directed four-pair kernel](../scripts/r940_enclose_all_four_ordered_pairs_of_raised_core_rim_curves_and_their_entire_outward_normal_cones.py) · [Fixed cover input](../computations/r940-whole-two-rim-edge-pair-cover-of-the-raised-core-20261206.json)

## Three whole ordered domains have now been proved on the fixed input

The first whole two-angle run **47637036189**, job **146042510372**, was triggered by `0c4e92e1b62074d5b9b23c4491598d36f4c8d037`. Its full four-domain partition took **7.77948 seconds** for **180,000** boxes in the scientific loop. It retained **34,719** certified leaves, **55,368** unresolved fine cells and **82** pending cells. The result for each complete ordered square, normalized to area one, is:

| Source edge | Target edge | Strictly certified normalized area |
|---|---|---:|
| Upper | Upper | 1 |
| Upper | Lower | 1 |
| Lower | Upper | 1 |
| Lower | Lower | \(8498295/2147483648\) |

The total four-domain certified area is \(6450949239/2147483648\), with \(2138985353/2147483648\) remaining. The latter comprises exclusively lower-edge self pairs. No negative point was certified by this pass. An uncertified interval enclosure is not a negative point.

Run artifact **15982471931**, **618,370 bytes**, SHA256 `eac45f8df270f77f32f3794d0d7c88f6661c18f0e5f55600d0b9e3e1259dcda2`, retains all four complete partitions in `cover.json` (3,546,742 bytes, member SHA256 `3b15bc993ec9650fdaef3f6b4e59cfd62cfcf11a971f251665c765977365344d`). The three complete ordered tests and the first-cut argument in this note prove that **the entire upper normal fan now clears every point of the upper solid**. The independent proof against the lower solid therefore finishes both-solid exterior balls for that complete upper fan. To finish the lower fan against the upper solid it remains sufficient to prove only its self-pair inequality. [All ordinary lower-core normal balls and the complete initial diameter](R940-all-lower-core-normal-balls-clear-the-whole-core-and-the-complete-initial-parallel-body-keeps-the-strict-diameter-budget.md)


## The unmarked endpoint distance on this same lower lid

Keep the original positive \(y\) protrusion \(c=.05\), the aperture \(a=1.04\), \(\ell=1.041\), \(q=.865766\), \(r=.4997\) and \(H=2.15\). The planar footprint contains the closed disk of radius \(\ell\) about \(ce_y\). Consequently \((0,\ell+c,0)\) belongs to the actual retained horizontal top, beyond the removed centered disk, and its true outward normal is \(e_z\). See [the stationary lid definition](R940-the-connected-normal-core-forces-a-horizontal-opening-of-at-least-two-rolling-radii-between-a-closed-lower-lid-and-a-genuine-upper-lobe.md).

At terminal phase \(\pi/2\) the upper image is the initial hard disk rotated by \(-\pi/2\) about the \(z\)-axis. The inward radius-\(r\) center at its original positive real rim position becomes \((0,-X,Z)\), where
\[
 X=q-q^3/3+2rq/(1+q^2),\qquad
 Z=H+q^2-r(1-q^2)/(1+q^2).
\]
The stationary top center is \((0,\ell+c,-r)\). The complete parallel body at this phase contains both closed radius-\(r\) balls. Indeed, for each hard point \(p\), \(p-RN\) is in its core and \(B_r(p-rN)\subset B_R(p-RN)\). Its diameter equals that of its boundary. Hence
\[
 D_1\ge 2r+\sqrt{(X+\ell+c)^2+(Z+r)^2}>5.00801188.
\]
In exact rational arithmetic the difference between the radicand and \((5.00801188-2r)^2\) is
\[
 \frac{1612143363508241834883983609527351543841}
 {61507644143765625000000000000000000000000000000}>0.
\]
The [complete initial-body diameter bound](R940-all-lower-core-normal-balls-clear-the-whole-core-and-the-complete-initial-parallel-body-keeps-the-strict-diameter-budget.md) gives \(D_0<4.993657\). Diameters are invariant under all Euclidean isometries and are \(2\)-Lipschitz under Hausdorff displacement. It follows that these two complete boundary images have full unmarked rigid-quotient Hausdorff distance \(>.00717744\). A subsequent modification with endpoint Hausdorff errors \(\epsilon_0,\epsilon_1\) retains the lower bound \( .00717744-\epsilon_0-\epsilon_1\).

## Directed continuation on the remaining lower-edge square

Two continuations recovered the exact uncovered cells. No previously proved rectangle was evaluated again. Run **47637894166**, job **146045225184**, covered a further \(1957068021/8589934592\) of the lower-edge square and retained \(6598873391/8589934592\). Its artifact **15982817447** has SHA-256 `52c760f68363da42daf4385a0cafd6420a1b57a4a8c21523bd0a01b11928eac6`. Run **47638217997**, job **146046264435**, certified a further \(108690938157/274877906944\) of the square using the correlated physical sine slope and integrated radial divided differences. It retained exactly \(102473010355/274877906944\) for further evaluation, with no certified negative point. The other three ordered squares were already complete. Artifact **15983275057**, 958499 bytes, has SHA-256 `a1e5f81787f4a2a9b39b0a23d92a2b53147f3f97ace913be2a9db5b41fd5c328`; its member `correlated.json` has SHA-256 `0d492aff5e94d321ffa1370b989ff46ca206709875f4ffa0e2130cf58167217d`.


## Closure of the entire last square by the actual spatial curve

Five subsequent runs retained every certified rectangle and evaluated only their predecessors' exact complements. Each row gives the residual area of the lower-to-lower square; all three other ordered domains were already complete.

| Run and job | New proof on the retained complement | Residual normalized area | Artifact |
|---|---|---:|---:|
| 47638841782 / 146048287005 | Direct lower chord and radial divided differences | \(71774484019/274877906944\) | 15983131218 |
| 47639105346 / 146049125705 | Positive directed denominator and independent finer integrals | \(14857/2097152\) | 15983156994 |
| 47639639370 / 146050839059 | Actual monotone floor-height chords | \(53911267/34359738368\) | 15983313618 |
| 47640635137 / 146053976934 | Integrated spatial velocity and acceleration | \(204383/134217728\) | 15984231537 |
| **47641556163 / 146056860924** | **One-dimensional curvature and endpoint comparisons over the entire short arcs** | **0** | **15984655319** |

For the last step let \(V=C'(u)\), \(A=C''(u)\) on the actual lower spatial curve. In the orthonormal normal plane use the wall endpoint \(n_0\) and the unit vector \(e\) toward the other endpoint \(n_1=n_0\cos\psi+e\sin\psi\). Set \(a=A\cdot n_0,\ b=A\cdot e\). If \(b\ge0\) and \(-a\sin\psi+b\cos\psi\le0\), the projection of \(A\) into this plane points inside the tested fan. The complete absolute space-curve curvature there equals the maximum of the fan projections divided by \(|V|^2\). The previously proved uniform upper bound on this maximum is \(1/(2R)<1/S\). At other angles one may also check \(S^2(a^2+b^2)\le |V|^4\) directly. Both alternatives control the entire normal plane of the spatial curve on the indicated one-dimensional interval.

For \(|h|\le\pi/10\) the actual subarc has length \(L\le\pi S/2\). Indeed \(|P'|\le q+2Rq/(1+q^2)+q^3\), the floor sine slope satisfies \(0\le y\le .9\), and dividing this planar speed by \(\sqrt{.19}\) gives a certified strict bound \(5S\) on the space speed. When the full arc has space curvature at most \(1/S\), its unit tangents turn by no more than elapsed arclength divided by \(S\). For any unit \(n\) normal at the starting point, projecting onto \(n\) and integrating gives \(n\cdot\Delta C\le S(1-\cos(L/S))\). Projecting the chord onto the tangent at the midpoint gives \(|\Delta C|\ge2S\sin(L/(2S))\). These two inequalities imply (1) simultaneously for the entire normal plane and either travel direction.

The second admissible comparison, if required on a retained subarc, fixes the *source* normal basis and ranges the acceleration over its whole arc. If either \(A\cdot e\le0\) throughout, or \(-A\cdot n_0\sin\psi+(A\cdot e)\cos\psi\ge0\) throughout, the same sign holds for the positive-weight integral \(\int_0^1(1-t)C''(u+th)\,dt\). The source tangent is perpendicular to the normal plane, so the chord maximum on the minor arc is at one of the previously certified two face normals. This conclusion uses a genuine global endpoint ball; a Boolean pass for this case makes no numerical assertion of positive raw gap on the diagonal.

The [final implementation](../scripts/r940_cover_the_residual_edge_domains_by_short_space_curves_of_bounded_total_normal_curvature.py) grouped the exact old residual into **498 disjoint parameter rectangles**. With **167 distinct directed one-dimensional angle boxes**, all 498 passed without a child subdivision. Their summed area is precisely \(204383/134217728\); the residual is zero, the four-domain normalized area is exactly 4, and the scientific check took 0.092918413 seconds. At all stages closed angular boxes include the endpoints, and the diagonal has the exact undisplaced equality. The 3738-byte final artifact **15984655319** has SHA-256 `39809af74bda4a1fa9c7ff6de2ed2c25d7dd3f7741c395b352f53b4fb3a3f03b`; its certificate `short-arcs.json` has SHA-256 `48f39e4351c442e0f4f25a385b94ad3fcfa8459d19b36ec67c638429cf2c3b98`. This completes (1) including all source cone angles, all angular pairs and both edges of the genuine upper solid.
