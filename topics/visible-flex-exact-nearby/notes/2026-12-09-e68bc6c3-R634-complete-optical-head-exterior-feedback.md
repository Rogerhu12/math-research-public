# The complete normalized optical head and exterior feedback at two finite cutoffs

At the R607 rotation lock let \(P\) be the eliminated exterior of the smaller eight-group construction, \(Y=I-P\) in the scalar trace coordinates, and \(Y_K=Y\,1_{\{|j|\le K\}}\). Use the physical Wronskian form \(B=D^{1/2}W D^{1/2}\) in R518 halfweight units. The original raw row is \(A=L B\) as in the [complete meridian arm proof](2026-12-09-e68bc6c3-R634-complete-distant-arms-of-the-physical-meridian.md); the fixed scalar phase and the exterior inverse enter as \(T_B=(PAP)^{-1}L_P\), \(\|T_B\|<50\). If the original normalized row is used, its forward Schur difference has the extra contracting left \(L_Y\) (on the physical low test one uses its inverse as specified in the preceding proof). The low degree here is measured in the **original standardized slow optical coordinates**. Both cap lines and the whole negative-band evolution are exact.

Let \(G=P1_{\{|j|<J\}}, F=P-G\). The remaining low-to-low Schur form has the following certified truncation error **on its two exterior leg endpoints**, measured in ordinary \(\ell^2\):
\[
 \left\|Y_K B(P T_B P-G T_B G)B Y_K\right\|<\varepsilon(K,J).
\]
The inverse in both expressions is the same full inverse on \(P\), including all travels between \(F\) and \(G\). These bounds apply to arbitrary unit combinations, with no multiplication by the number of retained rows.

| \(K\) | Actual retained scalar coordinates through \(K\) | \(J=524288\) | \(J=1048576\) |
|---:|---:|---:|---:|
|354|355|\(2.160\,10^{-18}\)|\(2.419\,10^{-85}\)|
|8192|8193|\(5.523\,10^{-15}\)|\(6.186\,10^{-82}\)|
|16384|16385|\(6.172\,10^{-12}\)|\(6.913\,10^{-79}\)|
|24576|24577|\(3.998\,10^{-9}\)|\(4.478\,10^{-76}\)|
|32768|32769|\(2.552\,10^{-6}\)|\(2.859\,10^{-73}\)|
|40000|40001|\(.000686\)|\(7.681\,10^{-71}\)|
|45000|45000|\(.03144\)|\(3.522\,10^{-69}\)|
|63999|50064|\(85100\)|\(9.531\,10^{-63}\)|
|74999|51808|\(3.819\,10^{8}\)|\(4.277\,10^{-59}\)|

## Input and the two pressure estimates

Write \(Z\) for normalized optical angle, \(X=3\theta\), \(\psi(Z)=\Phi(X(Z))\) and \(p_Z=(p\circ X)X_Z\). At either end a normalized optical input \(u\) of degree \(K\) and unit norm has physical boundary height \(g=m^{-1}d(D)^{-1}u\); the multiplier \(m\) and \(d(0)\) are the genuine R615 values. With \(u_K=\lceil(1+K)^{1/6}\rceil/.44\), the true bounds \(|m^{-1}|<3\) on \(|\Im Z|\le .00079\) and \(d(j)>.44(1+|j|)^{-1/6}\) give on either displaced contour of height \(s\le.00075\)
\[
 H=3u_K e^{sK},\qquad H_1=u_K e^{sK}\big[9K+9/(.00079-s)\big].
\]
These are bounds for \(g\) and its physical label derivative \(3g_Z\). They use the full \(L^2\) norm of the input and preserve signed-mode interference. [Complete standardized heights](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md) · [Endpoint analytic normalizers](2026-12-08-e68bc6c3-R607-optical-boundary-off-cone.md).

For \(0\le a<s\), price the entire pressure in Hardy radius \(a\) by
\[
 C_p(e,K;s,a)=\sqrt2\,{\rm MU}_e\,{\cal T}_e(H,H_1)\,
                     {\cal T}_e(1,3/[e_{\rm nat}(s-a)]) .
\]
Here \(e_{\rm nat}=\exp(1)\), \({\rm MU}_{S,N}<398,1034\), and
\({\cal T}_e(h,b)^2=\min_l\{(1/l+l/3)h^2+k_{t,e}l^2 b^2/12\}\)
over the explicit positive grid \(l\le.005999\) in the checker. This is the same translated complete positive problem and the same separated positive/negative test as in the preceding proof; there is no compression in either positive wing. The two independent tents are minimized separately.

