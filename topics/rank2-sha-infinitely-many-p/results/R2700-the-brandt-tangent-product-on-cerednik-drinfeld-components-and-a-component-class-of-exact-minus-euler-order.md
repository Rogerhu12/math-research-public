# R2700 — The Brandt tangent product on Cerednik–Drinfeld components and a component class of exact minus-Euler order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-brandt-tangent-product-on-cerednik-drinfeld-components-and-a-component-class-of-exact-minus-euler-order.md)。以下保留全部证明正文。

# The Brandt tangent product on Cerednik–Drinfeld components and a component class of exact minus-Euler order

Use the fixed weight-two definite quaternionic eigenfunction $f$ of $B:y^2=x^3+2025$, its cubic character $\Omega$, the integer coordinate $\ell$, and the multiplicative residue $M(q)$ of [the bounded-table theorem](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). Write $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. We give a description on the semistable *Shimura curve* obtained by switching the definite algebra at $q$ and infinity. The component group and the tangent symbols play different roles. The norm-$n$ conic of [the marked optimal-embedding calculation](../notes/2026-12-10-optimal-embeddings-of-prime-power-conductor-and-the-marked-tangent-values-of-the-original-angular-product.md) is a different curve and is not used here.

Shrink the fixed old compact level, if necessary, to eliminate projective stabilizers. One can impose a sufficiently deep principal congruence condition modulo the center at an existing old prime. The finite projective vertex stabilizers then meet this torsion-free congruence group trivially. Pull back $f$ and enlarge the old conductor $c$ to read the new torus level, keeping only the old prime divisors and $\mathcal O_c^\times=\{\pm1\}$. The natural map from the enlarged ring class group at $cq$ onto the previous one has a fixed size of fiber independent of good split $q$. The pullback multiplies the exponent of the old product by this fixed integer: the same old value, character and projection to $D_q$ occur on every fiber. We use this neat table below; passage to or from the original product preserves all the large-primary conclusions.

Let $q$ be a good rational prime split in $K$. Put
$$
                    k_q=q+1+a_q(B)=N_{K/\mathbf Q}(1+\pi_B(q)).
$$
For each sufficiently large odd $p$ and $n=p^h$ with $n\mid q-1$ and $n\mid k_q$, the following hold.

* The dual graph of the switched Shimura curve has a fixed integer vertex vector $a=(f,-f)$ on its two Brandt copies. Its class in the geometric component group has $p$-primary order $p^{v_p(k_q)}$. This exact order statement holds for all good $q$ outside the level, irrespective of the indicated congruences, for $p$ larger than a constant depending only on the table.
* Its gradient modulo $n$ is a harmonic edge class. On each old CM vertex take the two horizontal split-torus directions and the reference descending line as tangent markings $0,\infty,1$. The product of the tame symbols away from $0,\infty$ of a rational $K_2$ symbol on that component, multiplied over the old packet with cubic weights, is exactly $M(q)$ in $\mathbf F_q^\times/(\mathbf F_q^\times)^n$, up to inversion of the common angular orientation and the fixed level factor above.
* The ordinary monodromy pairing of $[a]$ with the cubic-weighted old CM vertex divisor is zero. The additional marked tangent units in the preceding assertion are essential to the comparison. For the positive-density optimal conductors of any successful $p$ one can further require $n\mid q-1$ and $\pi_B(q)\equiv-1\bmod p^h\mathcal O_K$, at any prescribed $h$. In particular $p^{2h}\mid k_q$. The large component order is present independently of success at $p$.

## A fixed vertex eigenvector and its integral component order

