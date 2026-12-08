# Four Fourier corrections and the full positive graphs of the same locked field

For the [R609 lock](../results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md), both inverse characteristic labels extend to \(|\Im Z|\le .000865\). This gives the following bounds for the complete positive wing and the negative shoulder of physical depth .00014. The height and conormal columns take unit physical \(L^2\) data of material orders \(0,\ldots,354\) on its inward face. Both are read in the actual half-weighted high terminal row. The last columns give the whole \(w^2F/W^{3/2}\) source on precisely these two pieces, with zero inward initial data and complete Cauchy matching at the outer cut.

| Label cutoff \(J\) | Height S | Conormal S | Height N | Conormal N | Gauss S | Gauss N |
|---:|---:|---:|---:|---:|---:|---:|
|32768|.001962|.000160|.001082|.000340|2.034e−8|2.098e−7|
|40960|2.009e−6|1.634e−7|1.208e−6|3.792e−7|2.082e−11|2.342e−10|
|49152|2.024e−9|1.647e−10|1.323e−9|4.152e−10|2.098e−14|2.565e−13|
|57344|2.016e−12|1.641e−13|1.429e−12|4.485e−13|2.090e−17|2.771e−16|
|65536|1.992e−15|1.621e−16|1.529e−15|4.797e−16|2.065e−20|2.963e−19|
|81920|1.909e−21|1.553e−22|1.712e−21|5.372e−22|1.978e−26|3.319e−25|

## Common inverse domain

Take exactly the transported maps \(\widetilde H_e\) and true parameter of R609. Its full northern return on width .00155 has error \(E_0<2.85\,10^{-9}\) and the two individual feet have errors \(<1.5\,10^{-9}\) on .0016. Use R609's complete Fourier inverse at the exact quadratic rotation, including the positive Diophantine tail with constant .09615 beyond \(\lceil31/\sigma\rceil\).

| Width loss \(\sigma\) | Input \(E_n\) | Value kernel | Derivative kernel | Derivative cost |
|---:|---:|---:|---:|---:|
|.0005|2.85e−9|1538.057|5073490.484|.014459448|
|.00008|8.241886e−11|14676.973|128297645.389|.010574145|
|.00002|1.743018e−12|38921.888|2327955904.382|.004057669|
|.00002|1.414518e−14|38921.888|2327955904.382|.000032930|

