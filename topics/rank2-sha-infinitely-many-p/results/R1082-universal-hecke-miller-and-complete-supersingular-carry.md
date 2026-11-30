# The complete Hecke–Miller correspondence and the supersingular principal parts of its first carry

**已证明。** 在原固定 $X_0(32)$ 的乘法 Hecke 对应中，全部循环 $p^2$ 同源及非循环 $E[p]$ 项同属一个有理二变量函数的除子公式。其第一个规范微分在每个超奇异圆盘的所有极项均由标记约化质量决定，最高极系数是该质量的单位倍。保留原整函数后，各有限精度在实际对应的像上仍可逐位恢复。

Use the same $X=X_0(32)$, origin $O=\infty$, inert supersingular CM subray of study primes $p>7$, original signed divisor $D=\operatorname{div}F$ and normalized $F(O)=1$. At the study prime let $W=W(k)$ with $k=\mathbf F_{p^2}$, and write $\sigma$ for the nontrivial unramified coefficient automorphism. The marks of $D$ are defined over $W[1/p]$ and reduce to supersingular marked elliptic curves. Write $n_x$ for their actual signed multiplicities, including the two $2$-orientations and every $137$ weight. The original Frobenius sign gives $F^\sigma=F^{-1}$. For an effective finite correspondence $H$ on $X$, write $\mathcal T_Hf=\operatorname{Nm}_{\pi_1}(\pi_2^*f)$, with its actual geometric multiplicities. Denote the usual two Hecke correspondences by $H_p,H_{p^2}$ and their function operators by $\mathcal T_p,\mathcal T_{p^2}$. The integral curve norm for the elliptic-group map $[-p]$ is denoted by $\mathcal N$. Function and correspondence identities are in the generic function field unless a reduction is indicated.

### One rational function on the entire pair of modular curves

Let $d=p^2+p+1$. The divisor $H_{p^2}$ on $X\times X$ has both degrees $d$. It parametrizes the $p^2+p$ cyclic subgroups of order $p^2$ and the single full $E[p]$ subgroup. The latter gives the identity on the coarse marked curve. The composite $H_p\circ H_p$ counts the return to the initial curve $p+1$ times. Consequently
$$
 \mathcal T_{p^2}f=\mathcal T_p(\mathcal T_p f)/f^p .
$$
This also fixes the degree and the normalization on constants. Both correspondences are symmetric since the level $32$ is prime to $p$ and its cyclic subgroup is unchanged by scalar multiplication prime to $32$.

On the elliptic Jacobian $X$ the action of $H_{p^2}$ is $a_{p^2}=a_p^2-p=-p$. Consider
$$
 \mathcal D=H_{p^2}-\Gamma_{[-p]}-(d-1)(X\times[O])-(d-p^2)([O]\times X).
$$
It has degree zero on each fiber in both directions. Its classifying homomorphism $X\to\operatorname{Pic}^0X$ is zero, since its two graph terms induce the same map $[-p]$. On $[O]\times X$ its line bundle is trivial: all $d$ terms of $H_{p^2}$ at $\infty$ give $\infty$. On $X\times[O]$ the only additional difference has divisor class $p^2[O]-\sum_{T\in X[p]}[T]$, of degree and Abel–Jacobi sum zero. The see-saw principle therefore makes $\mathcal D$ principal. Equivalently its fiberwise line bundles in the second variable are constant and trivial, so it is pulled back from the first variable, where the other axis trivializes it. Descent holds over $\mathbf Q$, by the rational axes or Hilbert 90. Choose $M_p\in\mathbf Q(X\times X)^\times$ with this divisor. Its residual multiplicative constant cancels in all degree-zero evaluations.

For a degree-zero principal divisor away from the axes, the product $M_p(D,y)$, with residue-field norms on closed points and tangential normalization at coincident exceptional fibers as necessary, has divisor $(H_{p^2})_*D-[-p]_*D$. In particular
$$
   \mathcal T_{p^2}F/(\mathcal N F)=\text{constant}\cdot M_p(D,\,\cdot\,).
$$
This is an identity of functions. The group map $[-p]$ and the full Hecke graph are individually retained. Scalar normalization at the cusp, wherever used below, is literal for $F$ and the Hecke operator, and the finite flat norm $\mathcal N$ is the field norm itself.

