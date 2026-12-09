# A complete disk tensor, its open circular collar and the two signed material witnesses

Consider a physical embedded $C^2$ disk with a planar Euclidean annular collar. Identify its outer circle with $|z|=1$ by physical arclength. Assume that the component harmonic functions with boundary values $e^{i\theta}$ define an orientation-preserving $C^2$ diffeomorphism $U$ of the physical disk onto the unit disk. The finite calculations below must verify regularity separately. An initial and terminal installation of each rigid disk may differ by a rigid rotation about its circular port. The intervening shell remains fixed. Physical embedding, reach, initial diameter and distinct terminal image are independent geometric requirements on this assembly.

## A single all-time comparison

Let $H_*=\rho(|z|^2)|dz|^2$ with $\rho$ positive, spatially smooth enough for the claimed metric, and identically one near $|z|=1$. Write $G$ for the physical disk metric. If $(1-\varepsilon)U^*H_*\le G\le(1+\varepsilon)U^*H_*$ everywhere, the same bound holds throughout the clock $\Psi_t=U^{-1}R_{\phi(t)}U$ on the common disk, with target $U^*H_*$. Pull back the two inequalities by $\Psi_t$ and use $R_\phi^*H_*=H_*$. Subsequent rigid compensation at either port preserves them. The two material copies can use independent continuous phase functions, since they agree with the shell in the protected neighborhoods discussed below.

At zero the condition is also necessary for a disk isometry group inducing the full arclength rotation on its boundary. Indeed uniformize the disk and conjugate the compact group of conformal automorphisms to ordinary rotations by sending its common fixed point to zero. The boundary map then conjugates two full simple rotation clocks with their prescribed orientation. It is a constant rotation in arclength angle, removed by a single normalization. The resulting conformal coordinate has harmonic components with the asserted boundary values. Rotational invariance of the metric gives the radial density. On a flat outer collar the normalized map is holomorphic with boundary values $z$, hence equals $z$ by reflection and uniqueness. This implication is local to the particular disk and circular backing used in the assembly.

Here is a quantitative open-collar correction at positive tolerance. Work in a thinner Euclidean collar mapped to the region $\rho=1$. Suppose the two eigenvalues of $(DU)^TDU$ lie in $[1-d,1+d]$, $0<d<1/8$ (one may take $d=\varepsilon/(1-\varepsilon)$ from the preceding convention). On the outer rim $DU\,\tau=\tau$. In the orthonormal basis of unit normal and tangent write $DU\,n=a n+b\tau$. Then $a>0$, $|b|\le d$ and $|a^2+b^2-1|\le d$. In particular $\|DU-I\|<3d$ on the boundary. Continuity gives a collar where $\|DU-I\|\le4d$, so $|U(z)-z|\le4d(1-|z|)$. Put $q=1-|z|$. Given $0<\eta<1$, a smooth cutoff increasing from zero to one between two positive values of $q$ in that collar can satisfy $|q\chi'(q)|\le\eta$, by spreading its transition in $\log q$. Set $\widetilde U(z)=z+\chi(q)(U(z)-z)$. The derivative is $B=(1-\chi)I+\chi DU$ plus an error of norm at most $4\eta d$. The exact identity
$$
 B^TB=(1-\chi)I+\chi(DU)^TDU-\chi(1-\chi)(DU-I)^T(DU-I)
$$
bounds $\|(D\widetilde U)^TD\widetilde U-I\|$ by
$$
 d+4d^2+8\sqrt{1+d}\,\eta d+16\eta^2d^2.
