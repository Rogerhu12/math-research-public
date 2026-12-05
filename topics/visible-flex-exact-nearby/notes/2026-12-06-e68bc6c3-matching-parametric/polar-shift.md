# Pole translation and the exact outer metric

On the studied strip \(t=0,\ 0\le s\le1/16\), let \(L_s\) denote the true pole coordinate. Throughout the common outer constant-curvature region the metric and the R403 equations at \(y\) are exactly the center metric and equations at \(w=y-(L_s-L_0)\). Moreover
\[
 -4.634\,10^{-8} < L_s-L_0-.006998s < 5.297\,10^{-8}.
\]
In particular the center's verified angular fields and polar comparison can be translated throughout their constant-curvature domain.

For \(K=\kappa=.025\) the regular pole energy gives \(v^2+\kappa a^2=1\), with \(v<0\), so \(L_s=y+\arcsin(\sqrt\kappa\,a_s(y))/\sqrt\kappa\). Equivalently \(a_s=\sin(\sqrt\kappa(L_s-y))/\sqrt\kappa\) and \(v_s=-\cos(\sqrt\kappa(L_s-y))\). At the fixed material endpoint \(z=.6284977435660741\), set \(a^\sharp_s=a_s(z+.005s)\). The three translated-gate metric tables and their third-order parameter remainder bound yield
\[
 -4.574\,10^{-8}< a^\sharp_s-a^\sharp_0-.0019722s <5.040\,10^{-8}.
\]
The script forms the three Bernstein controls after subtracting the linear model and the center field. It adds both the uncertain center radius and the uniform true metric remainder. On the full range of \(a^\sharp_s\), the derivative \((1-\kappa a^2)^{-1/2}\) lies between 1.0130940584 and 1.0130973077. The mean value theorem and fixed-point multiplication give the displayed pole bound. To reproduce, run polar-shift.mjs on the trans-geometry.json file of the translated-gate check. The companion JSON gives integer endpoints at scale \(10^{30}\).

At any interface in this region, a zero-mean angular potential discrepancy with finitely many Fourier coefficients admits a regular harmonic extension: for angular index \(n>0\) multiply its boundary coefficient by the \(n\)-th power of \([a/(1-v)]/[a_b/(1-v_b)]\), where \(b\) is the interface. Its outward derivative at that circle equals \(-n/a_b\) times that coefficient. Indeed \(d\log[a/(1-v)]/dy=-1/a\), so it solves the rotational Laplace equation and vanishes at the pole for \(n>0\). For the R403 variables \(A=q_y/a,\ B=q_\theta/a^2\), the unsigned numerator linearized at the exact round background \(A=\sqrt{\kappa},B=0\) equals \(-\kappa\Delta_g \delta q\). This gives an explicit angular trace extension. Its true nonlinear residual at the selected angular fields and the one-sided normal derivative comparison require additional bounds.
