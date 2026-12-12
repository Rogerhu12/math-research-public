# A growing prime-to-level norm character on an original small-line divisor

Let $p>7$ be prime, $X=X_{\rm ns}^+(p)$, and for primes $r\ne p$ let $Y_r$ be the normalized fibre product of $X$ and $X_0(r)$ over the $j$-line. Put $C_p^+=\mathbf Q(\zeta_p)^+$ and $e=(p-1)/2$. Use
$$u_r(\tau)=r^{12}\Delta(r\tau)/\Delta(\tau),\qquad q=e^{2\pi i\tau},\qquad \Delta(\tau)=q\prod_{n\ge1}(1-q^n)^{24}.$$
For a cyclic line $A\subset E[r]$ write $u_r(A)$ for its value. Define
$$ V_r(A)=u_r(A)^{r+1}/\prod_{A'}u_r(A'). $$
All choices of auxiliary prime in the theorem below are restricted to two and seven. The product runs over the $r+1$ lines. It is the constant $(-1)^{r-1}r^{12}$: it is a modular unit on $X(1)$, whose only cusp precludes a nonconstant modular unit, and the constant follows from the first Fourier terms of the $r+1$ values below.

**Theorem (proved).** There is an absolute $c>0$. Let $E/\mathbf Q$ have a rational normalizer-of-nonsplit-Cartan marking at $p$ and good supersingular reduction at $p$. There is some $r\in\{2,7\}$, a line $A\subset E[r]$, and a place $v|p$ of its field of definition $F_A=\mathbf Q(A)$, such that the actual degree-zero divisor
$$ Z_A=(r+1)P_A-\sum_{A'}P_{A'}\quad\text{on }Y_r $$
has image of order at least $c\sqrt{\log p}$ in the local norm quotient
$$ F_{A,v}^\times/N_{F_{A,v}C_p^+/F_{A,v}}((F_{A,v}C_p^+)^\times).       \tag{1} $$
Here $P_A$ is the original point with the chosen two markings, and the map to (1) is induced by evaluation at $u_r$. It is a good-prime Eisenstein Hecke character on degree-zero divisor classes. Its order divides $e$. No integrality away from $p$ or fullness assumption at $r$ is required. The same lower bound on the maximum of orders of Frobenius-orbit products, up to an absolute factor, holds for all supersingular elliptic curves over $\mathbf F_p$.

## 1. The stronger norm pairing

