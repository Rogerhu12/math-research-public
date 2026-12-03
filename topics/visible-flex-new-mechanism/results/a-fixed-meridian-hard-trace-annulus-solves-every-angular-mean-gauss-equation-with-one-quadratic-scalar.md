# At fixed meridian, complete cap traces and the angular mean Gauss equation cost one scalar

On an annulus let \(g=dt^2+p(t)^2du^2\), \(p>0,\ u\in\mathbb R/(2\pi\mathbb Z)\). Use the ordered orthonormal frame \((p^{-1}\partial_u,\partial_t)\), the shape components \((\ell,m,n)\), and
\[
 v=p',\quad L=p\ell,\quad M=p^2m,\quad f_0=\langle f\rangle_u,\quad f_\perp=f-f_0 .
\]
Everything below concerns a selected common metric. Its meridian may later be varied, with all formulas evaluated anew. Assume sufficiently smooth real periodic data; the explicit formulas also hold for continuous radial integrands when the displayed Codazzi derivatives exist. Initial shape and terminal cap shape are prescribed, including their signs in the same registered frame.

## One quadratic endpoint equation

Prescribe \(M(t,u)\) with constant mean \(M_0\), and the initial nonconstant angular trace \(L_\perp(a,u)\). Recover the unique nonconstant \(n_\perp,L_\perp\) from
\[
 p(n_\perp)_u=M_t,\qquad
 (L_\perp)_t=M_u/p^2+v n_\perp .
\]
The zero angular primitives are used. Suppose these three nonconstant shapes have the required two boundary traces, and the constant mixed shape agrees at each end, equivalently \(p^2 m_0=M_0\) there. The nonconstant traces can be imposed by the linear endpoint moments in the [fixed-cap annular construction](a-meridian-reflection-breaking-test-for-the-full-Gauss-error-with-fixed-cap-traces.md). For example \(M_k'=ikp n_k\) and \((L_k-vM_k/(ikp))'=i(k^2/p^2+(v/p)')M_k/k\) determine, at either end, the needed values/slopes and one integrated moment per nonzero frequency.

Define real radial functions
\[
 b=-p''-\langle L_\perp n_\perp\rangle+\langle M^2\rangle/p^3,\qquad
 w(t)=L_0(a)^2+2\int_a^t v b\,dt .
\]
Assume \(L_0(a)>0\) and \(w>0\) on the entire closed interval. Then
\[
 L_0=\sqrt w,\qquad n_0=b/L_0 \tag{1}
\]
are the unique fields with this initial \(L_0\) on the positive branch satisfying the full zero-mode Codazzi and Gauss equations. Indeed \(L_0'=v n_0\), since \(w'=2vb\). The equation \(L_0 n_0=b\) is exactly \(p\langle\ell n-m^2+p''/p\rangle=0\). Conversely the two equations imply \(w=(L_0)^2\) by integration. The calculation divides by \(L_0\) and never divides by \(v\). It applies to meridians with a turning point or a constant interval of \(p\). A negative branch bounded away from zero uses the corresponding signed square root.

Let \(L_{0,b}^{\rm cap}>0\) be the terminal mean trace. The endpoint condition is exactly
\[
               w(b_{\rm end})=(L_{0,b}^{\rm cap})^2. \tag{2}
\]
Here \(b_{\rm end}\) denotes the terminal radial parameter. If both given endpoint shapes satisfy mean Gauss for the corresponding boundary metric second jets, then (1) also recovers their prescribed \(n_0\) at each end. Positivity and the prescribed sign exclude spurious roots introduced by squaring. If a finite inlet polynomial or an approximate cap has nonzero boundary Gauss defect this last conclusion has the corresponding error: with all other traces and \(L_0\) matched the recovered \(n_0\) differs from the prescribed value by \(-p\langle E_{\rm prescribed}\rangle/L_0\). An approximate endpoint must report this discrepancy.

If the full nonzero modes and \(p\) agree with exact endpoint collars on open intervals, then (1) recovers the whole mean there by uniqueness, forwards from the first boundary and backwards from the second. If only traces match, intrinsic and shape matching at the seam still require the actual registered boundary geometry, the required regularity and compatible metric jets. The explicit calculation gives no collar of equality under only pointwise boundary hypotheses.

For frozen \(p\), every nonconstant shape is an affine linear function of controls in a hard-trace Codazzi space. Thus the left side of (2) minus its right side is a real polynomial of degree at most two in all such controls, with computable coefficients. This remains true before any small-amplitude linearization. Holding all but one chosen direction fixed, its three coefficients can be obtained by exact polarization at \(0,+1,-1\) or by the corresponding integrals. Each real root must additionally pass \(w>0\) *at all radii*. This gives a way of maintaining all endpoint traces and the complete radial family of mean Gauss equations simultaneously. It establishes neither the existence of a suitable scalar root for arbitrary frozen ends nor the remaining nonzero Gauss equations.

## Reflection-breaking subspaces with no scalar mismatch

Suppose the baseline \(S\) already has exact mean and satisfies its two end requirements. Let \(H\) be a meridian-antisymmetric Codazzi tensor of compact interior support as constructed in the [reflection test](a-meridian-reflection-breaking-test-for-the-full-Gauss-error-with-fixed-cap-traces.md), and suppose \(S\) is meridian-reflection invariant. Then \(\langle\operatorname{cof}(S):H\rangle=0\). Write \(D(t)=\langle\det H\rangle\). Add \(sH\) and a mean diagonal correction \(\operatorname{diag}(a/p,c)\). The exact correction is
\[
 \begin{split}
 L_0+a&=\sqrt{L_0^2-2s^2J(t)},\qquad J(t)=\int_{t_{\rm left}}^t v p D,\\
 c&=\frac{-n_0 a-p s^2D}{L_0+a}.
 \end{split} \tag{3}
\]
These are (1) at the new nonconstant field. Alternatively \(((L_0+a)a')+v n_0a=-vps^2D\) follows by differentiation, proving \(a'=vc\). The resulting angular mean Gauss equation is exact for every amplitude for which the square root stays positive. Both original collars remain unchanged if and only if \(s^2J(t_{\rm right})=0\). All sufficiently small amplitudes satisfy the square-root test if the original \(L_0\) has a strictly positive minimum.

There is a geometric sign test for this single scalar. Put \(g_1=v/p,\ A=p p''-v^2,\ K=-p''/p\). For a real cosine amplitude \(M_k=B_k\cos(ku)\), \(k>0\), let \(I_k(t)=\int_{t_{\rm left}}^t (k^2/p^2+g_1')B_k\). Each \(I_k\) and \(B_k\) vanishes on both open collars. As proved by direct angular integration,
\[
 2 k^2 p^2 D_k=(-I_k B_k+g_1B_k^2/2)'+g_1'B_k^2/2.
\]
Multiplication by \(g_1\) and integration by parts gives
\(2 k^2\int vpD_k=\int g_1'I_kB_k\).
Where \(k^2+A\ne0\) on the supporting interval,
\(g_1'I_kB_k=[A/(k^2+A)](I_k^2)'/2\).
Since \(A'=-p^2K'\), a second integration by parts gives
\[
            J(t_{\rm right})
      =\frac14\sum_{k>0}\int
             \frac{p^2K'}{(k^2+A)^2}\, I_k^2\,dt.                 \tag{4}
\]
First combine all amplitudes of the same frequency. Distinct frequencies have vanishing cross mean. The calculation applies to a finite bank and to smooth convergent series whenever termwise differentiation and integration are justified. Without the nonvanishing condition, the undivided formula for \(J\) can always be used under the preceding hypotheses.

On a constant-\(K\) interval satisfying the denominator condition, every such perturbation supported in its interior admits the exact two-collar correction (3). If \(K'\) takes both strict signs on two open intervals, choose independent nontrivial moment-zero perturbations supported on the separate intervals and with nonzero \(I_k\). Their respective integrals are \(J_+>0,\ J_-<0\). Using their sum with amplitudes \(1\) and \(\sqrt{J_+/(-J_-)}\) sets \(J(t_{\rm right})=0\) exactly. The common scale can then be taken small enough for (3). Both choices allow genuinely non-axisymmetric variations in a mean-exact, two-trace Codazzi space at fixed metric. A circle of intrinsic translations, an exactly developed closed surface and a macroscopic motion still require the other angular Gauss equations, global development, embedding, reach and the full material witness. The result constructs a space in which these remaining equations can be sought.

For a smooth family on the positive branch, \(a/s^2\to -J/L_0\) and \(c/s^2\to n_0 J/L_0^2-pD/L_0\) uniformly as \(s\to0\). Put \(W=\operatorname{diag}(-J/(pL_0),\,n_0J/L_0^2-pD/L_0)\). In an even weighted squared full Gauss norm, the exact-mean second-order change is therefore
\[
 s^2\left[\|\operatorname{cof}(S):H\|_w^2+
 2\langle E,\det H+\operatorname{cof}(S):W\rangle_w\right]+O(s^4).
\]
The odd terms vanish by reflection also for the corrected field, since \(a,c\) are even in \(s\). This criterion differs from the unconstrained quartic by the explicitly computable diagonal correction. A negative sign supplies small nonzero descent in this exactly mean-corrected space provided (2) also holds. It does not certify a zero of the remaining equation.
