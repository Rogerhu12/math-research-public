# The two inward physical Cauchy sections at the explicit rotation lock

Work at the actual [R607 field](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), including its R609 optical labels, both R612 moving turns and the compact corrected body. Write \(P_H\) for the material Fourier projection through \(|j|=H\), \(n=3j\). All norms use the physical or specified label circle with normalized measure. The conormal is oriented from each turn into the negative band. Define \(T_{12}\) by prescribing zero height and an arbitrary conormal at the turn, propagating through the complete physical equation, and reading height a time \(d\) away.

For every \(H\ge354,\ 0<d\le.00014(354/H)\),
\[
 \Re\langle P_H T_{12}P_H p,p\rangle>
 d\,\gamma_e\|p\|^2,\qquad \gamma_S=.08583040061,\quad\gamma_N=1.2230439422
\]
for every nonzero \(p=P_Hp\). In particular \(d\|(P_HT_{12}P_H)^{-1}\|<11.650884/.817633\). At \(H=354,d=.00014\) these give \(83221/5841\). The mean belongs to the compressed spaces; every intermediate material frequency belongs to the equation. The symplectic adjoint gives the corresponding reverse section with the conormal sign reversal.

At full depth .00014 in the opposite direction, start with unit low physical height or conormal, through order 354. Read the half-weighted exterior matching residual at the true turn, including the direct conormal and the **whole true positive Poisson map on the transported height**. The following are strict operator bounds. They allow the regular cap and a perturbation of its full original cut map of norm at most \(10^{-8}\).

| Exterior label \(J\) | Height S | Conormal S | Height N | Conormal N |
|---:|---:|---:|---:|---:|
| 65536 | .008827 | .000327902 | .000244124 | .000074423 |
| 81920 | 3.578e-6 | 1.329e-7 | 9.956e-8 | 3.036e-8 |
| 98304 | 1.425e-9 | 5.291e-11 | 3.982e-11 | 1.214e-11 |
| 114688 | 5.600e-13 | 2.081e-14 | 1.571e-14 | 4.788e-15 |
| 131072 | 2.182e-16 | 8.103e-18 | 6.134e-18 | 1.870e-18 |
| 163840 | 3.244e-23 | 1.206e-24 | 9.160e-25 | 2.793e-25 |
| 196608 | 4.735e-30 | 1.759e-31 | 1.341e-31 | 4.088e-32 |

For a physical high output at \(J=20480\) the four unnormalized \(L^2\) blocks \(T_{11},T_{12},T_{21},T_{22}\) cost respectively \(8.315\,10^{-26},1.695\,10^{-30},6.258\,10^{-26},1.684\,10^{-27}\) south and \(5.870\,10^{-29},5.409\,10^{-33},3.236\,10^{-29},4.784\,10^{-30}\) north. The physical high-to-low estimates follow by symplectic duality, interchanging diagonal blocks. In the actual root label, taking height as scalar and conormal as density, the same unnormalized four blocks at \(J=65536\) cost \(7.834\,10^{-13},2.952\,10^{-14},5.663\,10^{-9},1.743\,10^{-10}\) south and \(1.376\,10^{-13},3.317\,10^{-14},5.070\,10^{-11},1.293\,10^{-10}\) north.

## Angular Cauchy estimate

