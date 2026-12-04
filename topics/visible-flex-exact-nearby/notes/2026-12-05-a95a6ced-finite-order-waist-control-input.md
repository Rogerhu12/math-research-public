# A compact finite-order waist input with an unchanged circular grip

This note gives an actual alternative waist for the full-function control argument. It is the frozen seven-angle waist of the [independent R392 supplement](2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.md) plus the explicitly specified function below. Its radial metric is unchanged: \(H=.32\), \(c=2/3-.0000993993685275221\). The addition is not silently part of the original frozen numerical candidate. No complete positive mixed-row matching or full inverse is claimed here.

## Exact input and its material clock

Use true normal angle \(\phi\), represented in \([-\pi/2,\pi/2]\) and extended with period \(\pi\). Set
\[
 b=13/20,\qquad d=1/20,\qquad \epsilon=10^{-5},\qquad
 f(u)=\begin{cases}u^7(1-u)^9,&0\le u\le1,\\0,&\text{otherwise}.\end{cases}
\]
On the positive support \([b,b+d]\) define
\[
 g(\phi)={\epsilon\over240}
          f''((\phi-b)/d),
\]
put \(g(-\phi)=g(\phi)\), and set \(g=0\) elsewhere in the represented period. Define \(\rho_{\rm new}=\rho_{\rm frozen}+g\).

