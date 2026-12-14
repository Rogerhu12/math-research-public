# A convex potential and a product bound for the two reach pressures near a force set

**Proved under the stated contact hypotheses.** Consider [the normal force on a limiting pose](./R940-a-closed-pressure-curve-on-a-smooth-reach-limit-must-meet-the-upper-strain-in-positive-length.md). Assume the limiting $C^{1,1}$ sphere $S$ of reach $R$ has no nontrivial arcs on empty tangent balls of radius $R$, and no diameter contacts. For instance, strict inequality in (7) of the linked proof excludes the diameters. Use its outward normal $n$, centers $B=x-Rn$, $C=x+Rn$, pressure measures $\Lambda_\pm$ on unit tangent data, their projections $\mu_\pm$ on $S$, $\mu=\mu_++\mu_-$ and $K=\operatorname{supp}\mu$. Let $\pi$ be the signed scalar normal force.

There are two restrictions which use no continuity of second derivatives.

* A single convex function with Lipschitz gradient, in a common bi-Lipschitz coordinate on $K$, has smooth Hessian approximations simultaneously approaching their opposite extremal actions on the two directional pressure measures.
* Let $E\subset K$ be nonempty compact with $\mu(E)=0$, $\pi(E)>0$. Put
$$
 d_E(x)=\min_{y\in E}\frac{|C(x)-B(y)|^2-4R^2}{2},\qquad
 N_\epsilon=\{x\in K:0<d_E(x)<\epsilon\}.
$$
Then
$$
 \liminf_{\epsilon\downarrow0}
       \frac{\mu_+(N_\epsilon)\mu_-(N_\epsilon)}{\epsilon}
                         \ \ge\ \frac{R^2\pi(E)^2}{32}.                \tag{1}
$$
  In fact the response needs nontrivial variance of several centers, even as the displacement of their mean becomes negligible in the square integral below. An improvement on the positive side of every point of $E$ forces a further asymmetry between the two orders of testing $B,C$. For $\pi(E)<0$ interchange the signs and the centers.

The product bound concerns a small **squared cross-distance excess**, which can be very different from squared distance on $S$. We have not deduced the vanishing of the force on all pressure-null sets.

## Contact geometry and test identity

The open balls at $B(x),C(y)$ of radius $R$ lie on opposite sides of $S$. Therefore
$$
 \phi_y(x)=\tfrac12(|C(x)-B(y)|^2-4R^2)\ge0 .
$$
Equality holds exactly when $x=y$. Indeed the common point of two such tangent balls belongs to $S$, by approach from both sides. Each of the two centers has a unique point of tangency by the no-arc and no-diameter assumptions and the [shorter arc argument](./R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md). In particular $\{d_E=0\}=E$ on $K$.

For $h>0$ write $Z=C+h B$. The map from $K$ to $Z(K)$ has lower Lipschitz bound $2\min(1,h)$. In fact $(C(x)-C(y))\cdot(B(x)-B(y))=\phi_y(x)+\phi_x(y)\ge0$, whence the bound by expansion of the square and $C+B=2x$. The upper bound follows from Lipschitz continuity of $n$.

By (10) of the linked normal force argument, with $\nu=\pi-(\mu_+-\mu_-)/R^2$, every smooth test of both centers satisfies
$$
 \int\Psi\,d\nu=4\int L_B\Psi\,d\Lambda_+-4\int L_C\Psi\,d\Lambda_-,
 \quad
 L_B=\partial^2_{B,vv}+\frac{n\cdot\nabla_B}{2R},\qquad
 L_C=\partial^2_{C,vv}-\frac{n\cdot\nabla_C}{2R}.                     \tag{2}
$$
Values and derivatives are evaluated at $(C(x),B(x))$. All measures in (2) are supported over $K$.

## A potential on the common coordinate

Fix $h>0$. For $\epsilon\ge0$ define
$$
 U_{h,\epsilon}(z)=
 \max_{\lambda}
 \left\{z\cdot g-\frac h2 |g|^2
          +\int\left(\epsilon\mathbf1_E(y)-\frac{|B(y)|^2}2\right)
                   d\lambda(y)\right\},\qquad
 g=\int B(y)\,d\lambda(y),                                            \tag{3}
$$
where $\lambda$ ranges over probabilities on $K$. The maximum is attained by compactness and upper semicontinuity. Alternatively take the convex hull in $\mathbb R^4$ of the compact set of $(B(y),t)$ with $-|B(y)|^2/2\le t\le\epsilon\mathbf1_E(y)-|B(y)|^2/2$. At most five atoms then suffice.