For the **bounded** target leg \(G\), take \(a=0\) on both endpoint traces and use the genuine all-frequency physical bound \(5891.217\) in \(E=H^1_\theta\oplus L^2_\theta\). Since \(.14<X_Z<3.4\) on the real line, each \(E\) norm is bounded by the square root of
\[
 3.4(3u_K)^2+
 \big\{u_K^2(9K+12000)^2+C_p(e,K;s,0)^2\big\}/.14 .
\]
The pressure and derivative are densities under the change of variable; their squared physical norms each divide by \(X_Z\). The source takes the common minimum over \(s=\min(.00075,1/[j(K+1)])\), \(j=1,2,3,4\). The near-arm norm \(N_e\) is at most \(5891.217\) times this bound for the incident \(K\) and the opposite endpoint \(J-1\). The latter includes an arbitrary unit test from the entire observing subspace \(G\). [Original physical Wronskian and both means](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md).

For the **unbounded** target leg \(F\), take \(s=.00075,a=.000744\). The original four-head formula for \(\psi'\), evaluated by rational interval bounds, gives \(a\inf\Re\psi'>A_e=.000512,.000613\) in south/north order. The analytic inverse chart consequently contains that whole curvature strip. The inverse reparametrization costs \(\sqrt{1.529223}\); in \(P=\sqrt{wW}\,p_Z/\psi'\) the analytic factor is below \(5.04\). The material \(rY\) costs \(rH_1/(.68\cdot.78)\), the material \(Mu\) costs \(1.3H/.78\), before that same composition cost. The maximum of the three input estimates is propagated. In the [whole clock bound](2026-12-09-e68bc6c3-R634-two-contour-hardy-propagation-on-the-physical-clock.md) keep \(\ell=.00002,r=.024495\), but use reserve \(\delta=.000005\). Then \(\gamma\) is four times its previous value, hence below .60, and the ratio of the geometric prefactors is at most \(.85/.4\). The new whole propagation norm is \(<28\,000\,000\). At the opposite end the output optical widths \(b=.000335,.000299\) in the two respective launch directions satisfy \(b\sup|\psi'|<(A_e-\delta).7654\). The full root height and pressure in that strip cost \(4.3U,2.5U\) for the resulting propagated upper bound \(U\). Price the angular derivative after shrinking to \(\alpha=b-.000003\).

For the final high test use the \(m^{-1}d(D)^{-1}\) factors, the entire translated test cap and the entire arriving pressure exactly as in the preceding proof. In that formula the propagated height tent has length .000085 and the high-test tent has length .000035. The bound \(|3(m^{-1})_Z|<30000\) holds on the required \(\alpha\); the Fourier envelopes \(j^{0}(1+j)^{1/6}e^{-\alpha j}\) and \(j(1+j)^{1/6}e^{-\alpha j}\) decrease for all \(j\ge J\). This prices the infinite \(F\) in both orientations. Call the two bounds \(R_S,R_N\).

The three terms \(F T_B G,G T_B F,F T_B F\) give the total price \(50(R_N N_S+N_N R_S+R_N R_S)\). All tests in the table use this expression before decimal rounding. At \(K=74999,J=1048576\) the two near costs are below \(1.690\,10^{23},1.726\,10^{23}\), and the two infinite far costs are below \(2.310\,10^{-100},5.063\,10^{-84}\). The estimate does not apply a projected inverse inside the transfer. A solver that substitutes a finite inverse there must certify its residual on all the omitted rows.

The actual list is \(\texttt{smaller-retained.txt}\) from run 48363699877, job 148516834612, artifact 16314263268. Its ZIP SHA-256 is \(\texttt{3f1e3677dac5e2cf8d9443e5ad619ef9f415ef976b58676b0d3c82b99900a275}\); the extracted member SHA-256 is \(\texttt{5b9b81cdd577dd11607b4cf85e2d7077fbff2ccbf31f20f887b78839991a972d}\). Both were checked prior to counting. There remain 10159 scalar trace coordinates beyond 74999 in the original smaller partition, all three controls, the independent gauges and phase, and the within-band couplings of all 51808 displayed coordinates. Neither a finite inverse nor a nearby nonlinear zero is inferred from the endpoint error. [Original eight-group construction](2026-12-09-e68bc6c3-R634-complete-eight-group-midpoint-exterior.md) · [Reproducible directed checker](r508_physical_material_integral/r634_complete_optical_head_feedback.py).
