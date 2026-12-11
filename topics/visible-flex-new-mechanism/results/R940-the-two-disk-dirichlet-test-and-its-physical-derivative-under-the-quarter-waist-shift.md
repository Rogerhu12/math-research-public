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
