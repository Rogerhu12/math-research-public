# The full distribution of normalized area on a torus constrains every material registration

Let $m$ be normalized physical area and $d$ the area of the unit-area flat representative of its conformal class. In any common reference measure write $u=\sqrt m$, $v=\sqrt d$. For $t\ge0$ put
$$ J(t)=\int(u-tv)_+^2=\int(\sqrt{dm/dd}-t)_+^2\,dd. $$
This is invariant under all material diffeomorphisms, including changes of marking and orientation. The right second derivative is $2d\{\sqrt{dm/dd}>t\}$, and the left second derivative includes the level set at $t$. Hence the entire curve determines the probability distribution of the density ratio under $d$. In particular, $J'(0)=-2\int\sqrt{md}$ for positive metrics. Coincidence of the full curves is a necessary condition for a common metric.

Take two actual metrics within relative $\varepsilon$ of one common metric after any registrations. Define $K=(1+\varepsilon)/(1-\varepsilon)$,
$$ a=\sqrt{2-4\sqrt K/(1+K)},\qquad h=\sqrt{2-4K/(1+K^2)}. $$
In the common chart the [harmonic representative estimate](R940-the-affinity-of-intrinsic-and-canonical-flat-area-is-an-unmarked-quantitative-obstruction-for-every-torus-movie.md) gives $\|u_1-u_2\|_2\le a$ and $\|v_1-v_2\|_2\le a+h$. The positive-part map is a contraction. Thus
$$ |\sqrt{J_1(t)}-\sqrt{J_2(t)}|\le a+t(a+h). $$
Both square roots are at most one. The complete normalized tail discrepancy satisfies
$$ D=\sup_{t\ge0}\frac{|J_1(t)-J_2(t)|}{(1+t)^2}
\le\sup_{t\ge0}\frac{2[a+t(a+h)]}{(1+t)^2}. $$
If $h\ge a>0$ this upper bound is $(a+h)^2/(2h)$, with maximum at $(h-a)/(h+a)$. At one part per million $D<2.250001\times10^{-6}$. For a closed trial representative of energy $E$ with true harmonic energy bounded below by $e>0$, one also has $|\sqrt{J(t)}-\sqrt{J_{\rm trial}(t)}|\le t\sqrt{2-2\sqrt{e/E}}$ for the same metric.

On a finite quadrature, sort the thresholds $u/v$ for both fields and accumulate the three upper tail moments of $u^2,uv,v^2$. Between consecutive thresholds the signed difference is $A-2Bt+Ct^2$. The maximum absolute normalized difference is attained at a threshold or at $t=(A+B)/(B+C)$ in its interval when the denominator is nonzero. This computes the maximum over the continuous threshold variable for the specified quadrature. Directed estimates in the two material coordinates remain necessary for a continuum obstruction.

For arbitrary physical variations of the tangent matrix $T$, let $G=TT^\top$, $J_0=\sqrt{\det G}$, $C=J_0G^{-1}$ and $e_0=w^\top Cw$ for a true harmonic form $w$. Write angular brackets for averaging over the unit material torus, $E=\langle e_0\rangle$, $u=\sqrt{J_0/\langle J_0\rangle}$ and $v=\sqrt{e_0/E}$. For a real linear combination $\sum_i c_i J(t_i)$ put
$$p=u\sum_i c_i(u-t_i v)_+,\quad q=-v\sum_i c_i t_i(u-t_i v)_+,\quad
\alpha=p-\langle p\rangle u^2,\quad \gamma=q/e_0-\langle q\rangle/E.$$
Solve one zero-mean periodic equation $-\operatorname{div}(C\nabla z)=-\operatorname{div}(2\gamma Cw)$ and set $S=\gamma w\otimes w-\operatorname{sym}(\nabla z\otimes w)$. Differentiating harmonicity removes the harmonic representative variation and gives the material loads $\alpha\,\delta\log J_0+ S:\delta C$. This derivative exists even on threshold level sets because the squared positive part is continuously differentiable. At several maximizing thresholds the one-sided maximum derivative must price the active alternatives. [Tail calculation and physical adjoint](../scripts/r940_differentiate_the_entire_unmarked_flat_area_distribution_of_a_torus_and_eliminate_all_density_thresholds.py).

## All Lipschitz distribution tests at once