At each stage check \(E_n<\sigma/16\), \(d_n<1\), then use \(E_{n+1}\le2d_nE_n\). The infinite remainder starts at width loss .00000017 with \(q<.002981066<1/2\); its entire derivative cost is below .000373748. The total domain consumption, including every shift and the infinite remainder, leaves reference width \(>.0009239954796\). The complete composition has derivative product below 1.029765052 and lower real product above .9707676555. Thus \(h\) is analytic on actual width \(>.00089728766598\) and \(\|h'-1\|<.029765052\).

For \(b_N=h,\ b_S(z)=h(z+\pi\alpha+e_+(z))-\pi\alpha\), retain width \(r=.000896\). It lies inside the actual domain even after the foot error. The complex derivative difference for either end costs at most
\[
 d_b=M_h[1+1.5\,10^{-9}/(.0016-r)]-1<.029767246 .
\]
The maps are real and univalent there; the straight-line inverse continuation gives image width \(r(1-d_b)>.0008693285478\). The old and new normalized real conjugators agree after one common target translation, since their composition commutes with the irrational rotation and translation orbits are dense. Use that translation on both labels. The identity theorem identifies both sets of complex estimates on the intersection. In particular the sharper [R616 real curvature derivatives](2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md) and the narrow-strip logarithmic bound .006027 still apply to the same labels.

In the [endpoint density factorization](2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md), write \(z'=a'e^\ell,\ \psi'=(\psi_A'\circ z)a'e^u\) with \(a=b_e^{-1}\). On the new strip \(a\) takes values in the .000896 reference strip. The affine and transported endpoint factors are analytic on R609's original .0016 foot chart; its root density comparisons are available on \(|\Im X|\le.0072\). In particular \( |\Re\ell|\le .000025/(1-.000025)\) and \(|\Re u|\le .000025/(1-.000025)+.0000635\). The old inverse chart on .00384893 contains \(z\), since the imaginary displacement from the real line is at most \(r(1-.000025)^{-1}\). The old physical inverse derivative is bounded by \(3.75\cdot1.671\), which fits the .0072 root box throughout this continuation. Therefore \(g=\log(a')+u\) satisfies \(|\Re g|<.030307784\), \(|z'|<e^{.0305}\), and \(|\psi'|<1.723\) on .000865. Each logarithm uses the analytic branch positive on the real circle for its exponential. These estimates continue the measured endpoint densities, including their root motions.

## Deformed positive forms and the inward propagator

In the complete [physical positive Poisson proof](2026-12-08-e68bc6c3-R607-whole-positive-poisson-ports.md) take \(s=.000284/.000281\) south/north in \(x=Z/3\). Price its analytic factors with \(r=.000865,\ d=.0305\). The actual R612 log rates \(\rho_A,\rho_D\) over \(l=.005999\) are bounded by \((.556,.534)/(.480,.527)\). In the real drift, \(AD=(wW)^{-2}\) and the first ground correction \(f'/f\) costs \(g_f\). Consequently one can use
\[
 W\le W_e \exp[l(|u|+(\rho_A+\rho_D)/2)],\qquad
 b_f\le lg_f\exp[l(g_f+\rho_A/2)].
\]
The respective root upper bounds \(W_e<1.667/1.739\) follow from the signed root boxes. All descendants of the second inequality compare the two times at the same real drift coordinate.

The earlier [R596 central coefficient representation](2026-12-08-e68bc6c3-R596-central-fourier-band.md) gives \(\Re W_b>0,\ -\Re C_b>0,\ |M_b|<2.815\) on \(|\Im\theta|\le R_b=.07158/3=.02386\), at every physical time in \([4.29,7.11]\). Both the positive collars and inward shoulders are contained in this interval. The actual R607 minus R596 comparison on \(.005\) costs \(\delta W=.000013,\ \delta C=.000053,\ \delta M=.000064\); see the [shoulder calculation](2026-12-08-e68bc6c3-R607-physical-shoulder-and-positive-graphs.md). For imaginary physical displacement \(v\) put \(H=(R_b+v)/(R_b-v)\). Given actual real upper \(W_r\), lower \(C_r\) on \(-C\), the horizontal-strip disk estimate gives
\[
 |W(\theta+iv)|\le H(W_r+\delta W)+\delta W,\qquad
 |C(\theta+iv)|\ge(C_r-\delta C)/H-\delta C.
\]
The modulus ratio \( |W(\theta+iv)|/W(\theta)\) uses the smallest admissible positive real value in the relative error term. The argument of \(W\) costs \(2v/R_b+\delta W/[(W_{\min}-\delta W)/H-\delta W]\). These comparisons hold on both signs of the contour. Integrating the inverse physical Jacobian with step .000005 closes at .001340/.000675. The real part of the complete zero-turn form, including its far cut perturbation, pays \(>.30166995/.09635838\) of the current real energy. Bounding the root Jacobian out to .0018 independently verifies \(sJ_e<.0018\).

For the inward shoulder use the same [Hardy-space evolution](2026-12-08-e68bc6c3-R607-physical-shoulder-and-positive-graphs.md). At physical width \(R_i=.0024\) Cauchy's inequality bounds \(|M'|\) by \(2.815/(R_b-R_i)+\delta M/(.005-R_i)\). The logarithmic derivative of \(-C\) costs
\[
 (1+\delta C/c)\,2/(R_b-R_i)+\delta C/[c(.005-R_i)]
\]
with \(c=.454/.404\). This uses the right-half-plane map on the broad reference domain before adding the actual coefficient difference. For \(c_0=-M/C\), \(|c'_0|\le(|M'|+1.477|C'/C|)/c\). The resulting drift dilations are \(<1.086467/1.097680\), leaving physical analytic widths \(>.00191330055/.00196735723\) for the true short Cauchy evolution. Both contain the root contours needed for the upper table. The old finite-height inverse lower bounds hold unchanged.

The following independent complete positive-body entries include the physical mean. The boundary column uses the full \(H^{-1/2}\) load at the original polar cut. The metric and auxiliary columns retain all physical frequencies. Values in each cell are south/north.

| \(J\) | Physical \(P_{354}(H^1)^*\) body | Independent original cut | \(16\dot\eta\) | \(\dot\kappa\) |
|---:|---:|---:|---:|---:|
|49152|7.207e−8 / 4.242e−6|6.387e−12 / 2.901e−10|2.578e−7 / 1.716e−5|8.554e−10 / 4.256e−8|
|57344|7.180e−11 / 4.583e−9|6.363e−15 / 3.134e−13|2.568e−10 / 1.853e−8|8.522e−13 / 4.597e−11|
|65536|7.093e−14 / 4.902e−12|6.286e−18 / 3.352e−16|2.537e−13 / 1.982e−11|8.419e−16 / 4.917e−14|

The [directed Q160 source](2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs) uses the checksum-verified original Fourier kernel and the current shoulder system. The high tent length stays below the collar length for \(J\ge8192\), and its remaining positive powers times \(e^{-3Js}\) decrease there. The unrestricted positive inverses keep every intermediate angular and radial component. The rest of the negative band and the coupled finite matching equation have their own source and inverse.

## Uniformly separated material and optical frequencies

Both readouts also bound families of increasing material heads. The rows below bound all \(J\ge J_0,\ 0\le N\le J/G\) for unit height or conormal of orders through \(N\) on the .00014 inward face. Every angular order remains available between that face and the original polar cut.

| \(J_0\) | \(G\) | Height S | Conormal S | Height N | Conormal N |
|---:|---:|---:|---:|---:|---:|
|49152|24|.001069|.00002971|.00001055|.00006680|
|73728|16|.00004372|1.004e−6|6.643e−8|2.411e−6|
|98304|12|.0006764|.00002541|5.923e−8|.00006033|
|98304|16|1.054e−9|2.807e−11|5.436e−13|7.655e−11|
|98304|24|1.297e−15|2.924e−17|3.820e−18|9.159e−17|

The only material exponential losses of the positive body and turning height are \(e^{3N d_\theta}\) and \(e^{3N sJ_e}\), respectively. The short-shoulder computation bounds its input and differentiated initial forcing by \(\sqrt{2N+1}\,(1+3N)^2e^{3Nr_0}\). The actual \(d_\theta,BsJ_e\le r_0<.0022090/.0021865\). At \(y=J/J_0\ge1\) every term in either column is bounded by its own price at \((J_0,J_0/G)\) times \(y^3\exp[-3J_0(s-r_0/G)(y-1)]\). Indeed the physical factors have total power at most \(5/2\); the remaining canonical factor costs at most \(y^{1/2}\), since its tent length and derivative correction decrease. The term containing the minimum of two momentum bounds respects the same factor on both branches. The signed base at each listed pair passes \(3J_0(s-r_0/G)>3\) separately at both ends. Hence the maximum is at \(y=1\), including all larger cutoffs. The variational adjoint gives the transposed terminal pairings in the dual norms.