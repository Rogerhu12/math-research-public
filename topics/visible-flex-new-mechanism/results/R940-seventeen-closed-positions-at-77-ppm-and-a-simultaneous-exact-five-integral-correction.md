# Seventeen closed positions at 77 ppm and a simultaneous exact five-integral correction

**Proved.** The [eighth field with five integral enclosures](./R940-an-eighth-physical-correction-brings-the-five-integrals-into-a-single-contraction-box.md) has all three required geometric premises on the same objects. The seventeen positions are $C^2$ embeddings with reach at least $.29876$, initial diameter $D_0<2.98708$, and
$$
                  (1-.000077)g<F_j^*g_{\rm Eucl}<(1+.000077)g
$$
over the entire material sphere with $g$ the actual middle metric. After the exact five-integral corrections they are still $C^2$ embeddings, with
$$
 \begin{aligned}
     D'_0&<2.987134,\qquad \operatorname{reach}>.2987424>.1000097D'_0,\\
     (1-.000113004)g&<(F'_j)^*g_{\rm Eucl}<(1+.000113004)g,\qquad
          \delta_{\rm mat}(F'_0,F'_{36})>.3000087D'_0 .
 \end{aligned}
$$
All five integrals now agree exactly at all seventeen positions. The three mirror lengths use the same named material curves at every position. This is a finite table with no interpolation in time asserted. In particular exchange-related endpoints do not give an unmarked witness on their own.

## Complete geometric calculation

Use [the eight-field verifier](https://github.com/Rogerhu12/math-research-public/blob/0f644652a14708fbcf2632a8f49ca44b65561d60/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0f644652a14708fbcf2632a8f49ca44b65561d60/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49086008618, archive 16673173666 SHA-256 73130dbcec974cf590424941b20770abb8954697d5bb156ef1084f1f6fde1612, disks.json SHA-256 56702d17365fb8651e3f662f81223a7a272a229e1cd21b7913464f4924563df8. Use the identical pivot and local-0.npz specified in the five-integral proof. The eight correction grids, normalization, waist polynomial, pole prescription and entire material coordinate system agree. The nine explicitly encoded labels are $18,0,9,14,4,2,6,11,16$. The remaining eight are obtained by combined coordinate and material exchange $j\mapsto36-j$, preserving the middle and giving the same inequalities. Every correction uses the signed reflected controls and vanishes through order two at the pole, so the physical maps have the stated smoothness.

For detail, take 480 angular panels per quadrant and the 121 spans of the common meridian mesh. On each take the angular Taylor enclosure of order 16 and polynomial Bernstein coefficients in the meridian variable, using the same analytic angular integration, removable endpoint factors and real ball operations as for the [continuous cubic cover](./R940-the-entire-sixty-four-piece-path-at-154-ppm-by-a-degree-nine-time-test.md). The knots of all angular corrections are panel boundaries. The radial basis for each cubic correction is elevated to degree five by its values at the six odd twelfths using the inverse Bernstein evaluation matrix in real balls. The field construction uses the common refinement, so there is no knot inside an interpolated interval.

Write $U,V$ for the two first derivatives in the tested basis and $N=V\times U$. The field code scales the angular coordinate additionally by the remaining radial distance $z=1-v$ on the terminal span only. There it divides the vanishing angular derivative by $z$ and the angular mixed and double numerators by $z^2$ before taking ranges. To see the equivalence outside this span, the unscaled numerators for the mixed and angular rows, before the fixed meridian and angular normalizations, are
$$
                   zX_{v\phi}+X_\phi,\qquad X_{\phi\phi}-zX_v .
$$
The extra first derivatives disappear on normal pairing. Hence on nonterminal spans divide just the first numerator's normal pairing by $z$. On the last span both formulas with their two cancellations give the second form in the scaled basis. The vanishing factors are exact from the polar two-jet.

For each position let $G$ be its Gram matrix, $W$ the middle one in the same basis and $\Delta=G-W$. The static tests check positive definiteness of $.000077W\pm\Delta$, and $\det G>0$. They also check both signs of
$$
                  \sqrt{\det G}\,G\ \pm R (N\cdot X_{ij})_{ij}
$$
with these same regularizations. The initial test additionally checks $|X|^2<1.49354^2$ on every cell. Position and radius constants are consistently divided by the pivot scale when using unscaled fields. The height derivative and inner horizontal support tests are strict, with the removable factors on the last span. Consequently the [cylindrical radial test](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) applies at radius $.29876$ and implies embedding and reach, including reflected parts and poles.

The interval conversion checks both binary endpoints against the original ball, and real arithmetic in the compiled kernel expands the result endpoints by a padding based on $2^{-49}$ times the maximum absolute endpoint plus $2^{-1000}$ as in the cubic cover. The subdivision uses radial Bernstein averaging and interval evaluation on angular subintervals. All 480 angular panels finished with **33717993** accepted leaves, maximum angular and radial subdivision depths 6 and 10, with no unresolved test. Thus the three geometric hypotheses in the five-integral proof hold together.

## Common targets and motion

Keep the middle fixed. Apply the contraction in the cited eighth-field result, solving simultaneously for area, the three mirror lengths and the integrated mean curvature, and use the exchanged corrections for the reflected positions. That result now gives the corrected geometric estimates above including the same central comparison tensor. The diagonal ambient corrections preserve the coordinate symmetries. In particular the lengths are on the same material curves.

For the initial waist the two intercepts enclosed by the new calculation are in $(1.33523548793,1.33523548794)$ and $(.43903712311,.43903712312)$, with gap $>.89619836482$. The differential change from identity in the contraction is less than $.000018$ on the relevant ball. Therefore each of the two corresponding half-chords changes by at most $.000018$ times its length. Exchanging the two endpoints gives the corrected marked lower bound
$$
       .89619836482-.000018(1.33523548794+.43903712312)
                              >.3000087(2.987134).
$$
The reverse triangle inequality on the two opposed marks proves the claim for arbitrary rigid alignment. Neither this estimate nor exact agreement of the five scalar integrals supplies the missing intermediate poses or fixed-input convergence of the metric.
