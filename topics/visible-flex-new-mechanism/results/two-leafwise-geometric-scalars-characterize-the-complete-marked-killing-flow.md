# A two-scalar geometric test for an entire longitudinal Killing flow

Let \(Y:(\mathbb R/L\mathbb Z)\times(\mathbb R/W\mathbb Z)\to\mathbb R^3\) be a \(C^3\) torus immersion, with the given coordinate circles \(v=\mathrm{constant}\). Put
\[
 m=|Y_s|,\quad T=Y_s/m,\quad q=Y_v\cdot T,\quad
 h=|Y_v-qT|,\quad U=(Y_v-qT)/h,\quad k=Y_{ss}\cdot U/m^2 .
\]
Both \(m,h\) are positive. Here \(k\) is signed geodesic curvature, with the conormal chosen by increasing \(v\). Let \(a(v)=L^{-1}\int_0^L m(s,v)\,ds\) and introduce the fixed material coordinate
\[
                         p(s,v)=a(v)^{-1}\int_0^s m(\sigma,v)\,d\sigma .
\]
This is a global regular diffeomorphism of circle coordinates, with \(p(s+L,v)=p(s,v)+L\). Periodicity in \(v\) follows from that of \(m\). If a chosen binormal collar has \(Y(s,v)=\gamma(s)+u(v)B(s)\) and unit torsion, there \(m=\sqrt{1+u(v)^2}\) is constant along each circle and \(p=s\). The entire marked core action is preserved. A simultaneous reversal \((s,v)\mapsto(-s,-v)\) of the original metric gives \(p(-s,-v)=-p(s,v)\).

The translations \(p\mapsto p+H\) are isometries for **every** phase if and only if both \(h(s,v)\) and \(k(s,v)\) are independent of \(s\) on each leaf. For the proof use \(ds=(a/m)(dp-p_v\,dv)\). The metric becomes
\[
                  a^2\,dp^2 +2a(q-a p_v)\,dp\,dv
                  +[h^2+(q-a p_v)^2]\,dv^2.                         \tag{1}
\]
Therefore invariance is equivalent to constancy of \(h\) and \(q-a p_v\) on every leaf. Since \(\partial_v m=T\cdot Y_{sv}\) and
\[
 \partial_s q-\partial_v m = T_s\cdot Y_v = m h k,\qquad
 (q-a p_v)_s=m(hk+a'/a),
\]
periodicity also yields \(a'/a=-\int_0^L mhk\,ds/\int_0^L m\,ds\). If \(h,k\) are constant along each leaf, (1) is invariant. Conversely constancy in (1) yields \(h k=-a'/a\), so the positive \(h\) gives the necessity of the second scalar condition.

In particular the first normalized metric coefficient is exactly independent of \(s\) for **any** initial physical immersion. Along-leaf reparameterizations may vary from row to row. Asking for constant native \(Y_s\)-speed, native cross term and native transverse speed in the initially chosen labels imposes a gauge restriction that this test removes. The resulting action is the actual conjugated circle map \((s,v)\mapsto(s',v)\) defined by \(p(s',v)=p(s,v)+H\), and the metric in (1) is a single physical pullback. There is no appeal to a phase change of the intrinsic structure during the motion.

For a fixed shape, the periodic antiderivatives of \(m\) and \(m_v\) give \(p\) and \(p_v\), with \(p_v=(\int_0^s m_v)/a-pa'/a\). Solving the strictly increasing leafwise coordinate for each prescribed \(p\) evaluates all three entries in (1), before and after a true conjugated material phase. A numerical approximation needs to preserve \(m,h>0\) and compare on fixed-shape independent grids. The metric defect in this chart may differ substantially from a direct shift of the original physical \(s\) coordinates. The diameter, all normal-chord constraints and physical embedding are unchanged by this single reparameterization. For shapes with the protected helical collar satisfying the strict quantitative margins and this exact scalar test, the previously proved four-mark construction supplies the true change in the unmarked image.


## A uniform quantitative material metric bound

Write \(b=q-a p_v\) and let \(\ell=La\). For a phase fraction \(f=(H/L)\bmod 1\), the traversed segment on the leaf has true arclength \(f\ell\), independently of its start. Integrating \(b_s=m(hk-\operatorname{mean}_{m\,ds}hk)\) yields
\[
 |\Delta b|\le\ell f(1-f)\operatorname{osc}_s(hk)\le
                \tfrac14\ell\operatorname{osc}_s(hk).
\]
Indeed writing the two complementary segment means as \(A,B\) gives the integral exactly \(\ell f(1-f)(A-B)\), including the limiting zero phases. In (1) the metric is the Gram matrix of \(C=\left(\begin{smallmatrix}a&b\\0&h\end{smallmatrix}\right)\). The two translated frames have relative matrix
\[
 C_1 C_0^{-1}=\begin{pmatrix}1&\Delta b/h_0\\0&h_1/h_0\end{pmatrix}.
\]
Its difference from the identity has operator norm \(\sqrt{(\Delta b)^2+(\Delta h)^2}/h_0\). Thus every phase on the entire physical torus has relative metric operator error at most \(2d+d^2\), where
\[
 d=\sup_v\frac{\sqrt{\operatorname{osc}_s(h)^2+
                   [\ell(v)\operatorname{osc}_s(hk)/4]^2}}
                       {\min_s h(s,v)} .
\]
For one prescribed phase, \(f(1-f)\) replaces \(1/4\). These statements require true upper oscillation bounds, upper leaf lengths and positive lower speed bounds. Sampled oscillations inserted into the formula give a numerical diagnostic; they need a continuous enclosure to establish the quoted error on the full domain. The normal speed and its product with geodesic curvature are an equivalent pair of exact scalar equations since \(h>0\).
