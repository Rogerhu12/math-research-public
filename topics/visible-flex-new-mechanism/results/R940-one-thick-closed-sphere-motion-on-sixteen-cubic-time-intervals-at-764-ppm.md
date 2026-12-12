# One thick closed sphere motion on sixteen cubic time intervals at 764 ppm

**Proved.** There is an entire closed material sphere motion continuous in spatial $C^2$, with all positions embedded, satisfying
$$
 \begin{aligned}
 D_0&<2.986404,\qquad \operatorname{reach}(F_t)\ge .298648,\\
 (1-.000764)g&<F_t^*e<(1+.000764)g\qquad\text{on }M\times[0,1] .
 \end{aligned}
$$
Here $g=F_{1/2}^*e$ is a **single actual central embedding metric** for the whole motion. For every time sufficiently close to one from below both the marked discrepancy exceeds $.3D_0$ for either alignment sign and the unmarked discrepancy is strictly positive. This improves the available 914 ppm full-motion bound with a different family and comparison metric. The one ppm test and fixed-input refinement to solver tolerance are outstanding.

## Reproducible physical path

Use the [entire seventeen spheres](./R940-seventeen-complete-spheres-at-282-ppm-with-the-corrected-middle-metric.md) exactly as specified there. For the gap between consecutive labels $i,j$ among $0,2,4,6,9,11,14,16,18$ put $s=(36t-i)/(j-i)$ and use **physical positions**
$$
          (1-s)X_i+sX_j+4s(1-s)\big(A+(2s-1)B\big).                \tag{1}