The signed physical form uses drift \(c=-M/C\); reversing time changes its sign. For its flow \(\Xi\) started at either true section, \(B_x=\partial_x\Xi\), put \(y=h\circ\Xi,\ \ell=B_x p\circ\Xi,\ \alpha=W^{3/2}/(-C B_x)\), \(D_0=1/(w^2(-C)\sqrt W\, B_x)\). The complete equations are
\[
 y'=\alpha\ell,\qquad \ell'=\partial_x(\kappa D_0 y_x)-V B_x y,\qquad
 \kappa=-k,\quad |V|\le(2|k|+3w^2|F/W|)/|W|^{3/2}.
\]
Here outward reversal only changes the first-order system's signs. The R603 scalar metric rectangle contains the current amplitude; its closed root range gives \(\kappa(t)\le Kt,\ K=20.573/2.288\) for inward distance \(t\). The compact pulse misses these sections. The actual R608 comparison bounds the difference R607 minus the R603 field R596 by \(|\Delta M|<.000064,\ |\Delta C|<.000053,\ |\Delta W|<.000013\) on physical width .005. These follow by adding the two separate comparisons to R497. In the old positive-real width .07158 in \(X=3\theta\), apply the Cayley bound with displacement .0072 to the original R603 real-root boxes and then add those three differences. This gives on both present .00014 sections, at physical width \(R=.0024\), \(\Re W>.53/.94,\ -\Re C>.454/.404,\ |W|<2.2\). The [directed source](2026-12-08-e68bc6c3-R607-physical-shoulder-and-positive-graphs.mjs) checks these comparisons against the two original receipt blobs and their .00015 support. The [R608 full strip](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) gives \(|c|<1.477/.242\) on physical width .005. Consequently a drift and its inverse enlarge imaginary width by at most \(B=\exp[d(1.477/.242)/(.005-R)]<1.389078\), with the same bound on \(B_x,B_x^{-1}\). Starting on strip \(r_0=R/B\) suffices for the entire drift.

Bound \(|\alpha|,|D_0|,|V B_x|\) there by \(A,D,V_J\) using these enclosures and \(|F|<.14\). In the state \((\lambda y,\rho y_x,\ell)\), set \(\lambda=\sqrt{V_J/A},\ \rho=\sqrt{KdD/A}\). The analytic-scale operator norm with radius loss \(u\) costs \(k_0+k_1/u,\ k_0=\sqrt{AV_J},\ k_1=\sqrt{AKdD}\), by Cauchy on each full product before differentiating. This holds both for uniform norms and angular Hardy \(L^2\) strip norms. In an ordered \(m\)-fold integral distribute a loss \(\Delta\) equally. Its norm is at most \([e d(k_0+k_1/\Delta)]^m\), including time ordering \(1/m!\). Uniform convergence controls all intermediate orders without radial differentiation. Taking \(\Delta=e d k_1/(.8-e d k_0)\) gives propagator norm at most five and physical output strip \(r=(r_0-\Delta)/B>.00112386375/.00121930173\).

For either physical launch, Parseval on the two contours at \(\pm ir\) gives the physical four blocks. Towards a root label take \(s=.000161\) and the actual \([x=Z/3]\)-to-physical root derivative \(J_e\) and displacement \(sJ_e\) from the [whole positive Poisson proof](2026-12-08-e68bc6c3-R607-whole-positive-poisson-ports.md). In particular \(r>sJ_e\). For low height subtract the constant-in-drift-time trial \(h_0(x)\), whose momentum is zero. With \(\delta=(r-sJ_e)/3,\ n_*=1062\), its momentum source on \(r_0-\delta\) is bounded by
\[
 U=\sqrt{709}\,e^{n_*(r_0-\delta)}
 [KdD(n_*^2+n_*/\delta)+V_J].
\]
The height error on \(r-\delta\) is at most \(5d^2AU/2\); its physical derivative on the required contour costs the further reciprocal \(1/(r-\delta-sJ_e)\). The incident trial's translated \(L^2\) norm includes the original real height Jacobian, \(\sqrt B\) from inverse drift, and \(\exp(n_* B sJ_e)\). For unit conormal the total height costs \(5dA\sqrt{709}e^{n_*r_0}\) there. Convert its derivative by Cauchy on the physical margin \(r-sJ_e\). Use these two whole heights separately in the R607 positive cap; in its direct momentum row keep the actual \(J_e\), Frobenius multiplier and the projected high Fourier sign. This gives the displayed standard row in both orientations, paying the full product multiplier before Fourier projection.

## Positive real low section

