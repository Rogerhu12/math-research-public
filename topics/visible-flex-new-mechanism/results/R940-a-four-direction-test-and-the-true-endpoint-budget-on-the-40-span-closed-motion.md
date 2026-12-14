# A four-direction test and the true endpoint budget on the 40-span closed motion

## Motion and data

Take the [123 compact terms and full physical construction](./R940-one-material-tensor-for-the-72-control-sphere-motion-with-a-sharp-two-pose-test.md). Replace the entire additional displacement array on the 72 first-half vertices by the finer array below. Interpolate the additional field affinely on each of the 71 links, and use the same exchange and reversal on the second half. Keep the three spatial mirrors and the exact quintic Hermite lift of the three polar profiles. In the tensor product basis use 40 equal angular spans per quadrant. From the preceding list of 29 radial knot indices insert $\lfloor(i+j)/2\rfloor$ between each consecutive $i,j$ with $j-i>2$. This gives 49 radial knots, 5646 independent cubic controls and three polar controls at each vertex. The [exact position reader](../scripts/r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds.py) checks the middle exchange on the new control values. The same waist, polar and time compatibility argument gives continuity in spatial $C^2$.

The [position search](../notes/R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md#a-larger-actual-displacement-with-finer-angular-corrections) produced lifted-pressure.npz in [run 49242226860](https://github.com/Rogerhu12/math-research-public/actions/runs/49242226860), job 151491281347.

| Object | SHA-256 |
|---|---|
| Archive 16732352722 | 4c2b145314708201b4ed5a1fa6118386739a26d347de0f25bc628192b0638867 |
| File | 0d04243d5ee08d40b134c2cce2d3b67806b839371e407768d48b64a28eb7501b |
| $72\times5649$ little-endian binary64 row-major position array | 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566 |

## Four physical times at one material point

**Proved by interval arithmetic.** Any comparison metric for this motion has maximum relative spectral error strictly above $77.38572275$ ppm. The [point verifier](../scripts/r940_exact_endpoint_half_chords_and_a_two_pose_test_of_the_40_span_correction.py) at 0f47b39e21b292481b737b21ef27f8a37c09b7f6 uses
$$
          v=.27245,\qquad 480\phi/\pi=110+2/9 .
$$
Use $w_k=(\cos(k\pi/4096),\sin(k\pi/4096))$ in the material frame $(\partial_v/L,\partial_\phi/C)$ and write $P_k=w_kw_k^\top$. For the first two rows below, take the unique convex combination of their $P_k$ lying on the chord between the last two $P_k$. Use the weights of this same intersection on the second chord for the last two rows. This defines the weights exactly.

| Group | Link time | $k$ | Weight to within $10^{-12}$ |
|---|---:|---:|---:|
| Upper | 140 | 3047 | .016184826545 |
| Upper | 97.2 | 3813 | .983815173455 |
| Lower | 3 | 3729 | .602701753616 |
| Lower | 9 | 3916 | .397298246384 |

Explicitly, in the two coordinates $(P_{11},2P_{12})$ let the four points be $a,b,d,e$ in order. The first and third weights solve
$$
               (a-b)x+(e-d)y=e-b .
$$
The two-by-two determinant is nonzero and both weights are strictly between zero and one, by direct interval evaluation. Equality of traces supplies equality of the remaining matrix entry. The weighted squared lengths of the indicated physical directions in each group, before the common spatial scale, satisfy
$$
 \begin{aligned}
 .9676933687629179569&<A<.9676933687629179571,\\
 .9675436090506952515&<B<.9675436090506952518 .
 \end{aligned}
$$
A single material tensor gives identical weighted prices on the two sides. The [matching-direction inequality](./R940-two-matching-directions-or-four-crossing-directions-determine-the-optimal-common-metric.md) gives $10^6\epsilon\ge10^6(A-B)/(A+B)>77.38572275$. This argument does not assume optimality of the directions.

At this material point alone, the following symmetric matrix entries in order $11,12,22$ in the same frame and units pass the 79 ppm comparison for the full time interval.

```
0x1.fadb1bc283a4ep-1
0x1.68633a6d06de7p-5
0x1.da73ae2d7f61dp-1
```

The matrix is suggested by the [finite center computation](./R940-a-coordinate-independent-common-metric-from-finitely-many-time-Bernstein-inequalities.md). The verifier treats its entries as exact binary rationals and checks the two strict signs by time Bernstein control tests, passing with 146 leaves at maximum depth four. All these checks and the next traces are in [run 49248588561](https://github.com/Rogerhu12/math-research-public/actions/runs/49248588561), job 151512654049.

## Separate endpoint and marked-pair estimates

**Proved by interval arithmetic.** Evaluate the actual new positions at the two waist axis labels, restoring the physical scale. Write $X_i,Y_i$ for the two axial half-chords at link time $i$. Using the exact first and last angular endpoints on the first radial span gives
$$
 \begin{aligned}
 1.3352075316787336 &< X_0 <1.3352075316787337,\\
 .4387227710397193 &< Y_0 <.4387227710397194,\\
 1.3344148483559148 &< X_1 <1.3344148483559149 .
 \end{aligned}
$$
The original short material pair therefore changes from $Y_0$ to $X_0$ by the exchange at the final pose. In particular
$$
             X_0-Y_0>.896484760639,\qquad X_0-X_1>.000792683322 .
$$
These are direct endpoint estimates. No inheritance of the old $.000107$ endpoint window is needed.

Consequently, if this family is embedded and $D_0\le2.986716$, there is a common time with $\delta_{\rm mat}>.300157 D_0$ and $\delta_{\rm E}>0$. Indeed on the last link the marked half-chord covers $[X_0-.0000005,X_0]$, and $.896484760639-.0000005>.300157(2.986716)$. Its increase lower bounds the marked displacement by the triangle inequality. The half-chords are critical values of the radial function by mirror symmetry. Avoid the measure-zero critical values of the initial radial function on this positive interval. The images have unique inversion center zero, so such a value excludes congruence as in the [original mark argument](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md).

## Why the two-time and four-time tests must be distinguished

**Proved by interval arithmetic at the same material point.** On the complete grid of 711 times $t=j/5$, $0\le j\le710$, every single-direction pair gives a necessary tolerance strictly below 77.26 ppm. Four directions on this grid give the strictly greater lower bound $77.38572275$ above. In particular the four-pose phenomenon occurs on this physical input even when every pair on the grid is allowed every material direction.

The [pair verifier](../scripts/r940_refine_the_steep_material_cell_and_check_the_full_two_time_price_on_the_lifted_control.py) at 218a87a4cee5663b713166d84e36a9884f349194 checks all 505521 ordered grid pairs. For the two true Gram matrices $G_i,G_j$ it checks
$$
          (1+\sigma)G_i-(1-\sigma)G_j\succ0,\qquad
          \sigma=77.26\cdot10^{-6} .
$$
The positive leading entry and determinant are tested using Arb. This is precisely the strict one-direction price inequality simultaneously for every direction.

Between those times the maximum is larger. With the same convention for directions, time $97.15$ against time $3$ at $k=3764$ gives a one-direction lower bound exceeding $77.55963749$ ppm. With twentieth-link times the following crossing gives a still higher **lower bound on the complete family**, strictly over $77.63997766$ ppm.

| Group | Link time | $k$ | Weight to within $10^{-12}$ |
|---|---:|---:|---:|
| Upper | 140 | 3026 | .013931355371 |
| Upper | 97.15 | 3796 | .986068644629 |
| Lower | 3 | 3730 | .686286221884 |
| Lower | 9 | 3914 | .313713778116 |

Use the same exact intersection definition of the weights as above. The upper weighted price lies between $.9664335013308466945$ and $.9664335013308466948$. The lower lies between $.9662834452302791919$ and $.9662834452302791922$. Apply the same price ratio. The full-interval pair test with threshold 77.3857 ppm did not pass, as is required by the larger single-direction value. The pair-versus-four strict separation asserted above is for the entire fifth-link grid. The calculation is [run 49249730829](https://github.com/Rogerhu12/math-research-public/actions/runs/49249730829), job 151516471535.

## The separation persists for continuous time

**Proved by interval arithmetic.** At the same material point let $p_2$ be the largest price in ppm obtained by comparing one fixed direction at any two real times in $[0,142]$. Let $p_*$ be the infimum in ppm of the worst spectral error over time at this point, over positive definite tensors. Then
$$
 77.57276264 < p_2 < 77.60 < 77.64180913 < p_* < 77.68 .
$$
In particular there is a strict obstruction invisible to all two-time tests on this entire trajectory at this point.

For $p_2$ the [continuous pair verifier](../scripts/r940_test_the_two_time_directional_pressure_on_every_link_pair_of_the_real_four_contact.py) at cb671218a9f9b6784bb23350286d464bb621631a checks the same strict matrix inequality at $\sigma=77.60\cdot10^{-6}$ on all $142^2=20164$ ordered pairs of links. On each rectangle the controls of the difference are exactly the differences of the two univariate time Bernstein controls multiplied by their respective factors. These lie in the positive definite cone after alternating midpoint subdivisions of the two variables as needed. The number of accepted rectangles is 20244 and the maximum total depth is eight. Positivity in between follows from convexity. The single direction $k=3762$ at times $97.14$ and $3$ gives the lower bound on $p_2$.

For $p_*$ use the same intersection construction with this input.

| Group | Link time | $k$ | Weight to within $10^{-12}$ |
|---|---:|---:|---:|
| Upper | 140 | 3026 | .013427645613 |
| Upper | 97.14 | 3791 | .986572354387 |
| Lower | 3 | 3730 | .711547934646 |
| Lower | 9 | 3914 | .288452065354 |

The weighted prices lie in $(.9660562544208111833,.9660562544208111835)$ and $(.9659062533565223017,.9659062533565223020)$. The exact intersection and direct ratio calculation give $10^6(A-B)/(A+B)>77.64180913$. For the upper bound use this single exact binary matrix at this label in the same units.

```
0x1.fadb7df819614p-1
0x1.686b03f45cf49p-5
0x1.da7373a67fb21p-1
```

The two spectral comparison signs pass on 151 time leaves at maximum depth eight. All data in this section are checked by [run 49250709284](https://github.com/Rogerhu12/math-research-public/actions/runs/49250709284), job 151519762942. The lower bound for $p_*$ is also a lower bound on the whole surface. The two upper bounds in this section concern only the specified material label.

## The entire material sphere and time interval

**Proved by interval arithmetic.** The full physical family has one smooth comparison metric with relative spectral error strictly below 79 ppm. Its initial diameter is below $2.986716$ and its reach at all times is at least $.298672>.1D_0$. At one time both $\delta_{\rm mat}>.300157D_0$ and $\delta_{\rm E}>0$ hold. The error lower bound on this same motion is $77.64180913$ ppm.

The [complete verifier](../scripts/r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds.py) at 5534ecee304d8d8ef1285791b867b3cb5ff4920c uses the exact array above and checks the common middle exchange of its horizontal, vertical and polar displacement controls. The full 240 angular intervals are compatible with the 40 control spans because each new span is partitioned into six of these intervals. The 49 radial knots belong to the same 102-span verification mesh as before. Thus the [direct tensor product proof](./R940-a-free-common-tensor-on-the-entire-79-target-motion-and-two-enclosed-physical-prices.md#joint-verification-on-the-full-motion) applies on the unchanged fine mesh. No truncation to the old correction space is made.

Specifically, take the 313 differential arrays of that proof, including the original reference differential and both angular labels in the pair. Use the same reversal of the local angle and angular derivative, cancellation at the pole, and three-variable Bernstein products. For each angular and radial coefficient the two strict matrix inequalities use a single trial tensor on all 650 time coefficients, allowing midpoint subdivisions in time. Convex combination in radius and angle gives a pointwise common comparison on all 142 links. The [finite-control theorem](./R940-a-coordinate-independent-common-metric-from-finitely-many-time-Bernstein-inequalities.md) with time depth nine gives the asserted smooth metric. For a definite $C^1$ choice one may use the same depth nine and tolerance 79 ppm in its logarithmic determinant construction.

[Run 49248181893](https://github.com/Rogerhu12/math-research-public/actions/runs/49248181893) divides indices $0\le j<120$ by parity and pairs each with $239-j$, using all $0\le k<102$. The geometric checks run on both members of every pair.

| Residue | Job | Paired cells | Counts by bound in ppm | Focal leaves | Output JSON SHA-256 |
|---|---:|---:|---|---:|---|
| 0 | 151511301264 | 6120 | 6119 at 79, 1 at 80 | 1791965 | f36ce58095a9cfaf767f3bfeef44f0ca80f577913a32f1f5960abd0d54f7f133 |
| 1 | 151511300908 | 6120 | 6120 at 79 | 1784529 | 7fe0b38c6dfc31d5970a33fcd16d2b64ca6c18ca937b95062b31a6a65d2046f7 |

Across 12240 pairs the initial calculation accepts 13088 angular boxes and 99185 radial blocks. The single pair with an 80 ppm ceiling is $(j,k)=(110,76)$. The [separate refinement](../scripts/r940_refine_the_single_unsettled_angular_pair_of_the_forty_span_position_motion.py) at d85e121d0d80f1e2fec38381550594700007fca5 makes the center search less conservative, allows up to 130 center trials and increases the available spatial depth. [Run 49258841391](https://github.com/Rogerhu12/math-research-public/actions/runs/49258841391), job 151547352126, obtains the strict 79 ppm bound on this entire pair with six angular boxes, 281 radial tests and maximum angular, radial and temporal depths $1,8,9$. The two matrix tests themselves are unchanged. Attempts at 77.85, 78 and 78.5 ppm were inconclusive. Thus a common choice of 79 ppm works for the entire material surface.

The original calculation also accepts 3576494 geometric leaves over 24480 separate cells. For the geometry use both signs in the same [principal curvature test](./R940-one-material-tensor-for-the-72-control-sphere-motion-with-a-sharp-two-pose-test.md) with radius $.298672$. Each of the full displacements from the original uncorrected position includes the compact terms. Enclose each Cartesian component by the maximum modulus of its six radial coefficients over the whole angular interval, then multiply the Euclidean norm of these three bounds by the physical scale. The result is strictly below $.00014$ on every cell at each vertex. Affine interpolation of the displacements, including along the original cubic links, and the second-half exchange extend this bound to all times.

The strict spectral comparison gives immersion. The [one-sided position criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) now applies since $.00014<.0002174$ and $.2986651<.298672<.30$. This proves embedding and the full reach bound. Also $D_0<2.986436+2(.00014)=2.986716$, so $.1D_0<.2986716<.298672$. The separate endpoint and marked-pair calculation above applies, without requiring the old $.000107$ displacement allowance at either endpoint.

## Stronger geometry at every time

**Proved by interval arithmetic.** The same physical array has $D_0<2.98646$, $|Y_t|<2$ and reach at least $.298749$ on the entire family. In particular the ratio of reach to initial diameter exceeds $.100034$. The endpoint and critical-value argument above now gives a common time with $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$.

The [radius and size verification](../scripts/r940_global_curvature_and_size_for_all_equivariant_ambient_cubics_on_the_forty_span_motion.py) at 2a5ab0d63d0f87679dcab3649a20b3c7a626e67b is [run 49257060007](https://github.com/Rogerhu12/math-research-public/actions/runs/49257060007). For the initial pose form the exact radial Bernstein product for its squared norm on each cell, bound the angular polynomials by intervals and subdivide in radius or angle as needed. The squared radius lies strictly below $1.49323^2$ everywhere. For every original affine vertex and every cubic time control, bound each component by the maximum absolute radial coefficient on the angular interval. The norm of the three component bounds is below two after physical scaling. Convexity gives the entire temporal bound.

| Parity of $j$ | Job | Cells | Initial leaves | Geometry leaves | Unresolved sign tests | Output SHA-256 |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 151541302798 | 12240 | 12271 | 1904665 | 4 | f08e35aa4e16ee72b9e98545f7906cc0153111d7bee5cd0c27370ca09d897e4a |
| 1 | 151541302336 | 12240 | 12272 | 1900387 | 0 | b9f1e93e3765d8be2489ea1675b8fa533fc922b3bff856abb17084401afc002e |

The complete signed curvature check at radius $.29895$ is conclusive except at $j=4$, $k=19,20$, links 30 and 31. The [independent strip check](../scripts/r940_refine_the_small_curvature_strip_at_links_30_and_31_of_the_forty_span_motion.py) at 61e71352bc04c023bf31956a1a120f287fdd1098, [run 49262659447](https://github.com/Rogerhu12/math-research-public/actions/runs/49262659447), job 151560320006, covers $0\le j<10$, $16\le k<24$. It reruns every time link in both unresolved cells at $.298749$, accepting with 259 and 241 leaves respectively. Acceptance at the larger radius elsewhere implies the same bound at the smaller one. An inconclusive test at a larger radius gives no upper bound. The displacement and immersion already checked above allow the same one-sided criterion at $.298749$.

## A uniform class of non-affine position changes

Let $Y_t$ be this 40-span motion. Use the stricter geometry bounds above. Set $p=7\cdot10^{-6}$ and take any continuous family of maps
$$
     H_{t,r}(x)=x_r\left(1+a_r(t)+\sum_{j=1}^3 b_{rj}(t)x_j^2\right),
       \qquad |a_r|,|b_{rj}|\le p.                                     \tag{3}
$$
Set all coefficients to zero at the two endpoints. Then the family $H_t\circ Y_t$ consists of embeddings continuous in spatial $C^2$. Every reach is strictly greater than $.298659>.1D_0$. At one common time $\delta_{\rm mat}>.30018D_0$ and $\delta_{\rm E}>0$. This conclusion is uniform in the functions in (3). Spectral fit of each modified motion requires a separate check.

### Bounds on the world map

Drop $t$ in the notation. Write $u=H-I$, where $I$ is the identity. On $|x|\le2$,
$$
           \|Du\|\le 13p=.000091=:\alpha,\qquad
           \|D^2u\|\le12p=.000084=:\beta .
$$
Indeed the diagonal part of the first derivative has norm at most $p(1+|x|^2)$. The other part is $2\operatorname{diag}(x)b\operatorname{diag}(x)$, whose operator norm is bounded by its Frobenius norm, at most $2p |x|^2$. On two unit input vectors $v,w$ the second derivative is a sum of three vectors with components
$$
  2v_r\sum_j b_{rj} x_j w_j,\qquad
  2w_r\sum_j b_{rj} x_j v_j,\qquad
  2x_r\sum_j b_{rj} v_j w_j .
$$
Each vector has norm at most $2p |x|$ by Cauchy–Schwarz.

For a convex region containing the original surface, these derivative bounds give the useful general reach estimate
$$
       \operatorname{reach}(H(Y))
       \ \ge\ \frac{b(1-\alpha)^2}{1+\alpha+b\beta},
             \qquad 0<b\le\operatorname{reach}(Y),\quad \alpha<1 .       \tag{4}
$$
Every image chord length is bounded below by the old length times $1-\alpha$, by integrating $Du$ on the chord, so it preserves embedding. For a unit normal $n$ to $Y$ at $x$, the new normal is $DH(x)^{-\top}n$ divided by its length. This length is at least $1/(1+\alpha)$. Decompose the image chord $H(y)-H(x)$ into $DH(x)(y-x)$ and a remainder of norm at most $\beta|y-x|^2/2$. Its absolute component on the new unit normal is therefore at most
$$
          \left(\frac{1+\alpha}{b}+\beta\right)\frac{|y-x|^2}{2}.
$$
This proves (4) by the two-sided chord criterion. Substituting $b=.298749$ gives the claimed $.298659$ bound.

### The common displacement time

The endpoints are unchanged. Every $H_t$ still commutes with the three reflections. On the penultimate axis the half-chord differs from $X_1$ by at most $pX_1(1+X_1^2)<.000056$. Hence the same final half-micro-unit interval in the endpoint proof is covered. The unchanged endpoint gain gives $\delta_{\rm mat}>.30018D_0$ on this interval since $.896484760639-.0000005>.30018(2.98646)$. The same critical-value argument for $\delta_{\rm E}$ applies.

For the [cubic fit program](../scripts/r940_equivariant_world_cubic_deformations_of_the_forty_span_positions_and_the_independent_focal_retest.py), there are twelve coefficients at each of the 72 first-half vertices, linearly interpolated in time and reflected with exchange on the second half. This is a concrete finite-dimensional instance of (3) when the 7 ppm coefficient bound is respected and the center obeys the indicated exchange condition. The bound (4) also applies with other non-affine maps having the same derivative bounds on the enclosing ball.