### A canonical differential of the first carry

At the generic point of the special fiber all functions considered here are units. The sign relation $F^\sigma=F^{-1}$ makes its vertical valuation zero. Write bars on rational functions for reduction in $k(X)$. The two components of $H_p$ in characteristic $p$ are the graph of relative Frobenius and its transpose. On the separable source component pullback of $\bar f$ is $(\bar f^\sigma)^p$. The norm on the purely inseparable component with the other projection the identity is $\bar f^\sigma$. Thus
$$
 \overline{\mathcal T_p f}=(\bar f^\sigma)^{p+1},\qquad
 \mathcal T_p(1+pb)\equiv1+p(\bar b^\sigma)^p\pmod {p^2}.
$$
The second equality uses the **zero additive trace** on the inseparable component. The special-fiber $[-p]$ on $X$ is relative Frobenius squared. Its multiplicative norm is $\bar f$, and its additive trace is zero. Define in $k(X)$
$$
 R_F=\overline{(\mathcal T_p F\,F^{p+1}-1)/p},\qquad
 A_F=\overline{(\mathcal N F/F-1)/p},\qquad
 C_F=\overline{\big(\mathcal T_{p^2}F/(\mathcal NF\,F^{p(p+1)})-1\big)/p}.
$$
The displayed special-fiber formulas make each quotient integral. Multiplication, including all return terms, gives
$$
 C_F=(R_F^\sigma)^p-R_F-A_F,\qquad dC_F=-dR_F-dA_F.
$$
The formula for $C_F$ itself is also defined without the conjugation sign. Replacing $F$ by $F(1+pb)$ changes $C_F$ by $\bar b^{p^2}$. Indeed the two-step additive trace is $\bar b^{p^2}$, the $p$ extra returns contribute zero in the residue field, the additive norm trace for $[-p]$ is zero and $p\mid p(p+1)$. It follows that $dC_F$ depends just on $\bar F$.

### Every polar term at the supersingular points

Write $n_a=\sum_{x\bmod p=a}n_x$ and let $\tau_a\in X(W)$ be the unique $(p+1)$-torsion lift of $a\in X(k)$. Then $\sum n_a\tau_a=0$, by reduction of the Abel–Jacobi relation and the prime-to-$p$ torsion isomorphism. Let $F_0$ be the unique function with divisor $\sum n_a[\tau_a]$ and value $1$ at $O$. It satisfies $F_0^\sigma=F_0^{-1}$ and $\bar F_0=\bar F$, including the normalization at the ordinary cusp. Hence $dC_F=dC_{F_0}$. Moreover $[-p]\tau_a=\tau_a$ makes $\mathcal NF_0/F_0$ a constant.

For each supersingular marked $a$, let $b=\sigma a$ and fix a smooth $W$-parameter $t$ at $\tau_a$. For all $p+1$ cyclic $p$-subgroups $C$ at the characteristic-zero marked elliptic curve corresponding to $\tau_b$, set $w_C=t(\tau_b/C)$ in the $a$-disc, using the transported tame marking. Here $\tau_b/C$ denotes the target **modular point**, not a quotient of a point in the elliptic group law of $X$. All these targets specialize to $a$. Define the integral coefficients by
$$
 P_b(t)=\prod_C(t-w_C)
       =t^{p+1}+p\sum_{j=1}^{p+1}c_{j,b}t^{p+1-j}.
$$
Indeed the whole multiset is stable over $W$, with all roots of positive valuation. In fact $v_p(w_C)=1/(p+1)$ for every $C$.

