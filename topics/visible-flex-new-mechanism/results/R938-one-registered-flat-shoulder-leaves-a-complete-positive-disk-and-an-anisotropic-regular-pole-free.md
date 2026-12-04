# One ruled shoulder admits a free positive metric on the whole disk and a registered squared-distance trial at its regular pole

Fix a genuine ruled rotational collar, written in inward unit meridian coordinate \(s\) and in the registered angle \(u\). At its initial circle the metric is \(ds^2+(p_0+vs)^2du^2\), with \(p_0>0\). Retain the prescribed physical surface on \(0\le s\le d\), for some \(d>0\) inside the ruling interval, and denote its new end radius by \(p_j=p_0+vd\). The construction below makes an entire positive-curvature interior with a regular pole from that one prescribed curve. The shape and position of any previously tested polar donor impose no additional Cauchy data.

## Two exact radial moments with a free length

Write \(\rho\) for distance outwards from the new pole and \(x=\rho/R\), where \(R\) is the unknown distance to the inner edge of the retained collar. Select a polynomial \(k(z)=\sum_{i=0}^q k_i B_i^q(z)\) in the Bernstein basis on \([0,1]\). Require \(k_i\ge0\), \(k_0>0\), \(k_q=0\) and \(\sum_i k_i=2(q+1)(1+v)\). In the following formulas \(v\) is the **inward** slope of the ruled collar. Define
\[
 R=\frac{p_j}{\int_0^1 y^2k(y^2)\,dy-v},\qquad
 P(\rho)=R\left[x-\int_0^x(x-y)y\,k(y^2)\,dy\right].
\]
A positive denominator is needed. For \(v\ge0\) it suffices that \(1>(q+1)v\). In fact \(\int yk(y^2)dy=1+v\), and \(\int y^2 k(y^2)\,dy\ge\int y^3 k(y^2)\,dy\ge(1+v)/(q+2)\). The last bound follows by integrating each nonnegative Bernstein basis function against \(z\,dz\). It covers degree eight and the measured slope \(0.038052729489629455\) of the current native cut.

At the pole \(P(0)=0\), \(P_\rho(0)=1\) and \(P/\rho\) is a smooth function of \(\rho^2\). At \(\rho=R\) one has
\[
 P=p_j,\qquad P_\rho=-v,\qquad P_{\rho\rho}=0 .
\]
These identities follow by differentiating the two radial moments. Extend \(P\) by the original linear radius across the open ruled collar, using \(\rho=R+d-s\). On the interior \(P_{\rho\rho}=-x k(x^2)/R\). Hence \(P(\rho)\ge x p_j>0\) and its intrinsic curvature satisfies
\[
 0<K=\frac{x k(x^2)}{R P(\rho)}\le \frac{\max_i k_i}{R p_j},\qquad
 K(0)=\frac{k_0}{R^2},\qquad K(R)=0 .
\]
The strict inequality holds for \(0\le x<1\), using the regular limiting value at zero. These are whole-interval inequalities. For a finite native-input convention with rational coefficients the two moments, \(R\) and the curvature upper bound are rational. At the edge the displayed family guarantees \(C^2\) metric matching. One may impose additional vanishing derivatives of \(k\) if a smoother joining metric is required.

## Scalar polar data and the two-jet at the shoulder

Place the chosen reference point \(O\) on the vertical symmetry axis. Near the regular pole take \(f(x,u)=\sum_{m\ge0,\ m\ {\rm even}} x^m a_m(x^2)\cos(mu)\). Finite sums with smooth \(a_m\) are smooth in the usual Cartesian pole chart. Nontrigonometric shoulder remainders can be confined to a collar separated from \(x=0\).

Let \(H\) be the selected pole height, assume \(H>O_z\), and put \(f(0)=(H-O_z)^2/2\). Keep \(a_2(0)\) free. For the positive branch of the squared-distance equation its equation at the pole is solved exactly by
\[
 a_0'(0)=\frac{R^2}{2}\left[1-
 \sqrt{\left(\frac{2a_2(0)}{R^2}\right)^2+K(0)(H-O_z)^2}\right].
