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
