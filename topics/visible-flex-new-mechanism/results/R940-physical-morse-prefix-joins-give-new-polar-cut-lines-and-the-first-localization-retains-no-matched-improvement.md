# Physical Morse-prefix joins give different regular-polar cut lines, while the first outer-profile localization retains no matched improvement

The actual five-cell Morse prefix returns the two cut lines
\[
 \frac{p_2}{f_2}\simeq4.0012617001434357,\qquad
 \frac{p_3}{f_3}\simeq9.007573582022148,
 \qquad p_j=rf_{j,r}.
\]
These differ from the earlier explicit targets \(4,9\). The cells, their
physical radial scales and their smooth joins were evaluated rather than
replaced by a generic transfer matrix.

This result is numerical. Finite-prefix stability does not by itself prove
an infinite flat-tail line, a full angular inverse or a nonlinear bending.
The next physical localization uses these returned finite-prefix lines
and retains that limitation.

## 1. Actual cell and join definitions

For \(n=3,\ldots,7\), let \(d_n\) be the least nonsquare integer not smaller
than \(e^{n^2}\), and put
\[
 A_n=(d_n^{-1/2}+2d_n^{-9/2})^2,\qquad B_n=d_n^{-9},
 \quad \rho_n(X)=A_n(e^{-X}-e^{-2X})-B_n.
\]
The actual integers include \(d_3=8104\), \(d_4=8886111\),
\(d_5=72004899338\), \(d_6=4311231547115196\), and
\(d_7=1907346572495099690526\). These integers must not be rounded through
an IEEE-double JSON parser.

Let \(X_c=-\log(3/2)\), let \(X_R\) be the larger zero of \(\rho_n\), and set
\[
 X_o=X_R+.01 A_n^{-4}.
\]
The radius solves
\[
 r_{XX}=-\rho_n r,\qquad r(X_R)=1,\qquad r_X(X_R)=.01A_n^5.
\]
Its physical radius is \(s_n r\), and its positive graph slope is
\(w=\lambda_n s_n r_X\). The angular equation is exactly
\[
 f_{j,XX}=-j^2\rho_n f_j.
\]

The special-function representation used by the run follows directly from
the confluent hypergeometric equation. With
\[
 \mu=j\sqrt{B_n},\quad \kappa=j\sqrt{A_n}/2,\quad
 z=2j\sqrt{A_n}e^{-X},
\]
take
\[
 f_\pm(X)=e^{-z/2\mp\mu X}
 M(1/2\pm\mu-\kappa,\;1\pm2\mu,\;z),
\]
and the stable basis
\[
 E=(f_++f_-)/2,\qquad O=(f_--f_+)/(2\mu).
\]
Its exact Wronskian is one. The computation evaluates this basis and its
derivative at 220 decimal digits; it does not invert a nearly singular
double-precision fundamental matrix.

The original polar-profile cut is
\(r_c=.9978126519505377\). A bridge of physical width \(10^{-6}\) connects
the old falling-ramp germ to the first cell. Choose
\[
 s_3r_3(X_c)=r_c+10^{-6},\qquad
 \lambda_3s_3r_{3,X}(X_c)=w(r_c).
\]
The actual returned values are
\[
 \lambda_3=.02165576373947276296\ldots,\qquad
 w(r_c)=9.999999999972560337\ldots\,10^{-7}.
\]
For later evaluated cells,
\[
 \lambda_n=\lambda_3 e^{-(n^{5/2}-3^{5/2})}.
\]
Their physical scales are selected so that the intervening join has width
\(s_{n+1}A_{n+1}^2\). On each join, the actual intended smooth slope is
\[
 w(r)=(1-S(t))w_L(r)+S(t)w_R(r),
\]
where both functions are the neighboring analytic radius-inverted germs.
The entry germ is the original integral-defined smooth ramp; its numerical
evaluation uses an 18-term Taylor expansion anchored by high-precision
quadrature. A directed remainder for that evaluation is still required
before quoting certified cut-line intervals.

The evaluated rightmost radius is
\[
 .9979292171512978042269578579096348884\ldots .
\]
The sampled cell-curvature maximum is below .043308, the entry-bridge
maximum below .059598, and the largest intercell-join maximum below .010763.
These are actual finite-prefix samples, not the continuous full-tail
normal-pipe certificate.

For the proposed infinite continuation, only finitely many joins are to be
widened this way; from index 200 onward the original much shorter
Hu logarithmic germ-matching joins are restored. The current run does not
claim that this planned infinite continuation or its all-angular estimates
have already been proved.

## 2. Actual transfer, terminal variation and refinement

