# Five moving phase rows with one additional quadratic polar jet

**Proved.** Use the local polar setup and the uniform analytic observation hypotheses of the [four moving stress rows](./R940-four-moving-stress-rows-have-a-common-polar-matrix-and-small-unscaled-errors-on-both-edges.md). There may be **five** observations instead. Use the same fixed unequal positive matrix $A$ and the same fractional germ $K=\Psi(r^2,r^\delta)$, $\delta=10/3$, with $K_\delta\ne0$. Assume the following at the real reference.

1. The two singular coefficients have rank two, one even and one odd for the meridian mirror.
2. In the three-dimensional subspace with zero singular coefficients the two regular central values have rank two, one of each parity. The remaining line is even and has nonzero quadratic Cartesian jet.

Assume the bounded analytic exterior observation, local strain identities and moving expansion on the closed critical strip for these five observations as in the four-row theorem. The assumptions include translation covariance, real and mirror symmetries. We will use these local requirements in a two-belt reduction separately. Under the assumptions the high-frequency right inverse of the [phase Newton theorem](./R940-a-phase-Newton-theorem-for-four-moving-rows-of-different-polar-orders.md) exists with five columns and polynomially different weights on three groups of rows. There are three independent even radial means. With the low nonzero modes controlled as in that theorem, the nonlinear phase conclusion holds also for these five rows. In particular the second polar jet of the given embedding need not be fixed during the solve.

## Normalization and homogeneous terms

Use exactly the row operations of the moving stress theorem with three regular observations remaining after elimination of the two singular coefficients. Its singular expansion through degrees $-4,-2,\delta-4$ is applied separately to each output. In particular the proof that cancellation of the principal coefficients leaves a regular observation uses the local displacement decomposition separately for each linear combination, irrespective of their number. Normalize the first two remaining central tensor values in a fixed real diagonal and mixed basis. Subtract them from the fifth observation to give it zero central value. All operations are analytic on the same closed phase strip on a smaller ball, with uniform bounds, by inversion of the two finite minors and the expansion estimates. The resulting matrix $M$ intertwines the symmetries and has (11) of the moving stress theorem by construction in the same physical chart. In particular the fifth row need only be meridian even at the mirror background. No reality of its coefficients is required at individual complex phases.

Use five real radial weights in $(1,2)$ as in (1) of that theorem. Take moments dual in the same list of ten degrees, now selecting
$$
                -4,\ \delta-4,\ \delta,\ 2\delta,\ \delta+2
$$
in this order. These weights exist by the positive definite Gram matrix of the distinct powers with a smooth interior bump. For $m>0$ put $\ell=m^{-P}/3$, with $P$ a sufficiently large multiple of 24. Use $e^{-2im\theta}dr^2/(2\pi\ell^2)$ times the weights in $r/\ell$ and the prescribed southern copies. The explicit homogeneous columns of $M(h)Db(h)$ on these inputs, after removing $e^{2im\tau}$, are
$$
 \begin{pmatrix}
  A_m\operatorname{diag}(\ell^{-4},\ell^{\delta-4}) & 0 &0\\
  0&B_m\operatorname{diag}(\ell^\delta,\ell^{2\delta})
                              & \ell^{\delta+2}g_m(h,\tau)\\
  0&0&\ell^{\delta+2}d_m(h,\tau)
 \end{pmatrix}.                                                        \tag{1}
$$
Here $A_m,B_m$ are the fixed blocks of the four-row result. Their bounds are $C n_m^C\mu^m$ and the inverse bounds $C n_m^C\mu^{-m}$, $n_m=1+m$, by the [singular](./R940-the-singular-polar-pair-separates-at-every-mode-including-a-radial-mean-test.md) and [regular](./R940-two-regular-phase-stresses-separate-for-every-positive-polar-anisotropy.md) calculations. The fifth zero in the second column group follows from the vanishing of both homogeneous degrees for a zero central value. For the last column
$$
  |g_m(h,\tau)|\le C n_m^C\mu^m,\qquad
  |d_m(h,\tau)|\le C m^{-\delta}\mu^m,\qquad
  |d_m(0)|\ge c m^{-\delta}\mu^m.                                       \tag{2}
$$
The last two bounds are the [quadratic-jet result](./R940-a-fifth-polar-observation-from-a-quadratic-regular-jet.md), applied to the uniformly bounded complex quadratic coefficients and at the fixed real reference, respectively. Its formulas continue analytically from real inputs and phases. In particular the possible evolution of the second real quartic component in the complex linear combination does not increase the power of $m$.

