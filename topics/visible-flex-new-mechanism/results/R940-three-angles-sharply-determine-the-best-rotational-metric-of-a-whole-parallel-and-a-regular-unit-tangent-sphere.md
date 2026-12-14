# Three angles sharply determine the best rotational metric of a whole parallel

**Proved.** On two-mirror spheres, prescribe the orbits and use material arclength angle on each orbit. The optimum relative Gram error over smooth rotational targets is the supremum of one-dimensional latitude tests. At each latitude its exact optimal value is attained on a subset of at most **three** angles with a common diagonal target. Three can be necessary even on an actual smooth embedded sphere. If the target angular coefficient equals the true one, the analogous number is two and the optimum has a closed formula.

We give a sphere parametrization by unit tangent fields that makes the angular coefficient exact from the outset. Neither monotonicity of normal longitude nor a nonvertical normal is required. The optimization is over rotational targets in the chosen material chart. No new orientation or orbit search is implicit in the result.

## 1. Whole positions from tangents

Take $0<t<\pi$, $u$ of period $2\pi$. Use smooth $P(t)>0$, height $H(t)$, and $\pi$-periodic functions $\eta(t,u),\beta(t,u)$ odd in $u$. Set
$$
 e=(-\cos\beta\sin(u+\eta),\ \cos\beta\cos(u+\eta),\ \sin\beta),
 \qquad X=H e_z+P\mathcal I e,                                               \tag{1}
$$
where $\mathcal I$ is the angular primitive of mean zero. The first two components of $e$ are antiperiodic under the half turn and the last is odd. Thus the full primitive exists, with both vertical reflection laws, and $X_u=Pe$ exactly. It is enough to impose $|X_t\times e|>0$ on the cylinder for immersion there.

At either pole let $r$ denote distance in $t$ from that end. One sufficient germ is
$$
 P=p_0 r+O(r^3),\quad H=H_0+\tfrac12 h_0r^2+O(r^3),\quad
 \eta=O(r^2),\quad\beta=b_0 r\sin 2u+O(r^2),\qquad p_0>0 ,
$$
using smooth coefficients through the ends. Then
$$
 X_h=p_0r(\cos u,\sin u)+O(r^3),\qquad
 X_z=H_0+\tfrac12r^2(h_0-p_0 b_0\cos2u)+O(r^3).
$$
The remainders and their first two derivatives in polar Cartesian coordinates are bounded by constants times $r^3,r^2,r$. Indeed each such derivative costs at most one inverse power of $r$ by smoothness of the polar coefficients. These are regular $C^2$ poles, and the maximum absolute polar curvature is $(|h_0|+p_0|b_0|)/p_0^2$.

For example one can take $P/\sin t,H$ to be finite cosine sums in $t$, and use $\sin(2ju)$ with radial coefficients $\sin^2t$ times such sums in $\eta$, and $\sin^3t$ times such sums in $\beta$ except for $j=1$, where one uses $\sin t$. These give the indicated expansions. Another choice of unit tangent, regular even at vertical tangent directions, uses
$$
 e=\frac{(1-A^2-B^2)e_\theta-2A e_r+2B e_z}{1+A^2+B^2},\qquad
 e_r=(\cos u,\sin u,0),\quad e_\theta=(-\sin u,\cos u,0).
$$
Use the same parities and vanishing orders for $A,B$ as for $\eta,\beta$. The primitive and pole proof are unchanged, with $b_0$ twice the coefficient of $r\sin2u$ in $B$.

For the curvature of the physical map set
$$
 G=|X_t|^2,\quad h=X_t\cdot e,\quad R=\sqrt{G-h^2},\quad N=X_t\times e/R.
$$
In the basis $e,(X_t-he)/R$, the entries of $dN$ are
$$
 a=-N\cdot e_u/P,\qquad
 m=(-N\cdot e_t-ha)/R,\qquad
 n=(-N\cdot X_{tt}+2h\,N\cdot e_t+h^2a)/R^2.
