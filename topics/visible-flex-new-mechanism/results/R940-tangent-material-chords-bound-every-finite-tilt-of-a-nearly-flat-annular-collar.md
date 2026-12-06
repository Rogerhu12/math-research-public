# Tangent material chords give a sharp geometric size gate for a nearly flat annular collar

A nonzero clamped infinitesimal bending does not by itself give a large finite tilt of the inner circle. This note gives a direct finite-displacement estimate for the actual radial metric of a nearly flat collar. It applies to every realization of that metric, including nonaxisymmetric ones, and does not use curvature estimates or a Taylor series for a bending.

## The metric, the fixed outside circle, and the exact lens

Let \(0<a<b\), and use material polar coordinates \((r,u)\) on the closed annulus. Its initial metric is
\[
 G_0=(1+q(r)^2)\,dr^2+r^2\,du^2.
\]
The original radial graph has this metric with \(q=h_r\), but the later realization need not be a graph. After one ambient rigid alignment, require the outside material circle to be fixed pointwise:
\[
 F(b,u)=(b\cos u,b\sin u,0).
\]
First suppose \(F^*e=G_0\) exactly. For a material point \(p=(r,u)\), put
\[
 d=\sqrt{b^2-r^2},\qquad
 L(r)=\int_0^d
 \sqrt{1+q\!\left(\sqrt{r^2+y^2}\right)^2
                \frac{y^2}{r^2+y^2}}\,dy .
\]
At \(r=b\) all the expressions are interpreted by continuity.

Rotate the material chart so \(u=0\), and follow the two straight planar half-chords \((r,y)\), \(0\le y\le d\) and \(-d\le y\le0\). Their material radii are at least \(r\), so both curves stay inside the annulus, including when \(r=a\). They have exactly the same intrinsic length \(L(r)\). Their outside endpoints have fixed images \((r,d,0)\) and \((r,-d,0)\).

Write \(Y=F(p)\) in this frame and \(c=(r,0,0)\). Each Euclidean endpoint distance is no greater than the length of the corresponding image curve. The intersection of these two closed balls gives the stronger identity
\[
 \boxed{\quad
 |Y-c|^2+2d\,|Y\cdot e_y|\ \le\ L(r)^2-d^2 .
 \quad}                                                     \tag{1}
\]
In particular,
\[
 |F(r,u)-r e_r(u)|\le B(r):=\sqrt{L(r)^2-d^2}.                 \tag{2}
\]
This is an exact necessary condition, not a sufficient embedding construction. Equation (1) is the exact lens inequality for these two particular path bounds; it is not a claim that a global isometric annulus attains equality.

## A weighted slope bound stronger than the maximum-slope estimate

Cauchy--Schwarz on the actual half-chord integrand gives
\[
 L(r)^2
 \le d^2+d\int_0^d q\!\left(\sqrt{r^2+y^2}\right)^2
                         \frac{y^2}{r^2+y^2}\,dy .
\]
Consequently
\[
 \boxed{\quad
 B(r)^2\le
 d\int_r^b q(\rho)^2\frac{\sqrt{\rho^2-r^2}}{\rho}\,d\rho .
 \quad}                                                     \tag{3}
\]
Only an explicitly weighted square of the real metric slope is needed. If \(|q|\le\eta\), evaluating the elementary integral gives
\[
 \boxed{\quad
 B(r)\le
 \eta\sqrt{d\left(d-r\arctan(d/r)\right)} .
 \quad}                                                     \tag{4}
\]
The cruder estimate \(B\le\eta d\) is also valid. Formula (4) is stronger because the straight chord is initially tangent to the material circle: its radial velocity is \(y/\sqrt{r^2+y^2}\), not one. Thus (4) retains information lost by replacing every metric speed by \(\sqrt{1+\eta^2}\).

No regularity of \(q_r\), sign condition on Gaussian curvature, monotonicity of the slope, or angular symmetry of \(F\) has been used. In particular, oscillating and infinitely accumulated flat ends are included.

## One approximately common metric

