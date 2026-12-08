# Angular frequency separation for the complete polar graph

Take either R596 positive cap, its actual R592 normalized label \(Z\), \(x=Z/3\), and \(D_j=1+|j|\). Write \(c_2=(I+E_e)c_1\) for its Wronskian-one R530 graph. Set \(P_J=1_{|j|\ge J}\), \(L_K=1_{|j|\le K}\). With both mode signs and all interior Cauchy and polar data, the logarithms of **both** \(\|P_JD^{1/2} E_eD^{1/2} L_K\|\) and \(\|L_KD^{1/2}E_eD^{1/2}P_J\|\) are bounded above by the table. This applies to natural or raw boundary data, and to the same permitted gripped polar modification. The projections are applied after solving the whole cap.

| \(J\) | \(K\) | South | North |
|---:|---:|---:|---:|
| 20480 | 354 | −3.31402 | 2.29313 |
| 32768 | 355 | −18.9318 | −9.65044 |
| 49152 | 16384 | −17.3746 | −8.04242 |
| 65536 | 32768 | −16.5808 | −7.25832 |
| 98304 | 49152 | −37.0995 | −22.8660 |
| 131072 | 65536 | −57.7862 | −38.6395 |
| 229376 | 114688 | −120.3005 | −86.4108 |
| 262144 | 131072 | −141.2203 | −102.4157 |
| \(2^{20}\) | \(2^{19}\) | −646.1959 | −489.4282 |
| \(2^{22}\) | \(2^{21}\) | −2672.8895 | −2044.2628 |

Any further orthogonal compression of the indicated input and output subspaces obeys the same bounds. [Directed table](2026-12-08-e68bc6c3-R596-optical-cap-frequency-gap.mjs)

For the true optical canonical density \(p_Z\), the [root trace matrix](2026-12-08-e68bc6c3-R594-material-optical-bridge.md) gives the slow physical height
\[
      Y=B m_e R_*^{-1/2} c_1,\quad B=(3/2)^{1/3},\quad
      m_e=(\psi'_e)^{-1/6}(\beta a_0\circ\psi_e)^{-1/2}.
\]
Indeed its factor \(u=b^{1/6}\sqrt{wW}\mu^{-1/4}\), with \(b=(2/3)\sqrt\mu/(q\psi')\), equals \((2/3)^{1/6}m_e\). At \(c_2=0\) the conormal is \(\zeta_eY\), where \(\zeta_e=\pm\Theta'_e A_{\rm mat}\sigma_e\) includes the full root shift and orientation. On the working label strip, \(|\Theta'_e|<2.4,\ |A_{\rm mat}|<83,\ |\sigma_e|<6000\), hence \(|\zeta_e|<1.2\,10^6\). The antisymmetric indexing in the Wronskian only determines the common signs. Equations (8), (13) and (16) of [R530](../results/R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md) give, up to these orientation signs,
\[
 I+E_e=B^2R_*^{-1/2}\,m_e(\Lambda_{Z,e}-\zeta_e)m_e\,R_*^{-1/2}.
\]
All multipliers occur **before** the exterior Fourier projections, on their indicated sides. The subtraction of the identity has zero matrix between disjoint frequency sets.

Apply the [positive-wing deformation](2026-12-08-e68bc6c3-R596-positive-cap-analytic-ports.md) to this bilinear form. The map translates \(x\) at the turning circle by \(is_e\), with \(s_S=.00043,\ s_N=.00033\), and is the identity beyond the radial width \(l=.005999\). For a real translation the paired value is invariant when both root data are translated as prescribed by the change of variables (the bilinear variables are a mode and the conjugate of the test). By analytic continuation the same pairing may be estimated on either displaced contour. Equivalently conjugate the DtN operator by the exponential Fourier weight and use the bounded deformed form; no analytic regularity of coefficients on the undeformed far cap is needed. Orient the sign of translation to damp the high test frequency. The low input on that contour costs at most \(\exp(3s_eK)\); the high test gains \(\exp(-3s_eJ)\). Square summation over its two Hardy signs costs at most \(\sqrt2\). Reverse orientation of trial and test uses the adjoint deformed form, with the identical modulus and coercivity.

Write \(n=3J,\ k=3K,\ M_U=1100/585,\ m=.903/1.565,\ m_1=18060/31300,\ k_{\max}=.125856/.03163\), in southern/northern order. These are the preceding full trace form, displaced multiplier, its \(x\)-derivative and the collar curvature bound. For \(J\ge20480\) the deformed high extension has cost at most \(B\,1.05\sqrt{2n}\,w_e e^{-ns_e}\), including the differentiated multiplier, with \(w_e=3.275/4.218\). The two high lift factors decrease with \(J\); their values at 20480 are below the displayed constants. For all input frequencies the exact gamma ratio, including \(j=0\), gives \(D^{1/2}R_*^{-1/2}\le4(1+|3j|)^{1/6}\). Thus \(b=B\,4(1+k)^{1/6}\) bounds the low scalar diagonal. Extend the entire displaced low root function times \(m_e\) by the linear profile \(1-t/l\). Its energy costs at most \(b\,L_e(k)e^{ks_e}\), where
\[
 L_e(k)^2=m^2(1/l+l/3)+(m_1+mk)^2\,k_{\max}l/3 .
\]
This calculation also applies to constant input. The high-test root value for the \(\zeta_e\) term costs \(B\,1.05\sqrt2 n^{1/6}m e^{-ns_e}\). Consequently the asserted norm is at most
\[
 B\,1.05\sqrt2\, b\,[\,\sqrt n\,w_e M_U L_e(k)
                    +n^{1/6}m^2(1.2\,10^6)\,]\ e^{-(n-k)s_e}.
\]
The directed source evaluates the log before taking the exponential, retaining arbitrarily small log upper bounds without floating-point underflow. All intermediate material angles, the wing to the original polar cut and the polar constant are retained inside \(M_U\).
