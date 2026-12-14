# All physical areas after exact mirror calibration from one integrated form per cell

**Proved by interval arithmetic.** On the [three-scale motion matching every intrinsic mirror edge](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md), let $A_t$ be physical surface area. For the entire closed sphere, including every intermediate time,
$$
             -.000272862<A_t-A_0<.000557637,
       \qquad \max_t A_t-\min_t A_t<.000732 .                         \tag{1}
$$
The smaller width in the second assertion uses cancellation of a shared reference, as shown below. In particular each required change to reach the midpoint of the two actual area extrema is less than $.000366$ in absolute value. Together with the independent [five-time true integral](./R940-the-real-area-obstruction-after-three-exact-physical-mirror-lengths-even-with-unrestricted-registration.md), this puts the area-only lower test
$$
                 \max_{s,t}\frac{A_t-A_s}{A_t+A_s}
$$
strictly between $7.287$ and $15.88$ ppm. The upper endpoint bounds this one test. It gives no upper estimate of the pointwise strain.

## One frozen cofactor shared across physical positions

Use the [40-span motion](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md). Write $W$ for its true unscaled **initial** Gram tensor and $G_t$ for the physically calibrated Gram tensor. The common 79 ppm bound for unscaled positions and the log-scale bound $.0000332$ imply
$$
 \left\|W^{-1/2}(G_t-W)W^{-1/2}\right\|_{\rm op}
   \le e^{2(.0000332)}\frac{1+.000079}{1-.000079}-1
   <\delta=.000225.
$$
The area comparison with a frozen positive two-by-two matrix $M$ is the [constant cofactor estimate](./R940-the-first-and-last-affine-pieces-change-area-by-less-than-five-ppm-upwards.md). Write
$$
 P_M(G)=\frac{\operatorname{adj}(M):G}{2\sqrt{\det M}},\qquad
 S_M(W)=\tfrac12\sqrt{\det M}\,
 \big(\lambda_{\max}-\lambda_{\min}\big)(M^{-1/2} W M^{-1/2}).
$$
Then
$$
 \big|\sqrt{\det G_t}-\sqrt{\det W}-P_M(G_t-W)\big|
 \le \delta S_M(W)+\frac{\delta^2\sqrt{\det W}}{2(1-\delta)}.           \tag{2}
$$
Indeed the first variation at $W$ has the displayed quadratic remainder by applying the arithmetic-geometric mean difference to its two relative eigenvalues. The difference between that first variation and $P_M$ has nuclear norm $S_M(W)$ after conjugation by $W^{1/2}$. Its two eigenvalues are $\sqrt{\det M}(\sqrt{\lambda_{\max}\lambda_{\min}}-\lambda_i)/2$.

The spatial computation uses every one of the 240 angular panels and 102 radial spans, reflected to the other seven octants. As in the earlier tensor proof the columns are scaled by the two material units, with the angular pole factor $1-v$ cancelled on the final radial span. The corresponding positive measure in the integration restores all these units and factors, including the physical position scale squared. We use this convention for every spatial integral below.

On each panel-span rectangle, split the initial derivative coefficient nets into 16 radial and 8 angular intervals by de Casteljau subdivision. For each small rectangle enclose $W$ by taking interval hulls of the derivative coefficients and forming their three scalar products. Choose the matrix of binary midpoints of the three enclosures, checking strict positivity. With
$$
 M=\begin{pmatrix}a&b\\b&h\end{pmatrix},\qquad
 W=\begin{pmatrix}p&u\\u&v_2\end{pmatrix},
$$
the squared spread is
$$
 S_M(W)^2=\frac{(hp-av_2)^2/4+(au-bp)(hu-bv_2)}{ah-b^2}.
$$
All integrals of the resulting positive upper bounds use the exact subcell measure, with the mean of the linear polar factor on the last span.

## A shared positive form on the 48 spatial coefficients

