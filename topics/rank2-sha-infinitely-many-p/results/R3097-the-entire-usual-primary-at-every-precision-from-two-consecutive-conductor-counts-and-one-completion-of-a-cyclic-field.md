# R3097 — The entire usual primary at every precision from two consecutive conductor counts and one completion of a cyclic field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-entire-usual-primary-at-every-precision-from-two-consecutive-conductor-counts-and-one-completion-of-a-cyclic-field.md)。以下保留全部证明正文。

# The entire usual primary at every precision from two consecutive conductor counts and one completion of a cyclic field

Use the [quadratic study set of density $1/64$](../notes/2026-12-13-simultaneous-central-units-for-the-original-quadratic-twist-and-the-weight-four-cm-companion-on-a-chebotarev-set-of-density-one-sixty-fourth.md) for $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ with the finitely many exclusions of the [two half fields](../notes/2026-12-13-the-two-quadratic-halves-of-the-actual-graph-have-identical-division-fields-at-the-study-places-and-a-global-intersection-of-exact-degree.md). Put
$$
 F=K(\sqrt p),\quad C_b=F(A[\bar\pi^b]),\quad R=\mathbf Z/p^b,\quad
                w=\bar\psi\bmod p^b,\qquad b\ge1 ,
$$
where $\bar\psi$ is the character on $T_{\bar\pi} A$ and $\pi$ is the other prime over $p$. Fix one place $v$ of $C_b$ over $\pi$. Count fields inside a fixed closure, without any generators or identifications of their Galois groups.

Take all cyclic extensions $D/C_b$ of degree $p^b$ unramified outside the primes over $\pi$, Galois over $F$, such that conjugation by $\operatorname{Gal}(C_b/F)$ on the cyclic group is by $w$. Let $a_b,c_b$ count these fields for the two respective **local conductor exponents**
$$
                          2b,\qquad 2b+1
$$
at $v$. Use the conductor of a faithful character of the cyclic group, with the local valuation normalized at $C_{b,v}$. There is exactly **one** field counted by $a_b$ which is Galois over $K$. Let $j_b$ count those among the $a_b$ fields having the same completion at $v$ as this one, including it. Then
$$
             \boxed{\quad |\Sha(A/\mathbf Q)[p^b]|
                         =\frac{j_b^2}{p^b\max(a_b,c_b)}.\quad}        \tag{1}
$$
One may instead use any one completion occurring in either count and count its fiber in that count. Each has size $j_b$. In particular an exact count at just the two consecutive conductors, *together with* one local multiplicity, recovers the full finite-precision order with no unknown point index. Consecutive ratios of (1) recover all the elementary divisors, including the limiting corank. The two descents of the actual quadratic halves always belong to this specific fiber of $j_b$ fields.

A single sufficient and necessary test for finiteness of the original entire primary is
$$
                          j_b<p^{2b}\quad\text{for some }b.             \tag{2}
$$
In fact even $\max(a_b,c_b)<p^{2b}$ for some $b$ is equivalent. When the primary is finite, at all sufficiently large depths
$$
          a_b=p^{b+2k_p},\qquad c_b=0,\qquad
          j_b=p^{b+e_p}|\Sha(A/\mathbf Q)[p^\infty]|,                 \tag{3}
$$
where $e_p$ is the rational localization index and $k_p=e_p+\frac12\ell\Sha(A/\mathbf Q)[p^\infty]$. The exponent in the first count thus also recovers the global intersection degree of the two actual half towers.

## Descent without an extra marking

Write $S=T_{\bar\pi} A/p^b$. On $G_F$ it has character $w$. By the CM image and independence of the two good split lines, $C_b/F$ is abelian with an element acting on $S$ by a unit different from one modulo $p$ (one can use the common scalar $-1$). Consequently its positive cohomology with these coefficients vanishes. Inflation-restriction identifies $H^1(F,S)$ with the equivariant homomorphisms $G_{C_b}\to R$ for the action in the question. Surjections with a given kernel differ by a unit of $R$. Thus we count surjections up to common scalar.

At $\bar\pi$ an unramified restriction over $C_b$ is necessarily zero. Conjugation on a local unramified quotient is trivial, whereas inertia in the character extension acts on $S$ through nontrivial residual scalars even over $F$ (the quadratic index removes at most two). Inflation from that character extension contributes zero locally by the same scalar argument. At the old bad places the inertia character and its Tate dual have no invariants, also over $F$ since it is unramified there. Their local cohomology in degree one is zero. At every other place away from $p$ the character extension is unramified and the condition is exactly the unramified condition downstairs.

The quadratic decomposition on $F/K$ now writes the homomorphisms satisfying these conditions as pairs
$$
                 (y,z)\in V\oplus V_\chi ,
$$
where $\chi$ cuts out $F$. The first group uses $S$ over $K$ and the second $S\chi$, both unramified off $p$, with the full condition at $\pi$ and zero at $\bar\pi$. The two summands have opposite signs under the involution with the coefficient action included. Restriction identifies their local images with the even and odd parts at $\pi$ since two is invertible. The same statements hold for the local character over $C_{b,v}$: the involution of the ramified quadratic extension over the unramified subfield can be chosen with $w=1$.

