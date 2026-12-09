# Actual complex endpoint derivatives and an exact label-pole cancellation

For both endpoint inverse labels \(\psi_e=\Phi_e\circ H_e^{-1}\) of the
same R607/R609 field, the following bounds hold on the entire indicated
complex strips. The normalization and common real translations are the
ones identified in the [four-correction proof](2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.md).

| \(|\Im u|\le\) | \(\Re\psi'_e>\) | \(|\psi'_e|<\) | \(|\psi''_e|<\) | \(|\psi'''_e|<\) |
|---|---:|---:|---:|---:|
|.00028|.809|1.531|28|144000|
|.00056|.7831|1.557|284|2275000|

These are derivatives of the actual labels, including all four
corrections and the infinite remainder. No unavailable signed correction
array is regenerated. They also give a direct price for the label
contribution to the true turning pole, below.

## From the actual wide chart and real jets

The four-correction proof gives on \(|\Im u|<R=.000865\)
\[
 \psi'(u)=f(z(u))e^{g(u)},\quad f=\psi_A',\quad
 |f|<1.671\text{ on }|\Im z|<R_A=.00384893,
 \quad |\Re g|<.030308.
\]
Moreover \(z'=a'e^\ell\), where \(a=b_e^{-1}\),
\(|b_e'-1|<.029767246\), and
\(|\Re\ell|<.000025/(1-.000025)\) on the stated continuation.
It follows that
\[
 |\Re\log z'|<.0305,\qquad |z'|<1.031,\qquad |e^g|<1.031 .
\]
The logarithms use the same branches real on the real circle. In
particular \(|\Im z(u)|\le1.031|\Im u|\), since \(z\) is real there.

If \(h\) is analytic on a disk of radius \(r\) and
\(|\Re h|\le d\), its nonconstant Taylor coefficients obey
\(|[w^n]h|\le2d/r^n\). This follows by taking the \(n\)-th Fourier
coefficient of \(\Re h\) on a smaller circle and passing to the limit.
Consequently \(|h^{(n)}|\le2n!d/r^n\). Apply this to \(g\) and
\(\log z'\). At \(y_1=.00070\), put
\[
 r=R-y_1,\quad a=R_A-1.031y_1,\quad
 f_1=1.671/a,\ f_2=2(1.671)/a^2,
\]
\[
 z_2=1.031(2\cdot.0305/r),\quad
 g_1=2(.030308)/r,\quad g_2=4(.030308)/r^2 .
\]
Differentiating the displayed factorization twice gives
\[
 |\psi'''|
 \le1.031\{ f_2(1.031)^2+f_1z_2+
                  2f_1(1.031)g_1+1.671(g_2+g_1^2)\}
 <8905892.940<9000000.                                      \tag{1}
\]
Only the wide analytic chart is used for (1).

On the real line the sharper [measured real jets](2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md)
give simultaneously at both ends
\[
 .8103879867<\psi'<1.529222600,\quad
 |\psi''|<11.364,\quad |\psi'''|<9110.                       \tag{2}
\]
Hadamard's three-lines inequality on each half strip therefore bounds
\(|\psi'''(x+iy)|\) by
\(9110(9000000/9110)^{|y|/.00070}\).
This use is solely angular. It does not continue a material-time
function across any radial seam.

