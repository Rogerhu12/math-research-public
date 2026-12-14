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

## The ordered excess must fall below every cubic lower bound

There is a stronger geometric restriction on the positive **area** phase described after (11). At $\pi^+$-almost every point $y$ of that phase we must have
$$
 \liminf_{\substack{x\to y,\ x\in K\\x\ne y}}
                  \frac{\phi_y(x)}{|x-y|^3}=0 .                        \tag{12}
$$
Here the fixed center in $\phi_y(x)$ is $B(y)$. This is the order for which no quadratic estimate in $B(x)-B(y)$ was assumed. The conclusion at negative force is the reversed version. The proof applies on any Borel set of normal differentiability points with a positive-side local tangent ball improvement and positive component of force there. In using that statement take the positive part on a Hahn positive set, so compact subsets chosen below have no cancellation.

### Bounding the opposite pressure as well

Use a compact set $E$ and a common local exterior ball improvement as in (10), with $\delta$ decreased to be at most $R$. Define for $s>0$
$$
             r(s)=\sup\{|x-y|:x\in K,\ y\in E,\ \phi_x(y)\le10s\}.
$$
Then $r(s)\to0$ by compactness and uniqueness of contact. We have
$$
                 \mu_+\{e_E\le s\}\le D s,\qquad
                 \mu_-\{e_E\le s\}\le D r(s)^2 .                     \tag{13}
$$
The constant is independent of $s$ for $s$ sufficiently small.

In a fixed uniform neighborhood of $y\in E$, the function $h_y$ in (10) satisfies
$$
 \tfrac12\phi_x(y)\le h_y(B(x))\le\tfrac32\phi_x(y),\qquad
                           L_Bh_y\le-\delta/(4R).
$$
For the first inequality, twice $h_y$ minus $\phi_x(y)$ is the same ball test with increment $2\delta$. It is nonnegative by the local exterior ball and the interior ball at $B(x)$. For the last inequality use the explicit expression of $L_B$ as in the one-sided improvement proof.

Write $r=r(s)$. When $r=0$ the set of (13) is contained in $E$, so suppose $r>0$. Cover $E$ by $E_i=E\cap\overline B_r(y_i)$, with $y_i\in E$ mutually at least $r$ apart. The balls of radius $2r$ about these centers have bounded multiplicity by volume comparison in ambient space. Let $g_i$ be a smooth maximum of finitely many functions $-h_y$ for $y\in E_i$, within $s/4$ of the full maximum on $B(K)$. Use the same finite net and logarithmic sum as in the one-sided argument. In a fixed small neighborhood of $y_i$, $L_Bg_i\ge\delta/(4R)$ by the positive covariance term. Use there
$$
                          F_i(B)=\left(1+g_i(B)/(4s)\right)_+^3 .
$$
Cut it off smoothly in $B$ to have preimage of its support in that fixed neighborhood, with the cutoff one in a smaller fixed neighborhood. This is possible uniformly by injectivity on a compact set and uniform continuity of the inverse. On the cutoff transition the positive part and its derivatives vanish for small $s$: any nonzero part in the fixed neighborhood requires $\min_{y\in E_i}h_y<5s$, hence $\phi_x(y)<10s$ for some such $y$, so $|x-y_i|\le2r$. Thus on $K$ the cut-off test is bounded by a fixed constant and
$$
              L_B F_i\ge cF_i/s,\qquad
              F_i\ge c \text{ if }\min_{y\in E_i}\phi_x(y)\le s.
$$
Indeed the positive cube is convex and increasing, and its argument before taking positive part is at most $1+1/16$ locally. The $C^2$ test is allowed by smooth approximation.

Let $L\ge1$ be a Lipschitz constant for $C$, and set $M=1/(64L^2r^2)$ and $\psi_i(C)=1-M|C-C(y_i)|^2$. On the support of $F_i$ on $K$ we have $\psi_i\ge1/2$ and
$$
              -L_C\psi_i=2M-Mn\cdot(C-C(y_i))/R\ge M .