In $V_\chi$ localization to $\pi$ is an isomorphism onto a free $R$-line. Indeed its kernel is contained in the usual group for $A^{(p)}$ on the indicated line, zero by the [halfway Selmer calculation](../notes/2026-12-13-the-prescribed-halfway-conjugate-has-zero-entire-usual-sha-and-is-the-full-local-point-lattice-through-every-wild-layer.md), first residually and then at all precisions by the rank-zero Kummer sequence. The local line is free of rank one by the nontrivial residual inertia for this coefficient and its Cartier dual. Surjectivity also follows directly from the primitive odd class of the actual half fields. The difference $Z_b$ there gives a generator.

## The even line and the two possible conductors

Let $p^r$, $0\le r\le b$, be the index of the localization of the usual $S$-Selmer group inside its full $\bar\pi$-local line. Denote its strict subgroup by $V_0$, with zero at both places. Then
$$
             |V_0|=p^{b+r}|\Sha(A/\mathbf Q)[p^b]|,\qquad
             |V|=p^r|V_0|.                                            \tag{4}
$$
Indeed restriction and conjugate exchange identify the usual group for $S$ with the usual $p^b$-Selmer group over $\mathbf Q$. Its point term has size $p^{2b}$. The first assertion follows on dividing by the localization image $p^{b-r}$. For the second, the two-axis argument of the [finite Selmer calculation](../notes/2026-12-13-the-exact-size-of-the-liftable-inverse-weight-subgroup-of-usual-sha-in-every-anticyclotomic-layer.md) uses only the non-anomalous split local characters here. Explicitly, relax both places. The localization image in $R^2$ is self-annihilating for a perfect symmetric cross-pairing by Poitou–Tate and conjugation. The axes are isotropic and the self-pairing is $2u xy$ for some unit $u$. If the first projection is $p^dR$, pairing a vector attaining that valuation with itself and then every other vector forces the other projection into $p^{b-d}R$. This also holds when $d=b$. Both the rectangle and the image have order $p^b$, giving equality and $d=b-r$. Thus the localization of $V$ at $\pi$ has size $p^r$ and kernel $V_0$.

At $\pi$ the local coefficient for the even part is unramified with nontrivial residual Frobenius (by non-anomalous reduction). Consequently restriction to the local character field loses no order and the order of each even character there is attained on inertia, since conjugation on an unramified quotient is trivial. The same holds in the odd part by tame inertia. Write $p^i,p^j$ for these two inertia orders. We have $0\le i\le r$, $0\le j\le b$.

Write $D'=C_{b,v}=D'_0(\sqrt p)$ with $D'_0/\mathbf Q_p$ unramified. The logarithm identifies the principal units with
$$
                 p\mathcal O_{D'_0}\ \oplus\
                         \sqrt p\,\mathcal O_{D'_0}.
$$
The even character acts on the first summand alone, the odd one on the second alone. For the $m$th unit group, $m\ge1$, replace the two displayed coefficients by $p^{\lceil m/2\rceil}$ and $\sqrt p\,p^{\lfloor m/2\rfloor}$. Thus for $i>0$ the even conductor exponent is $2i+1$ and for $j>0$ the odd one is $2j$. A zero component contributes zero. The conductor of the sum is the maximum. In particular either of the two conductors in the question already forces a surjection on inertia, hence a global surjection as well.

For conductor $2b$ one must have $j=b$ and $i<b$. Normalize the odd class to the fixed generator by the common scalar unit; all remaining even classes give different fields. For conductor $2b+1$ one must have $i=b$, with arbitrary odd class. Such even classes exist only for $r=b$, when their number is $|V_0|\varphi(p^b)$. Dividing the number of pairs by $\varphi(p^b)$ gives
$$
 (a_b,c_b)=
 \begin{cases}
    (p^r|V_0|,0),& r<b,\\
    (p^{b-1}|V_0|,p^b|V_0|),&r=b .
 \end{cases}                                                           \tag{5}
$$
At conductor $2b$ the conjugate under $K$ sends the normalized even class to its negative. Therefore the only field Galois over $K$ has $y=0$. This is the descent of the odd division character. The actual halves have the same completions there since their even classes are strict.

Prescribing any one occurring local field at $v$ fixes the local character up to a unit by surjectivity. Fixing that unit by choosing one representative leaves exactly the kernel of localization on $V\oplus V_\chi$, namely $V_0$. No nontrivial scalar preserves the chosen surjection. Hence $j_b=|V_0|$ for every such fiber. Equations (4) and (5) prove (1).

## Growth

If the usual primary is infinite, its finite corank structure gives a divisible line, whence $|\Sha[p^b]|\ge p^b$ at every depth. Both counts in (2) and its variant are then at least $p^{2b}$. If the primary is finite of exponent dividing $p^d$, at precision $b$ the localization of the point subgroup has index $p^{e_p}$ once $b>e_p$. Every Selmer class has its $p^d$ multiple in the point subgroup. More precisely a fixed class in $\Sha[p^d]$ can be lifted to the Selmer group at precision $d$ and transported into precision $b\ge d$ by the inclusion of torsion modules. On the free local line this has image in $p^{b-d}R$, already in the point image for $b\ge d+e_p$. Thus $r=e_p$ eventually. This proves (3) and the converse assertions.

For infinitely many distinct study primes it remains to bound a full count or one of these completion fibers strictly below the threshold in (2). The local breaks by themselves do not provide that estimate.
