# A two-disk Dirichlet test for arbitrary common metrics and a physical derivative

**Proved.** Let a fixed material disk have a positively oriented boundary angle $\phi$. Let two $C^2$ disk immersions of it have positive metrics $g_0,g_1$ and let $f_i$ be real test functions on their respective images, pulled back to the common disk. It suffices that these functions are Lipschitz with smooth boundary values $b_i$. Write
$$
 E_i=\int |df_i|_{g_i}^2\,dA_i,\qquad
 B=\int_0^{2\pi} b_0(\phi)b_1'(\phi)\,d\phi .
$$
If one fixed positive tensor $g$ has $(1-\epsilon)g\le g_i\le(1+\epsilon)g$ with $\epsilon<1$, then
$$
 B^2\le \frac{1+\epsilon}{1-\epsilon}E_0 E_1,\qquad
 \epsilon\ge\frac{B^2-E_0 E_1}{B^2+E_0 E_1}
$$
when the last denominator is nonzero. The interior registrations can be chosen independently, including changes of the meridional coordinate. The hypothesis that they identify the same material disk and its boundary traces is essential.

Indeed Stokes gives $B=\int df_0\wedge df_1$ after pullback. This identity for Lipschitz functions follows also by smoothing in charts with the smooth boundary values fixed. Pointwise Cauchy in $g$ followed by integral Cauchy gives $B^2\le E_g(f_0)E_g(f_1)$. In a $g$-orthonormal eigenframe of $g_i$ with eigenvalues $a,b$, the energy density matrix relative to $dA_g$ is $\mathrm{diag}(\sqrt{b/a},\sqrt{a/b})$. Its lower eigenvalue is at least $\sqrt{(1-\epsilon)/(1+\epsilon)}$. Applying this twice proves the bound. Equality of Dirichlet minima or an exact conformal parametrization is unnecessary.

For the reflected caps used here, take the upper material disk and the physical normalized waist arclength $\Theta=S_t(a)$, where $S_t(0)=0$, $S_t'=\rho_t/C$. The registration has $\Theta=\phi+\pi t/2$ there. The two physical functions with traces **both** $\cos\Theta$ therefore have material traces $\cos\phi,-\sin\phi$ at $t=0,1$, respectively. Thus $|B|=\pi$. The same holds for two physical sine traces. This test is independent of all interior material angles and of the radial comparison profile. More generally arbitrary linear combinations of sine and cosine modes on each disk can be used with their exact skew boundary pairing.

## A computable energy and its shape gradient

Use $X=h n+h_a n_a+z e_3$, $n=(\cos a,\sin a,0)$, $\rho=h+h_{aa}$, $w=\sqrt{z_u^2+h_u^2}$ and $b=h_{au}$. The tangent fields are $\rho n_a$ and $h_u n+b n_a+z_u e_3$. Consequently
$$
 E_h(f)=\int (P+Q)\,du\,da,\qquad
 P=\frac{w}{\rho} f_a^2,\quad
 Q=\frac{\rho}{w}D^2,\quad D=f_u-\frac{b}{\rho}f_a .
$$
For support changes $v$ fixing the waist data and the vertical coordinate, differentiate at a fixed trial function to get
$$
 \delta E=\int
 \left[
 \frac{Q-P+2bDf_a/w}{\rho}(v+v_{aa})
 -\frac{2Df_a}{w}v_{au}
 +(P-Q)\frac{h_u}{w^2}v_u
 \right]\,du\,da .
$$
The same formula gives the derivative of the minimum in any fixed finite affine trial space with the prescribed trace. Choose linearly independent zero-trace variations. Their energy Gram matrix is positive definite since constants with zero trace vanish. Its inverse varies smoothly, and the derivative through the minimizing coefficients is zero by stationarity. All these formulas also apply to a fixed positive quadrature when the discrete matrix is positive definite. That version differentiates the quadrature objective only.

