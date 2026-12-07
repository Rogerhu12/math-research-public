# The complete mean reference with a triangular constraint column

This is an exact refinement of [R574](../results/R574-exact-angular-mean-propagation-on-the-four-mode-meridian.md).
It keeps the third reference variable, the zero angular mode, both independent
radial Cauchy data, and the true root multipliers. No assertion that the complete
matching operator is diagonal is made.

Use R574's actual optical coordinate \(x\), of period \(2\pi/3\), and write
\(n\in3\mathbb Z\) for a signed physical Fourier frequency. The mean reference is
\[
 c_n'=0,\qquad v_n'=\phi^{-2}\pi_n,\qquad
 \pi_n'=\phi^2[-(n^2+g)v_n+in c_n/2].
\]
Primes in this display refer to optical time \(s\). The coefficients \(\phi,g\)
are precisely the fixed-optical-time means of R574, including its full
off-shell term. This note neither substitutes material-time means nor assumes
analyticity across the curved images of the physical polynomial seams.

## An exact complete change of variables

For \(n\ne0\), put
\[
 w_n=v_n-\frac{i c_n}{2n}.
\]
The reference equations become
\[
 w_n'=\phi^{-2}\pi_n,\qquad
 \pi_n'=-\phi^2(n^2+g)w_n-\frac{i\phi^2g}{2n}c_n,\qquad c_n'=0.       \tag{1}
\]
Thus its coupling from the constant constraint has order \(1/|n|\), in
place of the order-\(|n|\) term in the untransformed equation. This is a
triangular, invertible change on the entire three-variable space, not a
restriction to \(c_n=0\). At \(n=0\) keep the original variables and equation;
the constant third datum is retained although its reference coupling is zero.

For independent forcing \((r_v,r_\pi,r_c)\) in the original equations, the
new forcing is exactly
\[
 (r_v-i r_c/(2n),\ r_\pi,\ r_c).
\]
Consequently a Duhamel formula for the full difference from the mean reference
must use this transformed forcing, or equivalently conjugate the entire
three-variable difference operator. No intermediate constraint component
can be discarded after an interaction.

Use the regular clock \(\eta=\int\phi^{-2}\,ds\) of R574 and its
\(a=\phi^4,\ b=\phi^4g\). Equation (1) is
\[
 \frac{d}{d\eta}\binom{w_n}{\pi_n}
 =A_\lambda\binom{w_n}{\pi_n}-\frac{i c_n}{2n}\binom0b,\qquad
 A_\lambda=\begin{pmatrix}0&1\\-\lambda a-b&0\end{pmatrix},
 \quad \lambda=n^2.                                                   \tag{2}
\]
All coefficients here are bounded on the closed clock interval:
\(0\le a<2.383,\ |b|<111.358,\ |\eta_N-\eta_S|<23.484\).
The singular endpoint factors have already been removed in R574.

Let \(F_\lambda(t,s)\) be the full two-by-two fundamental matrix in (2),
and let
\[
 k_\lambda(t,s)=\int_s^t F_\lambda(t,u)\binom{0}{b(u)}\,du.
\]
The entire three-by-three reference transfer, in the new variables, is
\[
 \begin{pmatrix}
 F_\lambda(t,s)&-i k_\lambda(t,s)/(2n)\\
 0\quad0&1
 \end{pmatrix}.                                                       \tag{3}
\]
This formula applies at either closed endpoint. The determinant of
\(F_\lambda\) is one, since \(\operatorname{tr} A_\lambda=0\).
Ordinary Volterra existence with bounded coefficients proves (3) without
any angular analytic-extension assumption. The original coordinates are
recovered by \(v=w+ic/(2n)\).

In particular the original forcing column also equals
\[
 \frac{i}{2n}\{e_1-F_\lambda(t,s)e_1-k_\lambda(t,s)\}
 =\frac{in}{2}\int_s^tF_\lambda(t,u)\binom0{a(u)}\,du .                 \tag{4}
\]
To verify the equality, differentiate \(F_\lambda(t,u)e_1\) in \(u\)
and integrate. Formula (3) avoids forming the large column on the right
of (4) and then canceling its stationary part.

For a certified finite-parameter calculation, \(F_\lambda\) and \(k_\lambda\)
are entire in \(\lambda\). This follows directly from uniform convergence
of their Volterra series on every compact complex \(\lambda\)-set.
Their parameter variations solve the same bounded-coefficient system,
with additional sources \(-a e_2e_1^TF_\lambda\) and
\(-a e_2e_1^Tk_\lambda\), respectively. Thus a closed interval of
frequencies can be enclosed without replacing it by a sample grid.
This is an input interface, not a numerical determinant certificate
for the still unsolved complete finite boundary.

