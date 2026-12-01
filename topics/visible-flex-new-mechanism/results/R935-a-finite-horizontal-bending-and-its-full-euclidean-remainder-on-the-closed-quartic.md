# A finite horizontal bending on the closed quartic, with the full Euclidean remainder

The [horizontal-bearing equation](R935-a-linear-horizontal-bearing-equation-and-the-cubic-over-all-meridian-widths.md) has the explicit whole-sphere solution $(Y_t,H_t)$ described there. Here it is used as a spatial family, alongside the actual finite Cartesian corrections from both width-selected profiles. The true isolated ground enters the identities in this proof. The binary meridian and its retained polynomial enter the actual spatial implementation.

## The discrepancy of a finite ground approximation

Let $\rho=\sqrt S R$, $a=S^{(m+1)/2}A$, $v=m-1/m$, $g=-v a/\rho$ and $c=-(\rho a'+(m^2-1)\rho'a)/m^2$. The formulas for $Y_t$ and $H_t$ use these same functions when $A$ is a retained polynomial. For all such $A$ with positive bearing clock they still give $|Y_p|=\rho$ and $H_p=-Y_z\cdot Y_p$ exactly. Write
$$
 B(z,p)=2H_z+|Y_z|^2-\rho'^2 .
$$
Consequently the Euclidean body $Z_t=(\ell Y_t,z+\ell^2 H_t)$ has signed metric difference
$$
 dZ_t^\top dZ_t-g_\ell=\ell^4dH_t\otimes dH_t+\ell^2 B(z,p)\,dz^2 .
$$
At the meridian $p=0$, $B(z,0)=2t(c'+\rho'a')$. In general $\partial_p B=-2Y_{zz}\cdot Y_p$ since $H_p=-Y_z\cdot Y_p$; hence the formula measures the exact remaining nonclosure at every real label. The undeformed quartic and exact ground give $B=0$ by the linear inverse-bearing equation. The finite code evaluates all three metric components from the actual spatial derivatives and separately compares them to the rank-one term. At the poles the angular parameter is replaced by the tangent coordinates of the material sphere.

## A positive inverse clock and complete polar jets

The combined field uses the physical load coefficient $h$ in the existing basis, so the time appearing in the formulas above is $t=h/\ell$. This keeps its first derivative equal to the actual stored first spatial mode. If $J$ is a bound on $m|g(z)|$ on the closed meridian, $|h|J/\ell<1$ gives a differentiable inverse at every bearing. For a time-polynomial load, a Bernstein coefficient enclosure on the entire load interval supplies a common bound. The radial factor can be enclosed without taking polar derivatives by
$$
 m^2g^2=\frac{(m^2-1)^2S^m A^2}{b+(1-b)z^2}.
$$
The polynomial, coefficient lists and width in this check are those of the actual selected body. An inadmissible coefficient interval is recorded together with the load and margin.

In material tangent coordinates put $w=\zeta e^{i\delta}$, $G=g/S^{m/2}$, $C=c/S^{m/2}$, and let a prime denote differentiation with respect to $z$. The single scalar residual $F=\delta+tG\operatorname{Im}(w^m)$ has $F_\delta=1+mtG\operatorname{Re}(w^m)>0$. Initial bisection gives the root. At the fixed root value first solve $F_\delta\delta_i+F_i=0$. Inserting both first derivatives and setting the second derivatives temporarily to zero in the same two-jet expression gives the residual for each second derivative; dividing by $-F_\delta$ yields its value. The full material two-jet of $\partial_t\delta=-G\operatorname{Im}(w^m)/F_\delta$ then gives the differentiated Cartesian, normal and curvature rows with respect to physical load without numerical differentiation of the inverse.

The 52 bisections approximate the uniquely specified real root. The derivative outputs evaluate the implicit derivative formulas at that approximation. To transfer them to the exact root, if $F_\delta\ge\mu>0$ and the computed value $\widetilde\delta$ has $|F(\widetilde\delta)|\le r$, the mean value theorem gives $|\widetilde\delta-\delta|\le r/\mu$. For example the first two derivatives as functions of a trial root $v$ are $G_i(v)=-F_i(v)/F_\delta(v)$ and $G_{ij}(v)=-[F_{ij}(v)+F_{i\delta}(v)G_j(v)+F_{j\delta}(v)G_i(v)+F_{\delta\delta}(v)G_i(v)G_j(v)]/F_\delta(v)$. A bound for $|\partial_vG_i|$ or $|\partial_vG_{ij}|$ on the enclosing root interval, multiplied by $r/\mu$, controls the corresponding substitution error. The same mean-value bound applies after composition with the Cartesian two-jet formula, with independent outward rounding for any machine evaluation. The finite spatial rows report the residual and observed jets; a bound on the root residual alone does not certify the whole spatial two-jet error. The directed endpoint procedure instead encloses the exact root in every evaluated interval for its position and diameter calculations.

The horizontal position uses $R w$ and the pair of powers $w^{m+1},S\bar w^{m-1}$. The vertical position uses $C\operatorname{Re}w^m$ and $GC(\operatorname{Re}w^{2m}-S^m)$. Its only radial primitive is that of $S^{m-1}[-(m+1)zA+SA']^2$. The source constructs one polynomial primitive and differentiates that identical polynomial for both radial derivatives. The rigorous endpoint evaluator uses its supplied coefficients as exact binary rationals, so a floating conversion of that primitive is charged by comparison in the physical metric.

The finite family permits both the full nonlinear departure $Z_{h/\ell}-X_\ell-hV_\ell$ and the departure with its own quadratic load term removed. For the latter, at $h=0$ put $d_1=-G\operatorname{Im}\zeta^m$ and $d_2=-mGd_1\operatorname{Re}\zeta^m$, so $\delta=td_1+t^2d_2+O(t^3)$. Its coefficient of $t^2$ in $Y$ equals
$$
 R\zeta(i d_2-d_1^2/2)+\tfrac12 imRG\,d_1(\zeta^{m+1}+S\bar\zeta^{m-1}),
$$
and the coefficient in $H$ equals $-mC d_1\operatorname{Im}\zeta^m-\tfrac12\int_0^z(a')^2+\tfrac14mGC(\operatorname{Re}\zeta^{2m}-S^m)$. After the physical load rescaling the first expression is divided by $\ell$ while the second keeps its coefficient. Removing this field once allows the previously retained Euclidean $W_2$ to continue as the actual quadratic coefficient rather than counting the auxiliary field twice. Any further spatial power controls change the measured Gram residual and the normal-ball inequalities. Both actual signs on the twofold tensor and the threefold tensor use independent spatial controls. The two-handed material discrepancy uses the actual nonlinear end positions, and the reach threshold on both legs uses the actual first endpoint's diameter.