On $X_0(r)$ the divisor of $u_r$ equals $(r-1)(\infty-0)$. Since every cusp at the nonsplit-normalizer $p$-level has width $p$, each cusp acquires ramification index $p$ under the prime-to-$p$ level pullback from $X_0(r)$. Thus $D_r=\operatorname{div}_{Y_r}(u_r)/p$ is integral, rational, and supported on cusps. Every cusp residue field on $Y_r$ contains $C_p^+$, because it lies over a cusp of $X$. The $(p-1)/2$ cusps of $X$ are transitively permuted over $\mathbf Q$ and defined over $C_p^+$: A. Bajolet, Yu. Bilu, B. Matschke, *Computing integral points on $X_{\rm ns}^+(p)$*, (2020), [§6.1](https://arxiv.org/abs/1212.0665). These assertions give residue field $C_p^+$ for each individual geometric cusp's closed orbit.

For any number field $F$ put $C=FC_p^+$. On $F$-rational divisors of degree zero disjoint from the cusps, evaluate a function by taking norms at its closed points. For a principal one, Weil reciprocity gives
$$u_r(\operatorname{div}h)=h(D_r)^p\in N_{C/F}(C^\times)^p.$$
Indeed every cusp residue field over $F$ contains $C$ (the cyclotomic subfield is Galois). $h(D_r)$ is a product of norms from these fields with integer exponents. Moving supports off the cusps gives a homomorphism on the $F$-rational divisor class group, into $F^\times/N_{C/F}(C^\times)^p$. When the curve has an $F$-point its full group $\operatorname{Pic}^0(F)$ is represented by such divisors, using the exact divisor sequence or Riemann–Roch. This applies to $F=F_A$. Further quotient and localization give (1). At good Hecke primes $l\nmid rp$, the multiplicative norm/pullback of $u_r$ along the Hecke correspondence is a constant times $u_r^{l+1}$: this identity holds already on $X_0(r)$ since its two rational cusps are individually preserved with degree $l+1$, and prime-to-$p$ Hecke lifts each line isogeny uniquely with its $p$-marking. The constant cancels on degree-zero divisors.

At $p$, good reduction ensures inertia acts trivially on the $r$-lines. Let $\mathcal O$ be a Frobenius orbit of such lines. Its size is the residue degree $f$ of the corresponding factor of $F_A\otimes\mathbf Q_p$. this extension of $\mathbf Q_p$ is unramified. Its compositum with the real cyclotomic field at $p$ is a totally tamely ramified extension of degree $e$. On residue units the norm subgroup consists of exactly the $e$th powers. The inclusion follows by reducing the norm. Conversely take any lift of an $e$th root of the residue, use its $e$th power as a norm of a base-field element, and use that every principal unit is an $e$th power by Hensel. At $v$ our evaluation is $V_r(A)$ and is a unit since $E$ and its $r$-isogenous curves have good reduction. The order of its norm residue class is therefore precisely the multiplicative order in $\mathbf F_p^\times$ of
$$ \overline{V_r(A)}^{(p^f-1)/e}
       =\bigg(\prod_{A'\in\mathcal O}\overline{V_r(A')}\bigg)^2.      \tag{2} $$
The reduction agrees with the modular value of the reduced isogeny: both the modular discriminant and the pullback of an invariant differential under a prime-to-$p$ isogeny are units on a smooth model. Supersingular reduction for $p>3$ over $\mathbf F_p$ gives trace zero. Frobenius squares to $[-p]$. Thus $f\le2$ for every line. In particular the three binary lines have a fixed one.

## 2. Two auxiliary levels and the choice of 7

Let $B$ be the maximum order of the (unsquared) orbit products in (2) for $r=2,7$. On $X_0(2)$ use the parameter $t$ given by
$$j=256(1-t)^3/t^2,\qquad t=-2^{-8}(\eta(\tau)/\eta(2\tau))^{24}.$$
Indeed writing $w=-256t$, the divisor of $w$ is $0-\infty$ in cusp notation. The function $(w+256)^3/w^2$ has the same principal parts as $j$ at both cusps. At infinity use $w=q^{-1}-24+O(q)$. At zero use $w(-1/(2\tau))=2^{12}/w(\tau)$, giving $w(\tau)^2+48 w(\tau)+O(1)$ with vanishing $q^{-1}$ term. At infinity the constant term is $744$, proving the identity. Then $u_2=-16/t$, and $V_2=t^{-3}$. At the fixed binary line the nonzero residue $t_0\in\mathbf F_p^\times$ therefore has order at most $3B$. Let $\zeta$ be a complex root of unity of this order with reduction $t_0$ at a chosen place. Set
$$j_0=256(1-\zeta)^3/\zeta^2.$$
It is an algebraic integer, has absolute logarithmic height at most $\log2048$, and lies in a field of degree at most $3B$. Choose an elliptic curve of invariant $j_0$ over the algebraic closure and an identification of its geometric reduction with the given supersingular curve. Such reduction exists over some finite local extension because $j_0$ is integral there. All the 7-line modular values have well-defined reductions at that place and specialize to the values of the eight 7-lines, with their natural multiplicities even at $j_0=0,1728$.

