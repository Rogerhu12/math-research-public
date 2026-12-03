# Every nonnegative mixed-sign waist test reduces to one angle on the terminal oval

Use the true terminal R938 oval with its material arclength \(u\). At a shoulder station in the positive branch let \(T=\operatorname{TV}(p;[0,t])\), \(X=\int_0^t p(v)\int_v^t p(z)^{-2}\,dz\,dv\), and let \(B\) be a valid upper bound on the absolute principal curvatures under the proposed target reach. The sign-independent integrated Codazzi estimate for a nonnegative periodic angular test \(\varphi\not\equiv0\) reads
\[
 {pK\over B}-BT\ \le\
 \frac{\int\kappa_w\varphi+B X\,\lVert D^2\varphi\rVert_{\rm TV}}
      {\int\varphi}.                                                       \tag{1}
\]
Here \(\varphi\) can be continuous with distributional second derivative a finite signed measure. The geometric assumptions and the use of a witnessed initial chord in \(B\) are specified in the [diameter and triangle result](R938-the-measured-diameter-and-the-optimal-triangle-on-the-true-terminal-oval.md). The result below evaluates the infimum of the **actual** right side of (1) over that entire test class. This tests the mixed-sign estimate. Keeping more signed information from the Codazzi equations or requiring a full isometric embedding gives additional conditions.

Measure \(x\) from a minimum-curvature, short-axis point to the next maximum, a distance \(L=\pi/2\). Let \(\theta(x)\) be the true change of normal angle, \(M(\omega)=\int_0^\omega\theta(x)\,dx\), and \(Q(\omega)=\omega\theta(\omega)-2M(\omega)\). Put \(A=BX\). Then (1) holds for **all** its admissible tests if and only if
\[
 \frac{pK}{B}-BT\le F(A),\qquad
 F(A)=
 \begin{cases}
 \kappa_w(0), & A=0,\\
 \theta(\omega)/\omega,\quad Q(\omega)=4A,\ 0<\omega<L,&0<4A<Q(L),\\
 1,&4A\ge Q(L).
 \end{cases}                                                              \tag{2}
\]
There is precisely one \(\omega\) in the middle case. The ratio and \(F\) agree continuously at both boundaries.

## Reduction to a tent with prescribed slope

The curvature is even about the chosen point and has period \(2L=\pi\). Indeed its reciprocal in normal-angle coordinates is
\[
 r(\vartheta)=.24+
 {c_e b^2\over(\sin^2\vartheta+b^2\cos^2\vartheta)^{3/2}},\qquad b=.035 ,
\]
so \(\kappa_w(x)\) strictly increases on \(0<x<L\). Rectangle symmetry and the prescribed perimeter give \(\theta(L)=L=\pi/2\). Average an arbitrary test over reflection and the angular half-turn. This preserves \(\int\varphi,\int\kappa_w\varphi\); the triangle inequality for measures can only decrease the total variation term. Conversely any test of period \(2L\) even about zero gives an admissible full-period test by repetition. Homogeneity lets us normalize to \(\int_{-L}^L f=1\) over one short period.

Its first derivative is a bounded-variation function and is odd almost everywhere. Set \(s=\|f'\|_\infty\) in the essential sense. A periodic real function of bounded variation must travel from its essential minimum to its essential maximum and back, so its variation over the period is at least twice its essential range. This follows by selecting points of continuity approaching the two extremes and using the two complementary arcs between them. Thus \(\|D^2f\|_{\rm TV}\ge4s\).

Choose the nonnegative even function \(g_s\) with mass one obtained by extending \(\max(0,h-sx)\) from \([0,L]\) and choosing \(h\) for that mass. For \(0\le s\le L^{-2}\), \(h=(1+sL^2)/(2L)\) and the graph spans the entire interval. For \(s>L^{-2}\), \(h=\sqrt s\) and its support on the half period has width \(1/\sqrt s\). In either case \(\|D^2 g_s\|_{\rm TV}=4s\), including the periodic endpoint jump when the graph spans the interval. The difference \(f-g_s\) is nondecreasing while \(g_s>0\) on \(0<x<L\), since \(f'\ge-s\). On the remaining part it is nonnegative. Equal integrals show it changes sign at most once, from negative to positive, apart from zeros. If \(x_0\) separates its two sign regions, \((f-g_s)(\kappa_w-\kappa_w(x_0))\ge0\) pointwise. Integration gives \(\int \kappa_w f\ge\int\kappa_w g_s\). The equality case \(f=g_s\) is immediate. Thus for each \(f\) there is a tent at least as favorable for both terms in (1). Smooth positive-test formulations have the same infimum by periodic mollification of the tents.

## Exact choice of angular width

For \(s\le L^{-2}\) the full-support tent is the convex combination, with weights \(1-sL^2,sL^2\), of the constant \(1/(2L)\) and the tent at \(s=L^{-2}\). Both objective terms are affine on this segment. The objective of the constant is \(\theta(L)/L=1\). At larger slopes and the limiting full-width case use \(\omega=1/\sqrt s\). The normalized tent is \((1-|x|/\omega)_+/\omega\). Its complete objective is
\[
 H_A(\omega)=\frac{2M(\omega)+4A}{\omega^2}.
\]
Differentiation gives \(H'_A(\omega)=2[Q(\omega)-4A]/\omega^3\). Since \(Q(0)=0\) and \(Q'(\omega)=\omega\kappa_w(\omega)-\theta(\omega)>0\), the only possible interior minimum solves the stated scalar equation and its value is \(\theta(\omega)/\omega<1\). For \(4A\ge Q(L)\), the minimum over positive widths is \(H_A(L)\ge\theta(L)/L=1\); the constant attains one. For \(A=0\), shrinking tents have weighted curvature tending to \(\kappa_w(0)\), and every nonnegative weighted mean is at least that minimum. This proves (2). At \(4A=Q(L)\), the constant and the full-width tent both attain the optimum.

The witness can be evaluated directly in the original normal-angle coordinate. For \(x(\vartheta)=\int_0^\vartheta r(v)\,dv\) one has
\[
 M(x(\vartheta))=\int_0^\vartheta v r(v)\,dv,\qquad
 Q(x(\vartheta))=\int_0^\vartheta(\vartheta-2v)r(v)\,dv .
\]
The root is bracketed on \(0\le\vartheta\le\pi/2\) and depends only on the fixed terminal oval and the scalar \(A\). On the interior branch \(F'(A)=4/\omega^2\). At the constant-branch transition the two one-sided slopes are \(4/L^2\) and \(0\). Near the flat inlet, \(\kappa_2=\kappa_w''(0)=3c_e(1-b^2)/(b^3 r(0)^4)>0\) with derivatives in arclength, and Taylor expansion yields \(Q(\omega)=\kappa_2\omega^4/12+O(\omega^6)\) and \(F(A)=\kappa_w(0)+2\sqrt{\kappa_2 A/3}+O(A)\). These formulas specify the physical station derivative where it exists. The closed majorant from the diameter and triangle result remains a cheaper sufficient way of detecting a failure of (1). Neither passing that majorant nor passing (2) supplies the other Gauss and boundary equations.
