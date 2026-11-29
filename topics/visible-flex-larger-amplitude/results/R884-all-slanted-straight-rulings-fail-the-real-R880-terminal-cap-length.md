# R884. Every possible straight ruling of the flat middle fails the true terminal R880 cap-length test

The terminal opposing R880 disks and the prescribed open rigid end collars have no simultaneous exactly isometric \(C^2\) extension across the flat middle and their two real shoulders. No central gate field, central symmetry of an unknown immersion, chosen rectifying parametrization or trial ruling direction is assumed. The argument includes affine regions of the unknown middle. The material and spatial comparison is strict even for the most favorable slope close to the outside end of a cap ramp.

## A straight chord through the chosen material midpoint

Lift the full material middle with metric \(ds^2+dy^2\) to \(\mathbb R\times(-B,B)\), where \(s\) is the actual closed-section arclength and \(B=2.52\). Let \(s=0\) be the original upper section midpoint. Suppose \(F\) is an exactly isometric \(C^2\) immersion. In the two actual rigid open collars choose symmetric labels \(\pm s_b\), with \(3.735<q_x(s_b)\), \(s_b<S=3.86\), and \(\kappa(s_b)\ne0\). On each of these vertical material lines \(F\) is nonaffine in a neighborhood and the unique constant-gradient direction is vertical, since its true angular section curvature is nonzero and the entire original axial segment is straight.

We use the local-to-global developability property of a flat isometric immersion: through every point where the gradient is not locally constant there is a unique straight material line whose connected portion in the whole open strip has constant gradient; two such portions are disjoint or the same, and no such portion enters a locally affine neighborhood. These statements apply with our \(C^2\) regularity. They follow, for example, from C. De Lellis and M. R. Pakzad, *The geometry of \(C^{1,\alpha}\) flat isometric immersions*, Theorem 1, Proposition 2.1, Corollaries 2.2 and 2.7 and Lemma 2.8 in the authors' linked preprint (the numbering differs in the final edition). The theorem allows local regularity on the entire unbounded planar cover. https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/Holder-developable-arxiv.pdf

Let \(N\) be the closed relative complement of the open set where \(DF\) is locally constant. A ruling through a point of \(N\) strictly between the two rigid lines cannot cross either rigid line. It cannot be horizontal, since its whole horizontal line would then have constant gradient and the lifted periodic immersion would be an unbounded affine unit-speed line. It therefore reaches both \(y=\pm B\) within \(-s_b\le s\le s_b\), where endpoints are interpreted by continuity. The true end collars themselves consist of such vertical lines. If \((0,0)\in N\), its ruling already supplies the desired chord.

If \((0,0)\notin N\), take the nearest points of \(N\) to its left and right on \(y=0\), inside the two rigid barriers, endpoints included. They exist by closedness and by the two barriers. Their full rulings are distinct, disjoint in the open strip and span the height. The region strictly between these two line segments is convex (the intersection of the two facing open half-planes with the height strip). Every point of that region has locally constant gradient: otherwise its own noncrossing, nonhorizontal full ruling must cross \(y=0\) strictly between the two chosen points of \(N\), contrary to their choice. Thus \(DF\) is constant on the connected region. Interpolate the two bordering line segments linearly at each height, choosing a fixed convex weight so that the resulting line passes through \((0,0)\). This full segment stays in that same affine region until its two material boundaries. Its spatial image is again a straight segment with its full Euclidean material length. This reasoning includes an arbitrarily large affine neighborhood of the midpoint.

In both cases there is some \(0\le w\le s_b\) such that the two endpoints have material abscissae \(\pm w\) at \(y=\pm B\), in either order, and their spatial separation is exactly \(2\sqrt{w^2+B^2}\). The upper/lower signs here refer to axial signs; the angular points both belong to the upper section graph. Nothing requires the unknown field to be reflection symmetric.

## The necessary distance at the two actual cap rims

Follow the original unit-speed meridian on each signed side from its middle mouth at \(u=0\) to the cap/lip seam \(u=L\). Each has true length \(L=.38\pi/2+10^{-6}<.596904\). The point at \(L\) is prescribed by the actual cap/lip map. There is no need to go an extra .006 to \(u=T\). By reflection of the **reference section** its two planar seam endpoints have the same \(z\) and opposite longitudinal coordinates \(\pm r\), where
\[
 r=q_x(w)+d(L)\sin\beta(w),\qquad
 0\le r\le w+.380003\sin(.32)<w+.12 .
\]
Write \(P(r)=\int_0^r\cos h(x)\,dx,\ V(r)=Y-H(r)\) for \(r\ge0\) at terminal phase in R880. By the evenness of \(\cos h,H\), the actual spatial seam chord is \(2\sqrt{P(r)^2+V(r)^2}\). The registration translation cancels. The triangle inequality through the two real shoulders now forces
\[
                \sqrt{w^2+B^2}\ \le\ \sqrt{P(r)^2+V(r)^2}+L .       \tag{1}
\]
We prove strict reverse inequality for every \(r\ge0\) with \(w\ge0,\ w\ge r-.12\). Thus neither longer slanted rulings nor a planar-region interpolation can satisfy (1).

## Complete scalar bound at terminal phase

