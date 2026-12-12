# The same two auxiliary levels detect every actual exceptional point

Use $Y_r$, $u_r$, $V_r$, $F_A$ and $Z_A$ of [the cuspidal norm theorem](R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor.md). For an actual non-CM exceptional pair $E/\mathbf Q,p>37$, write $J=j(E)$ and let $\bar J$ be its reduction at $p$, which exists by [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) and the potential good supersingular reduction used there.

**Theorem (proved).** There exist $r\in\{2,7\}$, an actual $r$-line $A$ and a place $v\mid p$ of $F_A$ unramified of degree at most two, such that the image of $Z_A$ in
$$
    F_{A,v}^\times/
       N_{F_{A,v}\mathbf Q(\zeta_p)^+/F_{A,v}}
                    ((F_{A,v}\mathbf Q(\zeta_p)^+)^\times)
$$
has order $\gg\sqrt{\log p}$, with an absolute implied constant. If $\bar J=0$ or $1728$ the order can be taken $\gg\log p$. There is no restriction on $J$ away from $p$ or on the number and signs of exceptional primes.

## 1. Specialization of the line set

After a finite local extension choose a good model of $E$. Its geometric special fiber $E_0$ has invariant $\bar J$ and is supersingular. For each $r\ne p$ the geometric lines are in bijection with those of $E_0[r]$, by finite étale specialization. The decomposition group acts on the reduced curve by isomorphisms from the Galois conjugate curve. Indeed one can take the good extension Galois and the isomorphisms on the generic fibres extend to the good models. Inertia acts through automorphisms of $E_0$. On identifying $E_0$ with the base change of any model over $\mathbf F_p$, a Frobenius lift acts by ordinary Frobenius followed by an automorphism.

The values $u_r(A)$ are units and reduce to the corresponding discriminant ratios on the special fiber. In detail, for the isogeny $\phi:E\to E/A$ and a differential $\omega$ take $\phi^*\omega'=\omega$. Then $u_r(A)=\Delta(E/A,\omega')/\Delta(E,\omega)$ by the complex lattice formula of the cuspidal norm theorem, so it is independent of the initial differential. Both discriminants are units for integral generators after good base change since $r$ is a unit. In particular if the reduced kernel is that of a degree-$r$ endomorphism with differential multiplier $\alpha$, the reduced value is $\alpha^{12}$ by the scaling law of the discriminant.

If $\bar J\notin\{0,1728\}$, the automorphisms are signs, so the decomposition action on lines is unramified and is exactly the projective Frobenius action for the chosen $\mathbf F_p$-model. The finite-field assertion and formula (2) of the cuspidal norm theorem now apply verbatim to the original lines. The remaining cases can be treated directly.

## 2. Two special fibers

For $\bar J=1728$, let $i$ be an automorphism of order four. The endomorphism $1+i$ has degree two as its dual is $1-i$ and their product is multiplication by two. Its kernel is unchanged by replacing $i$ by $-i$, as these endomorphisms are associates. The kernel is therefore fixed by the full decomposition group, and gives an original line with completion $\mathbf Q_p$. Writing $i$ also for the differential multiplier, we get
$$
                 \bar u_2=(1+i)^{12}=-64,\qquad
                 \bar V_2=(-64)^3/(-2^{12})=64 .
$$
The norm class has order $\operatorname{ord}_p(64^2)$, which is at least $\log(p+1)/\log(64^2)$.

For $\bar J=0$, let $\omega$ be an automorphism of order three. The two endomorphisms $3+\omega$ and $3+\omega^2$ are dual and their product is multiplication by seven, so each has degree seven. Their kernels are different since their difference has degree three. Every geometric automorphism commutes with both, as the automorphism group is cyclic of order six. Thus inertia fixes both lines separately, and Frobenius preserves the pair as it preserves the set of order-three automorphisms. These two actual lines give unramified places of degree one or two. The product of their reduced $u_7$ values is $7^{12}$ by the differential formula. Consequently the product of their reduced $V_7$ values is
$$
                           (7^{12})^8/7^{24}=7^{72}.
$$
The two lines make one or two Frobenius orbits. In the latter case the two orbit-product orders need not individually control the order of their product linearly, but here the two lines must be exchanged. Indeed the chosen supersingular model over $\mathbf F_p$ has trace zero and Frobenius square $[-p]$. If Frobenius fixed the order-three automorphism it would fix its differential multiplier, so $p\equiv1\bmod3$. Then on a model $y^2=x^3+c$ the coefficient of $x^{p-1}$ in $(x^3+c)^{(p-1)/2}$ is nonzero modulo $p$, being a binomial coefficient times a power of $c$. Summing $(x^3+c)^{(p-1)/2}$ over $x\in\mathbf F_p$ shows the trace is nonzero modulo $p$, a contradiction. Hence Frobenius interchanges the automorphisms and their kernels. The norm class therefore has order $\operatorname{ord}_p(7^{144})\ge\log(p+1)/\log(7^{144})$ by (2) there.

In each case the orbit used is the local decomposition orbit of an actual geometric line in characteristic zero. Restricting a chosen $p$-adic embedding to its field of definition supplies the place in the statement. All the evaluations thus concern global divisor classes of the original point.
