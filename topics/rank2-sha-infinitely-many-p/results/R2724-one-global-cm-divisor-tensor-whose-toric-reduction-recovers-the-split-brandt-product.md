# R2724 — One global CM divisor tensor whose toric reduction recovers the split Brandt product

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-global-cm-divisor-tensor-whose-toric-reduction-recovers-the-split-brandt-product.md)。以下保留全部证明正文。

# One global CM divisor tensor whose toric reduction recovers the split Brandt product

Use the fixed definite quaternion algebra $D$, the neat old Brandt table $f$ for $B:y^2=x^3+2025$, the split cubic angular product $M(q)$ for $A:y^2=x^3+225$, and the switched Shimura curve $X_q$ of [the marked component calculation](../notes/2026-12-12-the-brandt-tangent-product-on-cerednik-drinfeld-components-and-a-component-class-of-exact-minus-euler-order.md). Write $K=\mathbf Q(\lambda)$ with $\lambda^2=-3$, and $J_q=\operatorname{Pic}^0 X_q$ (the product of the Jacobians on geometric connected components if necessary). All constructions use the fixed neat level; its fixed old index has no effect at large study primes.

There is a fixed imaginary quadratic field $K'\ne K$ and a fixed rational $c_*>4$ with the following property. For every sufficiently large good prime $q$ split in $K$ and inert in $K'$, put
$$
 n=\gcd(q-1,q+1+a_q(B))_{(6)'},\qquad
 V_q=\mathbf F_q^\times/(\mathbf F_q^\times)^n ,
$$
where the subscript discards the powers of $2,3$. We construct one genuine divisor tensor
$$
                 \mathscr D_q\in J_q(K'^{\rm ab})_{\mathfrak q,0}\otimes_\mathbf Z
                                                    \mathbf F_q^\times .
$$
Here the subscript denotes the global points lying in the local connected Néron group over the unramified quadratic completion under the chosen embedding. Only CM points for $K'$ occur. Their individual CM conductors divide integers $\ll q$, the implied constant depending just on the fixed data. For each old marking the base pair has bounded conductor. The displayed tensor is given with representatives in the subgroup specializing to the identity component at the chosen embedding over $q$. Specializing these degree-zero divisors, applying the torus character given modulo $n$ by the old harmonic gradient, and reducing both factors gives
$$
           \operatorname{ev}_q(\mathscr D_q)
                          =2[M(q)]\otimes[c_*]\quad\text{in }V_q\otimes V_q. \tag{1}
$$
We choose the sign of the torus character and the split orientation consistently. In (1), the first factor records the split angular index, the other the fixed rational residue; the interchange of the two factors is canonical and trivial for a cyclic group. The evaluation can equivalently be performed on the specified tensor of identity-component points, prior to its map into the full Jacobian tensor. This distinction avoids assuming left exactness of tensoring with a finite group.

## A fixed nonsplit pair on every old component

Write $D=K+Kj$ with $jz=\bar z j$ and $j^2=-d_0$, $d_0\in\mathbf Q_{>0}$. Multiplying $j$ by a fixed integer if necessary makes $d_0$ integral. In the splitting over $K$ take $z\in K$ to $\operatorname{diag}(z,\bar z)$ and $j$ to the matrix with rows $(0,-d_0)$ and $(1,0)$. This splitting is integral maximal at all the indicated primes after removing a fixed finite set. Take a fixed positive integer $u$ such that $K'=\mathbf Q(\sqrt{-3u^2-d_0})$ is different from $K$. Such $u$ exist: equality requires $u^2+d_0/3$ to be a rational square, whose square root has bounded denominator; the difference of squares then leaves only finitely many possibilities for $u$. Embed $K'$ in $D$ by the element $u\lambda+j$. Its two projective fixed points and their product are
$$
          z_\pm=u\lambda\pm\sqrt{-3u^2-d_0},\qquad z_+z_-=d_0 .
$$
The old split axes have coordinates $0,\infty$ in this splitting. Use $1$ for the downward origin. This is an allowed common marking in the bounded table: any other common downward origin is a torus translate and does not change the first angular product, by zero augmentation. The representatives of the old packet can be taken supported at fixed old places with trivial entry at $q$ as in the marked component calculation. Thus the same chart is available on the standard vertex of each of these adelic sheets.

At $\mathfrak q\mid q$ in $K$, let $a$ be the reduction of $z_+$ in $\mathbf F_{q^2}$. Then $z_-$ reduces to $a^q$, and
$$
            d=aa^q=d_0\bmod q,\qquad
            -\frac{(a-a^q)^2}{aa^q}=c_*\bmod q,\qquad
            c_*=\frac{4(3u^2+d_0)}{d_0}>4 .                               \tag{2}
$$
The points are distinct, finite and outside $\mathbf F_q$.

For each $g\in\mathbf F_q^\times$ choose $b_g$ in a fixed order of $K$ integral in all the finitely many old vertex orders, with
$$
                 b_{g,\mathfrak q}/b_{g,\bar{\mathfrak q}}=g\bmod q,
                  \qquad 0<N_{K/\mathbf Q}b_g\ll q .                     \tag{3}
$$
Use $b_1=1$. Indeed the condition $b_\mathfrak q-g b_{\bar{\mathfrak q}}=0$ cuts out an index-$q$ sublattice in this fixed planar order, since the two residues vary independently. Minkowski's convex-body bound gives a nonzero vector with squared length $\ll q$. Its two residues cannot both be zero, which would entail norm at least $q^2$. Thus the ratio exists and both entries are units at $q$.

At an old marked vertex $x$, with fixed away-from-$q$ representative $h_x$, take the two points $P_{x,g}^{\pm}$ in the $q$-adic uniformization of $X_q$ given by the two fixed lines of $b_gK'b_g^{-1}$, with the same away-from-$q$ entry $h_x$. Locally their coordinates are $(b_{g,\mathfrak q}/b_{g,\bar{\mathfrak q}})z_\pm$ in the characteristic-zero chart. They specialize to $ga,ga^q$ in the smooth part of the component marked by $x$. These are actual global CM points. In the uniformization the fixed lines of a global imaginary quadratic embedding inert at the switching place give the two local orientations of its CM points; see [Bertolini–Darmon, Theorems 4.7 and 5.3, §5](https://www.math.mcgill.ca/darmon/pub/Articles/Research/17.Heegner-Cerednik/pub17.pdf#page=24). The adelic description allows an away-from-$q$ level entry and finite-level lifts: the endomorphism order is read by intersecting the embedded field with the corresponding old order and using the maximal unramified order at $q$. Equivalently first forget the neat markings to an Eichler level, and lift the level structure at the fixed old places by the CM torsion action. At fine level the torus reciprocity law gives an abelian field over $K'$ with fixed old ray conditions. The two orientations here are on the same geometric component; the twisted descent Frobenius of the whole switched curve also involves the local Atkin–Lehner action.

For the conductor bound, choose one integer $c_0$ so that for every old marking the original embedded $c_0\mathcal O_{K'}$ lies in its old integral order (away from the switch), enlarging $c_0$ at the fixed level places as needed. Both $b_g,\bar b_g$ are integral in these orders. Conjugating $c_0 N(b_g)\mathcal O_{K'}$ by $b_g$ gives $b_g(c_0\mathcal O_{K'})\bar b_g$, hence remains integral. At $q$ the embedding is unramified optimal and $b_g$ is a unit, since $q$ is large and good. Thus the CM order conductor divides $c_0 N(b_g)$. At a finer fixed marking the same argument with a sufficiently deep fixed order ideal puts the principal congruence torus units in the required old level, which gives the corresponding fixed-factor ray bound as well. Rational transport in the uniformization identifies these points with away-from-$q$ Hecke translates of the base pair. No choice of a new quadratic field or arbitrary local lifting of a tangent direction is needed.

## A convolution in a cyclic residue group

Let $m$ be any divisor of $q-1$ prime to $6$, and write $L:\mathbf F_q^\times\longrightarrow\mathbf Z/m$ for a surjective logarithm. At $t\in\mathbf F_q$ set $Q_g(t)=N_{\mathbf F_{q^2}/\mathbf F_q}(t-ga)$, and set $Q_g(\infty)=1$ using the monic leading term. With the two constants in (2),
$$
 \sum_{g\in\mathbf F_q^\times}(2L(g)+L(d))L(Q_g(t))=
 \begin{cases}
         2 L(c_*)L(t),&t\in\mathbf F_q^\times,\\
         0,&t=0,\infty .
 \end{cases}                                                             \tag{4}
$$
To check the constant, first $\prod_g Q_g(1)=(1-a^{q-1})(1-(a^q)^{q-1})=c_*$. Write $D_1=\sum_g L(g)L(Q_g(1))$. The involution $g\mapsto1/(dg)$ takes $Q_g(1)$ to $Q_g(1)/(dg^2)$. Since $\sum_g1=\sum_g L(g)=\sum_g L(g)^2=0\bmod m$, expanding the involution gives $2D_1=-L(d)L(c_*)$. These three elementary sums follow from the ordinary sums of powers on a full cyclic quotient because $6$ is invertible modulo $m$. For $t\ne0$ substitute $g=t v$, using $Q_{tv}(t)=t^2 Q_v(1)$. The two constants then cancel and give (4). At zero, $Q_g(0)=g^2d$, so the same sums give zero; at infinity all logarithms vanish. Subtracting $L(Q_1(t))$ in every term of (4) also leaves the identity unchanged, as the weights sum to zero. This normalization will put every divisor in the identity component.

## Specialization of the global divisor

Let $w_x$ be the original integral cubic weight on each old representative, with the component gradient carrying the $f$ values as in the marked component calculation. On $X_q$ form
$$
  D_{x,g}=[P_{x,g}^+]+[P_{x,g}^-]-[P_{x,1}^+]-[P_{x,1}^-],\qquad
  \mathscr D_q=\sum_{x,g}w_x [D_{x,g}]\otimes (g^2 d).
                                                                            \tag{5}
$$
In the second tensor factor group multiplication is written multiplicatively. All four points for a summand reduce at smooth points of the same component. The divisor has multidegree zero on the whole special fiber; it defines a point in the connected Néron torus after reduction. More explicitly, let $J^0_{\mathfrak q}=J_q(K'^{\rm ab})\cap\mathcal J_q^0(\mathbf Z_{q^2})$ under the chosen embeddings, where $\mathbf Z_{q^2}$ denotes the integers of the unramified quadratic completion. Equation (5) specifies a tensor in $J^0_{\mathfrak q}\otimes\mathbf F_q^\times$ as well as its image in the global tensor. The calculation uses this specified lift.

Let $\widetilde c$ be an integral harmonic edge cycle lifting the mod-$n$ gradient of the vertex vector $(f,-f)$. It exists by integral graph homology and the gradient is harmonic since $n\mid q+1+a_q(B)$. The connected special torus of the totally degenerate curve has character lattice the integral cycle lattice. Its character $\widetilde c$ on the specialization in (5) has values in $\mathbf F_q^\times$: at $x$ they are, with one common sign convention,
$$
   \prod_{t\in\mathbf P^1(\mathbf F_q)}
               \bigl(Q_g(t)/Q_1(t)\bigr)^{e_{x,t}},
$$
where $e_{x,t}$ is the outgoing cycle coefficient. Indeed the degree-zero divisor on the residual projective line is principal with trivializing function $Q_g(z)/Q_1(z)$. On the other components use constant trivializations; the displayed node values are the multiplicative gluing constants along the oriented cycle, up to reversing the character. This also proves the formula by linearity if markings repeat the same component. No uniformization period must be chosen to specialize these degree-zero divisors. Changing the harmonic lift by $n$ times a cycle changes the evaluations only by $n$th powers; the same conclusion holds over $\mathbf F_{q^2}$, where inclusion of $\mathbf F_q^\times$ preserves the indicated odd quotients.

Use $m=n$ in (4); the case $n=1$ is immediate. Applying $L$ on both tensor factors of (5) gives $2L(c_*)\sum_x w_x\sum_{t\ne0,\infty} e_{x,t}L(t)$. The last double sum is exactly the logarithm of $M(q)$ by the marked component calculation for the **original** split packet. A logarithm identifies the tensor square of the cyclic quotient with $\mathbf Z/n$, so this proves (1). In particular this identity retains the old weights, the two horizontal directions, and the split angular coordinate. A single difference of opposite nonsplit readings would lie in the norm-one group of order $q+1$ and lose all these odd components; the positive pair and its centered outer weight give (4).

## Simultaneous choice of the fixed factor and the original test

For any sufficiently large $p$ let $h$ be any prescribed positive integer. In the [marked Frobenius theorem for the bounded table](../notes/2026-12-12-the-exact-angular-vanishing-frequency-after-any-finite-pro-p-frobenius-test-and-an-obstruction-to-fixed-unit-symbols.md) and the marked component calculation, one may take $q$ simultaneously split in $K$, inert in $K'$, with $\pi_B(q)\equiv-1\bmod p^h$, $q\equiv1\bmod p^h$, and $c_*$ a non-$p$th power modulo $q$. These are compatible with the genuine optimal original governing conditions. For detail, take trivial cubic action and $-1$ on the higher $A$-division group, as in the component calculation. The Kummer extension for $c_*$ over $K(\mu_p)$ has degree $p$ for large $p$: a rational prime with nonzero valuation on the fixed $c_*>4$ shows its independence of the higher cyclotomic extension. A nonzero Kummer displacement with the prescribed higher cyclotomic identity can be imposed by the marked Frobenius theorem. The higher CM division over $K$ is abelian and creates no common nontrivial $c_*$-Kummer translation: cyclotomic conjugation acts nontrivially on that line. The original residual governing translations remain independently available by the scalar and commutator argument of that theorem. Finally the fixed quadratic extension $KK'/K$ is independent of the residual CM division at large $p$ by the generating inertia at the study places, and it adds no intersection with the $p$-extensions or the fixed cubic after base change (their degrees are odd). Thus its nonidentity may also be prescribed. This gives positive-density prime sets at each specified $p,h$; when the original primary is finite the optimal angular orders can be prescribed there as in the cited theorems.

On these sets $p^h\mid n$ and the $c_*$ factor is primitive on the full $p$-part of $V_q$. The $p$-part of the order of (1) therefore detects exactly the order of the image of $M(q)$ in that part of $V_q$. The auxiliary height $h$ is arbitrary, so a nonzero $p$-projection for some such divisor evaluation is equivalent, for each sufficiently large $p$, to finiteness of the usual $\Sha(A/\mathbf Q)[p^\infty]$: use the bounded table comparison, regularity of the original curve and its rank-zero cubic companion at the prescribed $q$, and its optimal primes at sufficiently large depth in the finite case. The variable switched Jacobian, outer angular weight, and the projection onto the particular old gradient remain in this comparison. Nonvanishing of these actual toric reductions for infinitely many distinct $p$ is still open.
