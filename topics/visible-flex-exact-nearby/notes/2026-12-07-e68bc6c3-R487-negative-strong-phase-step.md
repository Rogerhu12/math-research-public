# All three strong negative-band Hessian components of the phase-bordered step

At the exact R516 lock use the phase-bordered R528 Newton solutions for the wide control $h=a=1/256$. In each case this is the true linear Newton response to the whole R517 body, raw cap, and gauge sources augmented with the physical phase equation at the lock. All meridional degrees are included. The two solutions have different finite angular sectors. Throughout the closed negative band, in the orthonormal basis of the locked metric, the results are

| $m$ | $|z_{\tau\tau}|/w^2$ | $|(\nabla^2z)_{ss}|$ | $|(\nabla^2z)_{s\theta}|$ | $|(\nabla^2z)_{\theta\theta}|$ |
|---:|---:|---:|---:|---:|
| $3$ | $7.200638\,10^{-6}$ | $7.204753\,10^{-6}$ | $1.405540\,10^{-6}$ | $1.196228\,10^{-6}$ |
| $7$ | $1.451610\,10^{-5}$ | $1.450410\,10^{-5}$ | $8.661111\,10^{-6}$ | $6.492410\,10^{-6}$ |

Consequently the entire negative-band R510 scalar-and-log-metric jet size is below $7.205\,10^{-6}$ for $m=3$. For $m=7$ the corresponding bound is $1.451\,10^{-5}$, with the normal-normal entry determining the upper estimate. The performed estimates do not settle the $10^{-5}$ gate for this latter sector.

**Strong reduction.** Write $X,M,C$ for the unit entries of $B$, $p=v_\tau,\alpha=v_\theta$, $f=W^{-3/2}$ and $V=f(2k+3w^2F/W)$. Use the unnormalized basis $e_j=\cos(3j\theta)$ in this calculation and its actual mass matrix $H=\operatorname{diag}(1,\frac12,\dots)$. Let $P_m h$ denote the vector of raw moments $\langle h e_j\rangle$. In $D z''$ the positive matrix is $D_{ij}=\langle -C f e_i e_j\rangle$. Inside the negative region $\chi=1$. Differentiating the weak field equation in distributions, using
$$
 W_\tau=-2(pX+\alpha M),\quad W_\theta=-2(pM+\alpha C),\quad
 C_\tau=M_\theta+u(X-C)-Kp,\quad M_\tau=X_\theta+K\alpha-2uM ,
$$
gives the field terms
$$
 D z''=P_m\!\left[
 \left(uf(X-C)+pV/w^2\right) z_\tau-2Mf z_{\tau\theta}
 +Xf z_{\theta\theta}+(2uMf+\alpha V/w^2)z_\theta -V z
 -\partial_\theta((F/C)f z_\theta)\right]+\text{metric and body terms}.
$$
Thus derivatives of individual Hessian coefficients are unnecessary. The field is the shifted unknown $z+c_*1$ and the auxiliary is shifted by $\kappa_*$ as in the R528 jumped tests. The reported derivatives are unaffected. For a log-metric shape $d$ the known strong moment, in the notation of R528, is $b_2 d+[b_1+P_m(f(pX+\alpha M))]d'-b_0 d''$. Its weak derivative/value pieces are also retained in the jumped tests. For $\xi$, the compact profile and both primitives are bounded pointwise by the extrema of the three unsmoothed piecewise polynomials on the interval translated by $[0,\epsilon]$. The resulting enclosure is exactly zero outside the support. The unknowns cost $|\delta\xi|\le7.525166\,10^{-6}$ or $8.678192\,10^{-6}$, and $|\delta\eta|\le1.941667\,10^{-9}$ or $2.115303\,10^{-9}$. The shifted weak product norms are bounded by the previous R528 estimate plus $|\delta\xi|\|B_m^{-1}b_d\|$. The compact trial and its verified weak residual give total product bounds $3.852591\,10^{-8}$ and $4.442895\,10^{-8}$. The body is carried both in the integrated jumped test ($L^2<7.620\,10^{-9}$) and in the point evaluation ($L^\infty<1.14\,10^{-8}$ on this band). These follow from R497, R506 and the R517 reverse transfer. The frozen-amplitude term is kept explicitly.

