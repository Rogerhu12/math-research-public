# Coupling a high wave through the entire negative band to the opposite physical cap

Work at the matched R596 point with its two R592 labels and compact type-fixed equation. Let \(Y_e(b)\) be the complete homogeneous negative-band wave launched at turn \(e\) by an arbitrary unit pair of slow and fast coefficients with the standard R594 incident weight \(D^{1/2}\), \(D_j=1+|j|\), supported in \(|j|\ge J\). At the other turn \(i\), read its physical Wronskian with \((u_i,\Lambda_i^{(*)}u_i)\), where \(u_i\) is any physical height of angular degree at most 354. The complete positive cap (including either genuine adjoint orientation and the permitted grip) supplies its conormal. All angular orders of that conormal and all intermediate wave orders enter. The bound per end uses \(\|u_i\|_{L^2_\theta}\). The last column sums both orientations for a full projected material \(H^1\) test and an independent direct sum of incident pairs, using the disjoint-turn trace estimate from the [whole-wing forcing proof](2026-12-08-e68bc6c3-R596-positive-material-weak-crossing.md).

| \(J\) | Opposite cap south | Opposite cap north | Both pairs |
|---:|---:|---:|---:|
|196608|.000061346|.025172263|.026204404|
|204800|.000001508|.001447150|.001506484|
|212992|3.692924e−8|.000083134130|.000086542637|
|221184|9.046809e−10|4.781049e−6|4.977072e−6|
|229376|2.161270e−11|2.694192e−7|2.804654e−7|
|245760|1.217892e−14|8.495415e−10|8.843727e−10|
|262144|7.064457e−18|2.753609e−12|2.866507e−12|
|294912|2.207856e−24|2.733194e−17|2.845255e−17|
|327680|8.744743e−29|6.794054e−21|7.072610e−21|

Thus at 229376 the product of the squared last-column bound and the reference inverse prices \(5.674752(10^{15}/469571)\) is less than .000952. This prices one interaction between the specified spaces. Using a cap graph to select the incident pair requires its actual injection and testing bounds; other finite rows, the metric columns, gauges, and the rotation equation have their own couplings. [Directed calculation](2026-12-08-e68bc6c3-R596-opposite-cap-wave-coupling.mjs)

## Actual data at the end where the cap is tested

Write the canonical unweighted two-vector of the low cap datum as \(c\), so that the incoming/outgoing connection in these coordinates is the R518 Wronskian matrix. Its dual Wronskian rotation interchanges the two entries with a sign and is unitary. Split the physical data exactly into \((u_i,0)+(0,\Lambda_i^{(*)}u_i)\); the second term has zero slow coordinate. Define \(t_i(k)=\|1_{|j|\ge k}D^{1/2}c\|\) per unit \(u_i\). At \(k\ge1024\) it is bounded by
\[
 t_i(k)\le p_i\max(1,(20480/k)^{2/3})\sqrt{k/20480}
 e^{-3s_i(k-20480)}+2\,10^{11}(1+k)e^{-.0038k},
\]
where \(s_i=.00043/.00033,\ p_i=.000859410/.090162\).

For the purely conormal term use the exact (3/2)^{1/3} multiplier inside the projection from the [complete positive cap proof](2026-12-08-e68bc6c3-R596-positive-cap-analytic-ports.md). Its numerical ordinary-height prices at 20480 are below \(p_i\). With \(n=3k\), its lift factor \(w_{p,m}(n)\) is the sum of positive multiples of \(\sqrt{c_0+c_1 n^{-4/3}}\) and \(n^{-2/3}\), hence the displayed backwards ratio. For \(n\ge3072\) its triangular length is below .005999, and \(\sqrt n e^{-ns_i}\) decreases. The Gamma bound from R530 with \(\omega<5\) gives \(C_x^{1/2}R_*^{-1/2}\le1.05 n^{1/6}\) on this whole range, using \(r_c>(3/2)^{2/3}(.729)\). For all integer \(j\), \(1+|j|\le(1+9j^2)^{1/2}=C_x(j)\).