## The actual root trace and its constant-input cancellation

At either physical root put
\[
 R_e(x)=f_{0,e}(x)/\phi_{0,e}.
\]
R574's full forward-orientation Cauchy data are
\[
 v_e=R_eh_e,\qquad
 \pi_e=\frac23\phi_{0,e}f_{0,e}\lambda_e^{-2/3}A_e^{-1}p_e,\qquad
 c_e=-2R_e' h_e.
\]
Let \(Q_0\) be angular averaging, \(P_{\ne0}=I-Q_0\), and let
\(\partial_x^{-1}\) have symbol \(1/(in)\) at \(n\ne0\) and zero at \(n=0\).
The transformed height datum is exactly
\[
 \begin{split}
 w_e
 &=R_eh_e-\partial_x^{-1}P_{\ne0}(R_e'h_e)\\
 &=Q_0(R_eh_e)+\partial_x^{-1}P_{\ne0}(R_e\partial_xh_e).              \tag{5}
 \end{split}
\]
No endpoint momentum or constraint datum changes. Equation (5) is
integration by parts on the actual root circle, so it is valid with the
complete Fourier product, not only a finite angular matrix.

For output frequency \(m\ne0\), the coefficient from input \(n\) in
(5) is \((n/m)(R_e)_{m-n}\). A constant physical height has **exactly
zero nonzero-frequency \(w_e\)**. Its constraint datum and stationary
lift in (3) remain: this cancellation does not assert zero full polar
response to a constant input.

For integer angular cutoffs \(H>L\ge0\), with Fourier projections in the same
actual root coordinate \(x\), (5) implies the exact separated estimate
\[
 \|P_{|j|\ge H}w_e[P_{|j|\le L}h]\|_{L^2}
 \le\frac LH\,
 \|P_{|j|\ge H}M_{R_e}P_{|j|\le L}\|_{L^2\to L^2}\,\|h\|_{L^2}.       \tag{6}
\]
Indeed move the input and output angular derivatives in (5) to their
respective spectral projections. This gains \(L/H\) on that particular
propagating trace row and includes the case \(L=0\). It does not replace
the separate constraint and momentum rows or their adjoints.

## A new uniform price on the forced interior column

Write \(Y=\phi v\), \(U_n=\phi w_n\). The scalar equation of the mean
reference for \(U_n\) has forcing \(-i\phi g c_n/(2n)\).
R574 gives, for its full compatible scalar retarded Green function,
\[
 |n|\sqrt{\zeta(t)\zeta(u)}\,|G_n^{\rm mean}(t,u)|
 <36.887\,e^{4.975/(2|n|)},\qquad \int|g|<4.975.
\]
The identity
\(\phi^2=\zeta\exp[-\langle\log(wW)\rangle]\) and
\(wW>.992(.627)=.621984\) imply
\(\phi/\sqrt\zeta<1/\sqrt{.621984}\).
Therefore the constraint-forced part with zero homogeneous initial data
satisfies, at every interior time,
\[
 \sqrt{\zeta(t)}\,|U_{n,\mathrm{forced}}(t)|
 < \frac{36.887(4.975)e^{4.975/(2|n|)}}
          {2\sqrt{.621984}\,n^2}\,|c_n|.                              \tag{7}
\]
This proves the same diagonal operator bound in angular \(L^2\), with all
signed modes retained. For \(n=3j\), \(|j|\ge J\), the upper coefficients
in the table multiply \(|c_{3j}|/j^2\).

| J | strict coefficient in (7) |
|---:|---:|
|1|29.621484326|
|25|13.363136652|
|47|13.157278416|
|355|12.957424366|
|8192|12.928503789|

The stationary lift itself has the separate bound
\[
 \sqrt\zeta\,|\phi i c_{3j}/(6j)|
 < .202875862\,|c_{3j}|/|j|,
\]
using \(\zeta<.96\). The [short Q160 calculation](2026-12-07-e68bc6c3-R574-triangular-constraint-prices.mjs)
uses only the already proved strict constants of R574; it does not replay
any field, flow or previous inequality producer.

The weighted interior estimate (7) is not divided by a vanishing endpoint
weight to assert a Frobenius trace bound. Endpoint matching uses the exact
regular transfer (3) and all three root data (5), with the remaining
coefficient enclosures and the full physical difference operator still
to be supplied. In particular this note does not turn the former
\(30.875\) first-order coefficient budget into a second-order Born
budget and does not by itself prove a full nonlinear Gauss zero.