For a given world coordinate write its two rescaled derivative components in the tensor Bernstein basis of radial degree five and angular degree three. This gives $2\cdot6\cdot4=48$ coefficients. Use the same angular enclosure as the full 79 ppm certificate, putting the tail beyond degree three into each of the four controls. Hence the contained coefficients can depend on the argument. We account for this separately.

To integrate the quadratic form $P_M$ on the outer product of this derivative pair, first form the moments of each of the three cofactor entries against degree-ten radial and degree-six angular Bernstein polynomials, summing over the small rectangles. Here the cofactor includes the multiplier $1/(2\sqrt{\det M})$. The integral of $B_i^n$ from zero to $z$ is
$$
             \frac1{n+1}\sum_{k=i+1}^{n+1} B_k^{n+1}(z).
$$
On the polar rectangle with radial coordinate $x$ in $[0,1]$, use $(1-x)B_i^{10}=(11-i)B_i^{11}/11$ and put the other factor of the radial span width into the outer weight. The ordinary Bernstein product rule
$$
 B_i^n B_j^n=\frac{\binom ni\binom nj}{\binom{2n}{i+j}} B_{i+j}^{2n}
$$
then gives a single integrated symmetric positive form $T$ on the 48 coefficients for that panel-span. It serves every time and all three world components.

### Coefficient and arithmetic error

For columns of two time controls define $a_1,a_2$ as the maximum absolute spatial coefficient bounds, including their binary midpoints, and $e_1,e_2$ as the maximum absolute deviations from the respective midpoints. Let $N$ be the integral of the sum of the absolute values of all four matrix entries of the frozen cofactor. Positivity and partition of unity of the Bernstein basis bound the variation of the true bilinear integral from using the two midpoint polynomials by
$$
                             N(a_1e_2+a_2e_1).
$$
This uses absolute values **before** spatial integration, since the tails can vary. For the fixed midpoint polynomials write $T_0$ for the binary midpoint matrix and let $D$ bound the sum of absolute radii about it. Let $E$ bound the sum of absolute entries of $T_0$. The extra charge in the program is
$$
                         a_1a_2(D+10^{-12}E)+10^{-250}.
$$
Indeed a bilinear form evaluated by the two nested length-48 dot products has fewer than 200 rounding operations along any one contribution. Even allowing $2^{-52}$ per operation, the product of the relative-error factors differs from one by less than $10^{-12}$. Both operands and matrix entries are bounded by $10^5$. The accumulated absolute underflow allowance is then below $10^{-250}$ even charging $10^{-307}$ for each operation with a tiny result and multiplying by all subsequent operand bounds on its path. The kernel uses ordinary binary64 arithmetic with fast math and fused contractions disabled, and the same enclosing arithmetic as the tensor calculation for all coefficient bounds and final interval operations.

## Full time interval

On each of 43 affine and 28 cubic links in the first half, integrate every time Bernstein coefficient of the three world-component forms using the corresponding temporal Bernstein product rule of degree one or three. This uses $44+28\cdot4=156$ sets of position controls and gives $43\cdot3+28\cdot7=325$ integrated coefficients per world component. Denote the resulting three unscaled contributions by $p_i(t)$. For log scales $z_i(t)$, enclose
$$
                p(t)=\sum_{i=1}^3 p_i(t)+
                        \sum_{i=1}^3 (e^{2z_i(t)}-1)p_i(t).
$$
Form the first sum coefficientwise before taking any hull. Subdivide each link to depth six, applying the [same edge and Jacobian estimates](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md) on the shared time subintervals. As in that proof, enlarge the linear log-scale answers by $1.11\cdot10^{-8}$ on both sides to include the true nonlinear solutions. This bounds the real functions even between all control times. Exchange on the second half preserves physical area.

The computation gives
$$
    \int S_M(W)<.218255,\qquad \int\sqrt{\det W}<23.23594,
    \qquad .00004969565<L<.00004969567 ,
$$
where $L$ denotes the computed upper allowance in (2), integrated over the whole sphere. There is one constant $C_0=\int(\sqrt{\det W}-P_M(W))$ such that
$$
                         A_t=C_0+p(t)+e_t,\qquad |e_t|\le L.
