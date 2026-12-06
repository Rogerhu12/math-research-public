# A Fourier contraction for the genuine two-pole Green coordinate

This note isolates a quantitative part of the actual R483 border. It does not assert that the final R487 scalar already satisfies the numerical contraction hypothesis. The companion diagnostic evaluates sampled coefficients only; complete radial intervals, angular tails and both true caps remain inputs to the criterion below.

## Conductivity of the scalar sphere

Put \(r^2=2v\), \(p=v_\tau\), \(q=v_\theta\), \(W=2v-(p^2+q^2)/w^2>0\), and
\(\bar g=r^{-2}(g-dr\otimes dr)\), where \(g=w^2(d\tau^2+d\theta^2)\).
The conductivity which includes the integration density is exactly
\[
 A=\sqrt{\det\bar g}\,\bar g^{-1}
 =\frac1{\sqrt{2vW}}
 \begin{pmatrix}
  2v-q^2/w^2 & pq/w^2\\
  pq/w^2 & 2v-p^2/w^2
 \end{pmatrix},\qquad \det A=1.
\]
The area density in these coordinates is
\(\omega=w^2\sqrt W/(2v)^{3/2}\).
These identities use only the scalar and its first derivatives. They apply to each genuine regular cap as well as the annulus.

Choose a positive angularly independent scale \(a(\tau)\), with \(a\to1\) at the two regular poles, and set \(ds/d\tau=1/a\).
The conductivity in \((s,\theta)\) is
\[
 \widetilde A=
 \begin{pmatrix}A_{11}/a&A_{12}\\A_{12}&aA_{22}\end{pmatrix}
 =I+B.
\]
For example \(a=(\langle A_{11}\rangle_\theta/
\langle A_{22}\rangle_\theta)^{1/2}\) balances the two constant diagonal terms. This is a definition of a positive function, not a replacement of the actual coefficient by an angular average.

## Complete Fourier operator bound

For a threefold-invariant function let
\[
 \|f\|_{\sigma,\infty}
 =\sum_{j\in\mathbb Z}e^{\sigma|j|}
       \sup_{s\in\mathbb R}|f_j(s)|,\qquad
 f(s,\theta)=\sum_j f_j(s)e^{3ij\theta}.
\]
The supremum is taken before the Fourier sum. A supremum of pointwise Wiener norms is not a substitute for this norm.
Let \(b_{\alpha\beta}=\|B_{\alpha\beta}\|_{\sigma,\infty}\), and define the nonnegative matrices
\[
 P=\begin{pmatrix}2&1\\1&1\end{pmatrix},
 \quad M=(b_{\alpha\beta})_{\alpha,\beta=1}^2,
 \quad C=PM.
\]
Assume that the spectral radius \(\rho(C)<1\).
Assume also the usual polar decay, for example that every coefficient of \(B\) tends to zero at both ends with an integrable majorant in this Wiener norm. Then the full two-pole equation has a unique gradient with unit logarithmic flux:
\[
 \operatorname{div}_{s,\theta}\big((I+B)\nabla H\big)=0,\qquad
 H-s\longrightarrow c_\pm\quad(s\to\pm\infty).
\]
The additive constant is free. If \(H=s+h\), then, componentwise,
\[
 \begin{pmatrix}\|h_s\|_{\sigma,\infty}\\
 \|h_\theta\|_{\sigma,\infty}\end{pmatrix}
 \le (I-C)^{-1}P
       \begin{pmatrix}b_{11}\\b_{21}\end{pmatrix}.                 \tag{1}
\]
In particular this is a genuine infinite angular inverse, conditional on the displayed coefficient bound; no radial or angular projection occurs.