Here is more detail for the first bound in (2), for which losing fixed polynomial powers is harmless. Work in the unshifted Cartesian chart of the moving expansion. Homogeneous terms through degree $\delta+2$ are computed by the frozen constant first-order equations there with the fixed polar tensor $A$. Up to degree $\delta$ the angular sequences are polynomial or bounded by $C n_j^C\mu^{|j|}$ by the first Hessian in (4)–(5) of the [fractional calculation](./R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md) and its derivative in $A$. The next sources for degree $\delta+2$ use products with the polynomial degree-two jet, Cartesian or angular derivatives of the lower homogeneous terms and the metric and connection coefficients of the prescribed germ. All these sources have the same bound, allowing enlarged fixed exponents. The additional loads vanish to higher order at the pole in the moving expansion. To check the frozen inversion for this bound, write the two constant curl equations and the constant cofactor equation on the symmetric unknown. Eliminate one diagonal entry by the cofactor equation, then take the adjugate of the resulting constant first-order system. The second-order scalar operator on each remaining component is a nonzero constant multiple of $\lambda_2\partial_{11}+\lambda_1\partial_{22}$, since elimination gives $L_{22}=-(\lambda_2/\lambda_1)L_{11}$ plus the prescribed source. Thus (5) of the fractional calculation at noninteger degree $\delta+2$ gives the same bound. Convolution of two sequences bounded by polynomial factors times $\mu^{|j|}$ costs only a fixed further power by geometric tail summation. This proof also gives the bound for the radial density, since its extra metric factors through that order have finite angular bandwidth. All exponents are independent of $P$.

The unscaled errors on the actual two edges, before removing the complex exponential, have the same bounds as (4) of the moving stress theorem:
$$
                   C\ell^{-1/3},\qquad C\ell^{27/4},\qquad C\ell^{27/4}
                                                                         \tag{3}
$$
for the three groups on **every** column. The extra weight has fixed absolute integral in the normalized area. The same change of angle cancels in the homogeneous terms and costs at most $\exp(Cm\ell^\gamma)$ in the remainders. Choose $P$ sufficiently large for that factor. For negative modes use conjugate tests. The bounds (2) in the unshifted homogeneous calculation hold for either frequency sign on the whole complex ball by the two signed formulas.

## Three different orders

Put
$$
      a=43P/6,\qquad b=a+P/24,\qquad
                   D_m=\operatorname{diag}(I_2,n_m^a I_2,n_m^b).
$$
First postmultiply the tests by the inverse of the **block diagonal** part of (1) at zero, followed by $\mu^m D_m^{-1}$. The three right multipliers have sizes, up to fixed polynomial factors,
$$
                     \ell^{2/3},\qquad\ell^{1/2},
                      \qquad\ell^{b/P-\delta-2}=\ell^{15/8}.
$$
In the last equality $b/P=173/24$. With input-index row weights $D_m$, (3) is consequently small. The singular group has at worst $\ell^{1/6}$, the central group at worst $\ell^{27/4+1/2-43/6}=\ell^{1/12}$, and the last group at worst $\ell^{27/4+1/2-173/24}=\ell^{1/24}$. Increase $P$ to dominate all fixed polynomial powers. On either edge the retained homogeneous exponential has modulus at most $\mu^{-m}$. The last-column contribution to the central group from $g_m$ now costs at most
$$
                    C n_m^C n_m^{a-b}=C n_m^{C-P/24}.
$$
This too is small. For the last row the remaining multiplier $d_m(h,\tau)/d_m(0)$ is uniformly bounded by (2), and differs from one by $O(\|h\|)$ on a smaller ball by analyticity. Thus a possibly changing term of degree $\delta+2$ does not require a new polar anchor.

At zero load the demodulated, row-weighted matrix on the growing edge is identity plus a small matrix by the bounds just proved. The output has exactly that frequency by covariance. Postmultiply by its inverse to obtain (1) of the phase Newton theorem with $D_m^{-1}$ on the right instead of its original two-group diagonal. The postmultiplication is uniformly bounded and the proof gives the common complex-ball bound in (2) of that theorem for $D_m$. All normalized columns have polynomial cost at every fixed input order by the fixed choice of $P$. The inverse at zero on the five-weight subspace respects reality and the chosen parities by uniqueness. The odd rows are still the second and fourth ones.

## Means and nonlinear use

The two even regular observations restricted to compact radial meridian inputs are independent by (4) of the quadratic-jet result and the nonzero trace of the first even central tensor. In detail the fifth regular projection has zero constant term and a nonzero coefficient at $\delta+2$ even if it also has lower polynomial terms. The even singular row is independent by its singular mean. Thus the three even means are onto in any sufficiently small punctured disk, and the odd means vanish on the reflection subspace.

Use the phase Newton theorem with the operator $\operatorname{diag}(I_2,\Lambda^a I_2,\Lambda^b)$ acting on the five outputs and three mean coordinates at frequency zero. In the proof of (4) there take the ratio of the output and input weight on **each row**. It is at most $n_{k-m}^b$. The demodulation and covariance derivative argument is unchanged. Thus (5)–(6) hold with the larger exponent $b$ in the derivative allowance, and the same smoothing induction applies after increasing the finite orders accordingly. Finitely many low nonzero controls, once available, cost only a fixed constant on the strip. This proves the asserted five-row phase implication.
