# R578. Cell-averaged complete radial impedance and closed parameter boxes

Fix the actual positive-collar metric and moving-root parameter box used in R556/R557. For the scalar complete radial problem of R525, write
\[
 y''=\lambda^3 k(t)y,\qquad \lambda=\nu^{2/3},\qquad
 R_0(\lambda)=D_0(\lambda^3)-r_A\kappa_1^{1/3}\lambda-\frac{\kappa_2}{5\kappa_1},
\]
where \(k(t)=\kappa_1t+\kappa_2t^2+\cdots\) at the actual turning circle. The full collar continues to \(L=1/16\). The far continuation is retained, not fitted at a finite endpoint.

**Theorem.** On the actual north collar, the following strict bounds hold for every spectral parameter at least the displayed threshold. They cover the entire continuous parameter ranges, not just eigenvalues or sample points.

| lower \(\lambda\) | bound for every larger parameter |
|---:|---:|
|1024|20.111229282|
|1280|9.369556649|
|1536|3.895190683|
|1792|1.613457084|
|2048|.708976016|
|2304|.366788576|
|2560|.238910395|
|2816|.189133236|
|3072|.084942716|

The existing smaller bounds may be intersected with this table. Below 1024 keep the preceding full radial certificates. Above 3072 the existing weighted Langer continuation applies. Every infinite Sturm split \(K\ge65536\) has \(\lambda_K>3072\), so its complete scaled-tail proof is unchanged.

This theorem is a radial summand in the complete physical cap decomposition. The actual angular potential, change of label, nonradial and nonlinear terms must still be added. Other physical fields may use this scalar theorem only after placing their actual metric and root data inside the same parameter box; their angular labels are not transferred by it.

[Q160 source](../notes/2026-12-07-e68bc6c3-R557-averaged-radial-envelope.mjs) · [preceding complete finite comparison](../notes/2026-12-07-e68bc6c3-R557-direct-finite-riccati.md) · [whole weighted continuation](../notes/2026-12-07-e68bc6c3-R557-weighted-langer-continuation.md)

## 1. A complete error estimate using cell averages

