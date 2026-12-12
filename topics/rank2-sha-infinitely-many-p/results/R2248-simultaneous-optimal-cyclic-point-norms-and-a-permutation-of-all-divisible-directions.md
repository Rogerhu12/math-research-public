# R2248 — Simultaneous optimal cyclic point norms and a permutation of all divisible directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-simultaneous-optimal-cyclic-point-norms-and-a-permutation-of-all-divisible-directions.md)。以下保留全部证明正文。

# Simultaneous optimal cyclic point norms and a permutation of all divisible directions

Use the curve $E:y^2=x^3+225$, either $F=\mathbf Q(\sqrt{-71}),\mathbf Q(\sqrt{-239})$, and sufficiently large $p$ split in $F$ and in $\mathbf Q(\sqrt{-3})$. Put
$$
 T=\Sha(E/\mathbf Q)[p^\infty],\quad
 T/T_{\rm div}\simeq\bigoplus_{i=1}^h(\mathbf Z/p^{a_i})^2,\quad
 1\le a_1\le\cdots\le a_h,\quad
 s_i=\sum_{j\le i}a_j,\quad s_0=0,\quad w=s_h,\quad
 \delta=\operatorname{corank}T,\quad r_0=\delta+1.
$$
Write $w_*=\infty$ when $\delta>0$ and $w_*=w$ otherwise. For $M_L=E(L)^\wedge_p$ use the completed point norm. Identify the usual primary over $F$ with $T$, by the absence of the negative primary at the retained primes.

For every $B\ge1$ one can take a **single** full-spectrum field $D/F$ of group $(\mathbf Z/p^B)^2$ as in [the tridiagonal construction](../notes/2026-12-12-a-full-bicyclic-heegner-spectrum-and-the-triangular-growth-of-the-actual-point-index.md) with the following properties. For **every** cyclic subfield $C/F$ of degree $p^n$, $1\le n\le B$, simultaneously,
$$
 \begin{aligned}
    \ell\ker(T\to\Sha(E/C)[p^\infty])&=\min(n,w_*),\\
    \ell\big(\operatorname{Tr}_{C/F} M_C/p^n M_F\big)&=n-\min(n,w_*).
 \end{aligned}                                                       \tag{1}
$$
Furthermore the actual trace of $P_D$ to $C$ achieves the [cyclic orbit minimum](../notes/2026-12-10-the-minimum-index-of-one-actual-heegner-orbit-in-the-entire-cyclic-trace-kernel.md) at depth $n$. These statements concern all primitive directions at every depth, with no exceptional slopes. In particular if $\delta>0$ then $\operatorname{Tr}_{C/F} M_C=p^nM_F$ on every such field.

For $\delta=2$ one can require a stronger property in precisely this same pencil. Identify $T_{\rm div}[p^j]$ with $(\mathbf Z/p^j)^2$ compatibly. There exist permutations
$$
             \Psi_j:\mathbf P^1(\mathbf Z/p^j)
                              \longrightarrow\mathbf P^1(\mathbf Z/p^j)
                                                                    \tag{2}
$$
compatible under reduction, such that for $w<n\le B$ the cyclic field with quotient row $[u:v]\bmod p^n$ kills **the entire line of order $p^{n-w}$** in $T_{\rm div}[p^{n-w}]$ of direction $\Psi_{n-w}([u:v])$. Here the input is reduced to the indicated depth. Hence every cyclic subgroup of this order occurs, with exactly $p^w$ preimages in the assignment. In fact these are exactly the kernels on the divisible subgroup. For $n\le w$ those kernels are zero. If $w=0$ they are the full usual restriction kernels and every full-order cyclic subgroup occurs in just one cyclic subfield at that depth.

## All the integral one-variable ideals

Start with the pencil (4) of the tridiagonal construction. Its free positive basis will be chosen below. In the initial product of prime coordinates the acyclic primes can be mutually split, inert in the CM field and split in $F$. Passing to any cyclic quotient gives the actual trace, including the original marking. When a conductor coordinate disappears entirely, the [complete trace identity](../notes/2026-12-12-one-actual-tame-heegner-orbit-for-all-original-marks-and-conductor-independent-complete-trace-operators.md) gives a factor $-2$, a unit. We may therefore use the full initial trace throughout.

