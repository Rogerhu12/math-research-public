# A terminal diameter forced by the whole area and the two ordered normal balls

Let $\Sigma\subset\mathbb R^3$ be an embedded closed $C^2$ sphere of area $A$ and Euclidean diameter $d$. If its reach is at least $r$, then
$$
2rA+\frac{8\pi}{3}r^3\ \le\ \frac{\pi}{6}(d+2r)^3. \tag{1}
$$
In particular, every phase of a qualifying realization on the analytic strong rounded-strip reference has diameter greater than $.46$. This is a lower bound on the whole image after arbitrary material registration. It can be used alongside the required displacement of the two cap labels. Those labels can approach each other even when the extremal image pair is elsewhere.

For $0<v<r$, write the ambient tube using normal coordinates $F(p,s)=p+s n(p)$ with $|s|<v$. Positive reach gives the unique nearest footpoint, and the Jacobian is $(1+s k_1)(1+s k_2)$ for the chosen curvature signs. Integrating symmetrically cancels the term linear in $s$. Gauss–Bonnet gives $\int_\Sigma k_1k_2\,dA=4\pi$. The tube volume is exactly $2vA+8\pi v^3/3$. Any two tube points have separation less than or equal to $d+2v$ by using their respective footpoints. The Euclidean isodiametric inequality bounds the tube volume above by the volume of a ball of diameter $d+2v$. Letting $v$ increase to $r$ proves (1).

For the [actual reference parameters](R938-a-thick-area-preserving-contraction-that-retains-the-labelled-Gaussian-curvature-measure.md), $R=.105,\ L=.78,\ W=.02$, and $D_0>.988$. The four translated corner patches defining $A_{00}$ join to form the full convex body boundary at $L=W=0$ with equation $h^2+p_\sigma(|u|)+p_\sigma(|y|)=R^2$. These patches have disjoint interiors in the four sign quadrants. The body contains the radius-$R$ ball because $p_\sigma(x)\le x^2$ for $x\ge0$. Its area is at least $4\pi R^2$. For example, orthogonal projection of a convex boundary counted with its two sheets gives the projected areas, and averaging the projected areas over directions proves surface area monotonicity under convex inclusion. With $P\ge2\pi R$, the previously computed area formula gives
$$
 A_0=A_{00}+P(L+2W)+4WL
 \ge 4\pi (.105)^2+2\pi(.105)(.82)+.0624>.74 .
$$
A realization with relative Gram operator error $\eta\le.02$ therefore has area $A\ge(1-\eta)A_0>.7252$. The [fixed six material faces](R938-the-intrinsic-diameter-of-the-terminal-equal-area-strip-under-any-registration.md) give $\eta\le(117^2+1)10^{-6}<.02$ if one instead specifies the three coordinate entries normalized separately. The required reach exceeds $r=.0988$. If $d\le.46$, the right side of (1) is smaller than $.524(.658)^3<.150$. Its left side exceeds $2(.0988)(.7252)+8(.0988)^3>.150$. This contradiction proves the asserted strict lower bound.

The [93-change numerical field](../notes/2026-11-30-r938-ninety-three-physical-changes-of-the-compressed-strong-reference-sphere.md) had terminal vertex-set diameters below $.397$ and terminal area quadratures below $.284$. A finite vertex diameter is a lower bound for a whole-image diameter. Those two measurements alone do not establish an upper bound on the actual image. They identify concrete recovery directions in the still-free caps and cross sections. Formula (1) concerns the full sphere and gives a quantitative position correction whenever an independent upper diameter enclosure is available. In particular an image of actual diameter at most $.40$ requires more than $.03$ in Hausdorff distance to any admissible image, by $|\operatorname{diam}X-\operatorname{diam}Y|\le2d_H(X,Y)$.