$$
Use the quarter exchange and reversal for the second half. For $A,B$ use the two consecutive noncentral spatial blocks of port-$p$.npz from [the cubic bridge solve](https://github.com/Rogerhu12/math-research-public/blob/4640f5d6a0723798ef12f444a604c40a6523f8f6/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4640f5d6a0723798ef12f444a604c40a6523f8f6/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48957842705, archive 16611555276 SHA-256 5d7100df2503b853b3180d8feacbe20504fc678f218cc7e4b1054c09da853fb6. The index, gap and SHA-256 are as follows.

| $p$ | gap | SHA-256 |
|--:|:--|:--|
| 0 | 9–11 | b2dbf6b9b7adf49a39dcec1b4282ba0cd063fa64c277c3f73879ee52abb23e3e |
| 1 | 16–18 | d741d8dfb1d561742d87c298a0255749028043b776d5fb0f5eb1b1233adb0d53 |
| 2 | 0–2 | 7546832f679b5057a8b44d5e64fbbe216e7fa6e0ac65da0f32d95c8650331a57 |
| 3 | 6–9 | d61e849e9ae67b3f44b22da2c6c12e002c62ec40dc65204a12f1267390290ba8 |
| 4 | 2–4 | c35e222f9528057654f22ac1a987b547ea74539a843797c9504a51cb8c2420af |
| 5 | 4–6 | 306ef463834d81799759ea5456bbd79db43dbc152266440597cf2522295f0592 |
| 6 | 11–14 | 23955dfc8737495537cfe2edcfd89a72d5606392692cc09817a198183f78bb5e |
| 7 | 14–16 | ab3f2d5cc20eb3d1acb6f75851ef9f18735cce3d6a1b3a7e6a4d330f9104efee |

These are exact binary64 increments in the last cubic basis of the corrected poses, with 40 angular spans per quadrant and 48 radial spans. They vanish to second order in the polar charts. All spatial symmetry and matching conditions away from the time-exchange center are linear in the positions. The central pose itself has the required additional symmetry. Thus (1) gives spatial $C^2$ including the poles and mirrors, and continuity in that topology including all the time knots. The common polar first jets remain unchanged and the actual pole heights are linear interpolations, larger than the proposed tube radius.

## A joint space and time enclosure

Use [the full polynomial interval checker](https://github.com/Rogerhu12/math-research-public/blob/f17c7b6255e4f18dda1dce82c81bd4c1e74fe98f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f17c7b6255e4f18dda1dce82c81bd4c1e74fe98f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48962632990, archive 16614538550 SHA-256 8fc99801b44e3277ff24af177ad5d9ed6cc92eaf364c3dc34816b6ea75501c44, disks.json SHA-256 9f5cb39c7a06c606084414886f0bc770ca24fa8eadc8571c70649d7c35f210af. Its first two inputs are the same pivot-3.npz and local-1.npz as for the seventeen spheres; the eight further inputs are the table above. The code contains both the Arb construction and the compiled interval subdivision kernel.

Use 240 equal panels per quadrant, divisible by both 24 and 40, the same radial refinement and angular Taylor degree 17 with the odd final remainder. For the reciprocal turn in the waist acceleration the code tightens the whole-panel enclosure of the scaled $i$-th derivative by Taylor expansion from the center. In the angular variable normalized to $[-1,1]$ let $a_j$ denote the $j$-th derivative divided by $j!$ at the center, and $A_j$ the corresponding whole-panel interval. An enclosure for the $i$-th scaled derivative is
$$
        a_i+[-1,1]\left(
         \sum_{i<j<m}\binom ji |a_j|+\binom mi |A_m|\right),
          \qquad m=\min(i+5,17),\quad i<17 .
$$
This is the derivative Taylor formula, with the original interval for order 17. It gives a strictly positive lower bound on the turn whenever divided. The spatial basis and polynomial representation of all six position jets use the same radial Bernstein and angular Taylor rules as for the corrected seventeen poses. The $A,B$ positions are divided by the physical scale for the common unscaled test. Apply the same linear connection and polar divisions before forming the time controls.

The four Bernstein controls for (1) are
$$
          X_i,\quad(2X_i+X_j+4A-4B)/3,\quad
                   (X_i+2X_j+4A+4B)/3,\quad X_j .
$$
The Gram minus the reference $W$ in the normalized first-derivative frame has degree at most six in $s$. At $s=0,1/6,\dots,1$ form its three entries, subtracting $W$ in the spatial polynomial basis, and convert to degree-six Bernstein coefficients with the inverse evaluation matrix enclosed by Arb. This computes intervals for the exact polynomial coefficients, with no sampling assumption on intermediate times. Use angular intervals first, then radial and time subdivision by de Casteljau, taking convex hulls in the remaining coordinates. The test requires positive definiteness of $.000764 W\pm H_j$ for every time Bernstein coefficient $H_j$ of the Gram difference on a leaf. The actual Gram for geometry is enclosed by $W$ plus the hull of these coefficients.

For the other tests write $U,V$ for the two first partials in the normalized frame and $p=V\times U$, $a=\sqrt{\det G}$. The kernel checks positive determinant, positive vertical derivative and
$$
       a\,p_h\cdot F_h>R' |p_h|^2,\qquad
                a G\pm R'(p\cdot F_{ij})_{ij}>0
$$
in the corresponding scaled second-derivative frame, where $R'=.298648/\sigma$, subscript $h$ means horizontal components and the second matrix is tested for positive definiteness. The mixed and angular corrections added to the second derivatives are tangential and the mixed factor is divided by $1-v$ on the ordinary spans. On the last span the horizontal position and horizontal unnormalized normal are both divided by $1-v$ for the first test, the vertical derivative is likewise divided, and the pole factors of the first and second fields are removed polynomially, as in the seventeen-pose test. All the time controls are enclosed before the cross and scalar products.

For clarity about rounding, each conversion from an Arb ball to two binary64 endpoints is tested by strict containment back in Arb. The compiled kernel uses IEC 60559 binary64 with contraction disabled and no fast math. Each elementary endpoint operation or square root expands the rounded pair by
$$
                2^{-49}\max(|l|,|h|)+2^{-1000}
$$
on both sides. With round-to-nearest the padding covers the rounding of the endpoint operation and of the padding and final addition, including subnormal absolute errors. Endpoint extrema of four products suffice for a real interval product. The code checks finiteness and the magnitude ceiling on the expanded operations' input extrema and uses reciprocal and square root only with positive lower bounds. Each time split is applied both to the four position jets and to the **seven** Gram differences. A failed time test can request a tighter spatial decomposition; coverage is counted only on successful returns for the whole cell.

The four residue classes together completed 240 panels with **1,256,107,747** accepted leaves, no exceptions or uncovered leaves, maximum time depth ten, radial depth eleven and extra angular depth six. The separate initial radius test for the very same $X_0$ is the 282 ppm calculation. Since $5\cdot.298648>1.493202$, the [full cylindrical tube argument](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) proves the claimed reach and embeddings through the entire motion with the needed diameter normalization.

## Simultaneous displacement for a genuine cubic path

The terminal marked test follows from the two opposite labels and the exchanged initial marks as in the seventeen-pose proof. Its lower bound $.89673294540$ exceeds $.6\cdot1.493202$ strictly, so it remains sufficient on a late interval. We justify the unmarked test for the **cubic**, where a label need no longer run on a line.

The final waist contains no open arc of a real algebraic plane curve. On each open angular cell its coordinates consist of the analytic parent oval plus polynomials of degree at most three in $\phi$. The parent has nonconstant turn derivative by its nonzero first harmonic, as established in the [seventeen-parent calculation](./R940-seventeen-whole-thick-spheres-with-one-metric-at-696-ppm.md). The two real position components of the parent are algebraically independent over the trigonometric and angle field by the [primitive computation](./R940-every-finite-polynomial-update-of-the-118-interval-motion-still-admits-a-strict-fixed-metric-improvement.md#independence-of-the-two-horizontal-primitives), applied to this single nonzero phase. Scaling and adding two angle polynomials preserve that independence. The same applies on reflected pieces. Thus any fixed nonzero polynomial on the physical plane has only finitely many zeros on the final waist: on each of the finitely many pieces the composition is analytic past both endpoints and not identically zero.

The last two poses have some waist label in different positions, by the strictly different first harmonics and the periodic analytic parent argument of the seventeen-sphere proof. That label follows a nonconstant pair of polynomials in time on the last span. Its planar path lies on a nonzero polynomial equation, for example by linear dependence of enough monomials in two polynomials of degree at most three. Hence it visits the final waist only finitely often. The zero-height section is exactly the waist by the strict vertical test. The image thus differs from the terminal image in a punctured late interval. By the [finite-placement argument](./R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class), only finitely many images with the prescribed symmetries are congruent to the initial one. Continuity excludes all of those other than the terminal one sufficiently close to the end. This gives the two requested displacement inequalities at the same times.