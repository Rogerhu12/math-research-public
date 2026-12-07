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
