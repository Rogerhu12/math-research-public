# An analytic clock through all five waists with both curvature bounds and exact jet interpolation

**Proved.** On the [adjusted five-waist data](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md) one can impose a strictly affine first turn harmonic throughout, interpolate all five actual positions of the waist, and make the time dependence real analytic. The other seven harmonics have unconstrained analytic coordinates with an explicit derivative and a residual bound. The construction keeps the same eight angular frequencies and constant arclength speed. It permits interpolation of arbitrary finite time jets compatible with the prescribed harmonic and symmetry. It preserves the two signed transverse curvature constraints as well as the planar curvature and positive turning conditions at every longitude and time.

The direct interpolation of the turn coefficients fails for these data. Use $x=1-2t$, $r=B_1/A_1$, and let $S w$ multiply component $i$ by $(-1)^i$, counting from one. Assign $A,B,M,SB,SA$ to $1,r,0,-r,-1$ respectively. This changes the times of the two intermediate positions. For their degree-four Lagrange polynomial $\widehat w$ at $x=1/2$, the value of $q$ at $\phi=0$ lies in $(-.5230,-.5229)$. This follows by rational substitution of the five integer rows with their common divisor into
$$
 1+\sum_{\xi\in\{1,r,0,-r,-1\}}\left(\sum_{i=1}^8 w_i(\xi)\right)
 \prod_{\zeta\ne\xi}\frac{1/2-\zeta}{\xi-\zeta}.
$$
The first harmonic is exactly $A_1x$ in this failed interpolation.

## A fixed rational polytope

Keep $w_1=A_1 x$ and write $v=(w_2,\ldots,w_8)$. Take every degree-ten Bernstein coefficient on each of the 32 equal intervals of $u=(1+\cos2\phi)/2$ of the four polynomials
$$
 q-.08,\quad C-Rq-.02,\quad q+RCK_*-.004,\quad q-RCK_*-.004.
$$
Denote the $4\cdot32\cdot11=1408$ affine entries, retaining repetitions, by $s(x,v)=b+dx+Lv$. All five assigned vectors give strictly positive entries. Indeed the adaptive proof in the linked calculation ends at depth at most five, and further bisection takes convex combinations. The quarter shift acts on this list by reflection of the intervals and reversal within each interval. The same positivity holds on the linear segments connecting the five vectors in the new clock, proving nonemptiness of every open section $P_x=\{v:s(x,v)>0\}$. All sections are bounded since $q$ is positive and has mean one, giving $|w_i|\le2$ by Fourier inversion. The coefficient construction is sufficient for the inequalities and need not include every curve obeying pointwise tests.

## A chart with quantitative recovery

Fix $\mu>0$ and use
$$
 \Psi_x(v)=\tfrac12|v|^2-\mu\sum_\alpha\log s_\alpha(x,v),\qquad
 y=\nabla_v\Psi_x(v)=v-\mu L^T s^{-1}
$$
with componentwise reciprocal. For each $x$ this gives a bijection from $P_x$ to all of $\mathbb R^7$. In fact $\Psi_x-y\cdot v$ blows up at the boundary of the bounded section and has Hessian
$$
 H=I+\mu L^T\operatorname{diag}(s^{-2})L\succeq I.
$$
The inverse $V(x,y)$ is jointly real analytic by the implicit function theorem, also in neighborhoods of the two endpoints. Its derivative for an arbitrary perturbation of the input clock and the seven free coordinates is
$$
 \delta v=H^{-1}\left(\delta y-\mu L^T\operatorname{diag}(s^{-2})\,d\,\delta x\right).
$$
A feasible trial $\tilde v$ gives the a posteriori estimate
$$
 |\tilde v-V(x,y)|\le |\nabla_v\Psi_x(\tilde v)-y|,
$$
by integrating the Hessian on the segment and taking the scalar product with the difference. At fixed $x$ the inverse is therefore 1-Lipschitz in the free input. For the Euclidean projection $p$ of $y$ onto the **closed** section we have
$$
 |V(x,y)-p|^2\le 1408\,\mu.
$$
Indeed $(y-p)\cdot(V-p)\le0$ by the projection property and $(V-y)\cdot(V-p)=\mu\sum_\alpha (1-s_\alpha(x,p)/s_\alpha(x,V))$. These estimates also distinguish the numerical accuracy of the inverse from the physical metric error on the disk.

## One analytic path and its free variations

At the five assigned vectors compute $y_i=\nabla_v\Psi_{x_i}(v_i)$. Interpolate the $y_i$ by one polynomial $Y$ of degree at most four and put $v(x)=V(x,Y(x))$. The coefficient permutation above and the orthogonality of the sign matrix give equivariance of the gradient and its inverse. Uniqueness of interpolation gives $w(-x)=S w(x)$ and $M$ at zero. Every time lies in the open polytope, even though the polynomial in the new coordinates is not constrained between its node values. For rational $\mu$ the input polynomial has rational coefficients.

To assign finitely many derivatives at the nodes, differentiate the forward gradient on the desired jets and use ordinary Hermite interpolation of the resulting data. The free-coordinate derivatives can be arbitrarily large but finite. Equivariance is required at the central jet and across each reflected pair. Inverse composition recovers all the given jets by the chain rule. Further symmetric polynomial multiples vanishing to the required orders at the nodes are arbitrary. This has a useful completeness property. Given a continuous path strictly in these sections with the five values, approximate its continuous gradient image uniformly by polynomials, correct the five small value errors by the fixed Lagrange cardinals and symmetrize. The uniform error still tends to zero. The inverse estimate yields uniform approximation by paths satisfying the same five exact data and all the strict inequalities. The same argument works in $C^j$ for a $C^j$ path with prescribed derivatives through order $j$, using polynomial approximation of its highest derivative, successive integration, and the fixed Hermite cardinals. The inverse has bounded derivatives on compact neighborhoods of the limiting graph.

Use this clock in the prescribed-metric continuation of the linked proof. Uniform analyticity in the angular variable holds by compactness and the fixed harmonic count. The resulting exact collar is now also analytic in time, by the same uniform series recursion on small complex time neighborhoods. At the middle and both ends it retains the old Cauchy data. The strict initial diameter, reach and terminal marked inequalities on a sufficiently thin fixed collar follow as before. For a late interior witness choose a time close enough to the end to retain the marked margin. Since $|w_1|$ differs from its initial value, the plane curves are incongruent, giving positive unmarked displacement upon shrinking the width once. This argument gives no particular late time from the former piecewise linear clock.

The very same chart can be used before reconstructing the physical caps. It leaves the optimized harmonic derivatives at a central branch available to a full-cap solver. The curvature guarantee for the chart applies at the waist. Full metric control, immersion, and tube estimates on the rest of a closed motion are additional tasks.
