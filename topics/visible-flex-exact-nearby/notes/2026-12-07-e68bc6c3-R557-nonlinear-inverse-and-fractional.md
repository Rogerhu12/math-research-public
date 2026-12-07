# R557: true nonlinear inverse-label jets and full fractional transport

At the **same R556/R561 nonlinear radial zero with prescribed \(\alpha_{1693}\)**, let \(\psi_e\) be the actual inverse curvature label. All angles below have period \(2\pi\). The complete-circle bounds are
\[
\begin{array}{c|rrrr|r}
 &\psi'_{\min}&\psi'_{\max}&|\psi''|&|\psi'''|
 &\|C^{1/3}T_{5/6}(\psi)C^{-1/3}\|\\ \hline
 S&.79296&1.56354&20.365&7224.063&2.948621\\
 N&.88214&1.16503&9.846&4010.974&1.669122
\end{array}                                             \tag{1}
\]
Here \(C=(1+D^2)^{1/2}\), \(T_b(\psi)u=(\psi')^b u\circ\psi\).
The norm is on the **entire** Fourier space, including zero. No current Fourier or Sturm compression is substituted.

## 1. Exact same-field factorization

R561's complete current-to-old comparison proves
\[
\chi_{\rm new}=C_e\circ\chi_{\rm old}\circ R_e,\qquad
C_e=h\circ(h_*^{-1}+D_e\circ\psi_{\rm old}),             \tag{2}
\]
up to irrelevant real constant translations. Here \(h_*\) is the old exact northern correction, \(h\) is the current true return conjugacy, and
\(R_e=\Phi_{\rm old}\circ\Phi_{\rm new}^{-1}\).
The southern \(D_S\) is a function of the **old curvature angle**, holomorphic on width .023 with norm below \(5.963\,10^{-7}\); \(D_N=0\).
The comparison includes both moving roots, the actual metric parameter, the entire polar graph and the actual nonlinear correction.

Uniformly on real inputs,
\[
.9744<h'<1.0258,\quad |h''|<7.56,\quad |h'''|<2679.
\]
R516 gives
\[
.9999727<h_*'<1.00002714,\quad |h_*''|<.05403418,\quad
|h_*'''|<79.78923.
\]
The old **true inverse** labels have full triples/fourth entries
\[
(m_o,M_o,B_o,C_o)_S=(.81348742,1.52339064,7.414657,1906.74791),
\]
\[
(m_o,M_o,B_o,C_o)_N=(.90493466,1.13516476,.474707,273.10714).
\]
These old data occur only as exact factors in (2).

In the **new curvature angle**, R561 independently bounded
\[
\|R_e'-1\|_{|\Im\phi|<.05}
 <\epsilon_S=.000007634,\quad \epsilon_N=.000002231.     \tag{3}
\]
Thus \(|R_e''|<\epsilon_e/.05\) and
\(|R_e'''|<2\epsilon_e/.05^2\), by Cauchy. The strip in (3) is not inferred from a real derivative lower bound.

## 2. Complete inverse jets without losing correlated factors

For an increasing map with first bounds \(m,M\) and next absolute bounds \(B,C\), its inverse has
\[
m_{\rm inv}=1/M,\quad M_{\rm inv}=1/m,\quad
B_{\rm inv}=B/m^3,\quad C_{\rm inv}=C/m^4+3B^2/m^5.     \tag{4}
\]
Put \(L_e=h_*^{-1}+D_e\circ\psi_{\rm old}\).
Cauchy on the .023 strip gives \(d_k=k!\delta/.023^k\), \(k=1,2,3\), with \(\delta=5.963\,10^{-7}\) south and zero north. Direct composition yields
\[
\begin{split}
m_L&=m_{h_*^{-1}}-d_1M_o,\quad M_L=M_{h_*^{-1}}+d_1M_o,\\
B_L&=B_{h_*^{-1}}+d_2M_o^2+d_1B_o,\\
C_L&=C_{h_*^{-1}}+d_3M_o^3+3d_2M_oB_o+d_1C_o .
\end{split}
\]
For \(C_e=h\circ L_e\), use
\[
m_C=.9744m_L,\quad M_C=1.0258M_L,\quad
B_C=7.56M_L^2+1.0258B_L,
\]
\[
C_C=2679M_L^3+3(7.56)M_LB_L+1.0258C_L.
\]
The directed bounds give \(m_C>.974335071\) south and \(>.974373555\) north, with \(B_C<7.622007,7.615846\), respectively.

Now invert these factors using (4). The actual inverse identity is
\[
\psi_{\rm new}=R_e^{-1}\circ\psi_{\rm old}\circ C_e^{-1}.\tag{5}
\]
If \(P=\psi_{\rm old}\circ C_e^{-1}\), then
\[
M_P=M_oM_{C^{-1}},\quad
B_P=B_oM_{C^{-1}}^2+M_oB_{C^{-1}},
\]
\[
C_P=C_oM_{C^{-1}}^3+3B_oM_{C^{-1}}B_{C^{-1}}+M_oC_{C^{-1}}.
\]
Apply the same chain rule once more with \(R_e^{-1}\).
The resulting upper second/third derivatives are
\(20.364182551/7224.062465\) south and
\(9.845545343/4010.973271\) north. This proves the jet part of (1).

## 3. Full fractional transport

For each near-identity inverse factor \(\varphi\), use the R557 whole-space Bessel commutator bound. With \(m<\varphi'<M\), \(|\varphi''|<B\), put
\[
\delta=\max(M^{5/6}-1,1-m^{5/6}),\quad
L=(5/6)Bm^{-1/6}.
\]
Then
\[
\|C^{1/3}T_{5/6}(\varphi)C^{-1/3}\|
 \le \left[1+\delta+\frac9{2\pi}(2\delta)^{2/3}L^{1/3}\right]
 m^{-1/3}\max(m^{-1/2},M^{1/2})^{1/3}.                \tag{6}
\]
This includes the full periodized commutator kernel and every intermediate frequency.

For the old weighted pullback, its exact whole \(L^2/H^1\) bounds interpolate to
\[
L_o=M_o^{2/9}
 [M_o^{2/3}+M_o^{8/3}+((5/6)B_om_o^{-2/3})^2]^{1/6}.
\]
It is below 2.139200621/1.211433157. The inverse composition (5) factors the pullback in reverse order:
\[
T_b(\psi_{\rm new})=T_b(C_e^{-1})T_b(\psi_{\rm old})T_b(R_e^{-1}).
\]
Directed evaluation of (6) gives near-correction factors
1.378306981/1.377787579 and near-curvature factors
1.000049444/1.000014450. Their complete product gives the last column of (1); the squared bounds are 8.694365397 and 2.785967156.

No old label is used in place of the new label. Equation (2) is an actual identity between the two specified physical fields, and each nontrivial new factor has been priced. These bounds feed the same-point full Frobenius assembly; they do not themselves prove the finite Schur inverse or the all-angle nonlinear zero.

[Current exact comparison and analytic coordinates](../results/R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md) ·
[Old full inverse jets](../results/R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md) ·
[Whole fractional multiplier proof](2026-12-07-e68bc6c3-R557-near-identity-fractional-pullback.md) ·
[Directed source](2026-12-07-e68bc6c3-R557-nonlinear-inverse-and-fractional.mjs) ·
[Short receipt](2026-12-07-e68bc6c3-R557-nonlinear-inverse-and-fractional-receipt.json).