Let \(k\ge0\) on \([0,a]\), and keep any fixed terminal impedance \(r\in[0,\infty]\). Normalize the positive solution by \(y(0)=1\), and impose \(y'(a)+ry(a)=0\), with the Dirichlet interpretation at infinity. Let \(D_k=-y'(0)\). Both \(y\) and the corresponding solution \(\bar y\) for a nonnegative cell-average potential are nonincreasing, since \(y''\ge0\) and \(y'(a)\le0\).

On a partition cell \(I_i=[a_i,a_i+h_i]\), let
\[
 \bar k_i=h_i^{-1}\int_{I_i}k(t)\,dt,\qquad
 B_i=\sup_{x\in I_i}\left|\int_{a_i}^{x}(k(t)-\bar k_i)\,dt\right|.
\]
The exact Wronskian identity, with the same terminal impedance, is
\[
 D_k-D_{\bar k}
  =\lambda^3\int_0^a(k-\bar k)y\bar y\,dt .
\]
The primitive of \(k-\bar k\) vanishes at both ends of each cell. Integration by parts and monotonicity of \(y\bar y\) therefore give
\[
 \boxed{\quad |D_k-D_{\bar k}|
       \le\lambda^3\max_i B_i .\quad} \tag{1}
\]
Indeed the sum of the variations of \(y\bar y\) is
\(1-y(a)\bar y(a)\le1\). This is uniform in the unknown terminal impedance, including the Dirichlet limit.

If \(|k'|\le M_i\) on a cell, then
\[
 B_i\le M_i h_i^2/8. \tag{2}
\]
For \(x=a_i+s\), express the primitive through \(k'\). Its kernel is
\((s-u)_+-s(h_i-u)/h_i\), which is nonpositive, and its absolute integral is \(s(h_i-s)/2\le h_i^2/8\). This proves (2) without assuming that \(k'\) has one sign.

In the physical application take \(a=.003\). The true continuation from .003 to \(L\) has nonnegative impedance. Consequently the lower cell-average problem uses terminal Neumann data and the upper one terminal Dirichlet data, followed by the two-sided error (1). No unknown positive-collar behavior has been removed.

## 2. Directed average coefficients of the actual metric

Use the same original frozen metric, full amplitude interval \(\eta_0\pm1.336\,10^{-10}\), moving-root brackets, and fixed other metric parameter as in the preceding complete continuation. The static data identity is
27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203.

On 512 closed parent cells, the directed metric model encloses normalized derivatives through order six. Each parent is divided into 16 cells, giving 8192 cells. Integrate the midpoint Taylor coefficients through degree five exactly over each child; the whole-parent sixth normalized derivative multiplies the nonnegative sixth-power moment as a remainder. The result encloses the exact cell average for every allowed metric and root. Intersect its lower bound with zero using the true nonnegativity of \(k\).

The full-parent first derivative gives (2). The exact upper integer used for the common primitive error is recorded in the output. A convenient display is
\[
 \max_i B_i<3.635657670870\,10^{-13}.
\]
This price is multiplied by the upper endpoint cubed of each spectral box. It is an error for the whole continued impedance, not a separate error paid at every cell.

The two root constants and \(r_A\) are enclosed as in R525 and the preceding direct Riccati certificate. The Airy slope uses positive fundamental-function series at \(X=10\), with its positive tails retained; no rounded special-function value is inserted.

## 3. Positive transfer and its parameter derivative

For constant \(q=\lambda^3\bar k_i\), put
\[
 C=\cosh(\sqrt q\,h),\quad
 S=\frac{\sinh(\sqrt q\,h)}{\sqrt q},\quad
 A=\frac{CS-h}{q},\qquad A(0)=2h^3/3.
\]
The backward impedance map and its two nonnegative derivatives are
\[
 F_q(D)=\frac{CD+qS}{C+SD},\qquad
 \partial_DF_q=(C+SD)^{-2},
\]
\[
 \partial_qF_q
 =\frac{A D^2+2S^2D+CS+h}{2(C+SD)^2}. \tag{3}
\]
The last expression follows by differentiating the exact transfer; its limit for \(D=\infty\) is \(A/(2S^2)\). All numerator terms are positive. Formula (3) avoids subtracting two nearly equal large quantities.

Let \(E=\partial_\lambda D\) for either fixed comparison potential and fixed endpoint condition. Propagate
\[
 E_{\rm left}
 =(\partial_DF_q)E_{\rm right}
       +3\lambda^2\bar k_i\,\partial_qF_q . \tag{4}
\]
At a Dirichlet final cell use the displayed infinity limit. The Neumann final derivative is zero.

For a whole spectral box, monotonicity of the positive Dirichlet energy gives the impedance range from its two endpoint values. Equations (3) and (4) then enclose the parameter derivative throughout that box. These derivatives belong to the fixed lower and upper comparison problems; no derivative of the unknown true far impedance is assumed.

All transfers satisfy \(z=qh^2<.01\). Positive series for \(C,S/h,A/h^3\) are retained through \(z^2\). The tails for the first two are bounded by \(tz/[30(1-z/30)]\), where \(t\) is the last retained term. For \(A/h^3=2/3+2z/15+4z^2/315+\cdots\), the corresponding tail is bounded by \(tz/[18(1-z/18)]\). Every operation is outward at Q160.

## 4. A correlated bound on every parameter in a closed box

Write \(c=r_A\kappa_1^{1/3}\in[c_-,c_+]\) and
\(s=\kappa_2/(5\kappa_1)\in[s_-,s_+]\). For a box \([\ell,u]\), let \(d_-\) and \(d_+\) enclose the two comparison impedances at \(\ell\), and let their parameter derivatives lie in \([e_-^-,e_-^+]\) and \([e_+^-,e_+^+]\). Then throughout the box,
\[
 R_0(\lambda)\ge
 d_-^- -c_+\ell-s_+
 +(u-\ell)\min(0,e_-^- -c_+)-u^3B ,
\]
\[
 R_0(\lambda)\le
 d_+^+ -c_-\ell-s_-
 +(u-\ell)\max(0,e_+^+ -c_-)+u^3B ,
 \qquad B=\max_iB_i . \tag{5}
\]
This pays the cell-average error only once and keeps the correlation between the spectral parameter in the actual impedance and in its Airy term.

Use all 128 consecutive closed boxes
\([1024+16i,1040+16i]\), \(0\le i<128\). For a threshold below 3072, take the maximum of the absolute bounds in every box meeting the remaining interval and the complete weighted-continuation bound at 3072. This is a proved upper envelope for every larger parameter. It does not assert that the actual signed or absolute remainder is monotone. The table in the theorem is obtained by strict upward decimal enlargement of these exact maxima.

## 5. Execution and reproducibility

The new source is committed at 60285bc7e84206f42a4ad22bd90731cb8460bf49. Live V8 evaluation supplied indices 0 through 39, 64 and 96. The other 86 indices were computed once by read-only run 47884835802, jobs 146858988351, 146858988660, 146858988727 and 146858988890. Their four disjoint index sets explicitly skip all already completed boxes. The only shared inputs are the public static metric data and the same small directed arithmetic modules; no old field producer, Gram assembly or successful mathematical target was replayed.

All four jobs made a real partial clone and pull, read both README identities and found no differences. They used head 81a34fda57e493de61bf18b80014af3b14990310. The exact settings, state identity, index coverage and output digests agree across the assembled new computations.

The complete ordered JSON result plus one LF is 48703 bytes, with SHA-256
**374d550a759116ccaf1b8d847d19252110d020ed5a5dede566ad946d1960b255**.
It includes all 128 box inequalities, both comparison derivative ranges and each spatial error. Regenerable lists and full outputs are not committed. The source, parameters, run identities and digest determine them.


## Complete caps using the averaged envelope

The scalar envelope is now inserted into the **complete** R556 two-cap
operator. This is a new north radial summand calculation, not a replay of
the south calculation or of the previously paid nonradial terms.

The source is
`../notes/2026-12-07-e68bc6c3-R578-averaged-complete-caps.mjs`,
pushed at `71adb5818869cff0620e85560f5569123990ed2b`.
Its four retained inputs are the weighted continuation table, the
192-box direct Riccati output, the complete 128-box averaged output above,
and the complete three-lines cap output
`8c02ee182968a83ce5c5a0ff6f198bb7a26f0a673095e326d70b2c986ca669c6`.
All refer to state
`27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`.
The earlier three-lines proof is
`835b60381825fca54897e57742a9082e7c4554a0`,
`notes/2026-12-07-e68bc6c3-R557-three-lines-complete-caps.md`.
The finite-annulus source at
`1d9e2bc86eaaf323147e6be4c5fe2854ba6f32c3` is used without a change to its inequalities.

For each north cutoff, replace its radial form bound by the smaller of
the recorded radial bound and the new finite-annulus bound with
`averagedFiniteTail`. The suffix envelope covers every real spectral
parameter; all finite Sturm blocks, their complete derivative recurrences,
and the infinite continuation above each chosen terminal annulus are
included. For an unequal pair of cutoffs, replace only the factored radial
term by the square root of the product of the new two radial bounds.
The old complete bounds are sums of these precise Q160 radial terms and
the already established nonradial terms. Thus subtracting the identical
recorded radial term and adding the new one is an algebraic replacement
inside a proved upper bound. It assumes neither cancellation between
different operators nor an estimate on a diagonal Fourier truncation.
The code requires each resulting nonradial remainder to be nonnegative.

Strict outward upper bounds on the whole cap operators are:

| cutoff J | south, complete | north, radial | north, complete |
|---:|---:|---:|---:|
|16384|12.414845737|214.788679839|227.373461685|
|24576|7.033758344|91.129300957|98.194373132|
|26624|6.285729842|68.622335728|74.953624010|
|28672|5.671659849|55.152884009|60.882992541|
|32768|4.731663850|34.570056165|39.379324282|
|65536|1.985422750|5.482307712|7.619451357|
|131072|.951490278|.944675630|2.088698685|
|1125899906842624|.000176582941|.000337941411|.000394697941|

For $H=2^{50}$, the complete unequal north $H,L$ blocks have the
following strict upper bounds; the source retains the already proved
south unequal bounds verbatim.

| L | complete north H,L block |
|---:|---:|
|16384|.288754353858|
|24576|.189934890737|
|26624|.165954680025|
|28672|.149523291645|
|32768|.119987232012|
|65536|.050978072177|
|131072|.023712803137|

The single new assembled output, JSON followed by LF, has 9301 bytes and
SHA-256
`182c5babab7f84424e557250070318c7229d59a2da361ef82983dd5e00625e8b`.
Only its source and this short proof receipt are committed. The calculation
does not claim that a later nonlinear point inherits every nonradial
coefficient: transfer to that point requires its own root, label, potential,
and coefficient bounds. In particular, this complete-cap improvement
alone does not eliminate the finite middle block or prove the final
closed isometric family.
