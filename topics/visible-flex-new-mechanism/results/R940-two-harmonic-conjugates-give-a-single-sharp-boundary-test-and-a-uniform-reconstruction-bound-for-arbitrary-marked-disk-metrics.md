# One boundary scalar and one area density for arbitrary marked disk metrics

**Proved.** In the [four-measure test](./R940-a-waist-variation-detects-one-common-unrestricted-metric-on-the-entire-moving-closed-sphere.md) for the moving waist one can replace the three interior energy measures by a single boundary scalar for each clock pair. Its vanishing forces exact agreement of the entire unit-determinant part in harmonic coordinates. A quadratic bound for it under a common relative Gram tolerance has sharp constant. There is also a version requiring only approximate scalar fields on the two physical disks, and a sufficient uniform reconstruction bound.

## Boundary formula

Take two oriented regular disks $s,t$ with a common circle marking. Let $U_i$ solve the harmonic Dirichlet problem with boundary pair $(\cos\psi,\sin\psi)$, assumed to give diffeomorphisms to the closed unit disk. We use $C^2$ charts and solutions, with $C^1$ metrics and invertible differentials to the boundary. If working on the physical ovals, the boundary trace is the same pair of **material** functions at both clocks. Write $g_i$ for the induced metric in the $U_i$ chart,
$$
 \rho_i=\sqrt{\det g_i},\qquad \sigma_i=\rho_i g_i^{-1}.
$$
Use the positive quarter-turn $J$ of the coordinate plane. Both columns of $\sigma_i$ are divergence free by harmonicity of the coordinate functions. In particular there is a vector $Q_i$ of harmonic conjugates with
$$
 \nabla Q_i^a=J\sigma_i e_a .
$$
Indeed the curl is zero and the disk is simply connected. All additive constants below are immaterial. For $P_i=J Q_i$, using rows for differentials,
$$
 DP_i=-J\sigma_i J=\sigma_i^{-1}.
$$
In particular $P_i$ is a gradient with positive Hessian of determinant one. On the unit circle, parametrized counterclockwise, $Q_i'=\sigma_i n$ and $P_i'=J\sigma_i n$ with $n$ the outward normal. Thus the trace $p_i$ of $P_i$ can be obtained by integrating the rotated two Dirichlet-to-Neumann fluxes of the boundary pair, including the boundary change of variable to $d\psi$. The total fluxes vanish. Equivalently compute $Q_i$ directly on the physical disk and use its trace after rotation.

With $[a,b]=a_1b_2-a_2b_1$, set
$$
 I(s,t)=-\tfrac12\int_0^{2\pi}[p_s-p_t,p_s'-p_t']\,d\psi .