For the valuation, at this unique supersingular $p$-isogeny the completed semistable chart is $uv=p$, up to a unit absorbed into a parameter. The stabilizer of a marked source at level $32$ has no extra automorphisms beyond $\{\pm1\}$: an order-four or order-three generator would induce a root of $T^2+1$ modulo $4$ or of $T^2+T+1$ modulo $2$ on its cyclic $32$-subgroup. Locally one may also pass to an unramified rigidifying tame cover. The two degeneracy maps restrict on the branches as identity and Frobenius, in the opposite orders. Thus a smooth source parameter centered at $\tau_b$ pulls back to $uA+v^pB+pG$ with $A,B$ units, and the target parameter to $u^pA'+vB'+pG'$ with $A',B'$ units. This follows by reducing modulo $p$ on the two branches and lifting their unit series. The equality $uA+v^pB+pG=0$ on the source fiber implies $v_p(u)=p\,v_p(v)$ since both $v_p(u),v_p(v)$ are positive and sum to $1$. The target parameter has valuation $v_p(v)=1/(p+1)$. Consequently $c_{p+1,b}\in W^\times$. For the regular two-component model see Deligne–Rapoport, *Les schémas de modules de courbes elliptiques*, Ch. VI, and [Jordan–Ribet–Scholl, §2.2, p. 972](https://doi.org/10.1112/S0010437X23007662). The branch maps follow directly by evaluating the Frobenius isogeny and its dual on the tame cyclic marking.

Near $a$ the entire horizontal divisor of $\mathcal T_pF_0\,F_0^{p+1}$ is the divisor of $(P_b(t)/t^{p+1})^{n_b}$, since $n_a=-n_b$ and all parents whose $p$-quotients lie on this disc reduce to $b$. The remaining factor is an invertible formal power series and reduces to $1$: this follows in the regular completed local ring from the horizontal and vertical divisors and from the generic special-fiber norm relation. It is therefore $1+pG_a(t)$ with $G_a\in W[[t]]$. The full principal part, with the convention that regular terms are discarded, is
$$
 \boxed{\operatorname{pp}_a(dC_F)
     = n_b\sum_{j=1}^{p+1}j\,\bar c_{j,b}\,t^{-j-1}dt.}
$$
This includes the characteristic-$p$ vanishing of the $j=p$ summand. Its pole of order $p+2$ has a nonzero coefficient exactly when $p\nmid n_b$. At an ordinary point there are no horizontal contributions and the differential is regular. If all $n_b$ vanish modulo $p$, the differential is actually zero: $\bar F$ is a $p$th power up to a possible unramified divisor-class obstruction, which here vanishes because $\operatorname{Pic}^0(X)(k)=X(k)=X[p+1](k)$ has no $p$-torsion. With normalization at $O$, take a lift of the root from the corresponding divisor supported on the $\tau_b$. By multiplicativity, $C_{G^p}=p\,C_G=0$ in characteristic $p$. Conversely any nonzero mass gives the displayed pole.

### Precision and the weight-four coefficient

On $1+p^j$ for each $j\ge1$ the full multiplicative Hecke map $\mathcal T_{p^2}$ on the completed ring at the generic point of the special fiber induces $\bar b\mapsto\bar b^{p^2}$ on successive quotients. It therefore preserves order of congruence on this group. Given an element known to lie in its image, one recovers an antecedent uniquely modulo each $p^n$ by induction: divide out the image of a lift of the already determined approximation and take the unique $p^2$th root **in the image subfield** of its first remaining digit. Existence here comes from the given antecedent. This also applies to the undifferentiated multiplicative correction $f\mapsto\mathcal T_{p^2}f/(\mathcal N f\,f^{p(p+1)})$ on $1+p^j$. It makes no assertion of surjectivity onto all units.

There is a sharp limitation already on the unramified marked discs. In one such disc choose a point $P$ in the first formal neighborhood of the elliptic group origin and take the four sections $x_j=\tau_a+jP$ with coefficients $(-1)^{3-j}\binom3j$, $0\le j\le3$. Their divisor is principal, of degree and group sum zero, and its reduction is zero. Thus its canonical differential is zero. The local original weight-four marked polynomial from the pointwise Kummer subtraction is cubic in $z(x)=\log_\omega(x-\tau_a)/p$ modulo $p$, with top part
$$
 z\longmapsto \operatorname{Nm}(z)\operatorname{Tr}(\eta_a\bar z),
             \qquad \eta_a\ne0.
$$
The four sections read $6\operatorname{Nm}(v)\operatorname{Tr}(\eta_a\bar v)$, where $v=\log_\omega(P)/p\bmod p$, and this can be nonzero. The marked local structural embeddings realize every such input. These four formal sections are a local comparison, with no prescribed global CM discriminant. For the original fundamental packet the computed differential gives its full marked zero moments, while the original integral $h_1$ coefficient continues to require the lift-dependent higher moments of that packet.