$$
This follows by differentiating $N\cdot X_t=N\cdot X_u=0$. All radial derivatives of (1) are direct primitives, so no ODE for a fitted shape tensor is needed.

## 2. Exact minimax at one latitude

In the basis $\partial_t,P^{-1}\partial_u$, the actual Gram matrix and a diagonal rotational target are
$$
        S(u)=\begin{pmatrix}G(u)&h(u)\\h(u)&1\end{pmatrix},\qquad
        T=\operatorname{diag}(\lambda,\mu).
$$
A rotational target allowing a mixed term cannot improve the optimum. Reflect the target in $u=0$ and average, using the opposite signs of $h$ and the convex inequalities $(1-\epsilon)T\le S(u)\le(1+\epsilon)T$ for every $u$. This remains true globally.

For $0<\epsilon<1$ set
$$
   A=1-(1-\epsilon)\mu,\qquad B=(1+\epsilon)\mu-1.
$$
If some shear is nonzero both must be positive. The Schur complements show that feasibility is equivalent to finding a single $\mu$ for which
$$
 \max_u\frac{G(u)+h(u)^2/B}{1+\epsilon}
             \ \le\ \min_v\frac{G(v)-h(v)^2/A}{1-\epsilon}.            \tag{2}
$$
Every $\lambda$ between these bounds works. When $h$ vanishes identically one may simply take $\mu=1$. The left side of (2) is convex in $\mu$ and the right side concave. Equivalently put $z=(1+\epsilon)A/(2\epsilon)$, so $1-z=(1-\epsilon)B/(2\epsilon)$. Every ordered pair $u,v$ requires the interval condition
$$
  \frac{(1-\epsilon)^2h(u)^2}{1-z}
  +\frac{(1+\epsilon)^2h(v)^2}{z}
   \le 2\epsilon[(1+\epsilon)G(v)-(1-\epsilon)G(u)] .                    \tag{3}
$$
One $0<z<1$ must work for all pairs.

For a fixed tolerance each angular constraint on $(\lambda,\mu)$ is convex and closed. It is compact and separated from the coordinate axes by the diagonal entries of the inequalities. Thus failure is already failure on a finite list. Some three of them suffice: in a minimal infeasible list of at least four choose for each constraint a point satisfying all the others. Four chosen points in the plane have an affine dependence. Splitting the positive and negative weights after normalization gives intersecting convex hulls of two disjoint nonempty sublists. For each original constraint at least one entire sublist satisfies it. The common point would satisfy every constraint, a contradiction.

The optimum $\epsilon_*$ is less than one by compact positive definiteness and comparison with a sufficiently large scalar matrix. It is attained by compactness. If positive, take triples witnessing failure as $\epsilon$ increases to $\epsilon_*$ from below, repeating angles if necessary. A convergent subsequence gives a triple with optimum $\epsilon_*$: a strictly better target would work on the approximating triples with a slightly enlarged tolerance by continuity. The zero case is immediate.

When $\mu=1$ is prescribed, put $D=G(u)-G(v)-h(u)^2+h(v)^2$, $C=G(u)+G(v)$, $F=h(u)^2+h(v)^2$. The optimum is simply
$$
                    \max_{u,v}\frac{D+\sqrt{D^2+4CF}}{2C}.              \tag{4}
$$
In fact (2) becomes $C\epsilon^2-D\epsilon-F\ge0$ for each ordered pair. The formula also covers a vanishing optimum.

## 3. The full sphere target