Take an arbitrary primitive row $(u,v)$ over $\mathbf Z_p$ lifting the quotient data. Let $z=(\sigma-\sigma^{-1})/2$ be the cyclic parameter of the new generator. Substituting the group homomorphism into both odd parameters has linear part $(uz,vz)$ and all subsequent terms of degree at least three. Distinguish the two binary variables in the earlier formula (4) from their present linear coefficients $u,v$. Use the compatible formal Pfaffian lift in this substitution. Its signed Pfaffian vector has the form
$$
       z^{r_0} H(z),\qquad
       H(z)=\sum_{i=0}^h m_i h_i(z),\qquad
             m_i=p^{s_i}z^{2(h-i)}.                                  \tag{3}
$$
Group terms by the number $i$ of constant pairs used. The remaining pairs cost at least degree two, and the mixed row if used costs at least one. The negative entry has an extra degree. This is the matching filtration of the cyclic orbit theorem.

We claim that the $h_i(0)$ for $0\le i<h$ remain independent modulo the entire free block and $p$, and $h_h(0)$ is primitive on the free positive block. This needs care for repeated positive elementary lengths. To form $\bar h_i(0)$ use the reduced quadratic terms and row, and sum over all $i$ constant pairs of total valuation $s_i$. In computing positive Pfaffians one may use the tridiagonal representative since a change by a wedge with the row vanishes. The cross block has diagonal entries $\bar u^2+\bar v^2$, superdiagonal $\bar v^2$ and subdiagonal $\bar u^2$, with the constant pairs on the diagonal. If $\bar u\ne0$, consider the coordinate omitting $L_{k+1}$ for $0\le k\le h$. Its last row must match $R_l$ in the notation of that construction. Deleting row $k+1$ and column $l$ in the tridiagonal cross block leaves a leading principal block of size $k$ and a triangular tail with diagonal $\bar u^2$. Equivalently the tail is forced in the matching from the last row upward. All constant pairs must therefore be among the **first $k$** pairs. The coordinate is zero for $i>k$ and for $i=k$ the unique contribution uses exactly that prefix, with residual value up to sign
$$
                              \bar u^{\,2(l-k)-1}.
$$
If $\bar u=0$ use the reflected coordinates omitting $R_{k+1}$ and the nonzero $\bar v$ instead. This proves the claim, including the last assertion since all constants are used for $i=h$. In particular it gives
$$
                  (H_j(z):j)= (m_0,\ldots,m_h)
                              \quad\text{in }\mathbf Z_p[[z]]          \tag{4}
$$
by the unit minor of the columns $h_i(z)$. In (4) the left hand generators are the individual components of $H$. This proves the cyclic orbit minimum simultaneously at every quotient by the ideal formula of that theorem.

The vector $h_h(0)$ before reduction is obtained from the mixed linear row and actual quadratic terms on the free positive block. It is a homogeneous binary vector of degree $r_0$ in $u,v$. In the free block its coordinates reduce to a basis of all degree-$r_0$ forms by the tridiagonal minors. They therefore form an integral basis of those forms. This assertion uses the same constant basis in the compatibility maps at every quotient.

## Point norms on the whole pencil

Recall the [cyclic trace comparison](../notes/2026-12-10-exact-largest-cyclic-capitulation-and-smallest-point-norm-at-every-depth.md), formulas (2)–(6) there. Let $R=\mathbf Z_p[\operatorname{Gal}(C/F)]/(N)$, $N$ the full norm, and $I=(m_i)_i R$. The reductions at $z=0$ modulo $p^n$ of the integral trace-kernel parameters form a group $Y$ of order $p^n$. Its intersection with $M_F/p^n M_F$ is the point norm modulo $p^n M_F$, and its image in $T[p^n]$ is the entire usual restriction kernel. By the full-spectrum property and (4), the parameters before evaluation are exactly $rH$, with $r\in R\otimes\mathbf Q_p$ satisfying $rI\subset R$. In particular
$$
             Y\ \subseteq\ \sum_i(\mathbf Z/p^n) h_i(0),
                 \qquad p^w h_h(0)\bmod p^n\ \in Y.                 \tag{5}
$$
Here the sum description follows by evaluating the integral products $rm_i$ and the inclusion uses $H$ itself. These statements concern parameters in the original finite Selmer group; individual $h_i(0)$ for $i<h$ need not themselves be in that group at full precision.

For $\delta>0$ choose the free positive basis so that the projection of the reduced $h_h(0)$ to the quotient by the rational point plane is nonzero at every projective direction. Indeed by the binary basis property this projection can be prescribed by any $\delta$ independent degree-$r_0$ forms, up to a common scalar. One can first choose the free coordinates in the original augmented graph, and then apply the full prescription as in the tridiagonal construction. A change of free basis acts by the corresponding vector transformation and a common determinant factor on the positive Pfaffians. Thus one can include the forms $u^{r_0},v^{r_0}$ in the projection. For $\delta=2$ we instead choose the specific pair below, also without common projective zero. Once chosen the point plane is avoided for every direction at once. By the independence above the entire list of $h_i(0)$ is now independent modulo $p$ and the old point space, which also includes the negative line. A unit minor implies that the span in (5) has zero intersection with the old points modulo $p^n$, at every depth. This gives (1) in this case.

