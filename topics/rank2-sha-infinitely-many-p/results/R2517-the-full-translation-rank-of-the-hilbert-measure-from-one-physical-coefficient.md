# R2517 — The full translation rank of the Hilbert measure from one physical coefficient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-translation-rank-of-the-hilbert-measure-from-one-physical-coefficient.md)。以下保留全部证明正文。

# The full translation rank of the Hilbert measure from one physical coefficient

Use the [fixed tame level Katz measure](../notes/2026-12-12-a-fixed-tame-level-katz-measure-separating-every-integer-and-every-complete-inert-hilbert-reading.md) with $a=120$ and the fixed curve $E:y^2=x^3+225$. For example take $p,q\equiv11\bmod120$ with $p^m\mid q+1$, both sufficiently large. Use **one** odd character $\eta$ modulo $60$ with local signs equal to the old Atkin–Lehner signs at $2,3,5$. Write $\mathcal D=\mathcal D_\eta$ and
$$
         G=\mathbf Z_p^\times/\{\pm1\}=\Delta\times\Gamma,\qquad
         \Gamma=1+p\mathbf Z_p,\qquad \#\Delta=(p-1)/2.
$$
Let $W$ be the unramified coefficient ring, with residue field $k_0$.

Suppose one complete fundamental inert reading at the indicated conductor is nonzero modulo $p^m$. Divide $\mathcal D$ by its common $p$-power $p^e$ and put $b=m-e$, so the divided operator is over $W/p^b$. Then its kernel on locally constant functions on $G$ has finite length. More precisely the reduction after division to $k_0$ has, on functions modulo $p^s$, exact image dimension
$$
                     \sum_{\chi\in\widehat\Delta}
                        \max(p^{s-1}-h_\chi,0),                      \tag{1}
$$
with **every** $h_\chi$ finite. For large $s$ the sum of the $h_\chi$ is the dimension lost from the full space. At precision $b$ the length lost is at most $b\sum_\chi h_\chi$. The same conclusions with possibly larger finite defects hold if one uses only the translates of a single coefficient functional attaining the minimum valuation $e$. In particular every tame component is detected. If there is no nonzero fundamental reading the measure is zero.

## Translation on the actual measure

For $z\in\mathbf Z_p^\times$ let $[z]$ denote the action on functions on the ordinary trivialization tower in the convention acting on weight $w$ by $z^w$. Then
$$
                        [z]\mathcal D(f)=z\,\mathcal D(f(z\,\cdot)).
                                                                    \tag{2}
$$
Indeed the approximation of $f$ by an even polynomial in the construction uses the monomial of degree $L+1$ in weight $L+2$. Applying $[z]$ multiplies that monomial by $z^{L+2}$, with the same denominator bound and approximation error. This proves (2), even for the functions obtained using divided congruences. We use here the ordinary tower and its expansion principle as in [Katz, §§1.1–1.2](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf). In particular the action is invertible and the kernel is translation invariant. The same holds after division by a common power, either by saturation of integral expansions or by applying (2) and the expansion principle modulo the relevant smaller powers.

To see that a fixed $\eta$ works, at a fundamental discriminant take the eight split old ideal markings. Transport through the old prime-power isogeny reverses the corresponding local scalar residue and multiplies the reading by the Atkin–Lehner sign, as in the [sign calculation](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md). It preserves the crystalline type because the isogeny has degree prime to $p$. The relative logarithm is transported up to a constant, killed by the zero neighbor trace. Thus the eight summands in the character projection agree, up to the single unit factor supplied by the initial marking. Cuspidal torsion has zero logarithm at our primes. The CRT and ball isolation of the Katz measure therefore give nonvanishing for this $\eta$. The reverse implication is the complete-order trace argument there.

## No collision after projection to principal units

Fix an index $k$ of the expansion and keep the nonzero terms. In the notation of that construction each atom has coordinate
$$
                        v=\frac{n+\sqrt{-B/a}}2,
                   \qquad B=pqk-a n^2>0.
$$
The sign of the square root is determined by the unit chart. After combining opposite integers, **distinct atoms have distinct projections to $\Gamma$**. Indeed a collision would give a root of unity as a ratio. In a common algebraic closure the ratio belongs to the compositum of the two imaginary quadratic fields of square classes $-aB_1,-aB_2$. Each $B_i$ is prime to $30$ by the unit marking and old local norm conditions. Both quadratic fields therefore ramify at five, since $a=120$ has odd valuation there. In their compositum the only possible additional quadratic field is real. Hence neither $\mathbf Q(i)$ nor $\mathbf Q(\sqrt{-3})$ occurs. In an extension of degree at most four and Galois group of exponent at most two, every root of unity other than $\pm1$ would force one of these fields: the allowed orders divide $24$ by the exponent condition on the cyclotomic Galois group. Thus the ratio is $\pm1$. The inverse formula
$$
                         n=v+pqk/(4av)
$$
now gives the same pair, proving the claim.

Each coefficient defines an atomic measure $\mu_k$ on $G$ and hence an element of $(W/p^m)[[G]]$. The common power in the statement is the minimum of the valuations of all atom masses, since locally constant functions separate any finite set. Choose a coefficient with a mass of this valuation. After dividing, its residual measure has nonzero projection to **each** character of $\Delta$: at every projected atom the sole mass is multiplied by a unit. Distinct elements of $\Gamma$ give linearly independent point masses on a finite list, by passing to a sufficiently deep finite quotient. This argument avoids a possible failure of a character projection caused by multiple atoms in one fiber.

## The exact rank formula

Choose a topological generator of $\Gamma$ and identify $k_0[[\Gamma]]=k_0[[T]]$ by sending that generator to $1+T$. For each $\chi$ define $h_\chi$ to be the minimum order in $T$ of the corresponding projected coefficient measures after division and reduction. Use the dual character for functions if required by the pairing convention. These orders are finite by the single coefficient just found. At level $s$ the algebra is $k_0[T]/T^{p^{s-1}}$. The span of the coefficient measures on this finite quotient is exactly the ideal they generate. Indeed its annihilator under the perfect pairing with functions is the kernel of the restricted operator, which is translation invariant by (2). By finite duality the span is translation invariant as well. Ideals in each projected algebra are just the powers of $T$, giving (1).

Using only the translates of our chosen coefficient replaces the minima by the orders for this coefficient, with the same proof. At precision $b$ the length of the cokernel of the span inside the finite group ring is at most $b$ times its residual codimension. Filter that cokernel by powers of $p$, each successive quotient being a quotient of the first. Finite duality over $W/p^b$ identifies this length with the kernel length on functions. The nested kernels therefore stabilize with bounded length, as asserted.

There is a separate elementary bound to detect a whole ball without computing $h_\chi$. If an atom of minimum valuation occurs at index $k$, take any $s$ with $p^s>2\sqrt{pqk/a}$. Then **every** ball in $G$ at depth $s$ has image of exact order $p^b$ in the original measure. One ball does by isolation at that index, and all are translates by (2). This also holds at every finer depth. These are statements about the entire modular expansions of the ball images. Individual coefficients at a common index need not all be nonzero.

Nonvanishing, finite defect in (1), and unbounded residual ranks after removing the common power thus describe the same test at one study prime. Infinitely many different successful study primes still require a lower bound on the actual unnormalized readings.
