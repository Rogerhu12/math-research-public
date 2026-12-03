# An all-phase material upper test for the specific bf5e family

The neighboring R298 and R300 families already have a certified material lower bound of \(0.10060355D\). Their common unmarked embedding is bf5e/6955. Its initial diameter satisfies \(D>2.97972755\). This note bounds the entire complement of the original shoulder and reduces the remaining upper test to eleven certified circles from one existing table.

## The cap and the whole shoulder–cone connection

Write \(Y(s,u)\) for the unmarked embedding, with physical meridional arclength \(s\) and circular material angle \(u\). R298 §7 defines \(F_t=R_\alpha Y(s,u-\alpha)+b(s,u)e_z\) with one signed four-bump function fixed for the entire time interval. Take the identity Euclidean registration between any two times. The bump terms cancel exactly. The displacement is bounded by
\[
 A(s)=\operatorname{diam}\{R_{-u}Y(s,u):u\in S^1\}.
\]
Horizontal rotations commute with equatorial reflection. If \(|Y_s|\le L\), then \(A(s)\le A(s_i)+2L|s-s_i|\). On the interval between two certified ring diameters \(A(s_i)\le a_i,\ A(s_{i+1})\le a_{i+1}\), average the two endpoint bounds to obtain
\[
 A(s)\le (a_i+a_{i+1})/2+L(s_{i+1}-s_i).
\]
This holds without monotonicity. [R298 §§2, 5, 7](../../visible-flex-held-10pct/results/R298-the-complete-bf5e-marked-closed-family.md) · [R299](../../visible-flex-held-10pct/results/R299-exact-reach-and-normalized-displacement-range.md) · [R300](../../visible-flex-held-10pct/results/R300-the-fixed-height-lower-curvature-marker-variant.md)

At the cap rim \(R=\operatorname{fl}(.295)<.295001\), the bf5e finite collar has horizontal perturbation \(U=Y_h-R(\cos u,\sin u)\) with \(|U_u|\le .003091500R\). Its horizontal coordinates have only odd angular frequencies, giving \(U(u+\pi)=-U(u)\). Integrating over this half-period gives \(2|U(u)|\le\pi R\cdot.003091500\). The actual Frenet lift changes position by less than \(1.582\cdot10^{-16}\). Thus on the lifted rim \(|Y_h-R e_r(u)|<.00145\). The reference decomposition and parity follow R260's definition. All numerical constants are bf5e's own R293 §3 values. The placement \(d_* e_z\) preserves horizontal coordinates. [R293 §§3–5](../../visible-flex-held-10pct/results/R293-the-complete-bf5e-cap-below-the-original-tolerance.md) · [R260](../../visible-flex-held-10pct/results/R260-a-complete-finite-cartesian-collar-on-the-shared-988d-curve.md)

R293 §5 shows the whole cap projects one-to-one onto the planar domain bounded by the lifted rim. Its horizontal radius is therefore below .297. After the actual R298 §5 placement, \(1.18239<|Y|<1.278\), with the lower bound following from support. Since \(Y_z\) cannot vanish, all northern heights have one sign, and they span at most \(1.278-\sqrt{1.18239^2-.297^2}<.14\). On the entire cap
\[
 A<\sqrt{.594^2+.14^2}<.611.
\]
At the boundary all co-rotated horizontal points lie within .00145 of \((R,0)\), so \(A_R<\sqrt{.00290^2+.14^2}<.141\).

