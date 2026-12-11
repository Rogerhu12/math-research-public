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
