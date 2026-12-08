# The full physical positive cap with its Cauchy rim

Use an oriented smooth radial disk with $g=d\ell^2+a(\ell)^2du^2$, $0\le\ell\le L$, and the regular polar condition $a(0)=0,\ a'(0)=1$. The angle $u$ has period $2\pi$. Set $\xi=\exp[-\int_\ell^L a(v)^{-1}dv]$, so the entire disk is the unit disk in $z=\xi e^{iu}$ and the conformal factor of $g$ is $(a/\xi)^2$. The boundary data are the world curve $C(u)$, the exterior meridional derivative $D(u)$ and the meridional second derivative $E(u)$.

## All harmonic loads and an explicit extension

For an exact isometric immersion, let $Z=\Delta_g F$ and let subscripts $n$ denote complex Fourier coefficients with angular average normalized to one. Testing against $\xi^{|n|}e^{-inu}$ in Green's identity gives
$$
 a(L)D_n-|n|C_n=\int_0^L\xi^{|n|}Z_n a\,d\ell .
$$
It includes $n=0$. Cauchy--Schwarz in the radial integral followed by Parseval shows that
$$
 \sum_{n\in{\mathbb Z}}\frac{|a(L)D_n-|n|C_n|^2}
 {\int_0^L \xi^{2|n|}a\,d\ell}
 \le \frac{1}{2\pi}\int_D |Z|^2dA_g
 \le\int_0^L (1/r+rK_g)^2a\,d\ell .
$$
The last inequality assumes $K_g\ge0$ and both absolute principal curvatures bounded by $1/r$. The two principal curvatures have equal sign where $K_g>0$, and at given product $K_g$ the largest possible absolute sum is $1/r+rK_g$. The left side is the exact unconstrained minimum among all square-integrable world sources having those harmonic moments: in each mode choose $Z_n$ proportional to $\xi^{|n|}$. The minimizing source need not be normal to its Poisson solution.

There is an explicit regular world extension independent of any proposed Gauss map. For trigonometric polynomial data, write each Cartesian Fourier mode as
$$
 F_n=\xi^{|n|}\big[A_n+B_n(1-\xi^2)+C'_n(1-\xi^2)^2\big].
$$
Here $A_n=C_n$, $B_n=(|n|A_n-a(L)D_n)/2$, and
$$
 8C'_n=a(L)^2 E_n-[1-a'(L)]a(L)D_n-|n|(|n|-1)A_n+(4|n|+2)B_n.
$$
The trace and both physical meridional derivatives match at the rim. Every summand is a Cartesian polynomial in $\Re z,\Im z$ and the pole is a single point. The remaining world functions may contain any additional smooth term with zero two-jet on the rim. In particular cubic and higher powers of $1-\xi^2$ preserve the three traces exactly; low angular modes set the center, its full-rank first jet, and its normal curvature aspect. Consistency of the prescribed angular and mixed jets with the original surface is an additional input requirement.

## Sufficiency on a nonnegative-curvature disk

Let $F$ be a $C^3$ immersion smooth enough for the classical Gauss equation (the same derivation is distributional for $C^2$ with a smooth target metric and uses conformal regularity). Suppose its boundary derivatives in a $g$-orthonormal frame have Gram matrix $I$. Form $B_{ij}=-N\cdot(\nabla^g dF)_{ij}$ using the actual normal, and take its determinant in a $g$-orthonormal frame. Throughout this disk the two conditions
$$
 (\Delta_g F)^\top=0,\qquad \det_g B=K_g
$$
are necessary and sufficient for the pullback Euclidean metric to equal $g$, assuming $K_g\ge0$. They do not require a preliminary graph condition. To prove sufficiency, $\Phi=\langle F_z,F_z\rangle$ in the regular conformal disk coordinate satisfies $\partial_{\bar z}\Phi=2\langle F_{z\bar z},F_z\rangle=0$. Its boundary values vanish. Thus it vanishes throughout the disk and $F^*e=e^{2v}g$, with $v=0$ on the boundary. Dividing the determinant of $B$ by the determinant of $F^*e$ gives the actual Gauss curvature. Conformal change gives the same curvature in a second form:
$$
 K_{F^*e}=e^{-4v}K_g=e^{-2v}(K_g-\Delta_g v).
$$
Therefore $\Delta_g v=K_g(1-e^{-2v})$. Multiplying by $v$, integrating by parts and using the boundary values gives $-\int|\nabla v|^2=\int K_g v(1-e^{-2v})\ge0$. It follows that $v=0$. This sign argument is specific to nonnegative target curvature. The converse follows directly from the Gauss equation and the mean curvature vector identity for an isometric immersion.

There is a uniform determinant error estimate when the tangential Poisson equation and boundary Gram data are exact. If $|v|\le M$ and $|\det_g B-K_g|\le\varepsilon$, the same equation has the form $(-\Delta_g+b)v=e^{-2v}(\det_g B-K_g)$ with $b=K_g(1-e^{-2v})/v\ge0$ continued at zero. Comparison with the radial torsion function gives
$$
 \|v\|_\infty\le e^{2M}\varepsilon\int_0^L\frac{\int_0^\ell a(w)\,dw}{a(\ell)}\,d\ell .