$$
Here $\|B\|\le\sqrt{1+d}$. Take the displayed error below one. With $\eta$ sufficiently small, $B$ and $D\widetilde U$ retain positive determinant by the straight derivative homotopy (already $\|B-I\|\le4d<1/2$). The map is a global diffeomorphism by its local invertibility and boundary degree one. Its new values stay in the constant-density collar by convex combination and a sufficiently thin choice, since $1-|\widetilde U(z)|\le |U(z)-z|+1-|z|$. It is the identity near the rim. A fixed finite collection of interior marks and full compact orbits away from that circle can be kept outside the transition. The compensating rigid motion now leaves each material point of an open shell collar fixed. Use $\widetilde U^*H_*$ on its disk and the unchanged common physical shell metric. The reciprocal spectral conversion $d'\mapsto d'/(1-d')$ is required for a bound on $G$ relative to the updated target. At the prescribed one ppm threshold, positive numerical reserve must pay this correction.

## A loss that sees all three entries

At a quadrature point in any physical material chart set $A=G^{-1}$, $C_{ij}=\mathrm{Re}(\partial_i U\,\overline{\partial_j U})$, $s=|U|^2$ and $\rho=\exp h(s)$. Denote the positive eigenvalues of $T=AC$ by $\sigma_1,\sigma_2$. The squared affine-invariant distance of $G$ and $\rho C$ is
$$
 l=(h+\log\sigma_1)^2+(h+\log\sigma_2)^2
  =2\left(h+\tfrac12\log\det T\right)^2+\tfrac12\left(\log(\sigma_1/\sigma_2)\right)^2 .
$$
It sees all three tensor components and vanishes exactly at $\rho C=G$. The fit of $h$ for the area-normalized integral of $l$ is a convex quadratic program. The first term prices a radial logarithmic area density and the second prices conformal shear. The implementation uses a clamped cubic spline on $s$ with its last four controls zero, so the comparison becomes exactly Euclidean on its last span. A small stated coefficient prior makes the finite density minimization strictly convex.

The curvature of the comparison disk in these coordinates is $K=-2e^{-h}(h'+s h'')$. Choose a fixed $B>0$ and require that on every span the Bernstein coefficients of **both** cubics $B(1+h)\pm2(h'+s h'')$ are nonnegative. These are linear constraints on the same density coefficients. They imply $|K|\le B$ everywhere because $1+h\le e^h$. The flat comparison $h=0$ is a strictly feasible starting point. The particular numerical program fixes $B=5.75$, compatible with the necessary $|K|\le r^{-2}$ for $r\le.4$. This suffices for that intrinsic screening condition and does not establish an embedding. Directed arithmetic is still required to certify a returned floating-point control vector. Generalized spectral ratios and the true supremum have to be checked independently of the integral.

At fixed $U,h$, set $P=hI+\log T$ using the principal matrix logarithm. Differentiation of the trace function gives $\partial_G l=-2P G^{-1}$ and $\partial_C l=2P C^{-1}$, both symmetric. Varying $s$ adds $2U h'(s)\,2\operatorname{tr}P$ in the two real coordinate components. Include the area and total-area derivatives, and differentiate the fixed-boundary Dirichlet equation through one complex adjoint. The feasible coefficient constraints are stationary in the physical variables, so the differentiable finite least-squares envelope uses the fitted coefficients without differentiating the optimizer.

For physical material marks $X_i(\mathbf a)=F_{\mathbf a}(U_{\mathbf a}^{-1}z_i)$ the exact first variation is $\delta X_i=\delta F_i-DF_i(DU_i)^{-1}\delta U_i$. At either rigid sign, solve the weighted proper or improper Procrustes problem between paired initial $X_i$ and terminal $Y_i$, with nonnegative weights summing to one. For a unique optimal rotation $R$ and translation $t$, and positive RMS $L$, its derivative on these fixed weights is
$$
 L^{-1}\sum_i w_i(RX_i+t-Y_i)\cdot(R\,\delta X_i-\delta Y_i).
$$
For degenerate alignments use the minimum of these variations over optimal alignments or reprice the full minimum. At any weights the nonlinear minimized RMS is a lower bound on the marked supremum after that rigid sign. No optimality of the weights is needed for validity. The negative and positive signs may have different weights. All the point terms in $\delta U_i$ give a single two-component right-hand side per sign. The world coefficients of the metric, both signed witnesses and full rolling constraints can therefore be varied together on the same restored physical surface.

## Quantitative density consequence for time-dependent interior registrations

Let $U$ be the two actual harmonic boundary coordinates of a single physical disk. Normalize its area to a probability and call its image under $U$ the measure $\nu$. Suppose two phases can be registered to any single $H$ within ordinary relative tolerance $\varepsilon<1$, while their physical copies are rigid and the material boundary clock advances by $\phi$. Their comparison map $\Psi$ on the fixed physical disk has each squared length eigenvalue in $[1/K,K]$ for $K=(1+\varepsilon)/(1-\varepsilon)$. In particular both its length singular ratio and area distortion are at most $K$. Let $\mu=\Psi^*G$ and $V=R_{-\phi}U\circ\Psi$. This is $\mu$-harmonic with the same boundary values as $U$. In the $G$ Dirichlet form, the relative conductivity of $\mu$ has positive eigenvalues $\lambda\in[1/K,K]$. Testing the difference of the two weak equations by $V-U$ and applying Cauchy–Schwarz gives
$$
 \|d(V-U)\|_\mu \le
 \sup_{\lambda}\frac{|\lambda-1|}{\sqrt\lambda}\|dU\|_G
 \le(\sqrt K-1/\sqrt K)\|dU\|_G .
$$
Conversion back to $G$ gives $\|d(V-U)\|_G\le(K-1)\|dU\|_G$. Let $A_0$ be the area of the physical disk, $E=\tfrac12\|dU\|_G^2$ and $\lambda_1>0$ its first Dirichlet eigenvalue. Poincaré bounds the normalized mean displacement of the two harmonic maps by $(K-1)\sqrt{2E/(\lambda_1 A_0)}$. The pullback/physical area ratio has mean one and lies in $[1/K,K]$. Its total variation as a probability measure is at most $(K-1)/(K+1)=\varepsilon$, by bounding the absolute deviation by the secant joining its two extreme values. Consequently the Euclidean Wasserstein distance on the closed unit disk satisfies
$$
 W_1(\nu,R_{\phi*}\nu)\le 2\varepsilon+(K-1)\sqrt{\frac{2E}{\lambda_1 A_0}}.
$$
Indeed one couples the two harmonic maps on the *same* area points, then changes the domain probability with cost at most its total variation times the target diameter two. In particular a discrepancy for $P=|z|^{2j}z^n$ satisfies the sharper signed bound
$$
 |1-e^{in\phi}|\,\big|\textstyle\int P\,d\nu\big|
 \le 2\varepsilon+(n+2j)(K-1)\sqrt{2E/(\lambda_1 A_0)} ,
$$
using $|P|\le1$ and its Euclidean Lipschitz constant at most $n+2j$. Thus true density errors can constrain arbitrary interior registrations, even when the two boundary energies nearly coincide. Directed application needs a true moment enclosure, an energy upper bound and a Dirichlet Poincaré constant for the very same disk.

## A fixed noncircular disk cannot recover a large motion by shrinking both sweeps to zero

For the 103rd disk the directed boundary energy ratio exceeds 1.08952653732065 at a quarter-turn. The short-stroke power argument in its [boundary energy certificate](R940-the-103rd-double-lid-has-a-material-independent-harmonic-disk-descent-and-a-boundary-energy-test-for-arbitrary-clock-registrations.md) implies that both entire boundary sweeps tend uniformly to zero along any sequence with common metric tolerance tending to zero. This remains true if the two initial installations vary.

On one fixed compact smooth disk the reparametrization $\Psi$ for any selected time is $\sqrt K$-bi-Lipschitz in its fixed intrinsic length metric. If $K\to1$, every sequence of such maps has a uniformly convergent subsequence, and by applying the same argument to the inverses its limit is an onto isometry. The vanishing boundary angles make that limit fix the boundary pointwise. On the protected planar circular collar, the isometry fixes the unique short inward normal segments from each boundary point, hence a whole open set. In the interior an isometry of this disk fixing an open subset is the identity, for example by a conformal coordinate and the identity theorem. Equivalently one can use the normalized harmonic diffeomorphism above; uniqueness of the two scalar Dirichlet solutions immediately forces $U\circ\Psi=U$ for the limiting map. This also proves the claim for a $C^2$ physical disk with a $C^{1,\alpha}$ or Lipschitz induced chart metric: such an isometry is locally bi-Lipschitz in charts, has an isometric differential almost everywhere by the infinitesimal distance norm, and hence preserves the weak Dirichlet form. For the piecewise smooth disk here the protected collar is Euclidean. No convergence of second forms is involved.

Consequently the supremum of the actual Euclidean material displacement on both congruent copies tends to zero, since the compensating rigid rotations themselves tend uniformly to the identity. The stationary shell adds zero displacement, and rotation of the initial installation conjugates these estimates by an isometry. The initial diameters have a uniform positive lower bound from the fixed physical rim. This rules out a sequence on these fixed physical pieces that simultaneously approaches zero common-metric error and retains marked motion $.3D_0$, even with varied installations, strokes and all interior registrations. The argument gives a strictly positive gap for this assembly class; the earlier numerical constant .04284536985 applies to strokes actually reaching a quarter-turn.
