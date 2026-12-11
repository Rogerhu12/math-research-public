# The level prime itself and a global radical bound for dense polarized contacts

**Proved.** Let $E/\mathbf Q$ be a non-CM curve with a sufficiently large actual exceptional prime $p$, $J=j(E)$. For every prime $q\ge5$ of potentially good reduction, **including $q=p$**, let $S_q$ be the number of distinct marked norm-minus-one graph slopes whose principally polarized surfaces split geometrically on the good special fibre. At $p$ use the finite flat closures of the graphs. For every fixed $c>0$ and $0<\delta\le1$,
$$
             \sum_{\substack{q\ge p^\delta,\ v_q(J)\ge0\\ S_q\ge cp}}\log q
                      \ll_c \frac{h(J)+\log p}{p}.                  \tag{1}
$$
The same holds on counting distinct decomposable polarized fourfold classes from the rational family. In particular $S_p\ge cp$ forces $h(J)\gg_c p\log p$. Quantitatively for $0<\varepsilon<1$,
$$
       \frac{S_p}{p}\ll_\varepsilon
            p^{-1/2+\varepsilon}+
            \left(\frac{h(J)+\log p}{p\log p}\right)^{1-\varepsilon}. \tag{2}
$$
Thus along any hypothetical sequence with $h(J)=o(p\log p)$, for every fixed $c>0$ no $q\ge p^\delta$ with $S_q\ge cp$ can occur for sufficiently large $p$. The estimate concerns the actual original marking, without averaging over possible choices of Cartan at the given invariant.

## 1. Finite flat graphs

At $p$ the curve has potentially good supersingular reduction. Indeed on a Tate curve the projective inertia contains an element with two distinct rational eigenlines and eigenvalue ratio of order greater than two, by the cyclotomic quotient (a quadratic twist does not affect this). This contradicts the nonsplit normalizer, whose elements outside the torus square to scalars. With integral $J$, take a totally ramified good extension $L$ of degree $e\le6$ as in [the single-direction argument](R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts.md). The two valuations of $A^3,B^2$ there cannot both exceed the minimal discriminant valuation, which therefore is divisible by two or three. This gives the stated degree bound. Ordinary good reduction would again give inertia eigencharacters $1$ and the cyclotomic character over $L$, of ratio order at least $(p-1)/6$, impossible.

