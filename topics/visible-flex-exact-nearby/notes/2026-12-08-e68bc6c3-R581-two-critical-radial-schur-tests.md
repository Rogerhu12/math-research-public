# Two complete meridians in the positive radial Schur loss

Use the actual R580 volume and the 4,119 degree-six cells. Write the
three flux coefficients obtained by putting a fixed polynomial trial
$r$ in the scalar form as $f_d,f_a,f_v$. They test $z_\tau,z_\theta,z$
respectively. The zero-end radial complement consists of $z$ with
$z_\tau$ orthogonal in time to degrees zero through five at every
material angle. Integration by parts makes $z$ and $z_\theta$
orthogonal through degree four. Each cell has
$\|z\|\le(h/11)\|z_\tau\|$ and
$\|z_\theta\|\le1062(h/11)\|z_\tau\|$.
Thus arbitrary time polynomials $p_d,p_a,p_v$ of degrees at most
5,4,4 may be removed. If the residual coefficient norms are $b_d,b_a,b_v$,
the squared test bound in the dual radial energy is
$$ [b_d+(h/11)(1062 b_a+b_v)]^2/.0998. $$
This includes the full 355-mode trial and test spaces on each cell.

The checker works on each common subinterval of a signed cubic symbol
and a radial cell. The original field envelope and all four compression
radii add $e_d\|r_\tau\|+e_s\|r_\theta\|$ to the first residual norm,
$e_s\|r_\tau\|+e_a\|r_\theta\|$ to the second, and $e_v\|r\|$ to the
third. The stored trial and its derivative have degrees six and five.
The squared polynomial residuals therefore have time degree at most
18. Ten-point Gauss integration is exact, and the ten nodes are
bracketed using rational signs of the tenth Legendre polynomial.
The 4,096 angular samples enclose the quadratic angular integral:
the true polynomial flux has degree at most 1,062 in $3\theta$.
Rounded fitting values at the angular nodes define the real trigonometric
interpolant with cosine Nyquist term. At that highest frequency the
discrete square overestimates the continuous square. All lower Fourier
squares have their exact physical weight. This justifies using the
rounded fit without a stability condition on the fitting map.

On one cell let $0\preceq L\preceq H$ be the true radial Schur loss
and the earlier midpoint/half-jump majorant, with their common
$1+1/8$ load factor included. The remaining scaled physical parameter
penalties and the two trace gauges keep their previous estimates.
Select the restrictions of one or both trials as the columns of $Q$.
Let $G=Q^*HQ$. For a pair of measured diagonal bounds $s_1,s_3$ on
$Q^*LQ$, use $S=2\operatorname{diag}(s_1,s_3)$ by positivity. For one
trial, $S=s_i$. With $c>1$ one has
$$
L\preceq cH-c(c-1)HQ[(c-1)G+S]^{-1}Q^*H.
$$
On the support of $H$ apply $(c-x)^{-1}\le(c-1+x)/(c(c-1))$ for
$0\le x\le1$ to $H^{-1/2}LH^{-1/2}$. Compress the resolvent to the
columns $H^{1/2}Q$ and complete a square. This yields the displayed
ordering on the whole cell. Cells for which the selector uses no
column keep the original $H$. The choice of columns and $c$ uses
only the frozen cell Gram and the measured diagonal bounds. The
two endpoint heights and five internal radial coefficients form one
coupled local array during this update. Subsequent elimination
therefore keeps every high-to-low return and both physical load
columns.

The same meridians are columns 1 and 3 of the complete trace trial
in run 47958852789. The full signed linear contributions of the
unknown P24 scalar on the mixed $1,3$ and diagonal $3,3$ tests are
smaller than $1.207194\,10^{-7}$ and $1.614450\,10^{-7}$,
respectively, on the volume. These use 27,379 common intervals per
pair in run 47974147119 with energy $4.505093\,10^{-11}$. Endpoint
terms and the other physical coefficients are charged separately.

[Zero-test integrals and angular energies](r508_physical_material_integral/material_terminal_two_zero_tests.py) ·
[Complete local comparison](r508_physical_material_integral/material_terminal_joint_radial_border.py) ·
[Earlier full signed comparison](2026-12-08-e68bc6c3-R581-signed-tests-in-the-ordered-comparison.md)

## Complete integrals

Run 47980470665 finished all eight disjoint parts. The sums of the
positive radial losses before the independent $9/8$ load factor are
below $5.269058\,10^{-11}$ and $4.938644\,10^{-11}$, respectively.
Adding the remaining physical and compression costs to the signed
linear tests bounds the entire signed volume error relative to the
cubic comparison on trials $(1,1),(1,3),(3,3)$ by
$6.973075\,10^{-7}$, $6.232999\,10^{-7}$ and
$6.520909\,10^{-7}$. The raw boundary changes stay in the endpoint
comparison. They are independent of these volume costs.

The following ranges are squared material $H^1$ energies. The
unnormalized real cosine coefficients have weight one at zero and
one half otherwise. The value and angular terms use the exact
Legendre masses; the radial terms use the masses of the differentiated
basis. Summing their directed enclosures gives the following ranges
for the literal polynomials.

| physical angular index | trial 1 | trial 3 |
| --- | --- | --- |
| 0–46 | (.010484990364,.010484990365) | (.197489071320,.197489071323) |
| 47–128 | (5.9068263440,5.9068263441) | (7.1086422677,7.1086422679) |
| 129–256 | (25.0192318657,25.0192318661) | (23.0422649958,23.0422649961) |
| 257–354 | (33.6863686607,33.6863686610) | (31.0446589143,31.0446589146) |

Run 47981877678 summed the dyadic per-mode interval endpoints as
rationals. The five largest angular energies occur at
332, 353, 326, 297, 301 for trial 1 and 337, 347, 334, 342, 314
for trial 3. Each reported angular band and root index refers to
the material trial, whose normalization uses the reference trace.