Strict concavity in the mean gives a unique optimizing $g$, which is $\nabla U_{h,\epsilon}(z)$. Indeed, comparing with convex mixtures of optimizers at two inputs and differentiating with respect to the mixing coefficient gives
$$
             (z-z')\cdot(g-g')\ge h|g-g'|^2 .
$$
Thus $g$ is $1/h$-Lipschitz and the gradient assertion follows from the two supporting affine inequalities. The function $U$ is convex. For any convolution with a smooth nonnegative approximate identity of compact support, the smoothed Hessian $H_\tau$ satisfies
$$
                             0\le H_\tau\le I/h .                    \tag{4}
$$

Use the test
$$
            \Psi=U_{h,\epsilon}(C+hB)-\frac{|C|^2+h|B|^2}{2}+2R^2 .
$$
Its value $r$ on the contact graph is exactly
$$
 r(x)=\max_\lambda
      \left\{\int(\epsilon\mathbf1_E(y)-\phi_y(x))\,d\lambda(y)
                                  -\frac h2|g-B(x)|^2\right\}.          \tag{5}
$$
The maximum is at least zero by using $y=x$. It is at most $\epsilon$, is exactly $\epsilon$ on $E$, and is zero where $d_E\ge\epsilon$. In the last case the optimizer has $g=B(x)$. With $\Delta=g-B(x)$ at an optimizer, we therefore have
$$
       |\Delta|\le\sqrt{2\epsilon/h}\,\mathbf1_{N_\epsilon}(x).
                                                                         \tag{6}
$$

Smooth only $U$ in $\Psi$. Its value and first derivatives converge uniformly on the compact contact graph. The two operators on the smoothed test give, up to uniform $o(1)$,
$$
 L_B\Psi_\tau=h^2 H_\tau[v,v]-h+\frac{h}{2R}n\cdot\Delta,\qquad
 L_C\Psi_\tau=H_\tau[v,v]-\frac1{2R}n\cdot\Delta .
$$
Here $H_\tau$ is evaluated at $Z(x)$. Consequently
$$
 \begin{split}
 \int r\,d\nu+
 4\lim_{\tau\downarrow0}\left\{
      h\int(1-h H_\tau[v,v])\,d\Lambda_+
            +\int H_\tau[v,v]\,d\Lambda_-\right\}
       &=\frac2R\int n\cdot\Delta\,d\mu_h,\\
                         \mu_h&=h\mu_++\mu_- .                         \tag{7}
 \end{split}
$$
The limit of the sum exists by (2). Both summands are nonnegative.

For $\epsilon=0$, $r=0$ and $\nabla U_{h,0}(Z)=B$. We get simultaneously
$$
 \lim_{\tau\downarrow0}
  \left(\int |(I-h H_\tau)v|^2\,d\Lambda_+
                    +\int |h H_\tau v|^2\,d\Lambda_-\right)=0          \tag{8}
$$
by squaring the two contractions in (4). In particular, at almost every position for the common part of $\mu_+$ and $\mu_-$, the two conditional measures of directions are supported on orthogonal lines. To see this take a subsequence along which the errors in (8) tend to zero almost everywhere in the two measures. For almost every such common position this holds almost everywhere for each conditional probability. Any subsequential matrix limit at that position acts as the identity on one family and zero on the other. Both families are tangent and nonempty, so symmetry gives the two lines. The common part here has density $\min(d\mu_+/d\mu,d\mu_-/d\mu)$ relative to $\mu$. Equality of topological supports alone would not give it positive mass.

## The cost of forcing a pressure-null set

As $\epsilon\downarrow0$, $\epsilon^{-1}\int r\,d\nu\to\pi(E)$ by (5), since $\mu(E)=0$. This convergence holds uniformly over $h>0$, because the absolute difference is bounded by $|\nu|(N_\epsilon)\to0$. From (7) and (6), writing $m_\pm=\mu_\pm(N_\epsilon)$, we have
$$
 \pi(E)-|\nu|(N_\epsilon)
        \le\frac{2\sqrt2}{R\sqrt\epsilon}
                            \left(\sqrt h\,m_++m_-/\sqrt h\right).
$$
Take the infimum over all $h>0$. This proves (1). Both $m_\pm$ tend to zero, so **each** must satisfy $m_\pm/\epsilon\to\infty$.

