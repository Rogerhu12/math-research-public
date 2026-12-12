# Exact Legendre disk factorization with a common vertical bound

Use the family and geometric targets $\mathcal T$ of [the collision theorem](R2119-a-small-total-height-and-a-uniform-collision-set-for-all-horizontal-theta-targets.md), and its notation $W_m,e_m(x),\mathcal B$. Let $\lambda$ denote the Legendre coordinate given by the ordered elliptic two-torsion induced by the eight-frame, with the convention that the marked finite branch points are $0,1,\lambda$. The same convention is used on every fibre. Write $\lambda_x$ for its value at $x$. The map to the $j$-line is given by
$$
                 j=256(1-\lambda+\lambda^2)^3/
                                (\lambda^2(1-\lambda)^2).
$$
At any $q\nmid2p$, elliptic potential good reduction is equivalent to $\lambda,1-\lambda$ both being units by this formula.

**Theorem (proved).** Work at any such potentially good point $P$ on the modular family, with $W_m(P)\ne0$. Use $v_q(q)=1$ at the chosen embedding. The marked special point gives a disk $\mathcal D$ over the unramified base on which
$$
   v_q(W_m(P))=c_m(\mathcal D)+
             \sum_{x\in\mathcal T\cap\mathcal D}
                       e_m(x)v_q(\lambda(P)-\lambda_x).            \tag{1}
$$
Terms with $e_m(x)=0$ are omitted. Distinct geometric points in the disk have distinct $\lambda$. The constant is a nonnegative integer and
$$
           \sum_{q\nmid2p} \max_{\mathcal D,m} c_m(\mathcal D)
                                   \log q\ll p^2\log(2p).          \tag{2}
$$
Consequently outside a fixed set of rational primes of total logarithm $O(p^2\log(2p))$, at a product special fibre any two strictly positive valuations of nonzero marked values $W_m(P)$ are within a factor of the absolute contact bound $M$ of [the horizontal theorem](R2119-uniform-theta-contact-and-the-horizontal-hyperelliptic-divisor.md). The fixed set depends only on the profile and level.

## 1. The finite étale chart

Over the base $U=\mathbf P^1-\{0,1,\infty\}$ with $2p$ inverted, use the equation $Y^2=X(X-1)(X-\lambda)$. The eight-frame extending the prescribed two-frame and the Cartan matrix on the $p$-torsion form a finite étale choice, since these torsion schemes have invertible order. Divide by simultaneous negation of the frame, which is free and leaves the operator alone. This is a finite étale model of the open level problem over $U$. Indeed locally for the étale topology one recovers the displayed Legendre equation from an ordered two-frame by translating and scaling the branch points of the double cover and taking a square root of the leading coefficient. The only automorphisms preserving all branch labels are the two deck signs, since a projective transformation fixing three distinct points is the identity. Thus this construction also works at the elliptic $j$-values and in residue characteristic three.

The marked sections divided by the elliptic discriminant squared are regular functions on this model. The graph isogeny has invertible degree and the quotient is an abelian scheme. Its pullback on invariant differentials is an isomorphism and the elliptic discriminant is nowhere zero in a primitive differential. The individual evaluation construction over $\mathbf Z[1/2]$ and sign invariance are in [the individual mass theorem, §1](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md). By finite étaleness each closed geometric point gives a completed local chart over $W=W(\overline{\mathbf F}_q)$ of the form $W[[z]]$ where $z=\lambda-\lambda_0$ for a lift $\lambda_0$ of the residue value. Each $\lambda$ in that disk determines just one point in this sheet by Hensel lifting.

In the chart, divide out the largest power $q^{c_m}$ in the series of $W_m$. It is finite since the generic function is nonzero on every component. By Weierstrass preparation the remaining series is a unit times a monic distinguished polynomial, allowing degree zero. Its geometric roots are precisely the zeros in this disk, with the characteristic-zero orders there. Indeed each root yields a point by the étale chart, and every zero of the nonzero generic function on the algebraic curve is algebraic over the ground number field. Translation to any such point preserves orders because $\lambda$ is a parameter. This gives (1). The integer $c_m$ is the vanishing order along the unique special component through the point. To see this, reducing successively modulo $q$ detects whether the residual function vanishes identically in the special local ring, which injects into its completion. A nonzero function on an irreducible component has nonzero germ even at its isolated zeros. Thus $c_m$ is constant throughout that component.

## 2. One test fibre controls every vertical order

Choose a single root of unity $\lambda_*$ of two-power order greater than one, avoiding all finitely many $\lambda_x$ for $x\in\mathcal T$. It and $1-\lambda_*$ are units at every odd prime. Also $h(j(\lambda_*))=O(1)$ by the rational expression above. Use all geometric points over the conjugates of $\lambda_*$, taking account of the following degree normalization.

At a given odd $q\ne p$ and a fixed embedding, **each** conjugate of $\lambda_*$ has a fibre meeting every geometric special component. Indeed each component of the special finite étale cover maps surjectively to the connected base, since the image of a component is open and closed. Its fibre points lift uniquely over the chosen conjugate. Hence for every conjugate $\zeta$,
$$
        \max_{\mathcal D,m}c_m(\mathcal D)
             \le \sum_{P:\lambda(P)=\zeta}\sum_m v_q(W_m(P)).
$$
All summands are nonnegative and finite. Average over the conjugates $\zeta$. The collection on the right is then Galois stable, so after summing with $\log q$ the result is bounded by the corresponding average sum of heights of $W_m(P)$. Those heights are $O(\log(2p))$. In fact $j(P)$ has bounded height, so the fixed-level bound (3) of the collision theorem controls $h(W_m/W_l)$ for every pair. For a direct bound on the individual values one can use the following argument. At finite places over odd primes $j(P)$ is integral, including at $p$, so the potentially good bound of [the pairwise height theorem, §1](R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md) applies. At two, $v_2(1-\zeta)=1/\varphi(\operatorname{ord}\zeta)\le1$ and $v_2(j(P))=8-2v_2(1-\zeta)\ge6$, since $1-\zeta+\zeta^2$ is a unit. Thus $j(P)$ is integral everywhere. The same potentially good bound with bounded dyadic loss and the archimedean bound (3) there prove $h(W_m(P))\ll\log(2p)$. The number of points above each conjugate is $O(p^2)$ by the degree of the family. This proves (2), independently of the order of the chosen root of unity.

## 3. Comparing all positive valuations away from collisions

Exclude $2,p$, the primes of positive vertical order, and the set $\mathcal B$ in the collision theorem. Fix a disk with two marks positive at the given point. Each mark vanishes at the common special point. At any horizontal zero in that disk no extra mark can vanish on specialization by the exclusion of $\mathcal B$. Thus all the marks vanishing at the special point vanish at **each** of these horizontal zeros. Conversely vanishing in characteristic zero specializes to vanishing in the closed fibre by integrality. It follows that all positive valuations in (1) sum the very same distances with coefficients in $[1,M]$. This gives the stated comparison, and in particular applies to all vanishing marks on a product.