$$
The complete identity is
$$
 \boxed{\displaystyle
 I(s,t)=\int_{\mathbb D}\left(\operatorname{tr}(\sigma_s^{-1}\sigma_t)-2\right)\,dz
 = \int_0^{2\pi}p_s\cdot Q_t'\,d\psi-2\pi .}
$$
In the boundary integral $Q_t'$ denotes the trace derivative. For the first equality apply Stokes to $P_s-P_t$ and use
$\det(\sigma_s^{-1}-\sigma_t^{-1})=2-\operatorname{tr}(\sigma_s^{-1}\sigma_t)$
by the two unit determinants. For the second integrate $DP_s:\sigma_t$ by parts. Each self-pairing equals $2\pi$, and the cross-pairings agree. In particular the boundary expression is independent of translations of the conjugates.

The relative matrix has positive eigenvalues $e^{\pm u}$ where $u\ge0$, so the integrand is $4\sinh^2(u/2)\ge u^2$. The scalar is nonnegative and zero exactly when the two matrix densities agree everywhere. Therefore $I=0$ together with equality of the two harmonic area measures is equivalent to a marked isometry. For a family it suffices to use the initial clock against a dense set and the continuity hypotheses of the four-measure theorem. No symmetry of either matrix density is presumed beyond ordinary matrix symmetry.

## Quadratic estimate with the sharp constant

For an arbitrary common interior marking write $C_i$ for the physical conductivities in those common coordinates and $\|dY\|_i^2=E_i(Y)$ for the sum of the Dirichlet integrals of a scalar pair. The $U_i,Q_i$ are now expressed in those coordinates. The conjugate equation is $\nabla Q_i^a=J C_i\nabla U_i^a$ there. This follows by change of variables using $L^TJL=(\det L)J$ for a two by two matrix $L$. The formula for $I$ uses only the boundary values and is unchanged.

If both actual metrics are within relative error $\epsilon<1$ of a single metric, put
$$
 \lambda=\frac{1+\epsilon}{1-\epsilon},\qquad
 b=\sqrt{\lambda}-\frac1{\sqrt{\lambda}}
   =\frac{2\epsilon}{\sqrt{1-\epsilon^2}} .
$$
Each conductivity relative to the common one has eigenvalues between $1/\sqrt{\lambda}$ and $\sqrt{\lambda}$, by taking the square root of the ratio of the two metric eigenvalues. Thus $C_t$ relative to $C_s$ has eigenvalues between $\lambda^{-1}$ and $\lambda$. In particular
$$
 (C_t-C_s)C_t^{-1}(C_t-C_s)\preceq b^2 C_s
$$
by diagonalization relative to $C_s$.

In each scalar component,
$$
 J(C_t-C_s)\nabla U_s=\nabla(Q_t-Q_s)-J C_t\nabla(U_t-U_s).
$$
The two fields on the right are orthogonal in the integrated $C_t$ product. Indeed $C_t J C_t=J$ and the cross integral is an integral of an exact two-form with $U_t-U_s$ zero at the boundary. Also $J^TC_t J=C_t^{-1}$. Squaring and summing gives
$$
 E_t(Q_t-Q_s)+E_t(U_t-U_s)\le b^2 E_s(U_s).
$$
A pair on a disk has Dirichlet energy at least twice the absolute signed area swept by its boundary trace, by the arithmetic-geometric mean inequality on the singular values and Stokes. The conjugate difference has signed area $-I$ since the fixed rotation $J$ preserves area. Exchanging the clocks gives
$$
 \boxed{\displaystyle 2I(s,t)\le b^2\min(E_s(U_s),E_t(U_t)).}
$$

For sharpness take constant diagonal metrics $\operatorname{diag}(1+\epsilon,1-\epsilon)$ and $\operatorname{diag}(1-\epsilon,1+\epsilon)$ on the unit disk with the Euclidean comparison. Both harmonic pairs are the identity. Write $a=\sqrt{\lambda}$. Their conductivities have diagonal entries $a,1/a$ in opposite orders, so $I=\pi b^2$ and each energy is $\pi(a+1/a)$. This example approaches equality as $\epsilon\downarrow0$ and proves sharpness of the universal multiplier of $b^2$ for the common-metric convention. There is exact equality at each contrast in the underlying relative-conductivity estimate if $C_s=I$, $C_t=\operatorname{diag}(\lambda,1/\lambda)$ on the common coordinate disk, since the minimum energy is then $2\pi$. These conductivities too can be realized at that common-metric tolerance: take the two constant diagonal metrics above, conjugated by a fixed common linear coordinate change making the first metric Euclidean, restricting the resulting constant tensors to the unit disk. The comparison is transformed at the same time. The harmonic boundary data are prescribed anew on that disk, so both harmonic pairs are still the identity.

## A check without exact conjugates

On each physical disk take a trial $Y_i$ with the specified trace and a free pair $W_i$. Define the computable residual
$$
 r_i^2=\sum_a\int|\nabla W_i^a-J C_i\nabla Y_i^a|_{C_i}^2 .
$$
It is independent of the interior coordinates used on that disk. By the same orthogonality,
$$
 r_i^2=E_i(W_i-Q_i)+E_i(Y_i-U_i).
$$
Compute $\widehat I$ by the signed boundary formula with $JW_i$ replacing $P_i$. A necessary condition for the stated common-metric tolerance under **any** extension of the boundary marking is
$$
 \sqrt{2|\widehat I|}
 \le b\,\sqrt{E_s(Y_s)}+\sqrt{\lambda}\,r_s+r_t ,
$$
and the same inequality with $s,t$ interchanged. Indeed in the hypothetical common coordinates, use the signed-area bound for $W_t-W_s$, then the triangle inequality in $E_t^{1/2}$, $C_t\preceq\lambda C_s$, the preceding estimate for $Q_t-Q_s$ and harmonic minimization. Every term used to test the final inequality can be evaluated separately on the two physical disks or their marked boundaries. It does not require knowing the proposed interior registration. In particular an uncertified Ritz value need not be treated as an exact harmonic energy.

## A sufficient uniform estimate in the actual harmonic charts

Let $\ell=\log(\rho_t/\rho_s)$. In these charts the relative metric eigenvalues are $e^{\ell\pm u}$. Thus for $f=|\ell|+u$ the maximum relative error against the initial chart metric is at most $\exp(\max f)-1$. There is a direct way to use the boundary scalar with an area computation. If $L$ bounds the Euclidean Lipschitz constant of $f$ on the closed disk, then
$$
 \max f\le \inf_{0<a\le 2}
 \left[La+\frac{2}{\sqrt\pi\,a}\left(\|\ell\|_{L^2(\mathbb D)}+\sqrt I\right)\right].
$$
For any point $z$ in the disk the ball of radius $a/2$ centered at $(1-a/2)z$ is inside the disk and at distance at most $a$ from $z$. Average there and apply Cauchy–Schwarz, using $\|u\|_2\le\sqrt I$.

One may take $L$ to be the sum of the two suprema of $|\nabla\log\rho_i|$ and the two suprema, over points and unit directions $v$, of
$\|\sigma_i^{-1/2}\partial_v\sigma_i\,\sigma_i^{-1/2}\|_{\rm op}$.
Indeed $u$ is the supremum over nonzero fixed covectors $\xi$ of the logarithm of the ratio of their two conductivity quadratic forms. Each such log ratio has the claimed Lipschitz bound. These estimates give a sufficient common-$g_0$ test and, with uniform time control, a route to a full uniform estimate. They do not assert that the presently fitted physical families pass it.