For fixed $h$, let $V(x)$ be the minimum of $\int|B(y)-g|^2\,d\lambda(y)$ over optimizers of (5). This is a Borel function. Indeed the optimizing correspondence has closed graph, by upper semicontinuity in the probability and continuity of the optimal value in $x$, and the variance is continuous on it. For any optimizer
$$
 4R n(x)\cdot\Delta
    =\int |B(y)-g|^2\,d\lambda(y)+|\Delta|^2
                              -2\int\phi_y(x)\,d\lambda(y).
$$
Since $\phi_y(x)\ge0$ and $\int|\Delta|^2\,d\mu_h\le2\epsilon\mu_h(N_\epsilon)/h=o(\epsilon)$, (7) gives
$$
             \liminf_{\epsilon\downarrow0}\epsilon^{-1}
                  \int_{N_\epsilon}V(x)\,d\mu_h(x)\ge2R^2\pi(E).       \tag{9}
$$
Here $V=0$ outside $N_\epsilon$ since the single atom at $x$ is optimal there. In particular choosing an isolated maximizing center almost everywhere, or restricting every optimal mixture to diameter at most $O(\sqrt\epsilon)$, would be impossible along any sequence of scales tending to zero.

For a concrete consequence, let $\epsilon_i\downarrow0$. At some $x_i\in N_{\epsilon_i}$ one has $V(x_i)/\epsilon_i\to\infty$ by (9) and $\mu_h(N_{\epsilon_i})\to0$. Every finite optimal mixture there has a center $B(y_i)$ with $|B(y_i)-B(x_i)|/\sqrt{\epsilon_i}\to\infty$, by the variance decomposition. At every positively weighted atom optimality under mixing with the atom at $x_i$ gives
$$
 \phi_{y_i}(x_i)\le\epsilon_i+
                      \sqrt{2h\epsilon_i}\,|B(y_i)-B(x_i)|.
$$
Indeed the linearized scores $\epsilon_i\mathbf1_E(y)-\phi_y(x_i)-h\Delta\cdot(B(y)-B(x_i))$ agree at those atoms and dominate the zero score at $x_i$. Hence these pairs coalesce by uniqueness of contact and compactness, but $\phi_{y_i}(x_i)/|B(y_i)-B(x_i)|^2\to0$.

## A necessary asymmetry on a one-sided gap

Suppose in addition that at every $y\in E$ there is a local tangent exterior ball of radius $R+2\delta$ on the positive side $n(y)$, for a common $\delta>0$ and a common locality radius. The [one-sided improvement proof](./R940-a-closed-pressure-curve-on-a-smooth-reach-limit-must-meet-the-upper-strain-in-positive-length.md#both-pressure-measures-avoid-every-strict-one-sided-supporting-ball-improvement) gives $\mu(E)=0$ as required above. In the **opposite order** put
$$
                    e_E(x)=\min_{y\in E}\phi_x(y).
$$
Then
$$
                        \mu_+\{e_E\le\epsilon\}=O(\epsilon).           \tag{10}
$$
For completeness, use the finite cover of $E$ by compact small-diameter pieces $E'$ and the cutoff and smooth maximum estimates just before (21) of the cited proof, with one fixed $M$. On a neighborhood of $E'$ with cutoff one they bound
$$
 t\int \exp\left(-t\min_{y\in E'}h_y(B(x))\right)\,d\mu_+(x)
                              \le D_{E'}\qquad(t\ge1).
$$
The $2/t^2$ smooth maximum error only changes the constant. Here
$$
 h_y(B(x))=\left(1+\frac{\delta}{2R}\right)\phi_x(y)
                           -\frac{\delta}{4R}|B(x)-B(y)|^2 .
$$
For all sufficiently small $\epsilon$, $\min_{y\in E'}\phi_x(y)\le\epsilon$ places $x$ in that neighborhood by compactness and uniqueness. On this set choose $t=1/\epsilon$ to obtain (10), summing the finitely many bounds.

It follows from (1) and (10) that for every fixed $D>0$,
$$
 \frac{\mu_+\{x\in N_\epsilon:e_E(x)\le D\epsilon\}}
                 {\mu_+(N_\epsilon)}\longrightarrow0 .                \tag{11}
$$
Thus no uniform finite comparison of the two ordered excesses on the positive pressure support near $E$ is possible. For the upper-strain-free area phase with strictly negative trace of the shape operator in (14) of the cited proof, any nonzero positive force yields such a compact $E$ of positive force, by taking a common ball improvement and locality radius from the countable collection there, then using inner regularity. The result for negative force uses reversed signs throughout.

Equations (8)–(11) are restrictions on the putative obstruction. The proof does not identify any material curve in the limiting pressure support or prove that the full motion errors tend to zero.