For \((u_i,0)\) use the inverse matrix of the [two physical Cauchy variables](2026-12-08-e68bc6c3-R594-material-optical-bridge.md). That inverse supplies \(D^{-1/2}c\); multiply its \(j\)-th coefficient by \(1+|j|\). On the same .0038 label contour the three coefficient costs for unit physical pair are bounded by
\[
 3(1+j)^{-1/6}/.25+
 3(1+j)^{-5/6}(6000+119\sqrt{1063})/.15 <2.0\,10^5 .
\]
The Gamma inequalities there already give these simple bounds for \(j\ge1024\). The Fourier test contributes \(e^{-.0038(j-2.4\cdot354)}\). Sum squares over both signs and all 709 physical Fourier inputs, converting the input \(L^2\) height to its \(H^{1/2}\) norm at cost \(\sqrt{1063}\). The geometric sum with slope \(.0038-1/(1+k)\) is bounded by the second term in \(t_i(k)\).

For \(|j|<1024\), \(\|D^{-1/2}c\|<10^{13}\) suffices. On the real circle the triangular cap lift of \(u_i\) costs below 169, and the trace form costs below 1100 on collar lifts. Test the other entry against a real-coordinate lift of \((3/2)^{1/3}m_e R_*^{-1/2}D^{-1/2}g\) of length .005999. Here \(|m_e|<1.565,\ |(m_e)_x|<31300,\ R_*^{-1/2}<4\), the last inequality including zero by R530 (15). Its \(H^1_x\) norm is at most \((3/2)^{1/3}4[1.565(1+3072)+31300]\|g\|\). The lift costs at most \(14\) times that norm by the real triangular profile. The remaining real height term from the inverse root matrix costs below \(10^7\), using \(|u_{\rm trace}|>.25,|v_{\rm trace}|>.15\), shift below 6000, the same low Gamma bounds and physical-to-label \(L^2\) density ratio below five in norm. These contributions fit the stated head bound.

## Propagation of every retained and complementary component

Let \(M=M_0+\Delta M\) be the actual unweighted two-vector connection. The real reference diagonal block \(M_0(j)\) has norm at most \(4/\sqrt3<3\) by the [exact cosecant connection](2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md). Its high contribution costs \(3t_i(J)\). On disjoint bands \(j\ge J,\ |k|\le K<J\) (with both signs understood) the double-\(D^{1/2}\) norm of \(\Delta M\) is bounded by
\[
 O(J,K)=\frac{32(1+J)^3(1+K)^3 e^{123-.0014683J+.004085K}}
 {\sqrt{(1-e^{-2(.0014683-3/(1+J))})(1-e^{-.00817})}} .
\]
The [two-ended contour](2026-12-08-e68bc6c3-R590-complete-negative-wave.md) proves the entry estimate with exponent 230 and the displayed linear weights. The [R573 prefactor proof](../results/R573-exponential-frequency-separation-for-the-complete-two-ended-wave.md) contains exactly one \(e^{118}\) for the regular propagation. On this same switched contour of width .008 the [sharper full three-density integral](2026-12-08-e68bc6c3-R594-sharp-material-volume.mjs) on the wider .016 gives \(e^{10.7}\) for that factor, with identical \(\ell=2.74\). Thus \(230-118+10.7<123\). All short root layers, the singular logarithmic term and both density/coordinate changes retain their full original prices. Summing squares includes both signs and both components.

Irrespective of band separation, the [complete R594 two-port difference](../results/R594-the-infinite-matching-compression-at-the-forty-seven-mode-rotation-root.md) costs at most \(12000+3R(k,k)\). For \(k\ge20480\) take 65000: the R590 retained-edge formula at 20480 gives \(R<3014\) and later projections are contractions. One can obtain this same bound by evaluating its two exterior weights at 20480 and then projecting. At smaller cuts \(10^{12}\) follows directly from its full \(130[1.21582(2411+6544)]^2\) interior bound and the first insertion. These bounds apply before selecting either cap polarization.

Test the weighted output \(D^{1/2} M c\) and its Wronskian-transposed version. On frequencies below 1024 pay \(10^{13}O(J,1023)\). On each bin \([k,k+255]\), \(k=1024,1280,\ldots,65280\), pay
\[
 \min(O(J,k+255),V_k)\,t_i(k)/(1+k).
\]
The divisor converts the **actual** \(D^{1/2}c\) into the input \(D^{-1/2}c\) of the double-sided propagation price. The remaining whole infinite tail costs \(65000\,t_i(65536)/65537\). Both cap orientations obey the same estimates, including a nonsymmetric raw graph. Adding the reference contribution proves the table. No projection of an intermediate wave or the opposite cap conormal has been imposed.
