# Two single-switch curvature profiles give every common polar radius between two registered meridians

Two actual planar mirror meridians of a polar surface have the same physical arclength coordinate $s\in[0,L]$. Their positions, turning rates and end frames can be constructed before choosing the common radius $P(s)$. This order separates a genuine infeasible pair of spatial curves from an unsuccessful finite search over radial metrics. The result below both decides the continuous radial problem and constructs a radius. The required angular motion between the mirrors, a single isometric disk and its entire normal tube remain additional conditions.

## The attainable endpoint interval

Let $k_-\le k_+$ be bounded measurable real functions. Consider
$$
 P''=-kP,\qquad k_-\le k\le k_+,\qquad P(0)=0,\quad P'(0)=1,\quad P(s)>0\quad(0<s\le L).
$$
Derivatives can initially be understood almost everywhere. Fix the required terminal logarithmic slope $y=P'(L)/P(L)$. For this $y$ define two solutions of the initial-value equation:

- $F$ uses $k_+$ from $0$ to a switching point and $k_-$ thereafter.
- $G$ uses $k_-$ from $0$ to a switching point and $k_+$ thereafter.

For each solution separately choose the switching point so that the solution is positive and has terminal logarithmic slope $y$. Then the possible terminal radii are **exactly**
$$
                         F(L)\ \le P(L)\ \le G(L).                       \tag{1}
$$
In particular there is a simultaneous solution for specified $p>0,v$ if and only if the two switching profiles exist for $y=v/p$ and $p$ lies in (1). If the two bounds differ, an explicit solution is
$$
 P(s)=(1-\lambda)F(s)+\lambda G(s),\qquad
       \lambda=\frac{p-F(L)}{G(L)-F(L)},\qquad k=-P''/P.                \tag{2}
$$
If the bounds coincide use either extremal. The curvature of their convex combination is the corresponding positive, position-weighted average of the two curvatures. Formula (2) attains both terminal traces. Extending this test to a subannulus with prescribed initial $P_0>0,P'_0$ uses those common initial traces for every solution.

Here is the switching-point test, including possible conjugate points. Evolve first with $k_-$ alone. If it has a first positive zero at or before $L$, no candidate can stay positive through $L$. Otherwise write $y_-=P_-'(L)/P_-(L)$. If the $k_+$ solution stays positive through $L$, the allowable terminal logarithmic slopes are $[P_+'(L)/P_+(L),y_-]$. If it has a first positive zero at or before $L$, they are $(-\infty,y_-]$. Both families of one-switch profiles attain that same slope interval. To locate an extremal, increase the portion receiving $k_+$ from zero, keeping the high portion at the indicated end, and follow the positive branch until it reaches the requested slope. Start both trajectories afresh from the given initial data. Varying a cutoff on an interval on which $k_-=k_+$ gives the same trajectory.

For the proof compare any positive solutions $U,P$ with the same initial data. Their Wronskian obeys
$$
       W=UP'-U'P,\qquad W'=UP(k_U-k_P),\qquad (P/U)'=W/U^2 .           \tag{3}
$$
Increasing the curvature pointwise decreases the logarithmic slope up to the first zero. It can only advance the first positive zero; this follows by applying (3) up to that zero, or by the usual first-zero comparison. The solution and its first derivative at $L$ depend continuously on the cutoff by the integral initial-value equation and $L^1$ continuity of the switched coefficient. The family starts positive. At the first cutoff where positivity is lost there must be a zero at $L$: an interior first zero is simple and persists in the interior at nearby cutoffs. When that cutoff is approached from the positive side, the terminal value tends to zero and its derivative to a strictly negative value. The terminal logarithmic slope consequently tends to $-\infty$. This proves the slope test.

To prove (1), put $U=F$ in (3). $W$ vanishes at both ends since the terminal logarithmic slopes agree. It is nondecreasing before the switch and nonincreasing afterwards, hence nonnegative throughout. Since $P/F$ starts at one, $P(L)\ge F(L)$. With $U=G$ both monotonicities reverse. Conversely $P$ in (2) stays positive and satisfies $k_-P\le-P''\le k_+P$ by linearity. The inequalities and proof include signed curvature bands. They do not require a guessed polynomial clock or a grid of terminal dual weights.

