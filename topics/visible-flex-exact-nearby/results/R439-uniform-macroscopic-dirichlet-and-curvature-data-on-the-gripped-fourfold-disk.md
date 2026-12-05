# R439. A uniform macroscopic Dirichlet and physical curvature response on the gripped fourfold disk

**Proved on every fixed strictly positive cut of the R433/R435 family.** Let \(R\) be the chosen cut in the R433 regular elliptic core, with outward intrinsic radius derivative \(a'>0\). There is a fixed ball of actual even fourfold, mean-free macroscopic boundary heights on which every sufficiently small R435 surgery gives an embedded disk containing a truly flat stationary open grip. With \(s\) any fixed sufficiently large half-integer, its radial height response is \(C^1:H^s\to H^{s-1}\). On that ball the map and its differential differ from the genuine R433 filled-disk Dirichlet response by \(O(\rho^3)\) in these fixed operator norms, where the physical hole radius is \(\sigma=\alpha\rho\) for fixed \(\alpha>0\).

Equivalently, all sufficiently small changes of the **entire mean-free physical angular curvature** \(P_{\ne0}C(R,\theta)\) can be prescribed on a fixed ball of \(H^{s-2}\) about the old filled disk's output. The true gripped disk returns the physical mixed curvature \(M\). At the same prescribed angular curvature its output and Jacobi operator differ from the filled-disk mixed chart by \(O(\rho^3)\). The branch retains the exact rotational metric on its positive external portion; the allowed Hu controls determine its radial metric on the inner grip construction. This is a boundary chart of actual disks with their reconstructed Euclidean periods, not an independent prescription of both Cauchy functions.

## Proof

The [complete estimates and physical chart proof](../notes/2026-12-06-e68bc6c3-macroscopic-positive-boundary-response.md) use the [R435 gripped disk](R435-a-macroscopic-exact-polar-disk-with-a-genuine-fixed-open-grip.md), its [uniform period-correct exterior inverse](../notes/2026-12-06-e68bc6c3-nonlinear-exterior-hole-response.md), and its [positive radial sleeve](../notes/2026-12-06-e68bc6c3-temperate-positive-sleeve-hole.md). The new scale estimate is as follows. The filled positive disk admits the usual Dirichlet solution \(z_h\) for all \(h\) on one small physical boundary ball. Fourfold symmetry and the fixed pole Gauss curvature give its normalized Hessian \(HI\) at the pole. For the difference of two graphs or a height Jacobi field the actual equation is \(\operatorname{div}(\mathcal A\nabla U)=0\) with a uniformly positive tensor tending to \(HI\). For \(E(r)=\int_{B_r}\mathcal A\nabla U\cdot\nabla U\), zero total flux permits subtracting the circular mean in its boundary-energy expression. The first nonzero frequency is four. Its Wirtinger inequality and the exact normal/tangential decomposition of this energy give
\[
 E(r)\le\frac r8\,\frac{\max_{\partial B_r}\mathcal A_{nn}}
                         {\min_{\partial B_r}\sqrt{\det\mathcal A}}E'(r).
\]
For each \(2<\gamma<4\), one obtains \(\|\nabla U\|_{L^2(B_r)}\le C_\gamma r^\gamma\|h\|_{H^s}\), with the direction norm used for a derivative. Scaled interior estimates transfer this to the full mean-free inner trace and radial slope, including every fixed angular order needed in the surgery.

Replace the outer switch background in R435 by \(z_h\). In the normalized sleeve equations this costs only \(O(\rho^{\gamma-2}\|h\|)\), also at first order in \(h\). The old radial switch costs \(O(\rho^{1.9})\), and the shallow zero-source parameter curve at worst costs \(O(\rho)\). After correction by the same period-preserving and full seam inverses, the fixed outer band's physical derivative gains \(\sigma^2\). Taking \(\gamma=3\) proves the stated cubic estimate. The uniform strong estimate uses the pointwise second-order Darboux residual together with its exact flux expression, so no derivative of a rough Hessian coefficient is required in the strong source bound.

At the positive cut the order-two part of the height-to-\(P_{\ne0}C\) differential is \(P_{\ne0}[(a^2N_z)^{-1}\partial_\theta^2]\), an isomorphism on the mean-free spaces. The remaining terms are relatively compact. The short-cap index argument of [R371](R371-global-full-curvature-charts-on-positive-rotational-disks.md) excludes its kernel on the filled disk; a remaining ambient rigid height direction is removed by the fourfold symmetry and the additive normalization. The explicit boundary formulas use \(z_{\theta\theta}\), \(z_{s_m}\) and \(z_{s_m\theta}\), so the cubic \(C^1\) comparison transfers to the recovered physical chart by the uniform inverse.

## What a second positive endpoint would supply

The last section of the full proof gives a conditional frequency split at a strictly positive seam between **two genuine** endpoint charts. There the physical regular lines, in a common normal and material frame, have opposite imaginary parts \(\pm\sqrt K/C\). After preconditioning their difference, the high-frequency norm of the error is bounded by
\[
 q_N=C_0/\sqrt{1+N^2}+C_1\rho^3 .
\]
Here \(C_0\) bounds the smooth filled charts' order-minus-one remainder and \(C_1\) the fixed R435 comparison. If these bounds give \(q_N<1\), the tail has a Neumann inverse and the residual finite matrix is its Schur complement. A truncation after degree \(m\) costs at most \(q_N^{m+1}/(1-q_N)\) times the off-diagonal norm product. The present result provides the gripped positive-side chart in this test. It does not construct a second endpoint response through the finite negative band, validate numerical values for \(C_0,C_1\), invert that finite Schur complement, or close a surface.

Proof-note Git blob: `cb4c74e60179b4f63010c73022d83fac1f35c3f1`.
