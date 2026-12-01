# A material curvature patch of radius one sixty-fourth of the required reach

Let $X:M\to\mathbb R^3$ be a closed $C^2$ embedded surface with reach at least $\tau>0$, let $h=X^*e$, and suppose $(1-\eta)g\le h\le(1+\eta)g$ for one fixed positive material metric $g$. Write $V_g(x,s)=\operatorname{area}_g B_g(x,s)$ and $k_\pm=\sqrt{1\pm\eta}$. The [two-annulus comparison](R935-two-concentric-material-annuli-at-finite-metric-error-and-positive-reach.md) gives the hyperbolic comparison and the distance and area transfer between $h$ and $g$. The complementary spherical comparison gives, for every centre and $0<k_-s<\pi\tau$,
$$
 \frac{2\pi\tau^2(1-\cos(k_-s/\tau))}{1+\eta}
 \le V_g(x,s)
 \le \frac{2\pi\tau^2(\cosh(k_+s/\tau)-1)}{1-\eta}.                 \tag{1}
$$
The upper inequality holds for every radius.

For a smooth immersion with $|\kappa_i|\le1/r$, the Gauss equation gives $|K|\le1/r^2$. No conjugate point occurs along a geodesic before $\pi r$ by scalar Jacobi comparison. If the global injectivity radius were smaller, Klingenberg's cut-locus lemma at its minimum on the compact surface would give a smooth periodic geodesic of length twice that radius. Its ambient unit-speed acceleration is normal and has length at most $1/r$. Fenchel's total curvature bound gives length at least $2\pi r$. This also explains why an arbitrary loop with a corner at its base point would not suffice. The injectivity-radius bound for positive reach is recorded in [Aamari et al., Proposition A.1(ii)](https://arxiv.org/pdf/1705.04565#page=17). See also [Klingenberg](https://doi.org/10.2307/1970029) and [Fenchel](https://doi.org/10.1007/BF01454836).

In polar coordinates the area Jacobian $J$ obeys $J''=-KJ$, $J(0)=0$, $J'(0)=1$. For $j=r\sin(s/r)$ the Wronskian obeys $(J'j-Jj')'=(1/r^2-K)Jj\ge0$. All rays remain minimizing up to $\pi r$, so integrating $J\ge j$ gives the spherical lower area. For $r\sinh(s/r)$ the sign reverses and continuation of $J$ by zero beyond the cut length gives the global upper area, as in the referenced two-annulus result. For a $C^2$ embedding approximate $X$ in $C^2$ on the compact material by smooth immersions. The principal curvatures are bounded in absolute value by $1/\tau+o(1)$, giving the above comparisons with $r\to\tau$ on those immersions independently of their extrinsic reach. Their metrics relative to $g$ satisfy the original inequalities with $\eta+o(1)$. Include the smaller induced metric ball in the fixed $g$-ball for the lower bound, and include the fixed $g$-ball in the larger induced metric ball for the upper bound. Pass to the limit with the fixed $g$-ball unchanged. This proves (1).

## A finite numerical tolerance with either curvature sign

Take $s=\tau/64$, $\eta\le2/10^6$, and $k=5/(4\tau^2)$. Each of the following conditions on the fixed material rules out such an $X$.

1. The material has $K_g\ge k$ throughout $B_g(x,s)$.
2. The material has $K_g\le-k$ throughout a single coordinate rectangle $U$ containing $x$, with $g\ge m^2 I$ there and $m\operatorname{dist}_{\mathrm{coord}}(x,\partial U)>s$.

Here $g$ may be smooth or induced by a $C^2$ reference immersion, in which case $K_g$ is obtained from its continuous two-jet. In the first case Jacobi comparison up to the cut radius, with density zero beyond it, gives $V_g(x,s)\le 2\pi(1-\cos(\sqrt k\,s))/k$. In the second case every geodesic starting at $x$ of length at most $s$ stays in $U$. It has no conjugate point there. Two distinct minimizing geodesics to a first cut point before $s$ would bound a simple geodesic digon in the coordinate rectangle. Its exterior angles total at most $2\pi$, whereas its strictly negative Gaussian curvature integral forces their sum to exceed $2\pi$ by Gauss–Bonnet. Therefore all polar directions reach $s$ without a cut, giving $V_g(x,s)\ge 2\pi(\cosh(\sqrt k\,s)-1)/k$. For the $C^2$ reference case smooth its actual immersion. For any radius strictly smaller than $s$, the relevant smooth metric balls in the first case remain in the given open ball by uniform metric equivalence. In the second case the coordinate boundary margin and the signed curvature bound persist with arbitrarily small relaxation on a smaller rectangle enclosing these balls. Compare at the smaller radii using the relaxed constants, pass to the limit through radius inclusions, and increase the radius to $s$. Areas of open balls converge from below. An alternative hypothesis in the second smooth case is $K_g\le-k$ on the ball together with $\operatorname{inj}_g(x)\ge s$.

For the explicit gaps let $d=s/\tau=1/64$ and divide all areas by $\pi s^2$. In the positive case the spherical lower bound in (1) is at least $1-2\eta-d^2/12$. The positive material comparison gives at most $1-(5/4)d^2/12+(25/16)d^4/360$ by the alternating cosine series. Their difference is bounded below by
$$
 \frac1{196608}-2\eta-\frac{25}{16\cdot360\cdot64^4}>0 .
$$
In the negative case the material lower bound is at least $1+(5/4)d^2/12$. With $y=(1+\eta)d^2<1$, the normalized hyperbolic series is bounded above by $1+y/12+y^2/350$. Indeed the successive terms after $y^2/360$ have ratio at most $1/56$. Multiply by $(1+\eta)/(1-\eta)$. The coefficients use $(1+\eta)/(1-\eta)\le1+2.01\eta$, $(1+\eta)^2/(1-\eta)\le1+4\eta$, and $(1+\eta)^3/(1-\eta)<2$. The material lower bound exceeds the resulting upper bound in (1) by at least
$$
 \frac1{196608}-2.01\eta-\eta d^2/3-d^4/175>0 .
$$
For example $1/196608>5/10^6$ and the final two terms in this last expression sum to less than $2/10^9$.

A concrete coordinate application needs a signed bound on the whole rectangle and the metric lower bound to keep the indicated ball inside it. For a qualifying-class exclusion $\tau$ must be a **necessary lower bound** on the reach of every proposed realization, for example one tenth of a certified lower bound for its own initial diameter. Taking one tenth of a diameter upper bound tests a stronger, chosen radius. In a family with boundary metric estimates in mixed coordinates the relative operator tolerance is computed in the $g$-orthonormal frame. The conclusion uses finite radius and finite relative error throughout. A sampled Gaussian extreme alone supplies neither the radius nor the exclusion.


## A common scale for every allowed free initial realization

The preceding exclusion can be applied with a necessary reach lower bound for the entire allowed class, even when the initial physical position is free. Let \(g\) be a fixed metric on a material two-sphere, let \(A_*>0\) be a certified lower bound for its total area, and fix \(0\leq\eta_0\leq2\cdot10^{-6}\). For a possible initial embedding \(F\), write \(h=F^*e\) and \(D=\operatorname{diam} F(S^2)\). Suppose
\[
 (1-\eta_0)g\preceq h\preceq(1+\eta_0)g,\qquad
 \operatorname{reach}F(S^2)\geq cD,\quad 0<c\leq\tfrac12 .
\]
Put
\[
 C_c=\pi\left(\frac1{12c}+\frac12+c-\frac23c^2\right).
\]
Then the whole class satisfies
\[
 D\geq \sqrt{\frac{(1-\eta_0)A_*}{C_c}},\qquad
 \operatorname{reach}F(S^2)\geq
 \tau_*:=c\sqrt{\frac{(1-\eta_0)A_*}{C_c}}.
\]
In the present requirement \(c=1/10\), the exact constant is \(C_c=107\pi/75\).

The scale estimate is a corollary of the already proved [whole-area and normal-tube diameter inequality](R938-a-terminal-diameter-forced-by-the-whole-area-and-the-two-ordered-normal-balls.md), equation (1), applied to the initial physical image with \(r=cD\):
\[
 2cD\,\operatorname{Area}_h+\frac{8\pi}{3}c^3D^3
 \leq \frac{\pi}{6}(D+2cD)^3.
\]
Subtract the curvature term and divide by \(2cD\) to obtain \(\operatorname{Area}_h\leq C_cD^2\). The negative term \(-2c^2/3\) must be retained: the old inequality integrates the complete two-sided tube of a sphere, including its Gauss--Bonnet term. The two relative eigenvalues of \(h\) are each at least \(1-\eta_0\), so \(\operatorname{Area}_h\geq(1-\eta_0)\operatorname{Area}_g\geq(1-\eta_0)A_*\). This proves the stated bounds. The old proof already handles the boundary radius by taking normal tubes of radii strictly below \(cD\); no new assertion of injectivity exactly at the reach is needed.

Consequently an entire \(g\)-ball of radius \(\tau_*/64\) with \(K_g\geq5/(4\tau_*^2)\), or the negative-curvature rectangle with the boundary-distance and metric hypotheses of the preceding theorem at this same radius, excludes every such initial realization. In a proposed motion with reach at every time at least \(cD\), this \(\tau_*\) is also a common necessary lower bound for every time slice. This is a conclusion about a fixed \(g\) and the whole allowed class; it does not use the diameter upper bound of a currently stored physical realization.

A finite cubature value is not \(A_*\). The area input must be proved for the same fixed material metric. One possible source is a collection of disjoint material disks in an actual reference realization \(X\) of \(g\). For each disk,
\[
 \left|\frac12\int_{\partial P}X\times dX\right|
   =\left|\int_P N\,dA_g\right|\leq\operatorname{Area}_g(P).
\]
Thus certified lower bounds on these vector-area norms can be summed without assuming any convexity. Boundary orientation and complete curved boundary integrals are required; vertex polygons alone do not supply these quantities. This gives an input that may be accumulated during a genuine whole-material interval calculation. No area lower bound or curvature window for the returned compact metric is asserted here.
