# A projected meridional functional against either whole positive Poisson solution

At the matched R596 field take the compact type-fixed operator of R606 and both actual turning circles. On each outward positive annular wing let \(F\) be an arbitrary \(H^1\)-dual functional in physical modes \(P=P_{|j|\le354}\), in conformal time and physical angle \(\theta\) with normalized circle measure. Let \(G\in H^{-1/2}\) be an independent load on the original polar cut, including its constant. Use the standard incident height of R530 (8), (13), (16) in label \(Z\), at \(|j|\ge J\). The table bounds the action on the complete regular Poisson extension; the primal or adjoint graph, with the R521 grip of size \(10^{-8}\), is allowed. Equivalently it bounds the corresponding projected outgoing covector produced by these sources. Conjugate inputs and outputs use the same Hilbert measures.

| \(J\) | \(\|F\|=1\), south | north | \(\|G\|=1\), south | north |
|---:|---:|---:|---:|---:|
|20480|.521432657|1069.791264|.00005215478|.223699841|
|24576|.002707983|19.539740|2.708644e−7|.004085879|
|28672|1.405276e−5|.354893269|1.405643e−9|.000074210347|
|32768|7.285918e−8|.006416885|7.287924e−12|1.341810e−6|
|36658|4.917770e−10|.000141486700|4.919177e−14|2.958574e−8|
|40960|1.953153e−12|2.076093e−6|1.953731e−16|4.341237e−10|
|49152|5.218124e−17|6.646680e−10|5.219745e−21|1.389862e−13|
|65536|3.693052e−26|6.666523e−17|3.694272e−30|1.394011e−20|

For a purely homogeneous variational cross one can use a sharper bound. If the tested material field \(u=Pu\) belongs to the whole annular \(H^1\) space, integrate the Poisson equation by parts in each positive wing. Include the same original polar weak form in that pairing. The remaining pairing is \(\langle\Lambda^{(*)}_Z u_{\rm turn},g_{\rm high}\rangle\) with the proper pullback of the physical height. Both turning time traces together satisfy \(\sum_e\|u_e\|^2\le\frac12\coth(1/2)\|u\|_{H^1}^2\) by the sharp midpoint trace on disjoint unit time intervals. In the standard row this gives, for \(J=20480,24576,28672,32768,36658,40960,49152\), respectively, bounds .093862817, .001714334, .000031136714, \(5.629880\,10^{-7},1.241340\,10^{-8},1.821469\,10^{-10},5.831493\,10^{-14}\). For each end the source's column \(\texttt{ordinaryHeight}\) equals the untruncated deformed DtN estimate with its canonical multiplier. One may take the Euclidean sum of the two prices and multiply by 1.041. The functional bound in the table also allows independent volume data that do not arise this way. Any interior meridional interface and independent parameter/gauge rows are retained in the full matching equation.

## Whole-wing weak tests