The [physical test implementation](../scripts/r940_test_the_entire_physical_disk_against_the_common_waist_dirichlet_form_and_differentiate_the_physical_gap.py) takes a first term $(1-u)F(S_t(a))$, $F=\sin$ or $\cos$, plus
$$
 u(1-u)\sum_{i,j}c_{ij}T_i(2u-1)F((2j+1)a)
$$
with $T_i$ the Chebyshev polynomials. These functions have the exact waist trace. At the pole $\rho\asymp1-u$, $w$ stays positive, $f_a=O(1-u)$ and $f_u$ stays bounded. They are Lipschitz through the filled point. For the prescribed clamped supports the varied fields $v+v_{aa}$ and $v_{au}$ are respectively $O((1-u)^3)$ and $O((1-u)^2)$ there. The integrands and their variations are integrable with local uniform domination. The two-energy lower bound uses upper bounds on the trial energies, so certified integration needs no estimate of the Galerkin error. When either physical support moves the energies must be recomputed.

## Moving the physical surface by an entire minimized matrix

For a fixed smooth radial comparison on the disk and the stated waist arclength registration, choose any finite list of traces $\cos(j\Theta)/\sqrt{\pi j}$ and $\sin(j\Theta)/\sqrt{\pi j}$ with positive integers $j$ and no duplicates. Their harmonic extension energy matrix on the comparison disk is the identity. In conformal polar coordinates each extends by multiplication by $r^j$. Integration in angle gives orthogonality and radial integration gives unit energy. A rotation of the boundary or simultaneous reflection preserves this calculation. Every extension with these traces has energy at least the harmonic minimum by the cross term identity with a zero-boundary variation.

Partition the physical test energy matrix into trace and zero-boundary blocks,
$$
 H=\begin{pmatrix}A&B\\B^T&C\end{pmatrix},
 \qquad Z=\binom{I}{-C^{-1}B},\qquad M=Z^THZ=A-BC^{-1}B^T.
$$
Here the last block must be positive definite. For a physical disk with strain at most $\epsilon$ in this radial comparison, **every** choice of finite interior space satisfies
$$
 M\succeq\sqrt{(1-\epsilon)/(1+\epsilon)}\,I .
$$
Indeed $Zv$ produces an extension of the prescribed linear combination of traces, with energy $v^TMv$, to which the preceding comparison estimate applies. A low eigenvalue is a valid witness even for an incomplete interior space. For general comparisons the earlier paired bound can be used in matrix form. If $P$ is the skew boundary pairing between the two lists pulled back to their common boundary, then
$$
 \|M_0^{-1/2} P M_1^{-1/2}\|_2^2\le(1+\epsilon)/(1-\epsilon)
$$
by maximizing over the two coefficient vectors. For these comparisons a single-disk lower bound by the identity need not hold.

Shape derivatives satisfy $dM=Z^T(dH)Z$ since $HZ$ has vanishing lower block and $dZ$ has vanishing upper block. For any eigenvector $v$ of unit length, evaluating the physical derivative above on the single function represented by $Zv$ gives its Rayleigh derivative. In particular the penalty
$$
 \sum_i \min(\lambda_i(M)-\tau,0)^2
$$
has directional derivative $2\sum_i \min(\lambda_i-\tau,0)v_i^T(dM)v_i$. For a repeated eigenvalue the sum over its orthonormal basis is the trace compressed to that subspace. To see this directly, a cluster at an isolated value $\lambda$ remains within $O(\|dM\|)$ of it by the variational principle. Projecting the perturbed eigenvector equation onto the complement of the cluster bounds the complement of each perturbed eigenvector by $O(\|dM\|)$ divided by the spectral separation. Summing their Rayleigh quotients therefore gives first variation equal to the compressed trace. Applying the scalar first derivative to each cluster gives the formula including $\lambda=\tau$, where that derivative vanishes. This justifies updating the actual support through minimized trace matrices even when individual eigenvectors are nonunique. The discrete version holds under fixed positive quadrature with full interior rank and is a derivative of that finite problem.

## Directed energy upper bounds on the physical mirror repair

