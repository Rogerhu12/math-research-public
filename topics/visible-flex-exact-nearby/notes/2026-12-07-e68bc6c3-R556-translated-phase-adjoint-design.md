# A scalar adjoint for the translated odd-label phase

Fix the physical period \(L=2\pi/3\) and the prescribed rotation parameter \(\alpha\). Suppose the increasing degree-one lifts satisfy
\[
h_N(f(\theta)+\beta)=h_S(\theta)+\alpha L/2,\qquad
h_e(\theta)=\theta+p_e(\theta),
\]
where the \(p_e\) are odd and \(L\)-periodic. For any solution of the linearized identity with odd periodic variations \(\delta p_e\), the translation variation is
\[
\delta\beta=-\int_0^L w(\theta)\,\delta f(\theta)\,d\theta,\qquad
w=\frac{h_N'(f+\beta)^2 f'}{\int_0^L h_N'(f+\beta)^2 f'\,d\theta}>0,
\quad\int_0^Lw=1.
\]
Indeed, multiply the linearized identity by \(h_S'\) and integrate. The integral of \(h_S'\delta p_S\) vanishes by parity. For the north term, \(h_S'=h_N'(f+\beta)f'\); the substitution \(y=f+\beta\) leaves the integral of the even function \(h_N'\) times the odd function \(\delta p_N\) over one period, again zero. The remaining two terms give the formula. This is an identity for a given linearized solution; it does not assert the existence or differentiability of an unconstructed family of odd conjugacies.

For the augmented Gauss derivative \(B\), write \(\ell_\beta(\delta u)=-\int w\,Df(\delta u)\). The full adjoint equation is \(B^*a=\ell_\beta\). At a Newton step \(B\delta u=-r\), the signed first phase response is therefore
\[
\delta\beta=-\langle a,r\rangle.
\]
In particular a separate maximum bound for each individual foot adjoint is unnecessary when a bound for this single averaged adjoint is available.

## New numerical design, separate from a continuous proof

The [new observer](2026-12-07-e68bc6c3-R556-translated-phase-adjoint-design.mjs) assembles this one physical functional at the original R497 scalar, on the existing complete radial P1 grid and the four physical material modes. It first obtains the physical feet and an odd north-label design. It uses the positive normalized samples of \(h_N'(f+\beta)^2f'\), then integrates the exact fixed-metric pointwise speed derivative against each P1 basis function. The final characteristic Jacobian is included before averaging. The metric column uses a symmetric moving-root design with step \(2^{-27}\) and the product coordinate \(16\eta\); the auxiliary-source column is zero. A second physical-ray pass is compared with the first to catch implementation mistakes, without treating their agreement as an interval certificate.

The original full nonsymmetric raw-cap matrix, both physical parameter columns, and both gauges are retained when solving the transpose system. The two angular grids, 128 and 256, investigate the same newly derived single functional. Only source, parameters, run identifiers and hashes are retained; the transient row and adjoint arrays are not committed.

A continuous residual bound for this adjoint, the change from the original scalar to the actual nonlinear lock, and the nonlinear remainder are still required before using the observation to reduce the proved phase window. No bound for the exact \(P_3\) phase is asserted here.

## Observed new row and adjoint

New run **47816097478**, job **146618540807**, succeeded. On the 128- and 256-point physical angle grids the single adjoint product norms were respectively 20.479173586174298 and 20.47917421433264; the scalar row dual norm was .4692750781. These are numerical P1 observations, not upper bounds for the continuous adjoint.

At 256 points the absolute south and north mean tests were 1.0624451375483321 and .28894837602613743. The two parameter tests were .0013399978775702206 and .3204113080317935. The sampled north-label derivative lower bound was .8629044657020366 and the sampled label defect \(3.421\cdot10^{-14}\). The row SHA256 is **9fda144922105abae25d6fa49f142f92cf95f10188e90354788bb9d241e3c48b**; the adjoint SHA256 is **d19ed42918f42dc6f0520d2f0fcd206dc168e372b3e3f2b86c0bed7204ef0392**.

The actual pulls at 12:03:18.028326457 and 12:05:53.167450200 UTC reached 1e394ea592d326a05f52dfaf45d9284d06ed57f8 and 20e9a120bafddf69d4ec83805735e7837d535be5. The root and topic README blobs remained b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. Only the new functional was evaluated; no old successful certificate was replayed.