Write \(m=j^2\) and
\[
 g=w(f_r-mf/r).
\]
The exact join equations are
\[
 \frac{d}{dr}\binom{f}{g}=
 \begin{pmatrix}
 m/r&1/w\\
 -m(m-1)w/r^2&-m/r
 \end{pmatrix}
 \binom f g ,
\]
where the left side is the radial derivative of the two-component state.
The implementation scales \(g\) by the geometric mean of the endpoint
slopes, then uses fourth-order Magnus steps with Gauss nodes and additional
dyadic panels at both ends. The two resolutions have nominal 48 and 96
panels, respectively 64 and 110 actual subintervals per join.

At each terminal depth 4, 5, 6 and 7, both \(j=2,3\) were propagated with
four different terminal inputs: outer Dirichlet, outer Neumann, and the
two inner-cell slopes
\[
 m+.8\,m(m-1)A_n,\qquad m+.9\,m(m-1)A_n.
\]
Depth seven gives the displayed cut values for all four inputs. They agree
to the 65 digits printed by the run; the summary's zero printed spread is
not a proof of exact equality.

Changing 48 to 96 join panels changes the \(j=2\) cut slope by approximately
\(1.21\,10^{-18}\) and the \(j=3\) cut slope by approximately
\(7.25\,10^{-18}\). This is a numerical refinement observation, with the
cell parameters held fixed. It is not a validated quadrature-error bound.

The anticipated small-cell center of the natural-line cone is supported
by a direct expansion. For the zero-\(B\) right-bounded solution, put
\(t=e^{-X}\). The first two derivative coefficients give
\[
 F=-t+t^2/4,\quad F'=t-t^2/2,\quad
 G'=-t^2/2+5t^3/12-t^4/16.
\]
At \(t=3/2\),
\[
 F=-15/16,\quad F'=3/8,\quad G'=-9/256,\quad
 G'/F'-F=27/32.
\]
Thus the leading line is
\(m+(27/32)m(m-1)A_n\). The complete invariant-cone bounds,
the correct physical-state contraction factor, and decay of every
derivative still need to be paid for the infinite continuation.

## 3. The different outer-profile optimization did not retain an admissible improvement

The separate actual run **48319291647 / 148357093276** changed 21 physical
normal-slope controls and attempted to minimize the two cut amplitudes
subject to the two original line equalities and the complete-reference
physical budget. It executed 320 main iterations and two subsequent
100-iteration panel refinements.

No retained candidate simultaneously met the physical acceptance gate and
the two line tolerances. The last main iterate had line residuals about
\((-4.12\,10^{-5},1.59\,10^{-3})\), height \(2.5500231\), and was rejected.
The saved fallback remained the old profile; a small final full-ODE line
correction did not establish localization. Final report construction then
failed because a scalar plateau-end variable shadowed the radial derivative
array. Its failure receipt and real optimizer log are retained.

This does not exclude all outer profiles. The next computation changes both
the representation and the acceptance method: nearly linear smooth
partition-of-unity functions replace separated outer bells; the two returned
Morse-prefix lines are projected before a physical step is accepted; and
a constrained tangent step must actually decrease the cut-amplitude
objective. The scalar-name collision is corrected in that new source.
The failed 320-step problem is not silently rerun or labeled successful.

## 4. Exact source and actual receipts

Morse-prefix trigger **6fda890853e509072e19aa460eaf5e1084b29b94**.  
Actual run/job **48320810644 / 148362491874**.

Source
`scripts/r940_compute_actual_regular_polar_morse_tail_lines_with_physical_smooth_joins.py`
at blob **0ab8554d147dec75ac32edea1d629ada6a85736f**.
Configuration
`computations/20261209-actual-physical-morse-tail-prefix-for-the-regular-polar-cut.json`
at blob **b2d2026a55fe5054fff5809ee6fd44e3bdc8fc77**, SHA256
**c5d0c80d3083f0b011c4b3adb778de36fe53f4f050f9bed62068a45d7e587cb9**.

Artifact **16294018148**, 9,013 bytes, SHA256
**ab86e6f1f190d79d8d13699c8a2942703a5a65eb0ab714c1a13e72982610487d**.
The numerical JSON is 46,071 bytes, SHA256
**1c3d64af8c68385160539a6af2db7d5f950e110f0cdcab46f2af724808aeb835**.
Scientific runtime: 12.999394106 seconds.

Failed-localization trigger **eb17c1b6**; source blob
**ed2b3617396010ad212907e4e7fb7a0a5ad1fcc0**, configuration blob
**158b89164c56ec99cd0a1b36e9da164c00d88815**.
Its artifact **16293411853**, SHA256
**e9a05769d6f14cae7787aa3daa7ca0ed54530edd0a2c32f07a39c364b81aaa69**,
retains the actual checkpoint and failure receipt; the complete optimizer trace is in the original job log.
