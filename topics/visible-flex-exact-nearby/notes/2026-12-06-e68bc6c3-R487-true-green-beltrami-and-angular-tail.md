# Genuine Green coordinates by a complete Beltrami contraction

This supplements the [conductivity contraction and frozen-border estimate](2026-12-06-e68bc6c3-R487-true-green-contraction-and-frozen-border.md). It gives a second complete inverse, a rigorously priced angular tail on the specified final scalar, and a way to retain radial continuity. The finite annular coefficients have not yet passed either complete contraction test. The same-field diagnostic run 47668527864 returned a sampled positive-matrix radius about 1.283, so that computation did not certify the original sufficient test. Its frozen C9 trial also had a large derivative flux defect. The alternatives here retain these failed prices. None of the bounds below promotes the sampled diagnostic to a genuine Green certificate.

## The exact Beltrami coefficient

Let \(z=s+i\theta\), \(f=H+i\Phi\), and let \(\widetilde A\) be the determinant-one conductivity in the previous note. The conjugacy equations are
\[
 \Phi_\theta=\widetilde A_{11}H_s+\widetilde A_{12}H_\theta,\qquad
 \Phi_s=-\widetilde A_{12}H_s-\widetilde A_{22}H_\theta .
\]
They are equivalent to
\[
 f_{\bar z}=\mu f_z,\qquad
 \mu=\frac{\widetilde A_{22}-\widetilde A_{11}
                   -2i\widetilde A_{12}}
                 {\operatorname{tr}\widetilde A+2}.                 \tag{1}
\]
For the original physical coordinates \((\tau,\theta)\), write \(P=v_\tau/w\), \(A=v_\theta/w\), \(V=2v\). There is the particularly simple exact formula
\[
 \mu_{\rm old}=-\frac{(P+iA)^2}{(\sqrt V+\sqrt W)^2},\qquad
 W=V-P^2-A^2.                                                   \tag{2}
\]
For a positive radial scale \(a\), \(ds/d\tau=1/a\), the new coefficient is
\[
 \mu=\frac{\mu_{\rm old}-c}{1-c\mu_{\rm old}},\qquad
 c=\frac{1-a}{1+a}.                                            \tag{3}
\]
These formulas follow by substituting the conductivity matrix, using
\(A_{11}A_{22}-A_{12}^2=1\), and expanding \(f_z,f_{\bar z}\).
No derivative of the physical metric is needed.

The scale can be an exactly specified positive constant on each of finitely many annular radial cells, and equal to one on the two infinite polar cylinders. Its integral defines a strictly increasing Lipschitz coordinate. All equations then have their weak transmission meaning; no derivative of a discontinuous \(a\) is inserted. Values at the finitely many cut latitudes can be fixed by either one-sided convention.

## A full Fourier inverse, including the mean