The infimum over smooth rotational targets on the closed sphere equals the supremum of the latitude optima. To see the upper bound fix a larger tolerance below one. At every interior latitude choose a constant pair $(\lambda,\mu)$ giving strict feasibility in a neighborhood. In a sufficiently small polar neighborhood the fixed smooth metric $p_0^2(dt^2+\sin^2t\,du^2)$ works strictly by the expansions in Section 1. A smooth radial partition of unity, constant at either pole, combines a finite subcover by convexity. In the cylinder the components used in this argument are $\lambda\,dt^2+\mu P^2du^2$. When requiring $\mu=1$ throughout, take $p_0^2dt^2+P^2du^2$ on the end neighborhoods, assuming the standard smooth odd polar germs of $P$ as in the finite family above. A uniform tolerance below one exists by compactness with any smooth reference and a sufficiently large scaling for the unrestricted optimization. For the restricted formula (4) the same conclusion follows by taking $\lambda$ large in (2) as $\epsilon$ tends to one: $G-h^2$ has positive minimum and $G,h$ are bounded. This proves the asserted infima. No smoothness of an exactly minimizing pair is being assumed.

## 4. Three angles can be necessary

Here are data on one latitude with optimum $\epsilon=1/10$. Take three angles with the following values for $(G,h)$:
$$
 (1.1,0),\qquad (1.036,.08),\qquad (.925,.05).                            \tag{5}
$$
The pair $\lambda=\mu=1$ works. The first two lower bounds for $\lambda$ and the third upper bound in (2) are active, with derivatives in $\mu$ respectively $0,-.64,-.25$. The first and third forbid $\mu>1$. Convexity of the second lower bound minus the third upper bound forbids $\mu<1$. Thus the feasible point is unique and strict improvement impossible. Each pair alone can improve: for the first two raise $\lambda$ slightly, for the first and third decrease $\mu$ slightly and choose strictly between the bounds, for the second and third increase $\mu$ slightly and do the same. All remaining inequalities for the pair were strict.

To obtain a smooth embedded sphere with no two-angle witness for this latitude, keep the values $(1,0)$ on the rest of it except for disjoint smooth excursions along the three straight segments from $(1,0)$ to the data in (5), and their required reflections. All intermediate points except the tips satisfy both inequalities strictly at the identity. Thus any two angles with at most one active type can be made strict by a small change, and the other pairs were just treated. Convexity gives feasibility on the entire latitude.

Here are realization details. In $(0,\pi/2)$ use three disjoint intervals of length $.50$, setting the excursions to zero near their ends. Each can have scalar bump height one with derivative bounded by $6$: smooth a trapezoid with ramps of length $.20$ and a plateau of length $.06$ by a sufficiently short nonnegative mollifier. Extend $G$ evenly, $h$ oddly, both with period $\pi$. Then $|h'|\le.48$, and $z=-\sqrt{G-h^2-(h')^2}$ is smooth and strictly negative. At $t=\pi/2$ on a unit sphere require
$$
                  X_t=h e_\theta-h'e_r+z e_z .
$$
This has exactly the desired $(G,h)$. Its angular derivative is $-(h''+h)e_r+z'e_z$. In (1) take $P=\sin t$, and set $\eta=(h''+h)f(t)$, $\beta=z'f(t)$, $H=\cos t+(1+\langle z\rangle)f(t)$, where $f$ is smooth with support near $\pi/2$, zero there with derivative one. The angular derivative and the mean of $X_t$ agree with those prescribed, proving the equality.

For clarity on embeddedness, take $f$ with $-\tau\le f'\le1$ for any sufficiently small fixed $\tau>0$, and with support of arbitrarily small width. Such an $f$ is the integral of a short even positive bump equal to one centrally with two wider negative side bumps of equal combined mass, scaled together about $\pi/2$. In the support the map is uniformly close to the standard unit sphere as the width tends to zero. Its angular derivative there tends uniformly to $e_\theta$, and its radial derivative differs by $o(1)$ from
$$
             -e_z+f'(h e_\theta-h'e_r+(z+1)e_z).
$$
These estimates follow by differentiating (1) once and using $f=o(1)$ with bounded $f'$. Since $z<0$ uniformly, the vertical component of this derivative stays strictly negative for small $\tau$. Thus the radial projection of the map to the unit sphere is a local diffeomorphism everywhere with positive orientation. It is a diffeomorphism by compactness and simple connectivity, proving embeddedness. This sharpness example concerns the target test at its indicated latitude. It does not assert a large-amplitude motion.