For $\delta=0$ the last column is on the old point plane. The other columns are still independent modulo the old points. The only coefficients that can give an old point in (5) are the evaluations of $rm_h=rp^w$. These are multiples of $p^{\min(w,n)}$ by the norm-polynomial identity (6) of the cyclic trace comparison, which uses exactly the monomial ideal (4). Conversely $H$ gives the primitive old direction multiplied by $p^w$. Thus the norm modulo $p^n M_F$ is the cyclic subgroup on this multiple and (1) follows again.

There is also a uniform description for positive corank. The inverse image of $T_{\rm div}[p^n]$ in the finite Selmer group is the reduction of the compact kernel at the origin. Indeed it contains the rational point space and maps onto the indicated divisible torsion by the compact Kummer sequence, since every divisible torsion element lifts to the Tate module. By independence modulo the free block of the first $h$ columns and the very same norm-polynomial argument for $rm_h$, the intersection of $Y$ with this larger space is precisely the span of $p^w h_h(0)\bmod p^n$. Thus if $\delta>0$,
$
 \ker\big(T_{\rm div}\to\Sha(E/C)[p^\infty]\big)
    =\langle \text{image of }p^w h_h(0)\bmod p^n\rangle
    \simeq\mathbf Z/p^{\max(n-w,0)} .                                \tag{5a}
$
The estimate on the order follows from primitivity after passage to the quotient by points. Here and below the notation $\mathbf Z/p^0$ means the zero group.

## A permutation through every depth when the corank is two

Suppose $\delta=2$ so $r_0=3$. In the free positive kernel the quotient by the saturated rank-two point lattice is the Tate module of $T_{\rm div}$. Choose a basis of this quotient. The resulting two components $(A(u,v),B_1(u,v))$ of $h_h(0)$ are integral binary cubics. Choose the residual basis above so that modulo $p$ the pair agrees up to common scalar with
$$
             A_0=u^3+3d_0uv^2,\qquad B_0=3u^2v+d_0v^3,              \tag{6}
$$
where $d_0$ is a nonsquare in $k$. The forms are independent and have no common nonzero zero even over $\bar k$, since $A_0\pm\sqrt{d_0}B_0=(u\pm\sqrt{d_0}v)^3$. The ratio of the two conjugate linear forms identifies $\mathbf P^1(k)$ with the norm-one group in $\mathbf F_{p^2}^\times$: the map is injective by its invertible linear change and both sets have $p+1$ elements. Under this identification (6) is cubing. Since $p$ splits in the CM field it is $1\bmod3$, so $(3,p+1)=1$. Moreover cubing is étale at all these norm-one values since none is zero or infinity. The residual projective map is therefore a bijection with nonzero derivative at every rational point.

For the actual integral pair, every residue disk maps to the corresponding residue disk. In affine charts chosen separately at the source and target, each next lift of a point is sent by an affine map of the next digit with its linear coefficient a unit. This follows by Taylor expansion of the integral rational expression with unit denominator there. Hence $[A:B_1]$ induces the compatible permutations (2), by induction from the residue field. No congruences on the higher coefficients were imposed. The same pair is used throughout the quotients of this one pencil.

By (5a) the level-$n$ kernel on the divisible part is generated by the image of $p^w h_h(0)$. In the divisible usual subgroup this is exactly the cyclic subgroup of order $p^{n-w}$ with direction $[A:B_1]\bmod p^{n-w}$ for $n>w$. There are $p^w$ lifts of any projective row through those additional levels. This proves the assignment in (2), and when $w=0$ (1) proves its exactness. For example in that last case kernels for two fields at depth $n$ intersect in a subgroup of order $p^t$, where $t$ is the largest level through which their quotient rows agree projectively, taken to be zero if the rows already differ modulo $p$. Indeed (2) preserves that largest level and primitive lines in $(\mathbf Z/p^n)^2$ have exactly this intersection, by reducing the first line to a coordinate vector.

These are simultaneous conclusions conditional only on the indicated values of the original invariants. For positive corank the point-norm vanishing holds on a whole optimally chosen pencil. Producing a nonzero point norm in every eligible such pencil at some depth for infinitely many different primes, or otherwise excluding positive corank for those primes, remains necessary for the original existence goal along this route.