Give $z=m/(m+d)$ the probability distribution $\nu$ induced by $(m+d)/2$. This law recovers the full distribution above since $dm/dd=z/(1-z)$ and the canonical flat probability equals $2(1-z)$ times the mixture probability. Its first Wasserstein distance compares all unit Lipschitz tests on the fixed unit interval. For the same $a,h$ and arbitrary registrations as above,
$$ W_1(\nu_1,\nu_2)\le \sqrt{\tfrac12[a^2+(a+h)^2]}. $$
At one part per million this is less than $2.236069\times10^{-6}$. To see the constant, subtract $f(1/2)$ from a unit Lipschitz test $f$. In polar coordinates for $(u,v)$ the integrand is $F=\tfrac12(u^2+v^2)f(u^2/(u^2+v^2))$. At differentiability points its gradient length is at most $\sqrt{u^2+v^2}/2$, because $|f(z)|\le|z-1/2|$ and $(z-1/2)^2+z(1-z)=1/4$. The same bound along segments follows by smooth Lipschitz approximation. Integrate along the straight segment of the nonnegative two-component square-root fields: its $L^2$ norm is at most $\sqrt2$. The previous two square-root estimates and the one-dimensional transport duality give the displayed result.

On finite positive quadratures $W_1$ is the exact integral of the absolute difference of the cumulative distributions. Sorting their combined atoms computes it by a single scan. A maximizing potential is continuous and linear between consecutive atoms, with slope minus the sign of that difference. Extending constantly and averaging it on $[-\delta,\delta]$ gives a single continuously differentiable test whose dual objective is within $2\delta$ of the finite optimum. Its gradient remains bounded by one. For its physical variation, the two coefficients multiplying $\delta\log m$ and $\delta\log d$ are $\tfrac12 m[f+(1-z)f']$ and $\tfrac12 d[f-zf']$. Substitution for $p,q$ in the previous adjoint gives all world directions with one periodic solve. The true discrete transport distance can be recomputed after every proposed step. [Transport and physical adjoint](../scripts/r940_price_the_full_wasserstein_distance_of_balanced_area_laws_and_its_shape_gradient_on_closed_tori.py).

### One free canonical area law for the whole movie

Let $\nu_t$ be the law of $z=m/(m+d)$ under $(m+d)/2$. Its mean is exactly $1/2$. A common metric has a single such law. Write $Q_t$ for the nondecreasing quantile on $(0,1)$. The distance between two laws is $\int_0^1|Q_t-Q_s|$. Thus a necessary invariant radius, allowing any common law, is
$$
R=\inf_{0\le Q\le1,\ Q\ {\rm nondecreasing},\ \int Q=1/2}\ \sup_t\int_0^1|Q_t-Q|.
$$
Fix $N$ and take the average $q_{tj}$ of each $Q_t$ on each of the $N$ intervals of mass $1/N$. Minimize $\sup_t N^{-1}\sum_j|q_{tj}-c_j|$ over the ordered $c_j\in[0,1]$ of mean $1/2$. Write $L_N$ for the minimum. Conditional averaging on this fixed partition contracts $L^1$ and preserves the mean and order, hence $L_N\le R$. Taking its fitted step function as the whole quantile gives an upper bound $U_N$ by direct integration against the original $Q_t$. For each interval the integral of $|Q_t-q_{tj}|$ is at most the length times half its oscillation (the mean absolute deviation of a bounded real random variable is at most half its range). Summing telescopes the oscillations by monotonicity. Consequently
$$
L_N\le R\le U_N\le L_N+1/(2N).
$$
The inequalities hold for arbitrary collections of phases. With finitely many phases and finite quadrature, the compressed problem is a finite linear program. Its lower value and the directly measured upper value then describe that discrete collection. If preferred, subdividing at all true quantile breaks gives equality for finite atomic laws; the common intervals there have their own mass weights.

This optimization really releases the one-dimensional invariant. For values $0<c_j<1$ of weights $w_j$, partition a flat unit-area torus into strips of flat masses $2(1-c_j)w_j$. On strip $j$ multiply its flat metric by $c_j/(1-c_j)$. The physical-area measure there has mass $2c_jw_j$, so the distribution is exactly $\sum w_j\delta_{c_j}$. Smooth positive strip transitions and a common constant area renormalization approximate it in $W_1$ with unchanged marked conformal class. Endpoint values follow by contraction towards $1/2$. These comparison metrics concern the area law alone. The physical calculation continues to compare all three material coefficients with its own fixed tensor.

The next local physical space has $6\cdot7$ periodic cardinal cubics in each of three world-coordinate coefficient columns. Multiplication by a product of $C^2$ cutoffs makes the field vanish exactly at all the terminal witness labels. The multiplier is blended with one by $t^6$ before the terminal time. The initial control is zero. Both signed endpoint lower bounds and the initial diameter therefore persist for this particular additive modification. If the largest terminal control norm is $b$, the nonnegative spline weights sum to one before the multiplier and the new unmarked Hausdorff separation is at least its previous lower bound minus $b$. All curvature and ordinary-ball bounds must be evaluated on the changed positions and jets. The shape solve uses rows for both metric extrema, both periods, and either a threshold-square or a Kantorovich test. The latter can now use the single fitted law above throughout time.