## Actual mirror data and genuine collars

On a mirror of a rotational metric $ds^2+P^2du^2$ the mixed second form vanishes. If its signed meridian curvature from a real spatial curve is $n_i(s)>0$, then the circumferential curvature is $\ell_i=K/n_i$ wherever $n_i\ne0$, and $K=-P''/P$. Thus if both actual $n_i$ are in $(0,B]$, the pointwise requirements $0\le K$ and $0\le \ell_i\le B$ give exactly
$$
                      k_-=0,\qquad k_+=B\min(n_0,n_1).                 \tag{4}
$$
On a prescribed subinterval one can impose a stricter positive lower bound or a known curvature trace. On a region with signed mirror curvatures use the actual common interval for $K$, retaining the sign requirements of the design. In particular a positive-curvature latitude can only have one definiteness sign in one continuous orientation. Nonzero one-mirror turns of opposite signs forbid it. At zero meridian curvature one must enforce the actual limiting second-form data separately; the product relation at a single zero does not determine the other principal entry. At the pole the two meridians share one Cartesian two-jet, so $K(0)=n_0(0)n_1(0)$ is an additional endpoint condition. At a flat terminal shoulder the limiting ratios $K/n_i$ must equal the two measured circumferential curvatures.

Literal prescribed curvature collars can be included without any limiting argument. Propagate the initial traces across the left collar; propagate the desired $p,v$ backward across the right collar. Check positivity and bounds throughout both. Apply (1) on the remaining interval with those exact transferred boundary data. Matching $P,P'$ gives a global $C^1$ radius, and matching continuous $k$ at the joins gives $C^2$ there. An open hard collar representing a real spatial surface also has its own angular registration and second form. This scalar test pays its radius traces only.

There is a useful strict version for smooth geometries. Suppose $F(L)<p<G(L)$, and on some open interval the two extremal controls differ strictly with positive $P$, continuous bounds and positive gap. Then (2) has strict control slack on a compact subinterval. The actual curvature there can be varied by two small smooth functions with disjoint, nearby supports, with nonsingular differential of the map to $(P(L),P'(L))$. Indeed at a point $s$ the two-component column of that differential is $-P(s)\Psi(L,s)(0,1)^T$, where $\Psi$ is the transition matrix for $(P,P')$. For two nearby distinct points the columns are independent: the determinant-one matrix $\Psi(s_2,s_1)$ has upper-right entry $s_2-s_1+o(s_2-s_1)$. Integrating narrow positive test functions near those points preserves independence. Consequently sufficiently small changes of the endpoint values caused by smoothing internal switches or imposing short admissible end collars can be corrected exactly by these two amplitudes. The solution remains positive. Near a regular pole first choose a smooth even curvature profile with the required $K(0)$, strictly inside the admissible envelopes where needed. The normalized solution then has the smooth polar form $P(s)=s\,c(s^2),\ c(0)=1$. At a shared terminal simple zero with prescribed $\ell_i$, use a common local curvature profile having both limiting ratios and lying within its true interval. The existence of those local collar profiles is an explicit requirement. If only nonnegative $K$ was imposed but a strictly positive open interior is desired, small regularizations can be made there under the bounds whenever $k_+>0$; use the same retained two controls to restore the endpoints. At an equality extremal no strict smoothing or collar conclusion follows from (1) alone.

A finite implementation can enclose the two switching points and transfers directly, with interval propagation of the actual turn upper and lower envelopes and directed endpoint comparisons. The analytic statements above do not give this certificate for any earlier finite pair. For the [initial registered longer clock](../notes/2026-12-04-47335482004-the-old-pole-fails-a-single-rim-chord-and-a-longer-positive-clock-clears-both-registered-mirrors.md) the complete two curves must first attain their physical planar displacements and turning angles. Only then does (1) decide the common radial curvature range for those curves. Complete quarter-circle frame transport and the off-axis material metric still have to be checked on the resulting same metric.