For an entirely rational enclosure, set
\(\Delta=.000035,\ q_*=1.412,\ C_0=9110,\ B_0=11.364\).
The exact check \(9110q_*^{20}>9000000\) gives
\[
 |\psi'''(x+it)|\le C_0q_*^{k+1}
 \quad(k\Delta\le |t|\le(k+1)\Delta).
\]
For \(y=N\Delta\) define the two finite positive sums
\[
 V_N=\Delta C_0\sum_{k=0}^{N-1}q_*^{k+1},\qquad
 E_N=\Delta^2 C_0\sum_{k=0}^{N-1}(N-k-\tfrac12)q_*^{k+1}.
\]
The exact vertical Taylor identity is
\[
 \psi'(x+iy)=\psi'(x)+iy\psi''(x)
       -\int_0^y(y-t)\psi'''(x+it)\,dt .
\]
Thus the real part changes by at most \(E_N\), the imaginary part by at
most \(yB_0+E_N\), and \(|\psi''|\le B_0+V_N\).
The square of \(|\psi'|\) is bounded by
\((1.529222600+E_N)^2+(yB_0+E_N)^2\), so no rounding of a square root
is required in the verifier.
For \(N=8,16\) the respective Taylor remainders are below
.001351039715 and .027227090431. Their third-derivative bounds are
below 143944.790081 and 2274434.971607. These finite rational
inequalities prove every entry of the table.

## Two projective kernels

Let \(\psi\) be either label. Let \(u,v\) and their straight segment lie
in one row's strip, and write \(\delta=v-u\),
\(\bar f=(\psi(v)-\psi(u))/\delta\), \(f=\psi'\).
The case \(\delta=0\) is the continuous analytic limit. Because
\(\Re f>m\), one has \(|\bar f|>m\), with no exclusion of a complex
secant direction. The trapezoidal integral remainder and the endpoint
difference give
\[
 |f(u)+f(v)-2\bar f|\le C|\delta|^2/6,\qquad
 |\bar f-f(u)|\le B|\delta|/2 .
\]
Using
\(f(u)f(v)-\bar f^2=f(u)[f(v)+f(u)-2\bar f]-(\bar f-f(u))^2\)
therefore proves
\[
 \left|\frac{\psi'(u)\psi'(v)}{(\psi(v)-\psi(u))^2}
                        -\frac1{(v-u)^2}\right|
 \le\frac{MC/6+B^2/4}{m^2}.                                \tag{3}
\]
Here \(m,M,B,C\) are the four numbers in the table. Formula (3) does
not require a disk for the inverse label or a reciprocal Cauchy loss.

If also \(M|\delta|\le1\), the circular version obeys
\[
 \left|\frac{\psi'(u)\psi'(v)}
               {4\sin^2((\psi(v)-\psi(u))/2)}
                   -\frac1{4\sin^2((v-u)/2)}\right|
 \le\frac{MC/6+B^2/4}{m^2}+M^2+1 .                         \tag{4}
\]
Indeed for \(|z|\le1\),
\(|\sin(z/2)/(z/2)-1|\le(10/237)|z|^2\).
The resulting geometric inverse-square bound gives
\(|1/(4\sin^2(z/2))-1/z^2|<1\).
The right side of (4), which also bounds (3), is strictly below
**56500** at width .00028 and **996000** at width .00056.

## Exact cancellation for the true turning label

Use the notation and signed physical identities of
[the true Jost core](2026-12-08-e68bc6c3-R617-jost-and-three-ordinary-bands.md).
On either inward core remove the known constant endpoint translations.
Let \(F_\pm\) be the two bare endpoint curvature labels and
\(u_\pm=f(F_\pm)\), where \(f=\psi^{-1}\).
Write \(q_e\) for the actual endpoint mean of \(Q\), and use the exact
normalized densities \(k_\pm\) with initial value one. Then
\[
 r_\pm=f'(F_\pm)k_\pm/q_e,\quad
 Z=q_e(F_+-F_-)/6,\quad s_e=(u_+-u_-)/6 .
\]
The part remaining when the bare pole is restored to the actual one is
therefore exactly
\[
 \frac5{36}\left(\frac{k_+k_-}{Z^2r_+r_-}
                         -\frac1{s_e^2}\right)
 =5\left\{\frac{\psi'(u_+)\psi'(u_-)}
                   {(\psi(u_+)-\psi(u_-))^2}
                         -\frac1{(u_+-u_-)^2}\right\}.       \tag{5}
\]
The complete \(k_\pm\) and \(q_e\) factors cancel algebraically.
There is no estimate of those factors hidden in (5).

For a fixed material slice the earlier single-foot contour proof gives
holomorphic periodic lifts from \(|\Im u|<.00042\), with the other
foot in \(|\Im u_{\rm opp}|<.00084\) and the physical angle in
\(|\Im\theta|<.00171\). The imaginary part of each lift is harmonic,
zero on the real axis and bounded on the upper and lower boundaries.
Comparison with the linear harmonic function on each half strip
gives at width .00028 respectively .00056 and .00114.
Thus both endpoints in (5), and the segment joining them, are in the
second row of the derivative table. The true label-pole difference is
bounded by **4980000** at every point where the bare formula is used.
The limiting coincident case follows from (3).

This price applies to the label part of the potential, before
multiplication by \(zr_{\rm opp}\) or by the material-time factor
\(\ell\). The separate regular sine remainder in
\(\Omega^2\csc^2(\Omega s_e)-s_e^{-2}\), the combined bare physical
numerator, the complete middle and the pure shear retain their
original positions. It is not a norm for their sum.

[Independent exact-rational verifier](2026-12-09-e68bc6c3-R627-complex-endpoint-kernel.mjs)
checks the outer derivative, the exponential and logarithmic gates,
the two vertical sums, all derivative entries and the two kernel
prices. It uses only integer arithmetic and positive Taylor tails.
Together with the [direct complex coefficients](2026-12-09-e68bc6c3-R627-direct-complex-material-coefficients.md),
this supplies actual inputs for pricing R627's analytic parent.
The two different-foot evaluation operators, full mean, complete
regular parent norms and finite matching inverse still have to be
assembled.