Use \(a=1.28,\ d=.50,\ \epsilon=.0131,\ \lambda=d/a=.390625,\ B=2.52,\ Y<2.900003\). On a ramp the actual angle differs from its linear interpolation by at most \(a(.010205)<\epsilon\). For a two-component unit tangent the Euclidean vector error is at most the angle error. R880 gave \(H_{\rm max}>2.441,\ D_a>1.650\), hence \(P(3)=3-D_a<1.350\). The following intervals exhaust the true support and both tails by reflection.

* For \(0\le r\le .52\), \((P,V)\) starts at \((0,Y-H_{\rm max})\) and has unit speed. Thus its norm is less than \(.4601+.52\). Adding \(L\) stays below \(B\).

* For \(.52\le r\le2.50\), put \(t=r-.52\). Integration over the first .02 plateau at zero angle and the length-.50 rise followed by the constant-angle interval gives
\[
                  P(r)<.402+.287t,\qquad V(r)<.745+.959t .
\]
For the first inequality use \(.02+.5(\sin a/a+\epsilon)<.402\); for the second use \(Y-H_{\rm max}+.5[(1-\cos a)/a+\epsilon]<.745\). Both components are nonnegative. Let \(N(t)\) be the Euclidean norm of the two linear upper bounds. It is convex and \(N'(0)=(.402\cdot.287+.745\cdot.959)/\sqrt{.402^2+.745^2}>.97\). The derivative of \(\sqrt{B^2+(r-.12)^2}\) is at most .69 throughout. Their difference is therefore minimized at \(r=2.50\), where
\[
 \sqrt{2.52^2+2.38^2}
 -\sqrt{(.402+.287\cdot1.98)^2+(.745+.959\cdot1.98)^2}-L>.05 .
\]

* For \(2.50\le r\le3\), put \(t=(3-r)/\lambda\in[0,1.28]\). Integrating backwards from the end over distance \(3-r=\lambda t\), the linear ramp would give the vector
\[
    (P(3)-\lambda\sin t,\quad Y-\lambda+\lambda\cos t).
\]
The true vector differs in norm by at most \(\epsilon\lambda t\). Both coordinates of this comparison are positive (in particular \(P(3)>1.322\) by R880). Increase its end constants to \(A=1.350,\ Y_0=2.900003\) and write \(C=A-\lambda\sin t,\ E=Y_0-\lambda+\lambda\cos t,\ Q=\sqrt{C^2+E^2}\). A lower bound for the left minus the right of (1) is therefore
\[
 f(t)=\sqrt{B^2+(2.88-\lambda t)^2}-Q(t)-L-\epsilon\lambda t .
\]
The delicate minimum occurs inside this single ramp. Here is a continuous bound. The first square root is convex. Also
\[
 Q^2=A^2+(Y_0-\lambda)^2+\lambda^2+
      2\lambda[(Y_0-\lambda)\cos t-A\sin t].
\]
Through \(0\le t\le1\) the bracket is positive and its second derivative is its negative, so \(Q^2\) is concave there. Positivity and monotonicity of square root give concavity of \(Q\), hence convexity of \(f\). At \(t_0=.45\),
\[
                   f(t_0)>.0022,\qquad |f'(t_0)|<.0004 .
\]
For reproducibility the exact derivative used here is
\[
 f'/\lambda=-(2.88-\lambda t)/\sqrt{B^2+(2.88-\lambda t)^2}
                 +(C\cos t+E\sin t)/Q-\epsilon .
\]
For example \( .43496553<\sin(.45)<.43496554,\ .90044710<\cos(.45)<.90044711\) follow from the alternating Taylor sums through degree 11, with next-term bounds. Substitution and squaring positive bounds give \( .00223<f(.45)<.00225,\ .00028<f'(.45)<.00032\). The tangent-line inequality implies \(f> .0022-.0004>0\) throughout \([0,1]\). On \(1\le t\le1.28\), \(C\cos t+E\sin t=A\cos t+(Y_0-\lambda)\sin t>2.78\): the positive concave trigonometric expression has its minimum at one endpoint. The norm \(Q\) decreases, by differentiating the displayed \(Q^2\), and \(Q(1)<2.92\). The first ratio in \(f'/\lambda\) has magnitude below .754. Consequently \(f'>0\) on this last interval. This handles the entire soft angular ramp rather than only selected grid points.

* For all \(r\ge3\), \(H(r)=0,\ P(r)=r-D_a\le r-1.650\). The lower gap
\[
 \sqrt{B^2+(r-.12)^2}-\sqrt{Y_0^2+(r-1.650)^2}-L
\]
is strictly increasing: \((r-.12)/B>(r-1.650)/Y_0\), and \(z/\sqrt{1+z^2}\) is increasing. The value at 3 exceeds .03.

These inequalities contradict (1) for all material slopes at the midpoint, independently of any choice of the interpolating shoulders. They disprove an exact completion of the terminal R880 caps with the specified rigid end collars. The strict scalar gap concerns the equality of arclength and spatial length of an actual straight ruling. Relative Gram tolerance alone does not force a straight ruling on a near-flat metric. Thus no numerical \(10^{-6}\) exclusion is inferred. The true subset and characteristic results of R880 are unaffected.
