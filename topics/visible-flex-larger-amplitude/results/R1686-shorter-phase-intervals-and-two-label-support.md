# R1686. Shorter phase intervals, a displacement witness, and a two-label test

**Proved.** This extends the moving-aperture obstruction of [R1685](R1685-a-closest-point-obstruction-to-closing-a-moving-annulus-in-any-genus.md) to phase intervals shorter than a quarter turn. It allows the best phase to depend on the pair of labels. A geodesic cannot rotate its tangent freely toward a direction having a large transverse component. We quantify that loss. We also give a four-mark lower bound for the actual material displacement at the shorter clock. The separate [measurements](../notes/2026-12-11-r1686-short-clocks-and-pair-coverage.md) examine which clocks pass the two tests.

## The four marks off the axes of reflection

Take the compensated shift of a static disk or annulus as in [R1677](R1677-unequal-sectors-at-one-aperture-and-the-cost-of-radial-drift.md), with vertical mirrors at $b_j=\pi/4+j\pi/2$. Work in a fixed spatial frame in which the marking shift through $t$ is followed by counterrotation through $t$ and the outside remains fixed. The mirror maps $b_j+s$ to $b_j-s$ with the corresponding reflection of the position. Opposite marks have half-turn symmetry. Let the clock run through $0<\tau\le\pi/2$ and put $a=(\pi/2-\tau)/2$. At the initial angles $b_j+a$ let the horizontal radii be alternately $A,B>0$, the signed heights alternately $z_+,z_-$, and the two angular offsets relative to $b_j$ be $\phi_+,\phi_-$. Thus the successive initial azimuth increments are $\pi/2+\phi_--\phi_+$ and $\pi/2+\phi_+-\phi_-$.

The shifted material labels land at $b_{j+1}-a$. After counterrotation both pairs have acquired the same additional azimuth $2a-\phi_+-\phi_-$ and have exchanged radii and heights. In particular the two initial horizontal directions need not be perpendicular. Put
$$
 c=|\sin(\phi_+-\phi_-)|,\qquad
 W=\sqrt{(A-B)^2+(z_+-z_-)^2}.
$$
If $AB(1-c)\ge(z_+-z_-)^2/2$ and the fixed exterior has a vertical chord of length $d$, the full rigidly registered displacement is at least
$$
 \min(W,d/\sqrt2).
$$
Indeed the horizontal second-moment matrix before multiplying by $AB$ is the sum of the projections onto the two initial unit directions, with eigenvalues $1+c,1-c$. For $Q\in O(3)$ with $Q_{33}\ge0$, the cross term is controlled by $(1+c)+(1-c)Q_{33}$ using the singular values $1,Q_{33}$ of the horizontal block, even after absorbing the extra azimuth. Equivalently use trace at most $1+Q_{33}$ on the identity part and at most one on each unit projection. After centring the four marks, the mean square error is therefore at least
$$
 (A-B)^2+AB(1-c)(1-Q_{33})+\tfrac12(z_+-z_-)^2(1+Q_{33}).
$$
For $Q_{33}<0$ use the exterior chord directly. This is a conditional witness, not an existence assertion.

## A projected geodesic with a transverse cost

On a surface of reach at least one take a unit geodesic with tangent $E(s)$, unit parallel transverse tangent $T(s)$ and normal $N(s)$. For a unit target $y$ put $\theta(s)=\arccos(E(s)\cdot y)$, $q(s)=T(s)\cdot y$. At almost every $s$,
$$
 \theta'(s)^2+q'(s)^2+q(s)^2\le1 .
$$
In fact $(E\cdot y)'=l(N\cdot y)$ and $q'=m(N\cdot y)$ with $l^2+m^2\le1$. Their squared sum is at most $\sin^2\theta-q^2$. Divide the resulting bound on $\sin^2\theta\,\theta'^2$ by $\sin^2\theta$ and use $\sin^2\theta\le1$. The angle is Lipschitz, with derivative zero almost everywhere on the extreme levels.

