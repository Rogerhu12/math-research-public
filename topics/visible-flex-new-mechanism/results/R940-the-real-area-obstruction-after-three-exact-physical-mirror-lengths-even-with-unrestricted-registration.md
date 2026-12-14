# The real area obstruction after three exact physical mirror lengths

## The obstruction applies to unrestricted material registration

**Proved by interval integration.** Take the [40-span whole sphere](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) with the [three exact physical scale factors](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md), before any other physical change. Even permitting arbitrary independent material diffeomorphisms at each time, and allowing any one fixed comparison metric, its uniform relative spectral error on the full motion is greater than 7.287 ppm. This applies to these particular world images. Changing those images by a fourth scalar is still possible.

Indeed a comparison within $\epsilon<1$ bounds area from below by $(1-\epsilon)$ and from above by $(1+\epsilon)$ times the reference area. Here the exponent is one because the dimension is two and the comparison is on the Gram tensors. Thus any two true physical areas $A>B$ imply
$$
                           \epsilon\ge \frac{A-B}{A+B}.
$$
No assumption about mirror preservation or time regularity of the registration enters. The following enclosures use times in the first half, measured in the original link units. The second half exchanges the horizontal axes while reversing time.

| Link time | Area at rounded linear log scales | Certified physical area |
|---:|---:|---:|
| 0 | $23.0608353\pm5.62\cdot10^{-8}$ | $(23.06083473,23.06083587)$ |
| 3 | $23.0610176\pm1.39\cdot10^{-8}$ | $(23.06101707,23.06101813)$ |
| 9 | $23.0611725\pm1.24\cdot10^{-8}$ | $(23.06117197,23.06117303)$ |
| 37.5 | $23.0611258\pm2.89\cdot10^{-8}$ | $(23.06112525,23.06112635)$ |
| 71 | $23.0608507\pm1.39\cdot10^{-8}$ | $(23.06085017,23.06085123)$ |

These enclosures separate the rows at $0$ and $9$ by the stated amount. These five times suffice for the obstruction. Their extrema may differ from the full-clock extrema.

## The scale error paid in this calculation