For threefold functions use
\[
 \|q\|_\sigma=\sum_{j\in\mathbb Z}e^{\sigma|j|}
                    \operatorname*{ess\,sup}_{s\in\mathbb R}|q_j(s)|,
 \qquad q=\sum_jq_j(s)e^{3ij\theta}.
\]
For \(n=3j\ne0\), solving \(w_{\bar z}=\eta\) with bounded correction at both ends gives
\[
 (\mathcal B\eta)_n=\eta_n-
 2|n|\int_{\{t:\,n(t-s)>0\}}e^{-|n||t-s|}\eta_n(t)\,dt,
 \qquad w_z=\mathcal B\eta .
\]
For \(n=0\), exactly \(w_0'=2\eta_0\) and
\((\mathcal B\eta)_0=\eta_0\).
The one-sided kernel has integral \(1/|n|\). Consequently
\[
 \|\mathcal B\|_{\sigma,\infty\to\sigma,\infty}\le3,
 \qquad \|\mathcal B\|_{\sigma,1\to\sigma,1}\le3.                \tag{4}
\]
Here the radial \(L^1\) analogue is defined by summing coefficientwise radial integrals. Weighted angular multiplication is bounded by convolution in either norm.

If \(m=\|\mu\|_\sigma<1/3\), solve
\[
 \eta=\mu(1+\mathcal B\eta).
\]
The Neumann series is a contraction on the full infinite cylinder and all angular frequencies. If \(\mu\) has an integrable radial majorant in this norm, the \(L^1\) version gives finite end constants. Thus \(f-z\) is periodic in \(\theta\), bounded at the poles, and
\[
 \|\eta\|_\sigma\le\frac m{1-3m},\qquad
 \|f_z-1\|_\sigma\le\frac{3m}{1-3m}.
\]
The angular period of \(\Phi\) is \(2\pi\), so the logarithmic flux is exactly one. The real part is the genuine two-pole Green difference of the same conductivity. This is a sufficient test independent of the positive two-by-two matrix test in the previous note.

There is a useful sufficient bound which avoids a separate Fourier evaluation of \(\mu\). If \(b_{\alpha\beta}=\|B_{\alpha\beta}\|_\sigma\) and \(b_{11}+b_{22}<4\), equation (1) gives
\[
 \|\mu\|_\sigma\le
 \frac{b_{11}+b_{22}+2b_{12}}{4-b_{11}-b_{22}}.
\]
It is the complete Banach-algebra inverse of \(4+B_{11}+B_{22}\), including its mean. Thus hypothetical continuous annular prices
\((b_{11},b_{12},b_{22})\le(.25,.27,.26)\) would give
\(m_{\rm ann}\le1.05/3.49<.300860\).
The two true cap prices in the [actual analytic cap proof](2026-12-06-e68bc6c3-R487-low-schur-final-analytic-cap.md) add less than .000023793 to the whole-history norm for any \(\sigma\le\log1.01\). This would still be below \(1/3\). Those three finite annular thresholds remain to be certified; the displayed implication is not a report that they have passed.

For any globally continuous trial pair \(f_*=H_*+i\Phi_*\) with the same periodicity and end behavior, put
\[
 r=f_{*,\bar z}-\mu f_{*,z}.
\]
The full correction solves \(\eta-\mu\mathcal B\eta=-r\), and therefore
\[
 |\nabla H-\nabla H_*|
 \le\frac{4\|r\|_\sigma}{1-3m}                                \tag{5}
\]
on the real cylinder. Indeed
\(H_s-iH_\theta=f_z+\overline{f_{\bar z}}\), so there is no extra factor \(\sqrt2\).
If \(R=\widetilde A\nabla H_*-(\Phi_{*,\theta},-\Phi_{*,s})\), then exactly
\[
 r=\tfrac12[(1+\mu)R_s+i(1-\mu)R_\theta].
\]
This links the two posterior certificates. The nonzero-gradient condition and the KW pairing estimate remain those of the previous note.

## Polar gluing of the trial pair

Both trial functions must be continuous at each actual cap cut. In particular the annular formula
\(\Phi_*=\theta+\partial_\theta^{-1}(p_s-\langle p_s\rangle)\)
cannot be used independently on the two sides of a cut with a flux jump: that would insert a distributional derivative in \(R_\theta\).

There is a direct admissible extension. On the south cylinder \(t=s-s_{\rm cut}\le0\), let the two boundary traces be
\[
 H_*=s_{\rm cut}+c+\sum_{j\ne0}h_j e^{3ij\theta},\qquad
 \Phi_*=\theta+d+\sum_{j\ne0}\phi_j e^{3ij\theta}.
\]
Extend them as
\[
 H_*=s+c+\sum_{j\ne0}h_j e^{3|j|t+3ij\theta},\qquad
 \Phi_*=\theta+d+\sum_{j\ne0}\phi_j e^{3|j|t+3ij\theta}.
\]
On the north use \(t=s-s_{\rm cut}\ge0\) and \(e^{-3|j|t}\).
The corrections decay with all retained angular derivatives. The pair is globally continuous even if its first derivatives jump at a cut. Its defect is a bounded weak flux, with no hidden delta term. All coefficients of the true cap conductivity and all omitted boundary harmonics must still be bounded in the same norm. The actual R484 cap prices supplied separately are appropriate inputs; an artificial rotational cap is not substituted.

## Actual whole-annular angular tail

The successful final bidirectional certificate of [R496](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md), on the final state with hash \(27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203\), gives throughout the entire two-cut annulus and the complex physical strip \(|\Im(3\theta)|\le.017\):
\[
 \Re v>.30482508,\quad |v|<4.770958,\quad
 \Re W>.56890833,\quad |P|<1.510108,\quad |A|<.511009 .
\]
Fix any real \(a\in[.84,2.15]\) on the radial cell.
For the analytic square-root branches,
\(|\sqrt V+\sqrt W|\ge\sqrt{\Re V}+\sqrt{\Re W}\).
Equations (2)--(3) and \(|c|\le1.15/3.15\) give
\[
 |\mu_{\rm old}|<1.733530873,\qquad |\mu|<5.716358074.
\]
In particular \(1-c\mu_{\rm old}\) is nonzero on this whole strip. Directly from the conductivity formula,
\[
 |B_{11}|<20.816195162,\quad
 |B_{12}|<1.310313046,\quad
 |B_{22}|<44.159906221.                                       \tag{6}
\]
The complex bounds are not real Wiener norms and do not themselves satisfy a contraction criterion.

If \(G\) is any one of these analytic functions and \(|G|\le M\), its complete Laurent coefficients obey
\(|G_j|\le M e^{-.017|j|}\). Hence the exact tail beyond \(J\) in the weight \(\sigma<.017\) is at most
\[
 \frac{2M e^{-(.017-\sigma)(J+1)}}{1-e^{-(.017-\sigma)}}.        \tag{7}
\]
For an exact \(L\)-point DFT, the coefficient at \(|j|\le J<L/2\) includes all aliases \(G_{j+\ell L}\). Their total weighted error is bounded by
\[
 (2J+1)e^{\sigma J}
       \frac{2M e^{-.017(L-J)}}{1-e^{-.017 L}}.                \tag{8}
\]
These follow by contour displacement and summing both geometric tails. They do not assume that the nonlinear conductivity is an angular polynomial.

With \(L=4096,J=1536,\sigma=.001\), the full omitted tails in the order
\(\mu,B_{11},B_{12},B_{22}\) are respectively below
\[
 1.505\,10^{-8},\quad5.478\,10^{-8},\quad
 3.449\,10^{-9},\quad1.163\,10^{-7};
\]
the respective retained alias sums are below
\[
 2.053\,10^{-14},\quad7.475\,10^{-14},\quad
 4.705\,10^{-15},\quad1.586\,10^{-13}.
\]
The companion checker uses directed \(2^{-160}\) arithmetic on these already certified input inequalities. It performs no new scalar solve, and does not repeat the successful R496 field certificate. Floating DFT arithmetic, finite coefficient envelopes and radial continuity are distinct expenses.

## Paying the continuous radial intervals

Here is a direct sufficient input for the finite coefficients in the preceding calculation.
On each closed radial cell \([t_0,t_1]\), keep \(a\) fixed and enclose the exact endpoint Fourier coefficients. If
\[
 \sup_{t,\ |\Im(3\theta)|\le\sigma_0}
                  |\partial_t^2G(t,\theta)|\le M_{2,I},
 \qquad \sigma_0=.017,
\]
then the error in linearly interpolating coefficient \(j\) is at most
\[
 \frac{(t_1-t_0)^2}{8}M_{2,I}e^{-\sigma_0|j|}.
\]
This follows first from the one-dimensional Green kernel for zero endpoint values, whose integral norm is \(h^2/8\), and then from the angular contour bound. Its full weighted Wiener price is at most
\[
 \frac{h^2M_{2,I}}8
       \frac{1+e^{-(\sigma_0-\sigma)}}{1-e^{-(\sigma_0-\sigma)}}.
\]
Take the maximum of the endpoint coefficient bounds plus this coefficientwise remainder over all cells before summing.

For the conductivity, these second radial derivatives require only scalar time derivatives through order three and the genuine metric \(u,k\), because
\((w^{-1})'=-u/w\) and
\((w^{-1})''=(u^2+k)/w\).
The same statement holds for the Beltrami formula on each cell. In particular no \(k'\), \(k''\), or derivatives of a flattened substitute are required. The final C4 scalar supplies the needed weak derivatives across its genuine knots. Actual interval prices and any adaptive refinement must still be run on that one scalar.

A separately chosen finite piecewise polynomial \(\Phi_*\) can be retained exactly in the residual while only the conductivity part is interpolated. This preserves the cancellation against the trial conjugate without charging a large fictitious derivative of a sampled flux formula.


[Directed angular-tail checker](2026-12-06-e68bc6c3-R487-true-green-angular-tails.mjs) · [Exact input and short receipt](2026-12-06-e68bc6c3-R487-true-green-angular-tails-receipt.json)