Use the real ground \(f\), \(D=-C/W^{3/2}\), \(D_c=\partial_t+c\partial_\theta\), with \(c\) the oriented material drift, and denote the natural energy of a zero-turn field by \(E_0\). On the annulus \(f_{\min}<f\le1,\ |f'/f|\le g\), with \(f_{\min}=.4021/.2326,\ g=1.276/3.043\). The radial square in the complete positive form is \(\int D f^2|D_c(z/f)|^2\). To bound the \(L^2\) term, start the drift at **each** real section and integrate to the turn. The identity \(QJ=Q_{\rm start}\exp\int H\), with \(J=1\) at that section, bounds its integral kernel \(1/(Df^2J)\) by
\[
 {W_m^{3/2}e^b\over b_0 f_{\min}^2}\,{w(t')\over w(t)},\qquad W_m=4.427,\quad b_0=.388.
\]
Here \(b=.10/2.15\) bounds \(\int(-H)_+\) on all cut-to-turn subarcs. In [R519's sign proof](../results/R519-the-raw-polar-interface-as-a-relative-perturbation-of-the-complete-positive-cap.md), the \(F\) terms cost at most \(5.75(.000879112)[1.002/.388^2+1.725(1.515)/(.630\cdot.388)]\). South the remaining cost is zero. North add \((1.142/.388)^2\log(1.725/1.54)+4.427(.391)^2/[2(.388)^2(1.54)^2]\), using \(u_o'=-k\) in oriented coordinates on the negative-\(u_o\) part. [R595 real and strip cofactors](../results/R595-the-complete-nonlinear-output-flow-at-the-forty-seven-mode-root.md) and the [R596 inclusion](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) enclose the whole wing. In the integral for the \(L^2\) trace the other Cauchy–Schwarz factor, integrated over starting labels, is at most \(E_0\), since \(J\,d\theta_{\rm start}=d\theta(t')\). Integrating those section bounds with \(L=5.75,\ u_0=1.002,\ w(t')/w(t)\le e^{u_0|t-t'|}\) gives
\[
 \|z\|_2\le C_y\sqrt{E_0},\qquad C_y^2=
 {W_m^{3/2}e^b(e^{u_0L}-1-u_0L)\over b_0 f_{\min}^2u_0^2}.
\]
This uses no lower bound for the lapse at the small polar cut.

Use an \(L^2\) Riesz triple \(g_0,g_t,g_\theta\) for the wing functional, acting on \(z,z_t,z_\theta\); projection of its three components preserves or decreases its norm. In the undeformed region integration by parts in angle transfers the derivative in \(c z_\theta\) to \(cg_t\). Put \(n_*=1062,\ c_0=1.142/.388,\ c_1=1.142/(.2431\cdot.005)\) from the physical strip. The resulting dual-energy price \(B_f\) satisfies
\[
 B_f^2=(1+n_*^2)C_y^2+
 [W_m^{3/4}/\sqrt{b_0}+(g+c_1+n_*c_0)C_y]^2.
\]
Indeed \(\|D_cz\|_2\le(W_m^{3/4}/\sqrt{b_0}+g C_y)\sqrt{E_0}\). Restriction of the triple to a radial subinterval commutes with its angular projection and with this integration by parts.

## Translated collar and both terminal rows

Use \(l,s,R,J_b,H_b,\nu_0,K_0,\beta_U,c_{\rm pos}\), the actual multiplier \(m_e\) and the high test-lift price \(w_{p,m}\) of the [canonical cap proof](2026-12-08-e68bc6c3-R596-positive-cap-analytic-ports.md). In the translated chart \(x+\lambda\sigma(t)\) the functional is exactly the integral of
\[
 J_\lambda(g_0z+g_tz_t)+[g_\theta-(c+\lambda\sigma'J_\lambda)g_t]z_x
\]
up to the time-orientation sign of \(g_t\). All physical functions are composed with \(\Theta(t,x+\lambda\sigma(t))\). The real material Jacobian is at least \(j_a=q_{\min}m_\psi e^{-H_bl}\sqrt{.630}/(w_{\max}7.526)\). Expansion about the same real starting angle and the \(n_*\)-band limitation give angular \(L^2\) cost \(g_a=\exp(n_*J_b s)/\sqrt{j_a}\) for each translated component, \(n_*g_a\) for its angular derivative. This argument works for \(L^2\) time coefficients by finite Fourier summation and density.

Integrate \(g_\theta-cg_t\) by parts only in \(x\). At the deformed angles \(|c|\le c_c=1.142/.2431\) and \(|\partial_\theta c|\le c_t=(2.815/.0305)/(R-J_b s)\) by the [wider material coefficient strip](2026-12-08-e68bc6c3-R596-central-fourier-band.md). Keep the \(\sigma' z_x\) term with \(|\sigma'|/\sqrt k\le\nu_0\). For \(\|z\|\le a\|z_t\|\) the three Riesz slots together cost at most
\[
 D(a)=g_aJ_b\sqrt{a^2(1+n_*^2)+[1+a(c_t+n_*c_c)]^2+\nu_0^2}
\]
in the collar energy \(\|z\|_U^2=\int(|z_t|^2+k|z_x|^2+|z|^2)\). For zero trace use \(a=l\); for the directly imposed high lift, including \(m_e\), use \(a=l_{n_0}\) since the lift vanishes at its other endpoint. By the disjoint time supports, the total functional on the zero-trace natural space costs \(B=(B_f^2+K_0D(l)^2)^{1/2}\). At the original cut the [complete trace inequality](2026-12-08-e68bc6c3-R590-complete-positive-graphs.md) gives the independent price \(\sqrt{U_e+8.108405}\), where \(U_e=12255.772/912349.314\); its mean term is included. The high lift vanishes at that cut.

Coercivity on the translated zero-trace graph now gives \(\|z_{\rm corr}\|_0\le\beta_U\sqrt{K_0}\|z_{\rm lift}\|_U/c_{\rm pos}\) for either adjoint orientation. Multiply by the body or cut test above. Analytic continuation of the full pairing on the two translated contours gives the two retained Fourier signs. With \(n_0=3J\), the complete respective prices are
\[
 (3/2)^{1/3}1.05\sqrt{2n_0}\,e^{-n_0s}w_{p,m}
 \left[D(l_{n_0})+\beta_U\sqrt{K_0} B/c_{\rm pos}\right],
 \qquad
 (3/2)^{1/3}1.05\sqrt{2n_0}\,e^{-n_0s}w_{p,m}
 {\beta_U\sqrt{K_0(U_e+8.108405)}\over c_{\rm pos}} .
\]
The supremum over \(|n|\ge n_0\) uses the decreasing product \(\sqrt{|n|}\exp(-|n|s)\). Neither source imposes a projection on any intermediate Poisson solution. Run the [directed source](2026-12-08-e68bc6c3-R596-positive-cap-analytic-ports.mjs) with \(\texttt{--volume}\) for all eight cuts.
