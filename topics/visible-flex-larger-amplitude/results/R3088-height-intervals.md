# R3088. Eliminating the whole ambient height by a two-point test on the physical movie

Use the actual R2151 initial metric $g$ and any one of the paths
$$
 Y=(1-s)F+sP,\qquad 0\le s\le19/30,
$$
of [R2308](R2308-a-single-certified-position-step-drops-the-marked-whole-movie-error-by-more-than-03687-ppb.md). One may first compose $Y_t$ with any material diffeomorphisms continuous in spatial $C^2$, equal to the identity at the two endpoints. Write $x=Y_t(p)$, $S=-dn$ for the shape operator with outward normal $n$, and $w=dY_t\xi$ for any $g$-unit material direction. Throughout use
$$
 d=3\cdot10^{-8},\quad b=10^{-7},\quad A=4\cdot10^{-5}.
$$
For the unblended R2151 path one may take $A=10^{-3}$. Given a common $0\le a\le 10^{-6}$, intersect $[-d,d]$ with all the scalar intervals
$$
 \big|\,|w|^2-1-2z\langle Sw,w\rangle\,\big|\le a .
$$
Zero slope requires just the constant inequality. Denote the resulting interval by $[l_t(p),u_t(p)]$ and require that it be nonempty.

**Sufficient full-motion test.** For each fixed time require, for all ordered pairs of material points,
$$
 l_t(p)-u_t(q)\le C(|Y_t(p)-Y_t(q)|),\qquad
 C(r)=
 \begin{cases}
 Ar^2/4 & r\le 2b/A,\\
 br-b^2/A & r\ge 2b/A.
 \end{cases} \tag{1}
$$
There is then a continuous spatially $C^2$ family of closed embeddings with the exact original initial map, reach $>.330655>D_0/10$ and **whole-sphere, whole-time** relative Gram error $<a+5\cdot10^{-14}$. It retains $\delta_{\rm mat}>.66265$ and $\delta_{\rm E}>.06435$. Thus $.00995$ ppb is a sufficient input level for the $.01$ ppb metric test. More generally (1) gives an upper bound at the actual passing value of $a$. There is no prescribed finite basis for the new height, no temporal regularity condition on the interval endpoints, and no derivative of the second form to compute. The nontrivial step left is to meet the inequalities at a small value of $a$. In particular, at an asymptotic direction the constant test can still fail.

**Proof of scalar insertion.** Fix the time. On ambient space put
$$
 H(v)=\min_z\left\{\tfrac12 A|z|^2+b|v-z|\right\}.
$$
It is $b$-Lipschitz and convex. Also $H(v)-A|v|^2/2$ is concave by changing variables to $v-z$ and taking the infimum of affine functions. By convexity the minimum of $H(y-x)+H(y-x')$ over $y$ is $2H((x-x')/2)=C(|x-x'|)$, with the last equality obtained by minimizing on the radial segment. Thus (1) says exactly that the following lower and upper obstacles are ordered everywhere:
$$
 L(y)=\max\{-d,\sup_p[l_t(p)-H(y-Y_t(p))]\},\qquad
 U(y)=\min\{d,\inf_q[u_t(q)+H(y-Y_t(q))]\}.
$$
They are $b$-Lipschitz. With $Q(y)=A|y|^2/2$, $L+Q$ is convex and $U-Q$ is concave.

Set $f=\operatorname{conv}(U+Q)-Q$, where the convex envelope takes the infimum over finite mixtures with the prescribed barycentre. Then $L\le f\le U$. Translating all points of a mixture at $y$ by $v$ leaves the gap between its average $Q$ and $Q$ of its barycentre unchanged. Taking mixtures approaching the infimum proves $f(y+v)\le f(y)+b|v|$. Translating the same mixture by $v$ and $-v$ gives
$$
 -A|v|^2\le f(y+v)+f(y-v)-2f(y)\le A|v|^2,
$$
using convexity of $f+Q$ for the lower bound and concavity of $U-Q$ for the upper bound. A smooth nonnegative mollifier of mass one therefore gives an ambient field $\eta$ uniformly as close to $f$ as desired, satisfying
$$
 |\eta|\le d,\qquad |\nabla\eta|\le b,\qquad \|D^2\eta\|_{\rm op}\le A.
$$
In particular, the three bounds are independent of the number and spacing of the active constraints.

**Selection in time.** At the fixed time the unsmoothed values $f(Y_t(p))$ satisfy every directional inequality. Choose the mollification so the cost in these inequalities is strictly less than $10^{-15}$. The same smooth ambient field satisfies them with cost $<2\cdot10^{-15}$ in a neighbourhood of this time by continuity on the compact unit bundle. At zero take the zero field, which works on a relative neighbourhood because $Y_0$ induces $g$. Take a finite subcover and a continuous partition of unity with only the zero field active at zero. The pointwise convex combination $\eta_t$ retains the three bounds and the enlarged directional inequalities by affinity in the height. The same argument preserves any specified closed set of times on which the zero field itself passes, by using a neighbourhood of the whole closed set and the other open sets disjoint from it.

**Metric and tube.** The four monotone tests in R2308 hold for every indicated $s$, and $\min(.3308,1/3.02424)>.33066$. Thus use $R=.33066$ or $R=.3308$ at $s=0$. The two-ball proof of [R3087](R3087-implicit-ambient-height.md) gives reach at least
$$
 (1-b)\big/\big((R-d)^{-1}+A\big)>.330655
$$
for the level $\rho_t=\eta_t$ of signed distance from $Y_t$. On a normal ray let $h=\eta_t(x+hn)$, so $|h|\le d$ and $|h-\eta_t(x)|\le bd$. Put $K=3.025>1/R$. The original interval inequality gives $|w|^2\le(1+a)/(1-2Kd)<1.000002$. In the ray labels the true squared length is
$$
 |w-hSw|^2+
 \left(\frac{\nabla\eta_t(x+hn)\cdot(w-hSw)}
 {1-\nabla\eta_t(x+hn)\cdot n}\right)^2 .
$$
Its discrepancy from $|w|^2-2\eta_t(x)\langle Sw,w\rangle$ is bounded by
$$
 1.000002\left(2Kbd+K^2d^2+
 b^2(1+Kd)^2/(1-b)^2\right)<4\cdot10^{-14}.
$$
Use R3087's centered distance differences for the transverse parametrization of this same image. Uniform $C^1$ convergence allows an additional squared-length loss below $5\cdot10^{-15}$ and a position loss below $10^{-8}$. These labels are spatially $C^2$, continuous in that topology and exact wherever the ambient field vanishes. This proves the asserted metric inequality. At the last time the original R2308 displacement loss from $F_1$ is below $.001$, and the further loss is at most $d+10^{-8}$ before taking either rigid-motion infimum.

The same scalar construction works on any fixed marked motion of reach at least $.3307$ with its own induced initial metric, using $A=4\cdot10^{-5}$. Its new reach exceeds $.330695$, sufficient for $D_0<3.30695$. Its endpoint displacement bounds lose at most $4\cdot10^{-8}$ if the final correction is free. Condition (1) is sufficient for the construction and is not claimed necessary for unrestricted motions.