Suppose instead that both \(G_0\) and \(F^*e\) are within relative spectral error \(\epsilon<1\) of the same positive tensor \(g\). Then
\[
 F^*e\le C_\epsilon G_0,\qquad
 C_\epsilon=\frac{1+\epsilon}{1-\epsilon}.
\]
The two image half-chords have length at most \(\sqrt{C_\epsilon}\,L(r)\). The same ball argument proves
\[
 |Y-c|^2+2d|Y\cdot e_y|
 \le C_\epsilon L(r)^2-d^2 .
\]
Using (3) gives
\[
 \boxed{\quad
 |F(r,u)-r e_r(u)|^2
 \le (C_\epsilon-1)d^2+
 C_\epsilon\,d\int_r^b q(\rho)^2
                  \frac{\sqrt{\rho^2-r^2}}{\rho}\,d\rho .
 \quad}                                                     \tag{5}
\]
This compares two endpoint pullback metrics directly. It does not infer curvature bounds from a small \(C^0\) metric error.

## Consequence for a rigid circular inner opening

Assume that \(F(a,\cdot)\), as an unmarked set, is a rigid circular opening of radius \(a\). Its center and material phase can be arbitrary. If its plane has tilt \(\gamma\in[0,\pi/2]\) relative to the fixed outside plane, its largest absolute height is
\[
 |z_{\rm center}|+a\sin\gamma .
\]
Every one of its points satisfies (2), hence has absolute height at most \(B(a)\). Therefore
\[
 \sin\gamma\le \frac{B(a)}a.                                  \tag{6}
\]
The same conclusion holds with the square root of the right side of (5) in place of \(B\). For a continuous motion starting from a horizontal inner plane, the oriented normal also stays in the initial small component whenever this bound is less than one: it cannot pass through a vertical plane.

For the finite-width collar in
[the actual two-mode construction](R940-a-finite-width-rolling-collar-carries-two-clamped-infinitesimal-bends-with-certified-outer-displacement-directions.md),
take \(b/a=e^{1/4}\) and the proven real slope bound \(\eta\le1/64\). Put
\[
 t=\sqrt{e^{1/2}-1}.
\]
The exact metric then gives the explicit bound
\[
 \sin\gamma
 \le\frac{\sqrt{t(t-\arctan t)}}{64}
 <\frac{501}{100000}=0.00501.                                 \tag{7}
\]
The expression before the strict rational bound is approximately \(0.0050049347612\), or a tilt of about \(0.2868\) degrees. The decimal is an illustration; the rational inequality is the certified statement.

Even allowing the task's \(\epsilon=10^{-6}\) relative error at both endpoint metrics, (5) gives
\[
 \sin\gamma < \frac{257}{50000}=0.00514.                       \tag{8}
\]
This bound is for the plane of the collar's own inner circle. It does **not** bound the tilt of a different upper mouth after a deforming flare, cylinder and bent pipe. In that larger construction all these intermediate pieces must be included in the real boundary-value problem. Nor does it contradict either nonzero clamped infinitesimal mode: those are tangent directions at zero amplitude, while (7) is a bound on every finite realization with the stipulated fixed outer circle.

## Rational verification of the displayed prices

Here is a small reproducible computation using only rational arithmetic. The exponential upper bound is the Taylor sum through order 12 plus its positive geometric remainder; all following term ratios are at most \(1/28\). The 20-term alternating arctangent sum is a strict lower bound. The function \(t^2-t\arctan t\) increases for \(t>0\), because both \(\arctan t<t\) and \(t/(1+t^2)<t\).

The equivalent exact-integer calculation was actually executed on 2026-12-06 02:54:59 UTC: all four displayed rational inequalities were true, with zero geometry evaluations and zero PDE or optimization calls. This code is an equivalent reproducible form, not a claim of an additional Python execution.

~~~python
from fractions import Fraction as Q

term = Q(1)
upper = term
for k in range(1, 13):
    term *= Q(1, 2*k)
    upper += term
upper += term * Q(1, 26) * Q(28, 27)
assert upper < Q(2061, 1250)       # exp(1/2) < 1.6488

x = Q(1611, 2000)
assert Q(811, 1250) < x*x         # sqrt(exp(1/2)-1) < x
atan_lower = sum(
    (Q(-1 if k % 2 else 1, 2*k+1) * x**(2*k+1)
     for k in range(20)), Q(0)
)
base = x * (x - atan_lower) / 4096
assert base < Q(501, 100000)**2

c = Q(1000001, 999999)
near = (c-1)*x*x + c*base
assert near < Q(257, 50000)**2
~~~

This gate adds a necessary finite-pose check to the real natural-line computation. It neither closes the whole-handle common-metric problem nor excludes the genuinely new complete geometry currently being constructed.