The Leibniz formula gives
\[
 |f''|\le 7\cdot6+2\cdot7\cdot9+9\cdot8=240,
\]
\[
 |f'''|\le 7\cdot6\cdot5+
 3\cdot7\cdot6\cdot9+3\cdot7\cdot9\cdot8+9\cdot8\cdot7=3360 .
\]
Consequently \(\|g\|_\infty\le\epsilon\) and
\(\|g_\phi\|_\infty\le14\epsilon/d=.0028\).
The supports and all their translates are disjoint.

Each support has zero integral. In the positive support its primitive is exactly
\[
 \int_b^\phi g(t)\,dt
   ={\epsilon d\over240}f'((\phi-b)/d),
\]
and this primitive vanishes at both endpoints. Thus the full normal-angle mean of \(\rho\), its total material circumference \(2\pi\), and the physical clock \(\theta(\phi)=\int_0^\phi\rho\) outside the two supports are unchanged. In particular the two new starting fold labels have exactly their old material coordinates. Half-turn symmetry also annihilates both first Fourier moments, so the positive radius still determines a genuinely closed strictly convex plane curve.

At \(\phi=b\), \(g\) is \(C^4\) and its fifth derivative has the nonzero one-sided jump
\[
 {7!\epsilon\over240d^5}=21\epsilon d^{-5}.
\]
At \(b+d\), its first possible derivative jump is of order seven. The even reflection has the corresponding paired jumps. Thus the outer ends are two orders smoother than the selected leading folds. This is a statement about the actual waist; transport of their orders through the degenerate waist and the positive turn is a separate calculation.

## The certified angular box remains valid

For the frozen input the rigorous bounds are
\[
 \rho_{\rm frozen}>.7339565,\qquad
 2\|(\rho_{\rm frozen})_\phi\|_\infty<5.996.
\]
The new lower bound exceeds \(.7339465>.733\), and its gradient obeys
\[
 2\|(\rho_{\rm new})_\phi\|_\infty
 <5.996+28\epsilon/d=6.0016<6.47 .
\]

There is also a strict margin below \(1.15\) on the support of the addition. The exact seven coefficients have absolute sum less than \(.058\). Therefore on \(.65\le\phi\le.70\), the inverse normal relabelling has \(.592<r<.758\). The entire exponential-convolution window lies inside \((.570,.780)\), on the decreasing side of the unsmoothed triangle after \(\pi/6\). Its derivative magnitude is
\((\sqrt3/f_p)(2|\cos3r|)^{-2/3}>1\), by \(f_p<71/80\), \(\sqrt3>17/10\), and \(2^{-2/3}>3/5\). Since \(\pi/6<.524\), the smoothed normalized triangular value there is less than \(.954\). The actual transformed mean is positive, so
\[
 \rho_{\rm frozen}
 =1.15-.15\,{1-f_{\rm smooth}\over1-m}
 <1.15-.15(.046)=1.14310
\]
on this support. Adding \(g\) still leaves it below \(1.15\). On the complement \(g=0\). Thus the same complete box
\[
             .733\le\rho_{\rm new}\le1.15,\qquad
             2\|(\rho_{\rm new})_\phi\|_\infty\le6.47
\]
used by the frozen complete negative proof is valid. The circular region around zero is unchanged, since even its rough endpoint bound
\(\pi/6-.022+.058<.56\) lies below the new support.

For the [R394](../results/R394-negative-relative-entropy-controls-the-original-quarter-turn.md) normalized initial entropy, the prior exact upper bound is
\[
 {508715066970\over49541015220000}<.0103.
\]
The change of half the normal-angle variance is at most
\(\epsilon\|\rho_{\rm frozen}-1\|_\infty+\epsilon^2/2
 \le .267\epsilon+\epsilon^2/2\).
It remains strictly below \(.0104\). Hence the same radial boxes and initial entropy constant give the same genuine full-root quarter-turn bound \(V_*<1.171064\). This reuses the proved inequalities with their actual hypotheses; it does not reuse a numerical field for a different waist.

For finite regularity, one may approximate \(g\) by even positive mollification on sufficiently small neighborhoods of its supports. This preserves its zero mean and keeps the supports away from the grip. The strict boxes and the finite \(C^{4,\alpha}\) norms, for every fixed \(\alpha<1\), are uniform. The strict-negative characteristic estimates apply at each finite order. Up to the simple root, the full R392 bounds give \(|v|\) bounded away from zero, uniformly bounded \(u_\theta\), \(|v_\theta|\le C/n\), and \(|v_s|\le C(1+1/n)\), where \(n=\sqrt{-K}\) is comparable to the square root of the remaining distance. At a latitude a distance \(\delta\) before the root, combine its angular Lipschitz bound \(C/\sqrt\delta\) with the radial error \(C\sqrt\delta\); taking \(\delta=|\Delta\theta|\) gives a uniform root Hölder modulus of exponent \(1/2\). The same frame equations give a \(C^2\) convergent subsequence of genuine negative developments. Its waist is the specified new curve, and all position and frame periods persist. In particular this produces an actual finite-regularity negative body through the original root. The full curvature, horizontal-quotient, drift and injection tests depend on the same angular box and remain valid, with the initial support adjustment charged next.

## Full support error and the retained geometric margins

For \(\pi\)-periodic functions the inverse of \(1+\partial_\phi^2\) has Green kernel
\[
 G(\phi)=\tfrac12\sin|\phi|,\qquad |\phi|\le\pi/2 .
\]
Its derivative jumps by one at zero, its periodic endpoint jets match, and
\(\int|G|=\int|G'|=1\). If \(P\) is the centered planar support, then
\[
 \|\Delta P\|_\infty\le\epsilon,\qquad
 \|\Delta P'\|_\infty\le\epsilon.
\]
On the unchanged circular arc, \(\Delta P''+\Delta P=0\). Even symmetry gives \(\Delta P'(0)=0\), so its circle-center displacement is at most \(\epsilon\). The whole-image two-support lower bound therefore loses at most \(4\epsilon\), including the rotation of that center.

The negative radial estimates and root heights are unchanged. For clarity, the initial support perturbation lowers the old polar-angle determinant by at most $(1+.184)\epsilon$, and lowers its height Jacobian by at most $1.32\epsilon$. The old positive floors $.55$ and $.23$ therefore still give strict injection; those two decimal floors themselves are not asserted unchanged. The certified horizontal root interval merely widens to
\([1.036-\epsilon,1.250+\epsilon]\), and a root radius still exceeds \(1.151-\epsilon\). In the [R395](../results/R395-spherical-pole-positive-cap-with-complete-finite-budget.md) enclosing-sphere comparison, widening the root interval decreases the root-distance lower bound by at most \(\epsilon\). The pole-height increase from decreasing the largest guaranteed root radius is at most \(\epsilon\), since
\(2(1.151)^2<1.690^2\). Thus the entire focal sum decreases by at most \(2\epsilon=.00002\). Its previously proved excess over \(1.690\) exceeds \(.00024\), so the same \(D\le4.182\) follows whenever the new root is completely matched by the same positive metric. The meridian clock, selected regular pole, cofactor bound and length of that positive metric are unchanged, because the radial data \(a_*,a_s\) are unchanged.

Under that genuine full matching, the original \(h=.650,\alpha=.880\) support lower bound becomes greater than
\(.21061-4\epsilon=.21057>.05(4.182)\). The fixed circular grip and its diameter \(>.838529\) are unchanged. The same complete negative curvature bounds and matched positive bound \(<7.33\) permit the same signed normal-layer tube. No positive matching has been supplied by choosing \(g\).

## Two model calculations needed before using the control argument

For the frozen degenerate waist model \(Y_{ss}+n^2sY=0\), \(Y(0)=1,Y_s(0)=0\), put \(z=|n|^{2/3}s\). Its exact solution is
\[
 {\,\sqrt3\,\mathrm{Ai}(-z)+\mathrm{Bi}(-z)\over
                 2\sqrt3\,\mathrm{Ai}(0)} .
\]
The standard Airy initial values and negative-axis expansions, [NIST DLMF 9.2](https://dlmf.nist.gov/9.2) and [9.7, formulas 9 and 11](https://dlmf.nist.gov/9.7), give the leading term
\[
 {3^{1/6}\Gamma(2/3)\over\sqrt\pi}\,
 |n|^{-1/6}s^{-1/4}
 \cos\!\left({2\over3}|n|s^{3/2}-{\pi\over12}\right).
\]
In particular an integer derivative jump of the waist should not simply be assigned the same integer order after this passage.

For the positive frozen model, the decaying solution is proportional to
\(\mathrm{Ai}(|n|^{2/3}s)\), so its Dirichlet-to-Neumann multiplier has order \(2/3\), with nonzero coefficient \(-\mathrm{Ai}'(0)/\mathrm{Ai}(0)\). The change \(z=2s^{3/2}/3\) gives
\(U_{zz}+(3z)^{-1}U_z+U_{\theta\theta}=0\); it is the exponent-\(1/3\) weighted extension in the sense of [Caffarelli--Silvestre, 2007, original paper](https://arxiv.org/abs/math/0608640). These model identities identify the fractional orders that must be charged. They are not a variable-coefficient finite-amplitude parametrix, a low-frequency inverse, or a nonlinear zero of the physical mixed row.