$$
Separately, for an approximate tangential Poisson equation with exact conformal boundary, Cauchy--Pompeiu gives $\|\Phi\|_\infty\le2\|\partial_{\bar z}\Phi\|_\infty$ on the unit disk, since the integral of $1/|\zeta-z|$ over a disk of radius one is at most $2\pi$. This controls the difference of the two Gram eigenvalues by $4|\Phi|/(a/\xi)^2$. The scalar torsion estimate above assumes exact conformality, and is not transferred to a general approximately conformal trial.

## First complete physical map on the parabolic shoulder data

Use the two previously stored, separately discretized parabolic rims from archive 16067485333 and the full polynomial radial metric of the [positive disk](R940-the-positive-cap-at-a-parabolic-shoulder-is-equivalent-to-one-area-registered-Gauss-map-with-constant-connection-phase.md). The exterior cap derivative is the negative of the shoulder's continuing radial tangent. The three measured Cartesian traces, in order, are position, exterior meridional first derivative and meridional second derivative. A trial search over finite polar heights and aspects selected a height of 4.7 with equal polar principal curvatures on both inputs.

| Material angles | Harmonic load and allowed bound, each divided by $2\pi$ | Min and max sampled Gram eigenvalues | Max sampled absolute principal curvature | Min sampled Gauss curvature |
| --- | --- | --- | --- | --- |
| 2048 | 3.810906, 15.260043 | .165399, 1.452832 | 3.195076 | -1.326140 |
| 4096 | 3.810840, 15.260043 | .165300, 1.452819 | 3.195580 | -1.326551 |

The sampled fine-grid area Jacobian stays above .40151. Twice the largest sampled distance to the origin is 9.40000. Its three specified rim traces agree to $2.8\cdot10^{-15},5.6\cdot10^{-16},3.1\cdot10^{-16}$. Independently differentiating the original shoulder's rim position and its radial derivative gives discrepancies .002313 and .018596 from its stored angular and mixed jet slots (coarse values .006313 and .021128). The actual represented world cap therefore satisfies a consistent Cauchy trace of the reconstructed input, while the original shoulder still needs its own true boundary enclosure. Both the positive-curvature and isometry requirements fail on the global trials. Fourier sums and radial quadrature reported here are finite diagnostics.

Source `a04166a875eefbfd672186a5266c0c2d0198e48e`, trigger `2e4aaedfbcd6d562d4b7f3b68993e6535470ecb0`, run 48123354193, job 147679654713, artifact 16196032270 (23016103 bytes, SHA256 `1a468cb7d746b3aa487ac8ea58cf1eafd1f7a1214b2063411d39bba07c291a7d`). The archive supplies both full physical coefficient arrays, the material rim, six world slots on a reduced reporting lattice and the price on each full material row.

## Extension to a genuinely mixed disk with controlled negative Green potential

For a radial mixed-curvature target keep the same full boundary Gram data, a genuine immersion, and the exact equation $(\Delta_g F)^\top=0$. It still follows from the disk Hopf differential that $F^*e=e^{2v}g$. Assume $|v|\le M$ and put $A_M=(e^{2M}-1)/M$ ($A_0=2$). The coefficient $b=K_g(1-e^{-2v})/v$ now need not be positive, but its negative part is bounded by $A_M(K_g)_-$. For any bounded nonnegative radial function $W$, the solution of $-\Delta_g T_W=W$, $T_W|_{\partial}=0$ has maximum
$$
 T_W(0)=\int_0^L\frac{\int_0^\ell W(s)a(s)\,ds}{a(\ell)}\,d\ell
       =\int_0^1(-\log\xi)W(\xi)e^{h(\xi^2)}\xi\,d\xi ,
$$
where $g=e^{h(|z|^2)}|dz|^2$. This Dirichlet Green potential gives the following sufficient global criterion:
$$
 A_M T_{(K_g)_-}(0)<1,\qquad \det_g B=K_g
 \quad\Longrightarrow\quad F^*e=g.
$$
Indeed in the weak sense $-\Delta_g|v|\le b_-|v|$ for an exact determinant, by the scalar Kato inequality (or by smoothing $|v|$). With determinant error at most $\varepsilon$, the right-hand side gains at most $e^{2M}\varepsilon$. Comparing with the nonnegative Dirichlet potentials and taking the supremum gives
$$
 \|v\|_\infty\le
 \frac{e^{2M}T_1(0)\varepsilon}{1-A_M T_{(K_g)_-}(0)} .
$$
The exact tangential equation, prescribed orthonormal boundary frame, and initial bound on $v$ are essential to this estimate. It supplies no common metric by itself.

For choosing a new radial density the negative budget has an especially simple expression:
$$
 T_{(K_g)_-}(0)=\frac12\int_0^1(-\log x)\,[(xh'(x))']_+\,dx,\qquad x=|z|^2 .
$$
It is convex in the log density. A substantial negative annular curvature near the rim can therefore be included without losing this global determinant criterion. Validating the integral continuously on the particular chosen target, checking the physical curvature bounds, and obtaining the actual world equations remain separate requirements.

The [full Cauchy estimate](R940-the-complete-physical-Cauchy-collar-removes-the-curvature-sign-condition-and-two-world-jets-control-the-metric-error.md) removes the curvature-sign restriction under exact first boundary metric jets and supplies a separate bound from two physical derivatives for approximate fields.