For the turn-to-interior direction only, set \(\tilde q=B_x(d)q\circ\Xi_d\) and \(z^0(t)=-\tilde q\int_t^d\alpha,\ \ell_z^0=\tilde q\). The Green identity subtracts the principal pairing \(\langle p\int_0^d\alpha,\tilde q\rangle\) and leaves only \(\int[\kappa D_0 y_x\overline{z_x^0}+V B_x y\overline{z^0}]\). Bound the real \(|c|\) by \(b_0\) and the real \(B_x,1/B_x\) by \(B_r\). Then \(\|\tilde p-p\|\le E\|p\|,\ E=\sqrt{B_r}(B_r-1+n_* b_0 d)\), and polarization gives a principal real lower coefficient \((\alpha_{\min}(1+1/B_r)-\alpha_{\max}E^2)/2\).

For the current \(|c_\theta|\) use the old actual mixed derivative \((v_{\tau\theta\theta}-u v_{\theta\theta})/w^2\) plus \(.000064/.005\); the logarithmic derivative of \(-C\) costs at most \((1+.000053/b)(6/.07158)+.000053/(.005 b)\) with \(b=\inf(-C)\). For \(|\partial_x B_x|\) use \(B_r^2d\,2(1.477/.242)/.005^2\). The exact \(W_\theta=-2(pM+aC)\) then bounds \(\alpha_x\) by \(680/733\). The current real \(B_r<1.017257/1.004310\), and \(\sup\alpha<3.940/4.653\).

For the complete momentum launch, evaluate the Hardy \(L^2\) ordered series from width \(a=.0012\) to \(h=.0008\). The ratio \(ed(k_0+k_1/(a-h))<.334467/.069674\). Thus \(\|y(t)\|\le tU_y,\ \|y_x(t)\|\le t U_y/h\), where \(U_y=A e^{n_* a}/[1-ed(k_0+k_1/(a-h))]<53.654/43.133\). The latter is the Cauchy estimate for the product \(\alpha\ell\). Since \(\|z_x^0(t)\|\le(d-t)\sqrt{B_r}[\sup|\alpha_x|+\sup\alpha(\sup|\partial_x B_x|+n_*B_r)]\|q\|\), the gradient error divided by \(d\) costs at most .003808931/.000128809 and the full potential costs .000000904/.000000506. The actual principal term exceeds .08964023435/1.22317325648. Their directed differences yield the claimed lower bounds. For \(H>354\) multiply \(a,h,d_{\max}\) by \(354/H\). The initial Fourier norm is unchanged, the series ratio decreases, and each gradient or potential error is nonincreasing by its explicit positive monomials in \(d\) and \(Hd\). This proves the same result at every stated depth and cutoff.

## The actual inhomogeneous Gauss density

With zero Cauchy input on the inward section, transport the actual source \(S_G=w^2F/W^{3/2}\) across the negative shoulder and pair its continuation and the source on the whole positive wing with the same high terminal row. The homogeneous polar mismatch is zero at R607. On physical width .005 the full, unprojected R608 estimate is \(|S_G|<.79\). On the unshifted far positive arc the R614 real bounds replace .79 by \(1.724^2(.000278767/.000159047)/W_{\min}^{3/2}\), with each expression evaluated at its own end. Use these in the separate far and collar terms of the positive-body proof. For negative-shoulder forcing the ordered integrals yield height \(5d^2AB(.79)/2\), derivative bounded by that value times \(J_e/(r-sJ_e)\), and physical conormal \(5d B^2(.79)\) on the root contour. The full Poisson graph and direct multiplier give the following strict sums for the terminal sources from that shoulder and positive wing.

| \(J\) | South | North |
|---:|---:|---:|
|65536|4.368e-9|4.973e-9|
|81920|1.771e-12|2.029e-12|
|98304|7.047e-16|8.110e-16|
|114688|2.771e-19|3.200e-19|
|131072|1.080e-22|1.250e-22|
|163840|1.605e-29|1.866e-29|

For the augmented raw equation add \(|\kappa|\) times the independently reported frozen column. At \(J=131072\) those complete column prices through the same shoulder and positive wing are below \(4.121\,10^{-18}/2.047\,10^{-17}\). The residual on the rest of the negative band remains a separate source.