The physical meridional length from the shoulder cut to \(R\) is below .324. Indeed R277 gives \(h'<1.000000001,\ h(L_0)=L_*\), and the stored endpoint \(L_0=4314921964400839/2251799813685248<1.917\); the original cut \(7182982917234425/4503599627370496>1.594\). The actual R298 relative metric bound gives \(|Y_s|\le\sqrt{1+10^{-11}}\) throughout this part. Hence \(A<.141+2\sqrt{1+10^{-11}}\, .324<.790\) on the complete six-width bridge and unmodified developable cone. Reflection gives the southern bound. Thus every material label outside the original shoulder already has displacement less than \(0.3D\), for every phase and the same identity registration. [R277 §§2, 6](../../visible-flex-held-10pct/results/R277-the-original-meridian-has-consistent-rational-taylor-enclosures.md) · [R294 §13](../../visible-flex-held-10pct/results/R294-registered-full-time-family-and-material-mesh-generator.md)

## Recovering true enclosures on the remaining circles

The saved shoulder preview contains 257 nonnegative Laurent words for each physical coordinate, the angular chart, the selected meridional radii and the paid Euclidean error \(Z_i\) from the trial to the true shoulder, as an integer in units \(2^{-240}\). Use only the original first/last grid nodes and every 32nd grid node. Discard the extra chart-exit row, except if it coincides with a terminal or initial node. At every retained label the producer obtains subcell fraction exactly 0 or 1 by rational arithmetic. Its evaluator explicitly returns the standard basis for this endpoint before division. Multiplying by 0/1 and adding the lone nonzero binary64 word gives the original coefficient exactly. The JSON round-trips the binary64 value. The existing floating evaluations of trigonometric functions, inverse angle solver, and five PLY files are unnecessary. Hash the raw packet and check the actual source, original full trial identity, complete ring count and each retained endpoint fraction. [R294 §11](../../visible-flex-held-10pct/results/R294-registered-full-time-family-and-material-mesh-generator.md) · [Original producer](../../visible-flex-held-10pct/scripts/resume_980f70e5/sample_registered_shoulder_trial.cjs)

For raw angle \(\xi\), the physical material label is \(u=\xi+\eta(s)q(\xi)\), where
\[
 q(\xi)=\sum_{k>0}(1-k^2)c_k\sin(k\xi)/k,\qquad
 \eta(s)=1-S_5(\min(1,s/s_{\rm chart})),\qquad S_5(z)=z^3(10-15z+6z^2).
\]
The true support words are rational. The sampler's generic rational-to-binary64 conversion takes the leading 53 bits of numerator and denominator separately, divides, and scales by an integer power of two. For the moderate finite magnitudes checked by the reader, an additive error \(2^{-47}\max(1,|c_k^{\rm saved}|)\) encloses the two discarded mantissa tails, quotient rounding and possible final underflow. A nontrivial discarded integer tail affects that integer by a relative factor below \(2^{-52}\), quotient rounding costs at most \(2^{-52}\) relatively away from underflow, and any subnormal result costs at most \(2^{-1022}\) absolutely. The reader additionally verifies the empirical coefficient count and exponent range. The saved exact rational \(J_{\min}=1-\sum|(1-k^2)c_k|>0\) proves \(0<u_\xi<2\), including a non-strict upper 1 in the inactive chart.

Evaluate the three finite Laurent polynomials and \(R_{-u}\) with outward interval arithmetic at \(\xi_j=2\pi j/N\). Verify that each quadrature vector is within \(2^{-20}\) per coordinate of a chosen integer vector divided by \(2^{24}\). The true vector also pays \(Z_i\). From \(r(0)=1,\ |r'|\le1,\ s\le s_m<1.595\), R297's \(|Y|<1.49\), and R296's metric bound, the true speed in this raw angle satisfies
\[
 u_\xi\bigl(|Y_u|+|Y_h|\bigr)<2(2.595\sqrt{1+10^{-11}}+1.49)<8.18 .
\]
For each ring take the largest exact pairwise chord of these integer vectors, divide by \(2^{24}\), and add
\[
 2\left(2\,2^{-20}+Z_i+8.18\,\frac{22}{7N}\right)
\]
to obtain an upper bound \(a_i\). The factor 2 on the coordinate error exceeds \(\sqrt3\); the nearest raw angle is within \(\pi/N\). R297 gives \(|Y_s|=1\) on the original shoulder through its skew-frame defining equation. \(L=1+10^{-10}\) is more than sufficient. Apply the adjacent-ring formula on every retained interval. If its maximum together with .790 is below \(0.3\cdot2.97972755\), then the whole bf5e family, throughout its time interval, has \(\delta_{\rm mat}<0.3D\). An inconclusive upper test would leave the true value undecided. No statement transfers this bound to a different waist or common metric. [R297 §§1–3](../../visible-flex-held-10pct/results/R297-bf5e-paid-cartesian-geometry.md) · [R296](../../visible-flex-held-10pct/results/R296-the-complete-bf5e-original-shoulder-certificate.md)