Let $\eta$ be the trace-zero Cartan generator, $\eta^2=d$ nonsquare. After a further extension of degree at most two it acts on generic $p$-torsion over the base field, since the normalizer acts on it by signs. The absolute ramification index is at most $12<p-1$. Hence the $\mathbf F_{p^2}$-action on $E[p]$ extends uniquely to its finite flat good model. This uses Michel Raynaud, [*Schémas en groupes de type $(p,\ldots,p)$*](https://www.numdam.org/item/10.24033/bsmf.1779.pdf), 1974, Proposition 3.3.2(2), over the strict henselization, then uniqueness and descent. Here the generic fibre has rank one over that finite field. The action remains faithful on the special group scheme because it is unital and its source is a field. In particular an arithmetic Frobenius over $L$ acts by a sign $s$ on the specialized $\eta$ by uniqueness of extension. Inertia over $L$ acts trivially on the specialization, so there is no sign ambiguity from choosing this lift.

The graphs of the extended maps are finite flat and are the closures of their generic fibres. The corresponding quotients are abelian schemes with the descended principal polarizations. Indeed the kernels are maximal isotropic by flatness and the generic Weil pairing, so the polarization with pullback $pI$ descends, with degree one. All geometric calculations may be made after trivializing quadratic twists. In particular the binary identifications by the odd isogenies are unchanged.

## 2. The counting estimates in residue characteristic $p$

Write $R$ for the geometric endomorphism ring of the good fibre over $\mathbf F_p$. The map
$$
                    R/pR\longrightarrow\operatorname{End}(E_0[p])
$$
is injective since killing the kernel of $[p]$ scheme-theoretically gives divisibility by $[p]$. The projector proof in [the adjacent-graphs test](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md) uses only isogenies, duals, the graph kernel and binary torsion. For precision, a separating projector pulled back and pushed forward gives a matrix with scalar diagonal $k,p-k$, lower entry $F$ and upper entry $F^\dagger$, squaring to $p$ times itself. A coordinate projection cannot descend, since it would have to preserve the graph of an isomorphism of finite flat group schemes. Thus $1\le k<p$, $\deg F=k(p-k)$ and $F|_{E_0[p]}=k\gamma$ scheme-theoretically. The adjoint on the specialized Cartan is still conjugation by extension of the generic pairing identity. Consequently
$$
          h=2F-\operatorname{Tr}F,\qquad
          h|_{E_0[p]}\in\mathbf F_p^\times\eta,\qquad
          (p-2k)^2+(\operatorname{Tr}F)^2+\deg h=p^2 .
$$
The fourfold implication uses the same binary gluing as in the cited test: exchange or the lifting involution on one surface gives an elliptic product there or on its quotient by the binary diagonal. The quotient identification uses the matrix of determinant two carrying the two graph kernels to one another, which also holds scheme-theoretically by flat closure.

Let $\pi$ be the degree-$p$ Frobenius of $E_0$. Although it is not invertible on $E_0[p]$, conjugation by $\pi$ in the rational endomorphism algebra sends an integral endomorphism to its coefficient-wise Frobenius conjugate, by naturality of relative Frobenius. The restriction of this conjugate to the finite flat group is therefore the Frobenius **twist of the morphism**. In particular $\pi h\pi^{-1}-s h$ belongs to $pR$ by the injection above. It belongs to $2R$ as well, and has length less than $2p$, so vanishes. No cancellation of $\pi$ on torsion is used.

The arguments of §§2–3 of the single-direction bound now apply with $q=p$. In the anti-commuting plane, the lattice condition means that the restriction is in $\mathbf F_p\eta$ in the special group scheme. The lattice contains $p$ times the full plane lattice, and commutators are in $pR$ by the injection. Its area is at least $p\sqrt p/2$ since $\pi$ is primitive of norm $p$. In the commuting case the only pure line is generated by $\pi$, whose squared length is divisible by $p$, excluding the required nonsquare. Thus, if contacts exist, for some distinguished primitive direction of norm $m<p^2$,
$$
                     S_p\ll_\nu p^{1/2+\nu}+p m^{-1/2+\nu} .         \tag{3}
$$
Here the last term is exactly the [uniform ternary estimate](R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes.md), since the signed coordinates still determine the slope by faithfulness. If the distinguished line has no contact one uses only the first term.

## 3. Passing from a closed fibre to a positive depth

When the line supports a contact, its primitive generator $g$ on the special curve acts on the whole $E_0[p]$ as the reduction of a trace-zero $\gamma$ in the marked Cartan with square $-m$. This is enough to count depth at least $1/12$ at $p$ in [the rectangular determinant](R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction.md) if $m\le p^2/2^{16}$. Indeed define the action and $g$ over the residue field after a further **unramified** extension of the base of §1. On passing to a field containing all the torsion points, reduce modulo the ideal generated by the old uniformizer. The group scheme identity base changes to this possibly nonreduced ring and implies the required identity on every section. Its normalized depth is unchanged. Merely observing that all geometric torsion points reduce to zero would give no such bound.

It follows that $\log p\ll \sqrt m(h(J)+\log p)/p$ for that range of $m$. Applying (3) with $\nu=\varepsilon/2$ gives (2) there. For larger $m$ the second term in (3), divided by $p$, is already $O_\varepsilon(p^{-1+\varepsilon})$.

## 4. All rational primes together

At $q\ne p$ a primitive direction on the good special curve with the required Cartan action likewise counts depth at least $1/6$, since the good extension has degree at most six and the torsion and the endomorphism on the special fibre can be defined using unramified extensions there. For $q\ge p^\delta$ the off-line term in the single-direction estimate is $O_\delta(p^{1-\delta/4})$, taking its exponent loss $\delta/4$. At $p$ we have (3). Thus $S_q\ge cp$ forces a primitive supporting direction of norm at most $C(c)$, by the uniform ternary estimate with exponent loss $1/4$. This holds for $p$ large in terms of $c,\delta$.

For each such integer $m$ the slopes of the **pure generators** are just the two signs of the unique pair of square roots of $-m$ in the actual marked Cartan. Apply the rectangular determinant once per $m$, with either sign. The local depths at all the assigned primes are at least $1/12$. The sum of the resulting bounds proves (1), first on arbitrary finite subsets, hence in general. Each counted fourfold supplies an adjacent slope, and a slope determines the fourfold class. This gives the fourfold assertion and completes the proof. The range $q<p^\delta$ is excluded from (1) because the off-line estimate with a divisor loss need not be small there.