Fix a complex uniformization of this lift, with $\tau$ in the standard fundamental domain and $y=\operatorname{Im}\tau\ge\sqrt3/2$. The canonical analytic line (the one with target parameter $7\tau$) has value $u_7(\infty)=7^{12}\Delta(7\tau)/\Delta(\tau)$. The other line values are $u_7(a)=\Delta((\tau+a)/7)/\Delta(\tau)$, $a\in\mathbf F_7$, as follows directly from the lattice-index change of invariant differential. We claim that $|V_7(\infty)|<1$ and $|V_7(\infty)V_7(a)|<1$ for every $a$. These bounds in fact hold for any fundamental-domain $\tau$.

For clarity, from the product and $|q|\le e^{-\pi\sqrt3}$ one has
$$0.89e^{-2\pi y}\le |\Delta(\tau)|\le1.12e^{-2\pi y}.$$
The first follows using $\sum |\log(1-|q|^n)|\le |q|/(1-|q|)^2$, the second using $\sum |q|^n\le |q|/(1-|q|)$. On the entire upper half-plane, weight-twelve modularity then gives
$$|\Delta(z)|\,\operatorname{Im}(z)^6\le 1.12(3/(\pi e_{\rm Euler}))^6<0.003,$$
by maximizing on a fundamental domain. Consequently
$$|u_7(\infty)|\le(1.12/.89)7^{12}e^{-12\pi y}<1,$$
and, using $y\ge\sqrt3/2$,
$$|u_7(\infty)u_7(a)|\le
  (1.12\cdot.003/.89^2)7^{18}y^{-6}e^{-10\pi y}<60<7^3.$$
Monotonicity on this range gives both numerical bounds by substitution. The product constant at 7 is $7^{12}$. Hence $V_7(\infty)=u_7(\infty)^8/7^{12}$ and the asserted strict inequalities follow. In particular no possible one- or two-line orbit product involving this canonical line is a root of unity at this complex place.

## 3. The degree and height bound

Use the geometric reduction of the canonical line, and pick its Frobenius orbit in the original supersingular curve. If it is fixed put $v_*=V_7(\infty)$. otherwise there is a compatible other lifted line $a$ so put $v_*=V_7(\infty)V_7(a)$. Section 2 gives $|v_*|<1$, hence $v_*^m-1\ne0$ for every positive integer $m$. Its residue is the associated orbit product, of order some $m\le B$.

Each selected line value is a residue of a rational modular function at a point of degree at most eight over $\mathbf Q(j_0)$, by the fixed finite morphism $X_0(7)\to X(1)$. Thus the pair of values and $j_0$ lie in a field of degree at most $64\cdot3B$. Their absolute heights are bounded by an absolute constant: for fixed rational functions $j,u_7$ on the fixed projective modular curve, $h(u_7(P))\ll h(j(P))+1$ globally. For example apply the projective height comparison for positive-degree divisors to $m(j)^*(\infty)-(u_7)^*(\infty)$ of positive degree for sufficiently large fixed $m$, or use an integral polynomial relation. The height bound for $j_0$ therefore suffices. It follows that $h(v_*^m-1)\ll B$. The number is nonzero and vanishes modulo a place over $p$. By the product formula its height is at least $\log p/(192B)$. This proves $B\gg\sqrt{\log p}$. Squaring reduces the order by at most two, proving the stated bound in (1).

## 4. Scope of the remaining global question

This gives an actual homomorphism on the original global divisor classes and an unbounded lower bound for its value. The finite-field part uses supersingularity, and applies to any supersingular elliptic curve over $\mathbf F_p$. The genuine global requirement comes from the existence of the rational nonsplit-Cartan marked divisors supplying these particular reductions. An unrestricted local component-group estimate cannot bound their orders: even at level $p$ alone the component group of $J_{\rm ns}^+(p)$ over the strict unramified base usually contains many factors of order $p-1$. See B. Edixhoven and P. Parent, *Regular models of modular curves in prime level over $\mathbf Z_p^{\rm ur}$* (2024), [arXiv:2211.01690, Proposition 3.13](https://arxiv.org/abs/2211.01690). A useful next inequality would have to concern the globally realized small-line augmentation (or its Hecke or CM restrictions), not all local points. The hypotheses here include good supersingular reduction at $p$.