$$
For each link the program subtracts the interval for $p(0)$ and adds $[-2L,2L]$ to the hull for $p(t)$. The smallest resulting endpoint exceeds $-.000272862$ on link 52, and the largest is below $.000557637$ on link 38. This gives the first part of (1). For the second part, the hull across the links **before** these two operations has width at most
$$
                         .000557637+.000272862-4(.00004969565).
$$
Indeed subtracting the same interval can only increase width, and adding the symmetric remainder expands it by at least the indicated amount. Thus the true area range has width at most this number plus $2(.00004969567)$, less than $.000732$. The small outward rounding in the ball operations preserves these inequalities. The independently proved $A_0>23.06083473$ and (1) give the claimed upper bound for the area test.

## Reproduction

### Corrected joint run using every angular remainder

Use the [recomputed physical integrals and arc lengths](https://github.com/Rogerhu12/math-research-public/blob/20a26af37fa214545ddcbbb52922da6faea20241/topics/visible-flex-new-mechanism/scripts/r940_joint_signed_arc_remainders_and_all_unrounded_time_controls_of_the_true_area.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/20a26af37fa214545ddcbbb52922da6faea20241/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 20a26af37fa214545ddcbbb52922da6faea20241. This is the run for all the quantitative claims in (1). See [run 49395921220, job 152032357134](https://github.com/Rogerhu12/math-research-public/actions/runs/49395921220/job/152032357134). It uses the [corrected angular quadrature](https://github.com/Rogerhu12/math-research-public/blob/20a26af37fa214545ddcbbb52922da6faea20241/topics/visible-flex-new-mechanism/scripts/r940_all_odd_remainder_intervals_in_the_physical_three_mirror_length_calibration.py), paying for the full radius of every odd coefficient before taking an angular integral. The spatial area program already pays all variable tails against absolute coefficient bounds as shown above. The source checks the displacement array digest, original parameters and full panel coverage. The sums use interval endpoints with Arb.

The integrated allowance was enclosed by $4.96956600534\cdot10^{-5}\pm5.10\cdot10^{-17}$. The overall lower endpoint on link 52 exceeds $-.000272861525860$, and the upper endpoint on link 38 is below $.000557636492505$. Thus the original rounded constants and the $.000366$ half-width remain valid. The new archive records lower and upper endpoints separately.

| Object | SHA-256 |
|---|---|
| Archive 16811559712 | 6636ba281d5d8b45287b10f6ce0cdbd6197d55dace6330b2d4c721f5ea2727bc |
| File area-control.json | f41bc558f87ca1b5823c4d9f99809e5a892885ec7a9a3d83c27f09fb6113b799 |

### Earlier run superseded for the arc and combined estimates

The original arc step canceled odd powers even when an interval remainder could vary with the argument. A [first re-evaluation](https://github.com/Rogerhu12/math-research-public/actions/runs/49393782295) combined the repaired arc lengths with the original **formatted** area balls. Re-reading the printed balls enlarged the enclosures and only gave a range from about $-.000443$ to $+.000703$. Those serialized balls do not suffice to recover (1). This is why the corrected computation repeats the spatial integration and evaluates the final range before formatting the aggregate intervals. For traceability, the following original archive is kept as a historical record.

See [the full position, area and arc program](../scripts/r940_a_single_positive_spatial_integration_form_for_the_whole_area_path_after_mirror_matching.py) at aceaa7927ed0248e419d44298a4ff7091661086e, [run 49268409961](https://github.com/Rogerhu12/math-research-public/actions/runs/49268409961), job 151580038527.

| Object | SHA-256 |
|---|---|
| Archive 16741354419 | b38638ba3d6ec9ac2798dfd4f46e271f5a06e730c322800ad20b18caa309e23b |
| File area-control.json | da44831f467359db3308fefdb1918a612b0cb26815ed5b59fbe0f3acb46af96f |