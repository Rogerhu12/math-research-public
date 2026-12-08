# Exact first derivative of the two-foot mean with an arbitrary conjugacy residual

Fix the radial metric and the two material turning times of the [R596 field](../results/R596-forty-seven-meridians-and-two-complete-polar-cauchy-conditions-at-a-rotation-lock.md). This differential identity also holds at any varying scalar trial where the two physical feet and the indicated first derivatives exist. Write \(\theta\) for the physical angle of period \(2\pi/3\), \(X=3\theta\), and \(\langle v\rangle=(3/2\pi)\int_0^{2\pi/3}v(\theta)\,d\theta\). A coordinate \(H_e(\theta)\) increases by \(2\pi\) per physical period. Every prime on \(H_e,f_\sigma,e_\sigma\), or on a composed physical test is a derivative with respect to the physical argument \(\theta\). Fix the target in cycles \(\alpha\) and define
\[
 e_\sigma=H_N\circ f_\sigma-H_S-\sigma\pi\alpha,\qquad
 {\cal M}={1\over6\pi}\langle H_S'(e_+-e_-)\rangle,\qquad \sigma\in\{+1,-1\}.
\]
The factor \(1/3\) converts normalized physical angle to normalized \(H_S\)-angle, and \(1/(2\pi)\) converts the phase to cycles. No conjugacy is imposed on the trial.

Write \(Y_\sigma(\tau)\) for the foot from the southern endpoint to time \(\tau\), \(P_\sigma=Y_\sigma^{-1}\), and \(G_\sigma=H_N\circ f_{\tau\to N,\sigma}\). In particular \(Y_\sigma(N)=f_\sigma\) and \(G_\sigma\circ Y_\sigma=H_S+e_\sigma+\sigma\pi\alpha\). For the scalar change \(h\) set \(J^1h=(h,h_\tau,h_\theta)\) and
\[
 b_\sigma=\left({\sigma t\over WC},\
 { -c_\sigma u-\sigma tp/W\over w^2 C},\
 {-uB_{ss}/C-\sigma t c_\sigma p/W\over w^2 C}\right),
 \quad t=\sqrt{-KW},\quad c_\sigma={-M+\sigma t\over C}.
\]
Here \(B_{ss}\) is the radial Hessian entry denoted \(S\) in the physical characteristic formulas. The [one-foot identity](../results/R603-an-exact-first-jet-identity-for-the-true-nonlinear-acoustic-feet.md) at first order gives
\[
 H_N'(f_\sigma)\,\delta f_\sigma
 =-\left. {G_{\sigma,\theta}\,h_\theta\over w^2C}\right|_{S}^{N}\circ Y_\sigma
   +\int_S^N (G_{\sigma,\theta}\,b_\sigma\cdot J^1h)\circ Y_\sigma\,d\tau .
\]
The endpoint notation evaluates each endpoint expression along its own trajectory. In particular the upper contribution has a minus sign and the lower contribution a plus sign.