**Proved on the two endpoints of the [repaired piecewise family](./R940-a-complete-tube-and-both-large-motions-after-the-four-integral-physical-mirror-repair.md).** These endpoints coincide with those of the 256-slab successor. Take the exact binary64 trial coefficients for the cosine rows at the two endpoints of the [energy experiment](../notes/R940-the-actual-dense-caps-and-the-two-disk-energy-price-of-the-physical-repair.md). Interpret the trace term analytically as $(1-u)\cos S_t(a)$, regardless of the numerical trigonometry in the fitting program. The remaining coefficients multiply the indicated polynomial times the odd cosines. The two tests thus have **exactly** the boundary pairing of magnitude $\pi$.

Set $y=1-u$, $R=\rho/y$, $F=f_a/y$, $Z=f_u$. The energy density simplifies without loss to
$$
 y\,\frac{w^2 F^2+(R Z-h_{au}F)^2}{wR}.
$$
The explicit factor $y$ in the trial gives the cancellation in $F$. On the last span of the support, each ordinary and exponential polynomial in $\rho$ has zero constant coefficient in $y$ separately. Divide those polynomials before interval evaluation. The other spans are bounded away from $y=0$. This removes the polar singularity in all orders used. The density is invariant under the two coordinate reflections, so the quadrant integral is multiplied by four.

The [directed two-dimensional integration](https://github.com/Rogerhu12/math-research-public/blob/8d08b7ea7d7c378c7a6dc678e28af4c95a974ac3/topics/visible-flex-new-mechanism/scripts/r940_bound_both_full_physical_disk_energies_with_directed_jets_through_the_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8d08b7ea7d7c378c7a6dc678e28af4c95a974ac3/topics/visible-flex-new-mechanism/computations/20261211-directed-entire-physical-disk-energy-pair.json) in run 48756315122 take exact dyadics for the free arrays, rational decimal knots and physical constants, and evaluate in 128-bit real balls. On each knot span obtain the polynomial coefficients by the exact quintic recursion. At an interval for either independent variable propagate divided derivatives through order four. Products are ordinary coefficient convolutions. For a reciprocal or a square root solve successively for the coefficients in $xv=1$ or $v^2=x$ with the zeroth-order denominator strictly positive. The sine and cosine of $S_t$ use $(\sin S_t)'=S_t'\cos S_t$ and $(\cos S_t)'=-S_t'\sin S_t$, dividing by the new index. Radial and angular interval variables are both retained in each of the two univariate derivative calculations.

On a box of widths $h,k$, let $P,Q$ bound the absolute fourth divided derivatives in the two directions. The tensor Simpson error is at most
$$
 hk\,(h^4P+k^4Q)/120 .
$$
Indeed the single-variable Simpson bound is width to the fifth times the fourth derivative supremum divided by 2880. Decompose the product error as error in one variable followed by integration in the other, plus the positive Simpson rule in the first applied to the second error. Mixed derivatives are unnecessary. The full product of intervals is split at every radial knot. A cell is counted only with both positive denominators and the per-unit-area bound below .000009. All subdivisions cover their parents and the depth limit aborts on uncertainty.

The initial and terminal disks use 52114 and 57232 accepted leaves respectively, both to depth at most 9. The two rigorous upper bounds are
$
 E_0<3.123877340702,\qquad E_1<3.123277963515.
$
The stored directed product divided by $\pi^2$ is below .988564167563. Consequently every common tensor and every interior registration identifying this same material disk and the prescribed normalized waist traces must have
$
 \boxed{\epsilon>.00575079880}.
$
The report `entire-disks.json` has SHA-256 79db7fe3d58706ed8f9a0507b952981a55643a28fb4b8dc6373d07de39cca53f in archive 16507721525 with SHA-256 a81a5971575c0163f7de653d41d56760e677e8c6b124f2a0d6bbb75482971af1.

Thus the same physical endpoints that have a complete tube and can match the two mirror metrics to better than one part per million cannot match over the whole disk in this correspondence. This conclusion applies equally to any other interpolation with these same endpoints and same material disk pairing. It does not exclude changing the endpoint supports, the waist identification, or the material decomposition into disks.

