# One time moment and finite node tests for the full tube of a signed mirror polynomial

**Proved.** Consider an actual position polynomial of degree at most $d\ge1$ in a signed amplitude $s\in[-1,1]$, with $C^2$ coefficients on a smooth two-sphere. We give finite time tests for a single explicit metric, the complete normal tube, and both displacement requirements. The tests apply to a free tensor on the sphere. The space variable in them is still continuous. The polynomial degree must be allowed to grow in an exact-solution approximation.

## Exact common tensor

Write $X_s=\sum_{k=0}^d U_k T_k(s)$ with $T_k(\cos\tau)=\cos k\tau$ and $H_s=(dX_s)^T dX_s$. Use the one tensor
$$
                  g=(dU_0)^T dU_0+\tfrac12\sum_{k=1}^d (dU_k)^T dU_k .       \tag{1}
$$
It is the integral of $H_{\cos\tau}$ for $0\le\tau\le\pi$ divided by $\pi$. In particular the endpoint-half-weighted mean over $s_j=\cos(j\pi/N)$, $0\le j\le N$, with denominator $N$, gives exactly (1) whenever $N>d$. This follows by summing the geometric series for each nonconstant frequency at most $2d<2N$ on the full periodic grid and reflecting. Assume $g$ positive. It is also the unique minimizer of the time average of $\|H_{\cos\tau}-g'\|^2$ for any fixed inner product on symmetric tensors at a point. This last observation uses an inner product independent of the sought $g'$.

## A finite time margin

Let $P$ be a scalar or real symmetric matrix polynomial of degree at most $m<N$ in $s$. Use the same nodes and, in each application, a fixed background scalar product. Put $h=\pi/N$. For $m>0$ compute
$$
 \begin{aligned}
   B_0(P)&=\sec(mh/2)\max_j\|P(s_j)\|,\\
   D(P)&=\sec(mh/2)\max_j \left\|
        \left.\frac{d^2}{d\tau^2}P(\cos\tau)\right|_{\tau=jh}\right\|,\\
   B(P)&=\min\{ B_0(P),\ \max_j\|P(s_j)\|+h^2D(P)/8\} .
 \end{aligned}                                                           \tag{2}
$$
For $m=0$ use $D=0$. Second derivatives here are obtained from the same samples by cosine interpolation and the multipliers $-k^2$. The operator norm of $P$ on the whole interval is at most $B(P)$. To prove strict positivity throughout, it also suffices that all sample minima $p_j=\lambda_{\min}(P(s_j))$ be positive and, on every neighboring pair,
$$
              \tfrac12 h^2 D(P)<(\sqrt{p_j}+\sqrt{p_{j+1}})^2.                \tag{3}
$$
All bounds work pointwise on the material sphere. One can use different time grids for different polynomials.

Here is an elementary proof of the factor in (2). A real trigonometric polynomial $f$ of degree at most $m$ with $|f|\le1$ satisfies $|f'|\le m\sqrt{1-f^2}$. In fact a strict violation persists after multiplying by a factor slightly below one. At such a point match the value and derivative sign with a phase translate of $\cos m\tau$. The difference has alternating signs at the $2m$ consecutive extrema of this cosine, but has at least three zeros in the interval containing the contact, since it crosses in the wrong direction there. This contradicts the bound $2m$ on zeros per period from multiplying the Laurent polynomial by $e^{im\tau}$. Applying the inequality to the arccosine of the scaled polynomial and taking the scale up to one bounds the arccosine variation by $m$ times the interval length. At a maximum of absolute value, after a sign change and normalization to one, the nearest node has value at least $\cos(mh/2)$. The reflected grid handles the full period. Apply this to unit-vector quadratic forms, including those of the second derivative, for the two secant bounds.

On a step at fraction $u$, the difference from the linear interpolant is bounded by $h^2 u(1-u)D(P)/2$ by scalar interpolation in each direction. This gives the other norm bound and (3), using
$$
      \inf_{0<u<1} \left(p_j/u+p_{j+1}/(1-u)\right)
                   =(\sqrt{p_j}+\sqrt{p_{j+1}})^2 .
$$
In particular (3) can still work when a tight sample is next to a much looser one.

## Gram, focal radius and the whole tube

In a positively oriented chart $x^1,x^2$ use
$$
   C=\frac{\partial_1 X_s\times\partial_2 X_s}{\sqrt{\det g}},\qquad
   L_{ij}= C\cdot\partial_i\partial_j X_s .
$$
The denominator is independent of time. The second expression is a tensor since $C$ annihilates both first derivatives. At two prescribed poles the positions are on that axis, with $C$ vertical, up at the upper pole and down at the lower one. These polar requirements can be imposed on the coefficients for axis position and horizontal tangent plane, checking the signs at one time. Let $0<e<1$ and $R>0$. Use (2) on $H_s-g$ in the metric $g$ with $m=2d$, requiring $B\le e$. Use (3) on each of the following.

| Polynomial | Degree bound | Domain |
|---|---:|---|
| $(1-e)H_s+R L,\ (1-e)H_s-R L$ | $3d$ | entire sphere |
| $(1-e)(X_s)_h\cdot C_h-R|C_h|^2$ | $4d$ | off the poles |
| $z_+(s)-z_-(s)-2R$ | $d$ | polar values |

The subscript $h$ in the table denotes horizontal projection. A positive time-independent factor may be divided out before any test, as for the order-two polar vanishing of the horizontal expression. The conclusion is
$$
     (1-e)g\le H_s\le(1+e)g,\qquad X_s\ \text{embedded},\qquad
                   \operatorname{reach}(X_s)\ge R\quad(-1\le s\le1).         \tag{4}
$$
Indeed $|C|=\sqrt{\det H_s/\det g}\ge1-e$. Thus the first row bounds the two principal curvatures in absolute value by $1/R$, after dividing by $|C|$. The second row forces $C_h\ne0$ and $(X_s)_h\cdot C_h>0$ off the poles, excluding any further points on the axis. With $N_s=C/|C|$ it implies $(X_s)_h\cdot(N_s)_h>R|(N_s)_h|^2$. The [cylindrical tube criterion](R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) now gives (4).

## Common time for the two displacements

Assume the three coordinate reflections are material mirrors for every $s$, and reversing $s$ exchanges the two horizontal axes in space and material. Take $s=1$ as the initial pose with diameter bounded above by $D$. If the positive waist intercepts differ by strictly more than $.3D$, the same marked bound holds at some $s>-1$ arbitrarily near $-1$ with strictly positive unmarked change. The pair of opposite waist labels on the first axis suffices for the marked estimate by the triangle inequality, first at $-1$ and then nearby. For the image argument the first intercept is a nonconstant polynomial of $s$, and its value is a critical radius of the image by the two reflections fixing that axis. A congruence preserves the origin by central symmetry and uniqueness of a center for a compact set. The initial critical radii form a null set by Sard's theorem away from zero. Its preimage under the nonconstant polynomial has measure zero by local invertibility away from finitely many points. Thus almost every nearby parameter works. The rigid Hausdorff infimum is positive there by compactness after bounding the translations.

This method tests one approximation. In any refinement claim at fixed $g$, retain the original tensor rather than taking a new (1) at each degree. The tests after (1) work equally for that frozen positive metric. Neither the three-dimensional embedding nor convergence follows from a residual on a finite spatial grid alone.