Switch the definite algebra at infinity and $q$ to an indefinite algebra ramified at $q$, with the same level away from $q$ and maximal ramified level there. Over the unramified quadratic completion the Cerednik–Drinfeld model has geometric dual graph the quotient of the Bruhat–Tits tree with two types of vertex. The vertex classes of each type are the old definite Shimura set and the edges have Iwahori level at $q$. A vertex has its $q+1$ outgoing lines labelled by $\mathbf P^1(\mathbf F_q)$ in a lattice marking. There are no stabilizer multiplicities or extra edge thickness at the neat level. This is the double-coset description of [Boutot–Carayol, *Uniformisation $p$-adique des courbes de Shimura*](https://www.numdam.org/item/AST_1991__196-197__1_0.pdf#page=50); see also [Wei Zhang, §3.4](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1805782650994515969-1805782650994515969-e008722fe6128e5a2f3d91615120c2c2.pdf#page=18). Centers act trivially on the table, so the two orientations both act by the usual unnormalized spherical $T_q$ on $f$. Concretely passing to all superlattices instead of sublattices multiplies by a central idele at $q$. Both lists therefore sum to $a_q(B)f(v)$.

On the possibly disconnected graph put $a(v)=f(v)$ on positive vertices and $a(v)=-f(v)$ on negative ones. With the integral Laplacian $\Delta a(v)=\sum_{w\sim v}(a(v)-a(w))$ this gives $\Delta a=k_q a$. Here $k_q>0$ by Hasse. Thus $a$ has total zero on every connected component and defines an element of the critical group
$$
         \Phi=\operatorname{Div}^0_{\rm comp}(V)/\Delta\mathbf Z^V .
$$
This is the geometric Néron component group of the Jacobian, or the product for the connected components. Let $g_q$ be the gcd of the nonzero differences $a(v)-a(w)$ for vertices in the same connected component. At least one is nonzero since $\Delta a=k_q a\ne0$. It is enough to use differences along edges. Hence $1\le g_q\le 2\max|f|$. If $\Delta b=ma$, the rational vector $b-ma/k_q$ is constant on each connected component. Conversely such componentwise constants make $ma/k_q$ integral precisely when $k_q$ divides all its pairwise difference numerators $m(a(v)-a(w))$. Therefore
$$
                         \operatorname{ord}[a]=k_q/\gcd(k_q,g_q).
$$
This proves the claimed exact $p$-part with a fixed uniform bound on exceptional primes.

On the positive vertices use the divisor $Z=\sum_x\ell(\Omega(x))[v_x]$, summing over $\operatorname{Pic}(\mathcal O_c)$ and retaining repetitions. It has degree zero on each graph component. To see this, connected components of the adelic quotient of the tree are labelled by the norm quotient, by strong approximation for the norm-one quaternion group split at $q$. On the projective group this quotient is killed by two since central finite ideles have square norm. The same assertion holds for equivalence of positive vertices using the even-valuation subgroup at $q$, since central valuations are even. Thus each fiber of the packet in a given component is stable under the odd-order subgroup of $\operatorname{Pic}(\mathcal O_c)$, on which the cubic character remains nontrivial. Its sum there is zero. The monodromy pairing with $[a]$ is, up to the global sign convention,
$$
          k_q^{-1}\langle a,Z\rangle
             = k_q^{-1}\ell\left(\sum_x\Omega(x)f(v_x)\right)=0
                                      \quad\bmod\mathbf Z.
$$
The last equality is the empty-conductor toric central zero of the fixed table.

## The symbol at the nodes

Orient each edge out of the chosen vertex and put $C(v,w)=a(v)-a(w)\bmod n$. It reverses sign on the reversed edge. Its divergence vanishes by $n\mid k_q$. There is an integer antisymmetric harmonic lift $\widetilde C$: the reduction of the integral cycle lattice onto cycles modulo $n$ is surjective because the integral zeroth homology is free. Equivalently correct any lift by $n$ times an integral edge chain having its prescribed degree-zero boundary.

At any positively marked old CM vertex $v_x$ use the component coordinate $z$ taking its horizontal lines to $0,\infty$ and its reference downward line to $1$. For each oriented outgoing edge labelled by $t$ write $e_t=\widetilde C(v_x,w_t)$. The sum over $t\in\mathbf P^1(\mathbf F_q)$ is zero. Thus
$$
           G_x(z)=\prod_{t\in\mathbf F_q}(z-t)^{e_t}
$$
has order $e_t$ at each node, including $e_\infty$ at infinity. Its degree-zero divisor and the symbol $\{z,G_x(z)\}$ live on the marked residual projective component. In the convention $\partial_P\{u,v\}=(-1)^{\operatorname{ord}_Pu\,\operatorname{ord}_Pv}u^{\operatorname{ord}_Pv}/v^{\operatorname{ord}_Pu}$ one has
$$
       \prod_{t\in\mathbf F_q^\times}\partial_t\{z,G_x\}
                    =\prod_{t\in\mathbf F_q^\times}t^{e_t}.               \tag{1}
$$
Weil reciprocity makes this also the inverse product of the symbols computed from the leading terms at $0,\infty$. Integer harmonic lifts give the same answer modulo $n$th powers. At a positive vertex $e_t\equiv f(v_x)+f(w_t)\bmod n$. The added constant $f(v_x)$ contributes a power of $-1$, trivial in the odd quotient.

For the conductor-$c$ packet choose idele representatives supported at the old primes, possible since $K$ has class number one. At $q$ these representatives are trivial and have trivial conductor-forgetting label in $D_q$. Over each representative the $q-1$ descending lines form the angular torus $\mathbf F_q^\times$ via $t\mapsto w_t$. There are $q-1$ lines rather than $(q-1)/3$ because the old order has only the rational units $\{\pm1\}$. The projection to the conductor-$q$ ring class group sends this $t$ to its image in $\mathbf F_q^\times/\mu_3$, with a common inversion if the opposite split orientation is used. The weight at the line is $\ell(\Omega(x))f(w_t)$ since the old character is unramified at $q$. Taking (1) to these old powers and multiplying over $x$ gives exactly the projected $M(q)$. The quotients of $\mathbf F_q^\times$ and of $\mathbf F_q^\times/\mu_3$ by $n$th powers agree for $p>3$. This accounts for both tangential terms rather than replacing them by a pairing of vertices. No embedding of the split algebra $K_q$ into the ramified quaternion algebra of the generic switched curve is required; the markings are on the definite tree side.

## Compatibility with the angular order witnesses

In [the two-direction governing quotient](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md) and its [ordinary version](../notes/2026-12-10-the-ordinary-coefficient-primes-and-the-simultaneous-horizontal-readings.md) enlarge the finite field by the abelian $K(A[p^h])$ and the fixed cubic twist extension over $K$. Before modifying the governing Frobenius choose an involution above the Cartan scalar $-1$. In the compositum without the cubic field the kernel over $K(A[p])$ is a $p$-group: it is built from the depth Kummer radicals, the successive additive cocycle and cochain coordinates, and higher CM division. The order-two subgroup of the residual Cartan therefore lifts to an involution. The cubic field introduces no obstruction to an involution lift: above the order-two subgroup the kernel has odd order after the $p$-extensions and adjoining the degree-three field. The lifted element acts trivially on that cubic field, on the Kummer auxiliary field over $K(\mu_p)$ of $p$-power degree, and on $\mu_{p^h}$. In the CM Cartan modulo $p^h$ the unique order-two lift of the scalar $-1$ is again the scalar $-1$, at both split slots or in the unramified quadratic slot.

In the governing construction the first additive cocycle values can be taken zero at this initial lift. In detail, on the normal $p$-group over the residual division field the joint cocycle coordinates give the residual Selmer evaluation space. At an order-two element acting by $-1$, its additive values may be removed by conjugating that element in the semidirect extension: the corresponding translation is one half of its evaluation vector. Equivalently the restrictions of the cocycles to this order-two group are coboundaries and one can change the chosen global representatives by those coboundaries. Neither operation changes the abelian prescriptions. The governing matrices are then adjusted by the same commutators of elements fixing the residual division and depth Kummer fields used in the pencil construction. These commutators preserve every abelian extension of $K$. The explicit spanning commutators still exist: one can use the original lifts and extend them to the enlarged field before commuting, since their restrictions to the previous field remain the original ones. This leaves both $A[p^h]$ and the cubic twist fixed at the prescribed values. Chebotarev gives the required positive density. Thus $\pi_B(q)\equiv-1\bmod p^h$, and the determinant of $1+\pi_B(q)$ on its two-dimensional lattice is divisible by $p^{2h}$. For finite usual $\Sha(A/\mathbf Q)[p^\infty]$ take the exact-moment depth in [the second moment theorem](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md). Its full angular order conclusion survives with the above congruences, and $h$ may be arbitrarily large.

The component class has the stated large order whether or not the original primary is finite. The primary information is in its cubic-weighted tangential symbols (1), whose nonzero odd projection has the arithmetic meaning given by the bounded-table theorem. Forcing that projection at infinitely many distinct primary primes remains open.