For the two independent coordinate increments \(k_e=\delta H_e\), put \(\phi_e=H_e'h_\theta/(w^2C)|_e\). The following formula is exact:
\[
\begin{aligned}
6\pi D{\cal M}={}&
 \sum_\sigma \sigma \int_S^N
       \langle G_{\sigma,\theta}^{\,2}\,b_\sigma\cdot J^1h\rangle\,d\tau\\
 &+\langle k_S'(e_+-e_-)\rangle
   +\sum_\sigma\sigma\langle e_\sigma(k_N'\circ f_\sigma) f_\sigma'\rangle\\
 &-\sum_\sigma\sigma\langle e_\sigma(\phi_N'\circ f_\sigma) f_\sigma'\rangle
   -\langle(e_+-e_-)\phi_S'\rangle\\
 &+\sum_\sigma\sigma\int_S^N
      \langle(e_\sigma\circ P_\sigma)
      \partial_\theta(G_{\sigma,\theta}\,b_\sigma\cdot J^1h)\rangle\,d\tau .
\end{aligned}
\]
Indeed \(H_S'=H_N'(f_\sigma)f_\sigma'-e_\sigma'\). For any periodic test \(\phi\) this gives
\[
 \langle H_S'\,\phi(f_\sigma)\rangle-\langle H_N'\phi\rangle
 =\langle e_\sigma(\phi'\circ f_\sigma)f_\sigma'\rangle .
\]
It controls both northern terms. At the southern end \(G_{\sigma,\theta}=H_S'+e_\sigma'\); the common square cancels between the two legs. Integrating the remaining physical angular derivative gives the displayed southern sign. At any intermediate time, transport of the incoming measure gives the density \(G_{\sigma,\theta}-\partial_\theta(e_\sigma\circ P_\sigma)\). One angular integration by parts proves the last line. The terms from varying \(-H_S\) cancel directly between the legs. All integrations are periodic in physical angle.

Consequently the complete derivative at the exact conjugacy is the first volume row alone, with no endpoint trace of \(h_\theta\) and no angular differentiation of the transported density. It extends to every material \(H^1\) input. At an incomplete trial each omitted term is linear in the conjugacy residuals themselves. Its price involves derivatives of the scalar increment only through its second jet. This supplies a state-dependent equation for the mean with independent coordinate and metric controls; it does not posit differentiability of an unconstrained rotation number. Metric variations and moving turning times have their own columns. At the matched root the [former material-tail estimate](2026-12-08-e68bc6c3-R596-scalar-phase-material-tail.md) provides the same row in a different weak form.

## The complete material \(H^1\) row on the actual field

Let \(F_{\tau N}=f_{\tau\to N,\sigma}\), \(Q=-wC/\sqrt W\), and write \(H_N=h\circ H_0\) in the normalized angular argument \(X=3\theta\). Then \(G_{\sigma,\theta}=3h'(H_0)H_0'F_{\tau N}'\) with the last three derivatives all taken in normalized \(X\). The actual foot has \(F_{\tau N}'=Q_\tau e^{\int_\tau^N H}/Q_N\), so for \(\lambda=G_{\sigma,\theta}^2/(6\pi)\)
\[
 |\lambda/Q_\tau|\le {9|h'|^2(1.138)^2\over6\pi}
       {|Q_\tau|e^{.012204}\over(.739814705)^2}.
\]
No reciprocal of the starting \(Q_\tau\) enters this bound. The positive R592 single-leg coefficients \(B_z,B_p,B_a\) are precisely the majorants of \(|Q b_\sigma|\) in material \(h,h_\tau,h_\theta\) coordinates. In particular the certified joint variational entry \(v_0\) in each closed latitude bounds \(92e^{92(.0771)}\sum_{\ell=0}^2|Qb_{\sigma,\ell}|^2\) at every common angular argument there. It is also permissible to use the sum of squares of the separately recorded suprema. Multiplication by the preceding bound and Cauchy–Schwarz in the physical time and angle gives the ordinary material \(H^1\) dual norm. Its uniform real bound uses \(|h'|<1.007342\).

For input \(|j|\ge J\), use Parseval on the two displaced initial material contours from the [complete strip construction](2026-12-08-e68bc6c3-R596-scalar-phase-material-tail.md). There is no differentiation of a coefficient in the new volume formula, so one uses their entire available half-width \(r_i\) without a Cauchy loss: the contour factor is \(\sqrt 2e^{-Jr_i}\). Splitting \(h'^2=1+(h'^2-1)\) permits the old polynomial factor to use the full northern ordinate .01640 and charges only \((1.042496)^2-1\) on the narrower strip. On each of the 2952 actual closed physical pieces integrate the resulting squared three-coefficient norm, with a factor of four for both legs and two for the two signed contours. Add the two split norms after integration, and intersect with the unsplit analytic and real bounds.

| External material \(J\) | 0 | 355 | 4096 | 8192 | 16384 | 20480 | 32768 | 65536 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Norm of the scalar mean below | 9.947721 | 6.261012 | .098956348 | .010868556 | .000157423681 | .000019468089 | 3.845405e-8 | 2.697261e-15 |

At \(J=131072\) the bound is \(1.599283\,10^{-29}\). The [directed calculation](r508_physical_material_integral/matched_mean_volume_row.py) consumes the existing joint coefficient and foot tables. [Run 48000377484](https://github.com/Rogerhu12/math-research-public/actions/runs/48000377484), job 147253770314, produced artifact 16141360874 with SHA256 64a368ed36c9eb47db9482b9472f5fc121d5a5edcabaef72a1899cbb7b52dfbd. The fixed-metric scalar row and the meridional \(\xi,\eta\) columns are kept separately in the complete finite Schur system.