\]
Indeed the Cartesian Hessian at the pole has eigenvalues \(2(a_0'(0)\pm a_2(0))/R^2\). For \(A=I-(\nabla^2 f)^\sharp\), these give \(\det A=K(0)(2f-|\nabla f|^2)\) with both eigenvalues of \(A\) positive. This permits unequal principal curvatures at the smooth pole.

At the shoulder take \(f=|Y-O|^2/2\), \(f_s=(Y-O)\cdot Y_s\), \(f_{ss}=|Y_s|^2+(Y-O)\cdot Y_{ss}\), where \(Y\) is the one registered donor position. Its angular and mixed derivatives are obtained by differentiating those same three traces. A convenient full-circle inner extension uses each harmonic of the three traces as the coefficients of
\[
       x^m[a+b(x^2-1)+c(x^2-1)^2].
\]
At \(x=1\) write \(p_0^f,p_1^f,p_2^f\) for its desired value and first two \(x\)-derivatives. Then
\[
 a=p_0^f,\qquad b=(p_1^f-ma)/2,\qquad
 c=[p_2^f-m(m-1)a-(4m+2)b]/8.
\]
The physical-to-\(x\) scalings for the latter two data are \(-R\) and \(R^2\). The radial power may be increased by any even integer without losing Cartesian regularity, with the increased exponent in these formulas. Thus the contribution of every shoulder harmonic can be made order four or higher at the pole. The complete remaining angular trace after a finite reference projection is extended by three compactly supported radial Hermite basis functions at \(x=1\). Its support misses the pole, so no angular truncation is necessary in the definition of the hard boundary. Interior functions of the form above, vanishing to order two at the other end and preserving the prescribed polar terms, supply further scalar controls.

## A common pole, one actual spatial trial and a literal hard collar

If \(h^2=2f-|\nabla f|^2>0\), form \(S=A/h\) and the metric bundle connection on \(TM\oplus\mathbb R\) in the [registered squared-distance construction](R938-one-registered-squared-distance-and-its-scalar-curvature-defect-develop-a-whole-polar-surface.md). Transport a single orthogonal frame from the Cartesian pole along every ray. In a smooth Cartesian trivialization this is the ordinary differential equation with coefficient \(x^i C_i(tx)\) along \(0\le t\le1\). The coefficients are smooth through the origin, so its solution depends smoothly on the Cartesian endpoint. The polar frame \((e_\theta,-e_r,e_z)\) at the common pole is precisely the polar expression for that fixed initial identification. The two tangent columns correspond to increasing longitude and **inward** meridian distance. When integrating outwards the radial step in the connection therefore carries a minus sign.

The map \(X=O+Q(\nabla f,h)\) is a physical position on the entire disk with pole \(O+(H-O_z)e_z\), including for an imperfect positive-support trial. A fixed terminal frame rotation is no longer imposed on an independently chosen polar object. One can register the developed field against the true shoulder frame by a longitude-dependent rotation interpolated in a ring separated from the pole. Its effect on the actual metric and curvature must be read. If a continuous short rotation logarithm is unavailable, interpolation directly between the two world positions on an annular collar also supplies a single map, subject to a separate immersion check.

To retain the literal physical ruled collar, use the donor there and blend into the single developed position on a slightly wider interval where its original ruling is defined. Choose a smooth cutoff with vanishing first and second radial derivatives on both boundaries. Both angle derivatives and all radial derivatives then come from the same physical function. The scalar trace match and the positive target curvature bound alone do not control the physical curvature or the two directed normal balls of this transition. Exact matching throughout the disk, full reach, diameter and the common-metric refinement family require their own checks on that position.

The freely varied lengths and pole shapes above select new inputs. Each selected candidate fixes a particular metric on the whole disk and on its reflected partner. A refinement claim would have to retain that same metric across its sequence.
