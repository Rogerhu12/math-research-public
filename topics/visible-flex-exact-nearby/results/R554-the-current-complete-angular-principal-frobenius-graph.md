# R554. The complete current angular principal graph in physical Frobenius normalization

**已证明。** At each actual R540 lock, use the complete current Sturm operator, current R545 angular label, and exact cosecant reference of the full negative band. The **angular principal part** of the physical Frobenius graph, including its bounded Liouville potential and both gamma-ratio changes, has the effective true-label Fourier bounds below. All modes in the conjugated operators, including their zero channels, are retained.

This pays these entire components of the R551 assembly. The separate actual radial remainder, exact moment \(K_\Delta\), complete cap-form remainder and their finite complementary feedback remain to be assembled. No full cap graph or full inverse is inferred from the table.

## 1. The exact operator being bounded

Use normalized period-\(2\pi\) angles at a turning circle. Physical frequencies are \(n=3j\). In the current curvature angle let
\[
 H=-9\partial_x^2+V,\quad H\ge0,\qquad B=-9\partial_x^2.
\]
The current R546 bounds give \(\|V\|_\infty<v_e\), with
\(v_S=2.520,\ v_N=1.297\). These are the full current Liouville potentials.

Let \(\psi\) be the current inverse curvature label, \(f=\psi'>0\), and
\[
 T_\gamma u=f^\gamma u\circ\psi,\quad a=1/6,\ b=5/6,\quad
 R_{\rm ang}=r_c T_b H^{1/3}T_a^{-1}.
\]
The identity \(T_b=(T_a^{-1})^*\) follows by change of variable, since \(a+b=1\); it does not assert that the raw physical cap graph is self-adjoint.

Put
\[
 \alpha=(-1114+3\sqrt3)/1693,\quad S=-\pi\alpha/3,\quad
 \omega=\pi/S=3/|\alpha|,\quad \mu=|j\alpha|,
\]
\[
 R_*(j)=r_c\omega^{2/3}
            \frac{\Gamma(\mu+5/6)}{\Gamma(\mu+1/6)},\qquad
 E_{\rm ang}=R_*^{-1/2}(R_{\rm ang}-R_*)R_*^{-1/2}.
\]
These are the physical fast/slow coefficients and reference of R530. For
\(D=|D_x|\) in the **actual normalized label** and \(\Pi_J=1_{\{|j|\ge J\}}\), the result is a bound for
\[
 \|\Pi_JD^{1/2}E_{\rm ang}D^{1/2}\Pi_J\|. \tag{1}
\]

[R546 current potential](R546-current-physical-root-and-positive-collar-coefficients.md) · [R551 actual inverse labels and full kernel](R551-current-inverse-label-jets-and-complete-conformal-impedance-remainder.md) · [R530 exact physical face identities](R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md)

## 2. A whole-space bounded-potential inequality

The following argument includes low modes and needs only a bounded real potential. If \(B\ge0,\ H=B+V\ge0\), \(\|V\|\le v>0\), set \(C_v=(B+v)^{1/2}\). Then
\[
 \boxed{\ \|C_v^{2/3}(H^{1/3}-B^{1/3})C_v^{2/3}\|
                  \le 7v/3.\ }\tag{2}
\]

Scale by \(v\), so it suffices to prove the case \(\|V\|\le1\). Write
\[
 H^{1/3}-B^{1/3}=E_1-E_2+E_3,
\]
\[
 E_1=(H+2)^{1/3}-(B+2)^{1/3},\quad
 E_2=(H+2)^{1/3}-H^{1/3},\quad
 E_3=(B+2)^{1/3}-B^{1/3}.
\]
The resolvent integral for the fractional power proves its operator monotonicity. Since \(B+1\le H+2\le B+3\), scalar concavity at the commuting outer bounds gives
\[
 -\tfrac13(B+1)^{-2/3}\le E_1
                  \le\tfrac13(B+1)^{-2/3}. \tag{3}
\]
For every \(x\ge0\),
\[
 (x+2)^{1/3}-x^{1/3}
 \le2^{1/3}(x+1)^{-2/3}. \tag{4}
\]
Indeed, with \(r=(x+2)^{1/3},s=x^{1/3}\), the difference is
\(2/(r^2+rs+s^2)\); the denominator is at least
\((r^3+s^3)^{2/3}=[2(x+1)]^{2/3}\).
Also \(B+1\le H+2\le2(H+1)\). Monotonicity at exponent \(2/3\), followed by inversion, yields
\[
 (H+1)^{-2/3}\le2^{2/3}(B+1)^{-2/3}.
\]
Consequently \(0\le E_2\le2(B+1)^{-2/3}\), whereas
\(0\le E_3\le2^{1/3}(B+1)^{-2/3}\). Combining the signed inequalities with (3) gives a lower form bound \(-7/3\) and upper bound \(1/3+2^{1/3}<7/3\), in that weight. Scaling back proves (2). The inequalities hold first as quadratic forms on the common form domain and extend the displayed sandwich to a bounded operator.

There is no projection or inverse of a compressed operator in this proof.

## 3. Changing the full weighted space

Let \(m<f<M,\ |f'|<B_2\), using the current R550 values
\[
 (m,M,B_2)_S=(.79455,1.56033,330),\quad
 (m,M,B_2)_N=(.88396,1.16257,110).
\]
For \(T_b\), change of variable and one differentiation give
\[
 L_0=M^{1/3},\quad L_1=M^{4/3},\quad
 A_v=\frac{5B_2}{2\sqrt v\,m^{2/3}},
\]
\[
 \|T_b\|_{L^2\to L^2}\le L_0,\qquad
 \|C_vT_bC_v^{-1}\|
 \le H_{1,v}:=(L_0^2+A_v^2+L_1^2)^{1/2}.
\]
The last inequality is the Frobenius bound for the two-by-two matrix acting on
\((\sqrt v\|u\|_2,3\|u'\|_2)\). Complex interpolation on this same positive Fourier scale gives
\[
 L_{2/3,v}^{\,2}:=
 \|C_v^{2/3}T_bC_v^{-2/3}\|^2
 \le L_0^{2/3}H_{1,v}^{4/3}. \tag{5}
\]
There is no identification of current Sturm and label Fourier projections.

The exact gamma estimate in R515 gives
\[
 R_*(j)\ge r_c(3|j|)^{2/3},\qquad j\ne0.
\]
Use (2), the congruence \(T_b(\cdot)T_b^*\), and (5). Since
\[
 \|D^{1/6}\Pi_J C_v^{-2/3}\|
       \le3^{-2/3}J^{-1/2},
\]
the entire potential contribution \(E_V\) to (1) obeys
\[
 \boxed{\ \|\Pi_JD^{1/2}E_VD^{1/2}\Pi_J\|
       \le\frac{7v}{27J}L_{2/3,v}^{\,2}.\ }\tag{6}
\]
Both \(r_c\) factors and the physical frequency powers have canceled explicitly. Every low channel inside the weighted pullback and inside \(H^{1/3}\) is still present.

The current directed constants are
\[
\begin{array}{c|rr}
&S&N\\\hline
H_{1,v}&<605.818118&<262.169709\\
L_{2/3,v}^{\,2}&<5658.830260&<1735.059059\\
(7v/27)L_{2/3,v}^{\,2}&<3697.102437&<583.429674 .
\end{array}
\]

## 4. Both gamma-ratio changes, including the constant channel

On the normalized curvature circle put
\[
 P(j)=\Gamma(|j|+5/6)/\Gamma(|j|+1/6),\quad
 G=P-D^{2/3},\quad c=5/324.
\]
For \(x>0\), the R515 integral shows that
\[
 g(x)=\log\!\left(\frac{\Gamma(x+5/6)}
                        {\Gamma(x+1/6)x^{2/3}}\right)
\]
is decreasing and \(0\le g(x)\le c/x^2\). Thus \(G\ge0\), and for \(j\ne0\),
\[
 G(j)\le c e^c|j|^{-4/3}.
\]
At zero, the beta integral is at least 6:
\[
 B(1/6,2/3)\ge6,\qquad
 P(0)\le\Gamma(2/3)/6\le\pi^{1/3}/6<1/4.
\]
The second inequality is log convexity of gamma between \(1/2\) and 1. For
\(C=(1+D^2)^{1/2}\), it follows on the **whole circle** that
\[
 \|C^{2/3}G C^{2/3}\|<1/4;
\]
the nonzero modes are even below \(2^{2/3}ce^c<.025\). The zero channel is not deleted.

Let \(K=T_bPT_a^{-1}-P\), the complete R551 conformal kernel. Then the exact decomposition is
\[
 R_{\rm ang}-R_*=
 r_cT_b(H^{1/3}-B^{1/3})T_a^{-1}
 +r_c3^{2/3}K
 -r_c3^{2/3}T_bGT_a^{-1}
 +(r_c3^{2/3}P-R_*). \tag{7}
\]
For the transformed \(G\), use the same interpolation with the normalized
\(C\)-scale:
\[
 A_1=\frac{5B_2}{6m^{2/3}},\quad
 H_{1,1}=(L_0^2+A_1^2+L_1^2)^{1/2},\quad
 \widetilde L_{2/3}^{\,2}=L_0^{2/3}H_{1,1}^{4/3}.
\]
The contribution to (1) is at most
\(\widetilde L_{2/3}^{\,2}/(4J)\).
For the last diagonal in (7), \(|\alpha|<1\) and monotonicity of \(g\) give
\[
 0\le1-\frac{r_c3^{2/3}P(j)}{R_*(j)}
 =1-e^{g(|j|)-g(|\alpha j|)}
 \le\frac{c}{\alpha^2j^2}.
\]
Therefore the complete gamma contribution has price
\[
 \frac1J\left(\tfrac14\widetilde L_{2/3}^{\,2}
                                  +\frac c{\alpha^2}\right),
 \quad\text{coefficient }<605.536799\ (S),\ <119.283937\ (N). \tag{8}
\]

[Exact reference and gamma integral](../notes/2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md)

## 5. Complete current angular-principal prices

In (7), the current R551 kernel price
\(\|\Pi_JD^{1/6}KD^{1/6}\Pi_J\|\)
enters (1) with factor at most **one**, by the same exact lower bound on \(R_*\).
Adding it to (6) and (8), in the same actual label Fourier space, gives:

| Label \(J\) | Complete angular principal, south | Complete angular principal, north |
|---:|---:|---:|
|262144|<48.750544|<6.038744|
|1048576|<9.768742|<1.339150|
|4194304|<2.101454|<.306267|
|16777216|<.457988|<.070534|
|33554432|<.214074|<.034193|
|67108864|<.102338|<.016759|
|134217728|<.049689|<.008273|

These are genuine all-frequency high blocks of the specified complete principal graph. Their finite complements still belong to the eventual full Schur problem. The current caps' \(R_{\rm rad},K_\Delta,T^{1/2}GT^{1/2}\) have not been folded into this table; their quantitative changes of space are the next separate calculation. The entire statement remains at the two R540 fields; the R549 nonlinear graph requires its own coefficient transfer.

[Directed source](../notes/2026-12-07-e68bc6c3-R554-current-principal-graph.mjs) · [Short receipt](../notes/2026-12-07-e68bc6c3-R554-current-principal-graph-receipt.json) · [Standalone replay](../notes/2026-12-07-e68bc6c3-R554-current-principal-replay.mjs)

The source uses the actual R551 whole-kernel receipt and directed Q160 arithmetic. It evaluates two elementary gamma gates, the full-space potential constants, and all rows. Receipt intervals enclose certificate prices; they do not assert positive lower bounds for operator norms. No large physical payload is reconstructed.

The latest root true pull and unchanged-rule check is
\(432c98ec4d70d2dc8ba8886fcfde84dbbde07ae6\),
2026-12-07 06:41:52.509924 UTC; matching's subsequent actual pull is
\(652a65651e9d86f353af343c8bd50403e04c9328\),
2026-12-07 06:47:09.1363326 UTC, with both README blobs unchanged.

The first contents write at 07:05:21 UTC met an actual non-fast-forward HTTP 409. An immediate native pull --rebase failed with executor 502. The subsequent read-only three-speed job146462209647 actually pulled main at 07:09:05 UTC to 72a2fc9a7a3ad906bcf347cefb38181f1dcd15e9; root independently read its full log and both unchanged README blobs at 07:14 before resuming publication. A failed native pull is not recorded as success.