Here is the proof, including the zero mode. For a flux \(g=(g_s,g_\theta)\), solve
\(\Delta h=-\partial_sg_s-\partial_\theta g_\theta\) with zero change of logarithmic flux. For frequency \(n=3j\ne0\), the fundamental solution of \(\partial_s^2-n^2\) is
\(G_n(t)=-e^{-|n||t|}/(2|n|)\), so
\[
 h_n=-G_n'*g_{s,n}-inG_n*g_{\theta,n}.
\]
Since \(G_n''=\delta+n^2G_n\), the first derivative and angular derivative obey
\[
 \|h_n'\|_\infty\le2\|g_{s,n}\|_\infty+\|g_{\theta,n}\|_\infty,
 \qquad
 \|n h_n\|_\infty\le\|g_{s,n}\|_\infty+\|g_{\theta,n}\|_\infty.
\]
For \(n=0\), exactly \(h_0'=-g_{s,0}\); no unpriced mean equation remains.
The same bounds hold with radial \(L^1\) norms. Weighted convolution in the angle makes multiplication by \(B\) bounded componentwise by \(M\).
Apply the flat-cylinder solution operator to
\(g=B(e_s+\nabla h)\).
The positive majorant is \(C\); a positive weighted vector norm supplied by \(\rho(C)<1\) gives contraction. The inverse \(I-C\) has nonnegative entries. Decay and the \(L^1\) version give the stated endpoint constants. On genuine smooth polar charts the bounded correction to the logarithmic fundamental solution extends harmonically after removal of the logarithm, so the resulting \(H\) is the Green difference with masses \(+2\pi,-2\pi\).

## An a posteriori trial pair

It is not necessary to pay the size of an already accurate frozen harmonic trial as if it were an error.
Take \(H_*=s+h_*\) and \(\Phi_*=\theta+\psi_*\), with both corrections periodic in the angle and with the correct polar limits. Define the full flux defect
\[
 R=(I+B)\nabla H_*-
       \begin{pmatrix}(\Phi_*)_\theta\\-(\Phi_*)_s\end{pmatrix}.
\]
The second vector is exactly divergence-free and has unit mean radial flux.
Writing \(r_\alpha=\|R_\alpha\|_{\sigma,\infty}\), the true Green coordinate satisfies
\[
 \begin{pmatrix}
 \|(H-H_*)_s\|_{\sigma,\infty}\\
 \|(H-H_*)_\theta\|_{\sigma,\infty}
 \end{pmatrix}
 \le (I-C)^{-1}P\begin{pmatrix}r_1\\r_2\end{pmatrix}.              \tag{2}
\]
This follows from the same contraction applied to
\(\Delta(H-H_*)=-\operatorname{div}[R+B\nabla(H-H_*)]\).

There is an explicit trial conjugate which avoids a long radial primitive.
Let \(p_*=(I+B)\nabla H_*\) in the flattened coordinates, and put
\[
 \Phi_*=\theta+\partial_\theta^{-1}
       (p_{*,s}-\langle p_{*,s}\rangle_\theta).
\]
Then
\[
 R_s=\langle p_{*,s}\rangle_\theta-1,\qquad
 R_\theta=p_{*,\theta}+
       \partial_\theta^{-1}\partial_s p_{*,s}.
\]
All nonconstant modes are retained. The inverse derivative divides physical frequency \(3j\), not merely \(j\). For the stored frozen C9 trial this only requires its first two radial derivatives and the first derivatives of the conductivity. The final C4 scalar supplies these. Smoothing formulas, dyadic definitions and all angular tails must be retained when pricing this defect.

## Direct control of the actual KW pairing

All following quantities refer to the same metric, in the \((s,\theta)\) coordinates. Put
\(h_*=\nabla H_*\), \(d_*=h_*^\top\widetilde A h_*\),
and suppose the component bounds in (2) imply
\(|\nabla H-h_*|\le E\).
If \(\|\widetilde A\|_{\rm op}\le L\) and
\(d_*\ge d_0>0\), with \(\sqrt L E<\sqrt{d_0}\), then both the true and trial axial vector fields are defined and
\[
 X=\frac{\widetilde A\nabla H}{\nabla H^\top\widetilde A\nabla H},
 \qquad X_*=\frac{\widetilde A h_*}{d_*},
 \qquad
 |X-X_*|
 \le \frac{L E}{\sqrt{d_0}(\sqrt{d_0}-\sqrt L E)}.               \tag{3}
\]
This estimate needs no derivative of the metric and no bound on
\(\operatorname{div}X\).
Indeed apply the exact inversion identity
\[
 \left|\frac{u}{|u|^2}-\frac{v}{|v|^2}\right|
       =\frac{|u-v|}{|u||v|}
\]
to \(u=\widetilde A^{1/2}\nabla H\),
\(v=\widetilde A^{1/2}h_*\), and multiply by
\(\widetilde A^{1/2}\). The denominator is bounded below by
\(\sqrt{d_0}(\sqrt{d_0}-\sqrt L E)\).

Let \(e_*\) be the actual frozen, centrally supported weight used by the scalar equation, including its fixed normalization. Its true R483 pairing and the directly computable trial pairing are
\[
 A(v)=-\int de_*(X)\,dA_{\bar g},\qquad
 A_*(v)=-\int de_*(X_*)\,dA_{\bar g}.
\]
Therefore
\[
 |A(v)-A_*(v)|\le
 \frac{L E}{\sqrt{d_0}(\sqrt{d_0}-\sqrt L E)}
       \int|de_*|\,dA_{\bar g}.                                \tag{4}
\]
For a nonzero lower bound on the right comparison, every true solution of
\(F=-\lambda s_v^2e_*\), \(s_v=W/(2v)\), has \(\lambda=0\) by R483.
The cutoff derivative is included in \(de_*\); it cannot be dropped merely because the uncut \(-2\tanh H_*\) has positive axial pairing.

To use (4) in a nonlinear ball, the conductivity, trial-gradient lower bound, defect bounds and area integral must hold throughout that ball, including the true polar charts and transmission. Current sampled diagnostic values supply none of these uniform conclusions by themselves.

## A separate round-sphere test for a squared frozen border

A potentially cheaper exact-vanishing test is available if the augmented weight is \(A(v)e_*\), with \(A(v)\) as above. The identity gives \(\lambda A(v)^2=0\); if \(\lambda\ne0\), the metric is round. Thus only nonvanishing of the frozen pairing on all possible round metrics in the solution ball is needed for this particular vanishing theorem.

For clarity, take \(e_*=c\chi f_*\), where \(c\ne0\), and let \(y\) be the axial height of any such unit round sphere. Threefold invariance means that the only possible degree-one component of \(f_*\) is axial. Put
\[
 V=\int|f_*-\overline f_*|^2\,dA,\qquad
 E_*=\int|\nabla f_*|^2\,dA,\qquad
 T_*=\|(1-\chi)f_*\|_{L^2}.
\]
The round spectrum gives
\[
 |\langle f_*,y\rangle|^2
 \ge\frac{4\pi}{3}\,\frac{6V-E_*}{4}.
\]
To verify it, split the mean-free function into its degree-one projection and the remaining spherical harmonics. The former has eigenvalue two and the latter eigenvalues at least six. Consequently
\[
 6V-E_*\le4\|\Pi_1 f_*\|_2^2,\qquad
 \Pi_1f_*=\frac{\langle f_*,y\rangle}{4\pi/3}y.
\]
If \((6V-E_*)/4>T_*^2\), Cauchy--Schwarz then shows
\(\langle\chi f_*,y\rangle\ne0\). Since
\(\operatorname{div}X=-2y\), the frozen pairing is nonzero.
These integrals involve only the explicit scalar weight and the metric in \(C^0\), rather than a pointwise comparison of two Green gradients. This criterion is stated separately: it does not itself supply an inverse for the moving-border equation and does not imply that the existing unsquared frozen finite multiplier vanishes.

The remaining tasks are to price these inputs on the unique final physical scalar, to obtain the complete mixed Jacobi inverse and a true nonlinear zero, and then to perform the common closed grip correction and the whole-family geometry.