Integrating the last two terms gives at least $q(0)^2\tanh s$ on $[0,s]$, by expanding the integral of $(q'(t)+q(t)\tanh(s-t))^2$. Consequently
$$
 \theta(s)\ge\theta(0)-\sqrt{s^2-s q(0)^2\tanh s}
 \ge\theta(0)-s+\tfrac12q(0)^2\tanh s .
 \tag{1}
$$
The second version gives a simple upper bound on the projected displacement. Fix $L\in[2.56,2.60]$. Let $b(s)$ be the linear interpolation at times $0,.5,1,1.7,L$ of $0,.462,.761,.935,.988$ respectively. Then $b\le\tanh$ by concavity and the endpoint values. Define
$$
 H_l(y;E,T)=\int_0^l\cos\left((\arccos(E\cdot y)-s+\tfrac12(T\cdot y)^2 b(s))_+\right)ds,\qquad l\le L .
 \tag{2}
$$
The arguments $E,T$ here are initial. The bound is convex in $l$, because the cosine argument stays in $[0,\pi]$ and is nonincreasing. Formula (1) bounds the projected displacement above by (2).

## A set of phases for each separation

Use R1685 from the hypotheses through the opening bounds (1), replacing the phase interval by $[0,\tau]$. Take $V\ge1.83$. Here require that the positions and frames in the moving Euclidean coordinates are functions of $\theta=u+t$ independent of $t$. Use its length comparison $B$, its $Y,l(X),K(X)$, and the present $L$. Use $T=F_u/R$ at the measured circle. In place of the signed-arc and angular pair tests of R1685 use the following.

* For some $0<\chi<\pi/4$ with $\tau+2\chi>\pi/2$, require on $|\theta-b_j|\le\chi$
$$
 \epsilon_j P_z > f_L(-\epsilon_j E_z)+.013 ,
 \tag{3}
$$
with $f$ from R1685 and the same alternating signs.
* Write $s_*=\min(2\pi/3,\tau+2\chi)$. For every $0\le\delta\le(\pi-s_*)/2$ consider the pair at $\alpha+\delta,\alpha+\pi-\delta$. Use $U=(P_1-P_2)/2,\ A=(E_1-E_2)/2$. Call the phase $\alpha$ admissible for the test if $|U|>1.04$ and some unit $y$ gives $U\cdot y>.02$ together with one of
$$
 \begin{split}
 (U+\lambda A)\cdot y &> L+\lambda-2\arctan\lambda+.013,
       \qquad 0\le\lambda\le3,\\
 U\cdot y &> \tfrac12[H_L(-y;E_1,T_1)+H_L(y;E_2,T_2)]+.019 .
 \end{split}
 \tag{4}
$$
Require that every closed angular interval of length $\tau$ contains such a phase, for each $\delta$. The tests may use different choices at different separations and initial phases.

Then the same impossibility as in R1685 holds, including nonseparating annuli and arbitrary genus.

Indeed a closest pair of labels at separation at least $s_*$ can be ordered to begin at $\alpha_0+\delta,\alpha_0+\pi-\delta$. Choose a phase $\alpha$ supplied by (4) in $[\alpha_0,\alpha_0+\tau]$. On $l(X)\le L$, if both labels were closest, $Bl(X)>1.04$. The departure bound $.0047$ in R1685 applies unchanged since it uses only one unit of each geodesic. For the first test the tangent line to $f_L(q)$ with slope $\lambda$ has intercept $L+\lambda-2\arctan\lambda$, by taking $q=\cos(2\arctan\lambda)$ and $2\arctan 3<2.56$. For the second, changing the initial tangent within the surface through $.0047$ changes the initial angle by at most that much, and the transverse squared projection by at most that much too, since the derivative of a squared cosine has magnitude at most one. The change in (2) is bounded by $1.5(.0047)L$. Even allowing the actual geodesic length in $[l(X)/B,Bl(X)]$ the resulting error is below $.019$, by bounding the integrand by one in absolute value on the length difference. In either test project toward the common point in directions $-y,y$, and use convexity in length between $0$ and $L$. The value at zero is zero and $U\cdot y>.02$. This contradicts (4).

On the level $l=L$ the horizontal exclusion of R1685 still holds. The distance lower bound from the starting circle uses $V+L/B\ge1.83+2.56/B>\pi+\arccos(1/3)$. In its last tangent step one now has $D^2\ge4\sin^2(2.55999/2)>3.66$, forcing $x<.44$. The same convex upper bound at $0,.44$ is below $2.56$, whereas $4\sin^2((2.55999-.66)/2)>2.64$. Thus each point on this level keeps its height sign. Condition (3) fixes that sign for each nearest label as soon as its trajectory visits the indicated arc.

Every interval $[u,u+\tau]$ meets at least one signed arc. To meet only the arc at $b_j$, the initial label must satisfy
$$
 b_{j-1}+\chi < u < b_{j+1}-\chi-\tau
$$
after lifting around the visit. The four possible intervals have width $\pi-2\chi-\tau<\pi/2$ and are disjoint. Opposite ones have separation at least $2\chi+\tau$. Thus all closest labels of one level point lie within a single interval, and all shallower closest sets are contained in open semicircles. The boundary-degree proof of R1685 now applies.

## Angular interpolation

For use in the numerical search suppose the scalar derivative bounds in angle are $|P'|\le3.32,\ |E'|,|T'|\le3.55$. For example these follow from $R\le3.32,\,|p|\le1.2$ and the unit curvature cap. With $y$ fixed, changing $\delta$ by at most $a$ changes the first test difference in (4) by at most $(3.32+3.55\lambda)a$ and the second by at most $17.3a$. For the second use the angular-speed estimate on $\arccos(E\cdot y)$ and $|\frac{d}{du}(T\cdot y)^2|\le |T'|$. Thus grid phases with strict margins can cover all separations if one also pays the errors in the actual positions and frames. The clock visits the chosen phases exactly, so there is no phase-rounding cost at that step.