$$
Use $\Psi=F_i(B)\psi_i(C)$ in (2). It gives
$$
 \frac{c'}s\int F_i\,d\mu_+
        +4M\int F_i\,d\mu_-\le D'|\nu|(\overline B_{2r}(y_i)).
$$
Summing with bounded multiplicity proves (13). The use of the two different arguments in this product avoids any cost from differentiating the wrong cutoff.

### Consequence for normal differentiability points

If (12) failed on a set of positive $\pi^+$-measure in the indicated phase, restrict to a compact $E$ of positive force in a positive Hahn set with uniform ball improvement and
$$
            \phi_y(x)\ge c |x-y|^3\qquad
            (y\in E,\ x\in K,\ |x-y|<r_0).                           \tag{14}
$$
The inequalities at fixed rational $c,r_0$ give closed conditions in $y$ by continuity. We may also require uniform first-order remainders for the normal at $E$ in a single graph coordinate system, by Egorov's theorem and inner regularity. To apply it, take suprema of the linearization error divided by distance over a countable dense set of chart arguments within radii tending to zero. This gives the same suprema by continuity off the base point. All these restrictions retain positive force after suitable choices.

We give two estimates involving the two orders separately. The larger ball inequality gives
$$
             \phi_x(y)\ge c_1|B(x)-B(y)|^2 .
$$
On the other hand, (14) and the sum of the two orders give
$$
 c|x-y|^3\le\phi_y(x)+\phi_x(y)\le L|x-y|\,|B(x)-B(y)|.
$$
Thus $\phi_x(y)\ge c_2|x-y|^4$ uniformly near $E$, and $r(s)=O(s^{1/4})$.

Also
$$
                  \phi_y(x)-\phi_x(y)
                   =2R(x-y)\cdot(n(x)+n(y))=o(|x-y|^2)                \tag{15}
$$
uniformly as $x\to y\in E$. In a graph, uniform differentiability of the normal gives uniform differentiability of the graph gradient, since the graph normal component is bounded away from zero. Integrating the gradient along a chart segment gives the uniform quadratic expansion of height. In tangent coordinates the quadratic term in twice the height cancels the normal variation paired with the tangent displacement. Equivalently, in fixed graph coordinates the dot products with the two normals are the two signed tangent-plane remainders divided by the respective graph area factors. Their quadratic parts cancel and the area factors differ by $O(|x-y|)$.

For $x\in N_\epsilon$ take $y\in E$ realizing the minimum. We have $|x-y|=O(\epsilon^{1/3})$ by (14) and uniform contact uniqueness, so (15) gives $e_E(x)\le s_\epsilon$ with $s_\epsilon=o(\epsilon^{2/3})$ uniform. By (13)
$$
 \mu_+(N_\epsilon)\mu_-(N_\epsilon)
                 \le D^2 s_\epsilon r(s_\epsilon)^2
                 =O(s_\epsilon^{3/2})=o(\epsilon),
$$
contrary to (1). This proves (12). The argument does not use any second derivative of the normal.

More generally, if on such a uniform compact set the two ordered lower bounds have powers $\beta,\alpha\ge2$ for $\phi_y(x),\phi_x(y)$ respectively, then necessarily
$$
                           \beta>2+4/\alpha .
$$
For $\beta=2$ use $s_\epsilon=O(\epsilon)$ directly. For $\beta>2$, $s_\epsilon=o(\epsilon^{2/\beta})$ and $r(s)=O(s^{1/\alpha})$ by the same estimates. In particular two lower bounds with the same power would need a power exceeding $1+\sqrt5$. These restrictions still allow faster decay of ordered excesses and do not imply a nontrivial arc.

## Opposite mass growth near a source of positive area

**Proved.** Continue in the open patch away from the upper strain and the protected marks, under the same no-arc and no-diameter hypotheses. Here $\pi$ is absolutely continuous with respect to surface area by (5) of the [normal force proof](./R940-a-closed-pressure-curve-on-a-smooth-reach-limit-must-meet-the-upper-strain-in-positive-length.md#the-normal-measure-at-low-regularity). Work in the positive area phase of (12), on a positive Hahn set. Use a compact subset $E$ of positive force with the common positive-side ball improvement of (10). In particular $\mu(E)=0$. All sets may be restricted to the interior of one graph chart, with bounded slope on a larger patch. Write $F_r$ for the open $r$-neighborhood in its two horizontal coordinates.

For any compact $F$ of positive force consisting of points of uniform area density one of $E$, with $F\subset E$, we have
$$
           \lim_{r\downarrow0}\frac{\mu_+(F_r)}{r^2}=0,\qquad
           \lim_{r\downarrow0}\frac{\mu_-(F_r)}{r^2}=+\infty .           \tag{16}
$$
Such compact sets exhaust $E$ up to area zero, by Lebesgue differentiation, Egorov's theorem and inner regularity. One can take dyadic radii in the uniform density statement, since intermediate radii change the relative missing area by a bounded factor.

There is a pointwise consequence. For every prescribed positive sequence $g_j$ with $\sum_j 1/g_j=\infty$, set $r_j=2^{-j}$. At $\pi^+$-almost every point $y$ in this phase,
$$
 \liminf_{j\to\infty}\frac{\mu_+(B_{r_j}(y))}{r_j^4}=0,\qquad
 \limsup_{j\to\infty}\frac{\mu_-(B_{r_j}(y))}{r_j^4 g_j}=\infty .       \tag{17}
$$
Here the balls can be ordinary Euclidean balls in space. In particular even $g_j=j\log(j+1)$ is allowed. The assertion is for each given sequence separately. At a negative area source use the opposite signs.

### Upper estimate and the nested compact sets

If $x\in F_r$, then $\operatorname{dist}(x,E)=o(r)$ uniformly. Otherwise a disk of radius a fixed positive multiple of $r$ missing $E$ would fit inside a disk of radius $2r$ centered at a point of $F$. The two ordered excesses are nonnegative and their sum is at most a constant times squared distance by the Lipschitz bounds on $B,C$. Thus $e_E=o(r^2)$ on $F_r$ and (10) gives the first estimate of (16).

The divergent estimate uses only the second-order measure identity, the null pressure on $F$ and the absolutely continuous force there. We claim in fact $\mu(F_r)/r^2\to\infty$. Suppose along a sequence the ratio is bounded by $D$. For any fixed integer $N$ choose
$$
 F=F_0\supset F_1\supset\cdots\supset F_N,\qquad
                 \pi(F_i)\ge\pi(F)/2
$$
compact, with $F_{i+1}$ a set of uniform density one of $F_i$. This costs arbitrarily little area, hence arbitrarily little force at each of the finitely many steps.

Take a smooth nonnegative planar kernel of integral one supported in the open unit disk, rescaled to radius $r$ and convolved with the indicator of $F_i$. Call the resulting function $\chi_i$. Use it on the horizontal coordinates of $(C+B)/2$ in (2), with a fixed ambient cutoff isolating the graph, equal to one on the patch in use. On $S$ the test and all its derivatives vanish off $(F_i)_r$. The first and second derivatives are bounded by $D_1/r$ and $D_1/r^2$ independently of $i,N$. On $(F_{i+1})_r$ the second derivatives are uniformly $o(1/r^2)$, by subtracting the constant one before differentiating the convolution. The integrals of the test against $\nu$ tend to $\pi(F_i)$ by differentiation almost everywhere on $F_i$, vanishing off the compact set in the limit, and $\mu(F_i)=0$.

The terms from $(F_{i+1})_r$ on the right of (2) consequently tend to zero along the sequence, since $\mu(F_r)\le Dr^2$. The remaining terms have absolute sum bounded by
$$
               \frac{D_2}{r^2}\mu\big((F_i)_r\setminus(F_{i+1})_r\big)
$$
with one $D_2$ for every choice of the nested sets. Summing and passing to the limit gives $N\pi(F)/2\le D_2D$. This contradicts arbitrary $N$. Subtracting the upper estimate gives (16).

### Ball growth

Integrating $\mu_+(B_r(y))$ over $y\in F$ against area gives at most $D_3r^2\mu_+(F_r)=o(r^4)$ by Fubini. Fatou's lemma proves the first part of (17).

For the second part suppose on a set of positive force that $\mu_-(B_{r_j}(y))\le D_4 r_j^4 g_j$ for all sufficiently large $j$. By countable selection and inner regularity we may use a compact $F$ as in (16) with this estimate, constant and starting index uniform. Convolve the indicator of $F_{3r/2}$ with the same smooth kernel of radius $r/4$. This is one throughout $F_r$ and zero outside $F_{2r}$, with derivatives supported strictly between those radii. The test in (2) now has integral tending to $\pi(F)>0$ by dominated convergence. Its derivative bounds give
$$
       \mu_-(F_{2r}\setminus F_r)\ge c r^2
$$
for all sufficiently small $r$, since the positive pressure there is $o(r^2)$.

At $r=r_j$ take a maximal $r/4$-separated set in this annulus. Balls of horizontal radius $r/4$ cover it up to their boundaries. Each covered piece is inside a spatial ball centered in $F$ of radius $2^m r$ for one fixed integer $m$, by the bounded graph slope. Thus each piece carries at most $D_4 2^{4m} r^4 g_{j-m}$ of negative pressure. The disjoint horizontal disks of radius $r/8$ at the separated points lie in $F_{3r}\setminus F_{r/2}$. Counting them shows that this enlarged annulus has planar area at least $c'/g_{j-m}$. The enlarged dyadic annuli have bounded overlap, which contradicts the divergent series. This proves (17).

The proof distinguishes absence of pressure **on** the force set from its necessary concentration **around** the set. It does not yet exclude the latter concentration or force a circular arc.

## A full line in the pressure limit at a simple negative saturation

**Proved.** At $\pi^+$-almost every $y$ of the same positive area phase there are dyadic radii $r\downarrow0$ with the following properties. Use the rescaling $x\mapsto(x-y)/r$, keep the ambient unit directions and divide both pressures by $\mu(B_r(y))$. They converge locally weakly along these radii. The positive pressure tends to zero. The limiting negative pressure $\Lambda$ on the tangent plane is nonzero, and its position projection $\tau$ has the origin in its support. Moreover
$$
  v\in\ker(S_y+I/R)\quad\text{for }\Lambda\text{-almost every }(z,v),
  \qquad \int D^2 f(z)[v,v]\,d\Lambda(z,v)=0                          \tag{18}
$$
for every compactly supported smooth planar $f$, where $S_y=-Dn(y)$ in tangent coordinates. In the simple case take the first axis along this kernel. Then
$$
                       \tau=dz_1\otimes\lambda(dz_2),
                  \qquad 0\in\operatorname{supp}\lambda .                \tag{19}
$$
In particular the support contains the **entire** line through zero in the saturated direction. Even in the double case the origin belongs to the convex hull of support points on each circle centered there. Reverse the pressure signs and the curvature signs for negative area force.

### Choosing scales with control on both sides

At our point take normal differentiability, negative saturation and a strict gap for the positive principal bound, by (14) of the normal force proof. The force has bounded area density locally. Set
$$
        m_i=\mu(B_{2^{-i}}(y)),\qquad b_i=\log_2(2^{4i}m_i).
$$
By (17) with $g_i=1$ these masses are all positive and there are successive record indices $J$ with $b_J\to+\infty$. Set $N=\lfloor b_J/8\rfloor$. For large records the whole interval $[J-N,J]$ consists of positive indices tending uniformly to infinity, since $b_J\le4J+O(1)$. On it $b_i\ge b_J-4N$ by monotonicity of $m_i$. Also
$$
               \sum_{i=J-N}^{J-1}\log_2(m_i/m_{i+1})\le4N
$$
by the record property.

There exists an integer $j$ in the middle third with
$$
             m_{j-k}/m_{j+k}\le 2^{200 k}
              \qquad(1\le k\le\lfloor N/4\rfloor).                    \tag{20}
$$
Otherwise associate to each such integer a violating interval $[j-k,j+k]$. Greedily keep intervals in nonincreasing length, discarding those meeting a previously kept interval. Triples of the kept intervals cover every proposed center. The sum of the kept radii is at most $4N/200$ by the preceding nonnegative sum. Their triples together contain at most $7\cdot4N/200$ integers, too few.

At the chosen radii $r=2^{-j}$, $r^4/m_j\to0$. By (20), normalized masses on any fixed enlarged balls are bounded. On each fixed smaller closed dyadic ball the masses are bounded below by a positive constant. Local weak compactness and a diagonal subsequence thus give limits with the origin in the support of their sum. This last step uses the upper limit inequality on compact balls. Control on enlarged balls alone would not establish the assertion about the origin.

### The rescaled identities

For a scalar test $h(x)$ applied in (2) at $x=(C+B)/2$ we have
$$
 \int h\,d\nu=
 \sum_{\sigma=\pm1}\int\left(\sigma D^2h[v,v]+R^{-1}n\cdot Dh\right)
                                                          d\Lambda_\sigma .
$$
In tangent and normal coordinates $(p,q)$ centered at $y$, write $f_0=q-p^T S_y p/2$. On any ball of fixed multiple of $r$ intersected with the surface one has $f_0=o(r^2)$ and $D_v f_0=o(r)$ uniformly over unit tangents, by normal differentiability. Test with $f_0$ times a nonnegative smooth cutoff in the rescaled coordinates and divide by $m_j$. Errors from differentiating the cutoff are $o(1)$. The left side is $o(r^2)O(r^2+m_j)/m_j=o(1)$. Both rescaled limits are supported on the tangent plane with tangent unit directions. The limiting integrands apart from the cutoff are
$$
                         1/R-\sigma v^T S_y v .
$$
Both are nonnegative. The positive sign has a strict gap and the negative sign can vanish only on the indicated kernel. Testing next with $r^2 f((x-y)/r)$ using a smooth ambient extension gives (18), since $r^2(r^2+m_j)/m_j\to0$ and the first derivatives tend to zero.

In the simple case (18) is $\partial_{11}\tau=0$. For any nonnegative smooth compactly supported transverse function, the weighted projection to the first coordinate has second derivative zero. It is an affine density, hence constant by positivity on the whole real axis. Integrating against a fixed nonnegative smooth first-coordinate function of integral one defines the transverse measure in (19). Products of test functions then give (19).

Finally, suppose the origin is outside the convex hull of the support on a circle. There is an affine function strictly positive at zero and strictly negative on that compact intersection, allowing the intersection to be empty. Add a small positive multiple of $|z|^2$ retaining both inequalities. Use the cubed positive part times a smooth radial cutoff equal to one inside the circle and zero beyond a sufficiently thin outer annulus. The cutoff derivatives meet the support only where the positive part already vanishes. The Hessian on the support is positive semidefinite and strictly positive near zero, contradicting (18) by smooth approximation of the $C^2$ test.

The full line in (19) is a statement about rescaled measures at selected scales. Extending a curve on the unscaled surface, or proving that its tangent sphere stays fixed, requires further information.