**Joint evaluation.** For an output $E_1^Tz'(t)+E_0^Tz(t)$ choose $b=D^{-1}E_1$ in the jumped test and $S^Tb-E_0$ in its Neumann evaluation kernel, with the R528 conventions. Compute their complete joint Gram, including the cross terms, with the true material radial and angular weights. For the two normal second derivatives $E_1,E_0$ come from the displayed strong equation after the verified $D^{-1}$. For the tangential directions take $(z_{\tau\theta}-uz_\theta)/w^2$ and $(z_{\theta\theta}+uz_\tau)/w^2$ directly. Charge the independent pointwise body through the exact moment embedding $\sqrt{E^TD^{-1} H D^{-1}E}$. Incorporate the signed metric and auxiliary weak actions before taking absolute values. The closed-bin angle weights include both the true meridional Taylor remainder and all discarded angular aliases. The new strong coefficient rows use strip bounds $500,500,150$ for $uf(X-C)+pV/w^2,\ 2uMf+\alpha V/w^2,\ f(pX+\alpha M)$, respectively. These follow immediately from the R496 $\lvert\Im y\rvert\le.045$ bounds, $|u|\le1$, $|p|/w<1.512$, $|\alpha|/w<.513$, $w<1.723$, $w>.9987$ here, $|K|<2.477$, and the unchanged R522 strip prices. The 4789 retained full-time cells cover both actual turning latitudes, and the four exact rate choices permit taking their cellwise minimum. The other 7117 meridional cells enter the joint Gram. No Dirichlet condition is imposed at a turn.

At any fixed material angle $\|\partial_\tau z(\cdot,\theta)\|_{L^2_\tau}\le \sqrt{2m+1}\,\|z\|_{H^1}$ by the orthonormal material angular basis. For every point of this band take a one-sided interval of length $1/32$ inside it. Averaging the derivative there and paying the full pointwise second derivative yields
$$
 |z_\tau| \le \sqrt{32(2m+1)}\,\|z\|_{H^1}+\tfrac1{64}\sup|z_{\tau\tau}|.
$$
Use $w^2<2.966$, $w>.9987$ to get $|z_\tau|/w^2<9.127\,10^{-7},1.651\,10^{-6}$. The R528 Neumann angular evaluation constants similarly give $|z_\theta|/w^2<1.626\,10^{-7},4.073\,10^{-7}$ and $|z|<4.034\,10^{-8},5.160\,10^{-8}$. Incorporating the R528 joint metric upper bounds then proves the two scalar-and-metric jet claims above.

**Nonlinear effect of this actual shell.** Fourteen complete closed meridional Taylor cells also enclose the actual coefficients on the shell and up to the true northern root. Their full real upper bounds for $|p|,|\alpha|,|X|,|M|,|C|$ are $2.095727,.232397,.058684,.217525,1.086717$. The corresponding absolute material angular derivatives are bounded by $1.856629,2.875988,.841979,2.339742,3.417092$. Use the complete angular coefficient sums and $|dy/d\theta|<7.527$ before integration; the narrower inequality $|W_\theta|\le2(|pM|+|\alpha C|)$ is exact. In the [joint finite-difference argument](2026-12-07-e68bc6c3-R487-broad-phase-gauss-cross.md), differentiate $D_1,D_2,J$ directly on this measured collar, using $|F_\theta|<4.8\,10^{-6}$ from the full R497 strip. Substitution of the **actual** two negative-band jet prices above now gives the full localized Gauss contribution, including the old amplitude change and actual R501 output flow:
$$
 \|E(z,\delta\eta,\xi)-E(z,\delta\eta,0)-\xi B_\xi(0)\|_{(H^1)^*}
 <2.362\,10^{-12},\qquad 5.480\,10^{-12}.
$$
The first constant uses the full $m=3$ step and the second the full $m=7$ step. They bound the effect of the northern logarithmic shell. The residual at $\xi=0$ with $z,\delta\eta$ already changed and the nonlinear rotation and remaining angular equations remain separate.

[Strong coefficient visitor](2026-12-07-e68bc6c3-R487-strong-meridional-coefficients.mjs) · [Continuum joint Gram and finite phase forcing](2026-12-07-e68bc6c3-R487-meridional-jump-dual.py) · [Exact local nonlinear coefficients](2026-12-07-e68bc6c3-R487-broad-phase-gauss-actual-jets.py) · [Complete receipts](2026-12-07-e68bc6c3-R487-negative-strong-phase-step-receipt.json)
