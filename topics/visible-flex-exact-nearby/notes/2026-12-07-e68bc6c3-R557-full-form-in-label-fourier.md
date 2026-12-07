# R557: complete positive-form, exact-moment and angular remainders in the true Fourier label

This is proved at **each R540 field**, using its own complete cap and actual R545 label. The R556 field is not substituted. All low and intermediate angular orders are retained. This result bounds three complete components of the physical Frobenius graph; the separate radial impedance-to-Airy error and the R554 angular principal graph are added separately.

Let \(H=-9\partial_x^2+V\ge0\) be the current Liouville operator on the normalized curvature circle, \(C=(1+D_x^2)^{1/2}\), and \(P_{\ge K}\) its true Sturm projection. In the actual label write \(\Pi_J=1_{\{|j|\ge J\}}\), and \(T=T_{5/6}(\psi)\). R550 and the preceding R557 lemma give
\[
(m,M,B,L_{1/3})_S=(.79455,1.56033,330,3.541253),\quad
(m,M,B,L_{1/3})_N=(.88396,1.16257,110,2.005418),
\]
where \(m<\psi'<M,\ |\psi''|<B\) and
\(\|C^{1/3}TC^{-1/3}\|<L_{1/3}\) on the entire space.
Put
\[
a=(5/6)Bm^{-2/3},\quad l_1=M^{4/3},\quad
\beta_2=(1+v/9)^{1/3},\quad v_S=2.520,\ v_N=1.297.
\]

## 1. One normalization for every component

For a raw cap remainder \(E\) in Liouville measure, R530 gives the physical graph remainder
\[
(3/2)^{2/3}\beta^{-1}TET^*,\qquad
\beta=(\kappa_1/q_0^2)^{1/3}.
\]
The common Frobenius impedance has
\(R_*(j)\ge r_c(3|j|)^{2/3}\), \(r_c=(3/2)^{2/3}r_A\).
Consequently its double-halfweight norm is at most
\[
Q_e\|\Pi_JD^{1/6}TET^*D^{1/6}\Pi_J\|,\qquad
Q_e=\frac{1}{r_A\beta3^{2/3}}
 \le\frac{(q_{0,\max}/3)^{2/3}}{d_e}.                 \tag{1}
\]
Here \(d_S=1.94,d_N=.939\), and \(q_{0,\max}=1.008,.921\).
The last inequality follows from the actual radial lower bound
\(D_0(\nu^2)\ge d_e\nu^{2/3}\) and its proved Airy limit.
Thus \(Q_S<.249129098,Q_N<.484648261\).
There is no conversion of a lower impedance bound into an upper raw error.

For a nonnegative spectral weight \(W\), suppose \(W_j^2\le r\) at every order and \(W_j^2\le c_Kj^{-2/3}\) for \(j\ge K\). On the finite complement put
\[
d_K^2=\sup_{j<K}(j^2+2v/9)W_j^2.
\]
The exact derivative estimates and min-max bound imply
\[
\|\Pi_JD^{1/6}TWP_{<K}\|
 \le\ell_W:=J^{-5/6}(a\sqrt r+l_1d_K).               \tag{2}
\]
Indeed \(\Pi_JD^{1/6}\) is bounded by \(J^{-5/6}D\), and
\(\|D WP_{<K}\|\le d_K\). This pays actual finite-to-Fourier-high leakage.

Set \(A=1+H/9\). Since \(C^2\le(1+v/9)A\), operator monotonicity gives
\[
\|C^{1/3}WP_{\ge K}\|^2
 \le \beta_2c_K[1+(1+v/9)/K^2]^{1/3}=:h_W^2.
\]
It follows that
\[
\|\Pi_JD^{1/6}TWP_{\ge K}\|
 \le f_Jh_W,\qquad f_J=J^{-1/6}L_{1/3}.             \tag{3}
\]
The input projections in (2),(3) are orthogonal. Hence the square of the whole column norm is at most \(\ell_W^2+f_J^2h_W^2\). No compression of an unknown inverse is used.

## 2. Entire positive-form remainder, including raw and designed caps

R550 gives the exact full-space factorization
\[
E_r=W(K_0+K_1)W,\qquad \|K_0\|\le1,\quad
\|K_1\|<\gamma,\qquad
\gamma_S=.05034,\quad\gamma_N=.04728.
\]
These larger values include the designed genuine grips. The same diagonal weight has
\(W_j^2<99.602035,81.068446\) at every order, including zero.

If \(c_N^{\rm ret}\) is the Q128 retained coefficient in the current whole-form receipt, the original **raw** positive-majorant formula proves
\[
W_j^2\le2c_N^{\rm ret}j^{-2/3}\quad(j\ge N).
\]
To see the factor 2, the Taylor and whole-Poisson terms are bounded before normalization by \(R_{\rm raw}/\lambda\), with
\(\lambda\ge2c^{1/3}j^{2/3}\); their recorded coefficient is at least
\(R_{\rm raw}/(4c^{1/3})\). The recorded nonnegative angular fee only enlarges this majorant. This deduction uses the actual raw proof, not multiplication of a normalized error by a lower bound on \(D_0\).

Equations (1)–(3) give
\[
{\cal E}_r(J)\le Q_e(1+\gamma)
                \big(\ell_W^2+f_J^2h_W^2\big).      \tag{4}
\]
Every interaction inside \(K_0+K_1\) is kept. The finite \(d_K^2\) is priced on every interval between the recorded thresholds, using the better of the all-order and power majorants. The scalar function
\((j^2+2v/9)j^{-2/3}\) is increasing on these intervals.

## 3. The exact finite-frequency moment

Let
\[
\Delta_j=I_f(\nu_j)-3/10,\quad
M=A_1-D_1,\quad K_\Delta=\tfrac12(\Delta M+M\Delta).
\]
The complete radial identity \(I_f+I_g=1/2\) implies \(|\Delta_j|\le.3\), also at zero where \(\Delta_0=.2\).
The same current receipt, before discarding the exact moment, gives
\[
|\Delta_j|\le d_Nj^{-2/3},\quad
d_N=\frac{2(c_N^{\rm lim}-c_N^{\rm ret})}{M_{0,\rm used}}
\quad(j\ge N).                                    \tag{5}
\]
Here both coefficients are taken from the **same retained-row calculation**, and \(M_{0,\rm used}\) is exactly the Q128 maximum used there. Subtracting the two integer coefficients leaves the upward-rounded virial fee. The denominator is not replaced by a larger rounded norm.

Use \(W=|\Delta|^{1/2}\). On \(P_{<K}\), the two finite columns of
\(T\Delta M T^*\) are \(TWP_{<K}\) and \(TMWP_{<K}\). The latter obeys
\[
\ell_{MW}=J^{-5/6}
 [aM_0\sqrt{.3}+l_1(M_1\sqrt{.3}+M_0d_K)],
\]
where \(M_0=\|M\|_\infty\) is bounded by the actual recorded interval and
\(M_1=\|\partial_xM\|_\infty\) by one third of its physical-\(\phi\) derivative.
Thus the entire low contribution costs \(\ell_W\ell_{MW}\).

For multiplication,
\[
L_M:=\|C^{1/3}MC^{-1/3}\|
 \le M_0^{2/3}(2M_0^2+M_1^2)^{1/6}.
\]
This follows from the full \(L^2/H^1\) multiplication bounds and interpolation; the same bound holds for its adjoint. Using (5) on the high spectral part gives
\[
{\cal E}_\Delta(J)\le Q_e[
 \ell_W\ell_{MW}+f_J^2\beta_2d_K^{\rm tail}
       (1+(1+v/9)/K^2)^{1/3}L_M].                  \tag{6}
\]
Both halves of the anticommutator obey this bound. Its two mixed finite/infinite products were not deleted.

## 4. Entire angular-kernel remainder

Write \(E_a\) for the raw first-moment angular remainder after \(M_{C_1}+K_\Delta\). R550 rechecked the full column estimate
\[
\|E_aP_{\ge N}\|,\ \|P_{\ge N}E_a\|\le3.41/N
 \quad(N\ge8192).                                  \tag{7}
\]
It is self-adjoint. The two complete Gram kernels each have norm at most one half times their multiplier norm, including the zero channel. Therefore
\[
\|E_a\|\le U_a=.8\|A_1\|+.7\|D_1\|+.3\|A_1-D_1\|.
\]
The actual values are below .081164022 and .614490336.

For \(K\ge8192\), put
\[
s_K=[1+(1+v/9)/(4K^2)]^{1/3},\quad
\ell_0=J^{-5/6}[a+l_1(K^2+2v/9)^{1/2}].
\]
Decompose the entire Sturm space into \(P_{<K}\) and dyadic blocks
\([2^nK,2^{n+1}K)\). Equation (7), orthogonality of these output blocks, and the \(C/A\) comparison give
\[
X_K=\|C^{1/3}P_{\ge K}E_aP_{<K}\|
 \le\frac{\sqrt{\beta_2s_K}(3.41)2^{1/3}K^{-2/3}}
             {\sqrt{1-2^{-4/3}}}.
\]
For the high/high block, the block Schur matrix, after factoring
\(\beta_2s_K(3.41)K^{-1/3}\), has entries at most
\(2^{(m+n+2)/3-\max(m,n)}\). Each row sum is
\(A t-Bt^2\), \(t=2^{-n/3}\), where
\[
 A=\frac2{2^{1/3}-1}+\frac1{1-2^{-2/3}},\quad
 B=\frac{2^{2/3}}{2^{1/3}-1}.
\]
Its continuous maximum \(A^2/(4B)<4.425026<4.5\) is checked at Q160. Consequently
\[
{\cal E}_a(J)\le Q_e[
 U_a\ell_0^2+2\ell_0 f_JX_K+
 f_J^2\beta_2s_K(15.345)K^{-1/3}].                 \tag{8}
\]
This includes both cross blocks and every dyadic high block.

## 5. Directed prices and continuation

The source evaluates (4),(6),(8) with outward Q160 arithmetic. It selects among certified thresholds only; no numerical operator sampling is used. The bounds are:

| Actual label \(J\) | All three components, south | All three components, north |
|---:|---:|---:|
|16777216|.075168368|.024549220|
|33554432|.058912820|.018919059|
|67108864|.046312063|.014608154|
|134217728|.036532555|.011298534|
|268435456|.028787279|.008842362|

These components are the full cap form relative to its actual \(D_0\) and \(C_1\), with \(K_\Delta\) now explicitly paid in the common Frobenius convention. The independent radial Airy error is still required, as are the already separated angular principal graph and the full finite Schur feedback. No entire angular inverse or final closed family follows from this table.

[Fractional pullback proof](2026-12-07-e68bc6c3-R557-near-identity-fractional-pullback.md) ·
[Current raw complete caps](../results/R550-complete-current-raw-cap-reflections-in-the-true-locked-labels.md) ·
[Raw positive-majorant derivation](2026-12-06-e68bc6c3-R508-effective-first-multiplier-bounds-in-the-complete-positive-caps.md) ·
[Full column and all-order proof](2026-12-06-e68bc6c3-R508-complete-cayley-with-intermediate-angular-orders.md) ·
[Exact physical convention](../results/R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md) ·
[Directed source](2026-12-07-e68bc6c3-R557-full-form-in-label-fourier.mjs) ·
[Short receipt](2026-12-07-e68bc6c3-R557-full-form-in-label-fourier-receipt.json).

Root actually pulled main at 2026-12-07 08:19:59.118658359 UTC to
a11c7fa51ec001cfd5fd4f6f310910aa92ee06ec. Both README blobs remained
b9484a599d60e395cafa7258690df32bca330fc2 and
7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.
