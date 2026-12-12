# The class group on the entire mixed intermediate field

Use the hypotheses of [the two-generator unit presentation](R2119-two-explicit-ratios-present-the-whole-middle-unit-module.md), including the allowed deep poles. Let $F_1=K(\mu_p)$, $F_h=K(\mu_{p^h})$, $L=F_h M_{h-1}$, $G=\operatorname{Gal}(L/F_1)\simeq(\mathbf Z/p^{h-1})^2$, $R=\mathbf Z_p[G]$. As there use just the tame cyclotomic character $\omega$ on $D=\mu_{p-1}$, retaining both signs over $K$. For an intermediate field $A$ put
$$
         C(A)=(\operatorname{Cl}(A)\otimes\mathbf Z_p)^\omega,
         \qquad C=C(L),\quad r=\dim_{\mathbf F_p} C(F_1)/p.
$$

**Theorem (proved).** For every subgroup $B\subset G$, extension and norm identify respectively
$$
                    C^B\simeq C(L^B)\simeq C_B .
$$
The module $C$ has a square presentation over $R$ of size $r$ with matrix entries in its maximal ideal. At every character $\alpha$ of $G$ the module specialized by $\alpha$ over $\mathbf Z_p[\alpha(G)]$ requires exactly $r$ generators. In particular
$$
 v_p |C|\ \ge\ r\left(1+\frac{(p+1)(p^{h-1}-1)}{p-1}\right),
 \qquad r\ \ge\ \dim_{\mathbf F_p}\operatorname{Cl}(K)/p .              \tag{1}
$$
If $r=0$ the entire component vanishes. A nonzero rank forces contributions in every integral character specialization, even when the character has both cyclotomic and anticyclotomic parts.

## 1. Invariants and norms

For an intermediate $A$ let $U(A)$ be its completed ordinary units in the same tame component. All $U(L)$ Tate cohomology groups vanish on every subgroup by the two-term free resolution. This also holds for $U(L^{B_1})$ under $B_2/B_1$ when $B_1\subset B_2$: take $B_1$-invariants of the resolution. Invariants of each $R$ are free over $\mathbf Z_p[G/B_1]$ by summing each coset, and exactness on the right follows from $H^1(B_1,R)=0$.

Take the divisor sequence for $L$ with principal divisor group $P_L$. Tensor with $\mathbf Z_p$ and apply the tame idempotent throughout. Hilbert 90 and $H^2(B,U(L))=0$ give $H^1(B,(P_L\otimes\mathbf Z_p)^\omega)=0$. For this use the sequence of units, nonzero field elements and principal divisors; flat scalar extension commutes with finite group cohomology. Hence each invariant class in $C$ has an invariant representative. Invariant fractional ideals descend away from $p$, since the extension is unramified there. The unique prime over $p$ is killed by the projector. Together with the injectivity already proved by the unit presentation, this identifies $C^B$ with $C(L^B)$. The same proof applies between any two intermediate fields.

Class norms are onto: the Hilbert class field of the lower field has trivial intersection with the upper field by total ramification at its unique prime above $p$. By Chebotarev each ideal class is represented by a prime splitting completely upstairs, hence is a norm. Projection gives the assertion on $C$. Extension composed with norm is the group norm, so the latter maps onto invariants. For a cyclic group of any intermediate step the finite class module has Herbrand quotient one. Its group norm from coinvariants to invariants is thus an isomorphism. Factoring through a series of cyclic steps proves the claimed coinvariant assertion for every $B$. Also $H^1(B,C)=0$ by inflation-restriction and induction on such a series, using the invariant assertion in the smaller fields.

## 2. The integral presentation and specialization

The minimal number of generators over $R$ is $r$ by the result on coinvariants and Nakayama. Take a surjection $R^r\to C$ with kernel $W$, a $\mathbf Z_p$-lattice. Then $H^1(G,W)=0$ since $C^G$ consists of norms and norms lift from the free module. Also $H^2(G,W)=0$ by $H^1(G,C)=0$. Thus $H^1(G,W/pW)=0$. Over $\mathbf F_p[G]$ the only simple module is the trivial one. Vanishing of $\operatorname{Ext}^1$ from it implies vanishing from all finite modules by composition series, so $W/pW$ is injective. The group algebra is self-injective (the coefficient-of-identity pairing identifies it with its dual), and an injective finite module is a direct summand of a finite free module by dualizing a free cover of its dual. It is therefore free since the ring is local. Lifting a basis and comparing ranks gives $W\simeq R^r$.

Let $D_0$ be the resulting relation matrix. Minimality puts its entries in the maximal ideal $(p,g-1:g\in G)$, and $\det D_0$ is nonzero on every rational constituent by finiteness. Every entry remains in the maximal ideal of each specialized integer ring. Thus each specialized cokernel needs exactly $r$ generators and its length is at least $r$. In computing the $\mathbf Z_p$-determinant of $D_0$ we can work over $\mathbf Q_p$ on the product of the rational character fields, since conjugation of a linear endomorphism preserves its determinant. Each distinct field factor uses the field norm of the specialized determinant. Its contribution to the valuation is the specialized length, because the cyclotomic factors are totally ramified. The number of factors is
$$
            1+\sum_{i=1}^{h-1}\frac{p^{2i}-p^{2i-2}}{\varphi(p^i)}
             =1+(p+1)\frac{p^{h-1}-1}{p-1}.
$$
Finally the bottom $\omega\epsilon_K$ rank equals the $p$-rank of $\operatorname{Cl}(K)$ by [the first-layer reflection argument](R2119-the-first-wild-field-of-an-integral-source-is-the-reflected-unit-line.md), since a ramified ordinary line exists in the family under consideration. This proves (1). The bound is necessary and does not by itself estimate the possible size of $K$.