Use [the certified integration program](../scripts/r940_true_area_with_calibrated_mirror_arcs_by_uniform_bivariate_analytic_quadrature.py) at 87123103151f8c97c44807a88eb3175c9be0c2ec, [run 49265739694](https://github.com/Rogerhu12/math-research-public/actions/runs/49265739694), job 151570855489. The input positions, complete cubic links, displacement parameters and their digests are those of the 40-span result. The three scale equations prescribe meridian lengths $2.286706$ and the actual unscaled initial waist length.

At each of the five times integrate the two nonzero squared velocity components divided by the norm of that same velocity, on each of the three edges. The scale check uses the [revised edge integration routine](../scripts/r940_all_odd_remainder_intervals_in_the_physical_three_mirror_length_calibration.py) with the same normalized centered variables, now using the denominator at the time in question. The waist Taylor enclosure can depend on the angular variable. Only the midpoints of odd coefficients cancel in its mean, as in the [corrected three-scale proof](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md#interval-computation-of-lengths-and-gradients). Their sum is the length and their proportions give the two nonzero entries in each row of the log-length Jacobian $J$ at log scale zero. Solve the linear equations for the logarithmic target differences using the explicit inverse in the three-scale proof. A binary64 approximation to each answer is checked within $10^{-12}$ by a direct ball comparison. No ball inversion of a guessed nonlinear solution is needed.

For the rounded linear log scales in job 151570855489 use the [separate verification](https://github.com/Rogerhu12/math-research-public/blob/2ab03811aa92f145ea728486dff0bcb5475ec228/topics/visible-flex-new-mechanism/scripts/r940_recheck_both_area_comparisons_after_enclosing_every_odd_mirror_remainder.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/2ab03811aa92f145ea728486dff0bcb5475ec228/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 2ab03811aa92f145ea728486dff0bcb5475ec228, [run 49393782295, job 152024756660](https://github.com/Rogerhu12/math-research-public/actions/runs/49393782295/job/152024756660). The five SCALE outputs of the original job are enclosed by the printed centers with an added $10^{-56}$ radius per component. The direct interval comparisons in CHECK include all odd coefficient radii. The maximum component discrepancies from the linear solutions are respectively below $2.875,3.064,3.462,3.349,3.995$ times $10^{-15}$. This supplies the required $10^{-12}$ checks for the original physical multipliers. The five spatial integrations depend only on these multipliers and the unchanged positions. The separate RANGE output of the revised job uses rounded area controls and plays no role in this proof.

The preceding contraction argument gives a maximum-norm distance at most $10(.0000332)^2$ from this linear answer before rounding to the exact nonlinear log scales. Including rounding, each physical multiplier is therefore within a factor $\exp(\pm1.11\cdot10^{-8})$ of the one used in the quadrature. The two-dimensional Jacobian on every plane is within $\exp(\pm2.22\cdot10^{-8})$. The displayed area intervals include this factor.

## Enclosing the spatial integrals

Use one octant of the actual closed motion, with 240 angular panels and 102 radial spans. Take derivative columns $U,V$ from the same normalized material jets as in the 40-span proof. On the final radial span remove the vanishing factor $1-v$ in the angular column, putting it in the integration weight instead. Convert radial Bernstein coefficients to powers of the centered radial argument $s$, retaining the centered angular power argument $x$. Both variables range over $[-1,1]$. All Taylor remainders remain in coefficient balls. Apply the indicated rounded log-scale exponentials to the two columns. In terms of the source constants, the weight on the cell is
$$
                 16hCL\, q_{\rm scale}^2\,\Delta v\,(a+bs),
$$
where $2h$ is the angular span, $\Delta v$ the radial span and $a+bs=1$ except on the last span, where it equals $\Delta v(1-s)/2$. The integral below is against **probability** measure $ds\,dx/4$, with integrand $(a+bs)|U\times V|$.

### Fixed-polynomial estimate

First freeze each coefficient at the midpoint of its ball. Weight absolute scalar coefficients by $r^{i+j}$ at power $s^i x^j$. For a column $U$, let $p_r(U)$ be the Euclidean norm of the vector whose three components are the sums of the absolute nonconstant coefficients in that component with these weights. On the complex bidisk $|s|,|x|\le r$ this bounds $|U-U_0|$ pointwise by the scalar triangle inequality in each component.

Write $U_0,V_0$ for constant terms and $w=|U_0\times V_0|$. Set
$$
        D_r=|U_0|p_r(V)+|V_0|p_r(U)+p_r(U)p_r(V).
$$
Then $|U\times V-U_0\times V_0|\le D_r$ throughout that bidisk. This uses the complex bilinear cross product and the Hermitian norm, for which $|u\times v|^2=|u|^2|v|^2-|\bar u\cdot v|^2$. It avoids an unjustified replacement of sums of vector norms by norms of component sums.
All these bounds include the midpoint coefficients. The test chooses $(r,n)=(4,9)$ if $D_4<.4w$ and otherwise $(2,17)$ if $D_2<.4w$. Failing both, bisect a spatial variable and repeat, substituting into the weight on radial splits.

For the polynomial $Z=((U\times V)\cdot(U\times V)-w^2)/w^2$ the supremum on the bidisk is at most $.8+.16=.96$, using the bilinear dot product. Thus the branch of $\sqrt{1+Z}-1$ given by its binomial series has modulus at most $.8$ there, since the sum of the absolute scalar binomial coefficients of positive order at $.96$ is $1-\sqrt{1-.96}$. It agrees with the positive real square root after adding one on the real square. By Cauchy's formula its coefficient at $s^i x^j$ has modulus at most $.8/r^{i+j}$.

Apply the tensor product Gauss–Legendre mean with $n$ nodes per dimension. It is polynomially exact through degree $2n-1$ separately in each variable, with positive weights summing to one. Before multiplication by the affine weight a missed term must have $i\ge 2n-1$ or $j\ge 2n-1$. Thus their absolute coefficient sum is bounded by
$$
                    \frac{1.6}{(1-1/r)^2r^{2n-1}}.
$$
On the real square each such monomial multiplied by the affine weight is bounded in absolute value by $(a+|b|)$ times the $(2n-2)$-th power of one of the two arguments. That power has exact integral and exact quadrature value $1/(2n-1)$, so the error for this weighted monomial is at most $2(a+|b|)/(2n-1)$. Since $1.6/(1-1/r)^2\le6.4<2n-1$, the absolute quadrature error on the weighted norm of the frozen polynomial is at most
$$
                            2(a+|b|)w/r^{2n-1}.
$$
The Legendre recurrence is evaluated in ball arithmetic. Each double seed is bracketed by an actual sign change, followed by three interval Newton inclusions. There are $n$ ordered disjoint final intervals in $(-1,1)$, and the usual mean weights $1/[(1-z^2)P_n'(z)^2]$ are enclosed and positive.

### Variable remainders

Let $e_U,e_V$ denote the Euclidean norms of the three-component vectors of sums of absolute radii, without the power weights. On the real square each actual column differs from its frozen polynomial by at most this amount, even if each remainder depends on the arguments. The cross-product norm changes by at most
$$
      e_U(|V_0|+p_2(V))+e_V(|U_0|+p_2(U))+e_Ue_V.
$$
Charge this separately against $a+|b|$. The quadrature itself uses the full coefficient balls and hence contains the value for the fixed midpoint polynomial. All partitions and the sum over the 240 panels are checked in the program.

The 122400 original time-cell pairs gave 74029 integrations at order nine and 70223 at order seventeen. The maximum additional spatial depth was four. The second column in the table quotes the printed linear-scale enclosures. The final column is obtained by applying the multiplicative area factors to those bounds before decimal rounding. This keeps the precision in the printed linear-scale values even when the ball formatter prints fewer digits for a wider final enclosure.