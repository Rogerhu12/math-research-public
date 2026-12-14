# R4352 — The first Hecke extraction of the genuine Rankin row has exact filtration $p+r$ before the return to the cubic Hecke weight

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-first-hecke-extraction-of-the-genuine-rankin-row-has-exact-filtration-p-plus-r-before-the-return-to-the-cubic-hecke-weight.md)。以下保留全部证明正文。

# The first Hecke extraction of the genuine Rankin row has exact filtration $p+r$ before the return to the cubic Hecke weight

Work with the same two fixed Fermat colors and the [good-level Rankin rows](../notes/2026-12-14-the-actual-inert-rubin-quotient-is-one-common-old-betti-functional-on-two-entirely-good-level-hecke-rows-at-every-precision.md). Put $F=\theta(D^{pr-1}\bar\alpha)$, $s=\theta(D^{r+1}\alpha)$, $B=F E_N$, and reduce at the specified inert prime. Thus $r=i(p+1)/3$ for $i=1,2$. Write $U,V,\vartheta$ for index extraction, index multiplication, and $q\,d/dq$, respectively, where $q$ here is the Fourier variable. Let $w$ denote Katz filtration at the fixed prime-to-$p$ level, using a fixed finer $\Gamma_1$ level of order at least five to remove stabilizers if necessary.

For all sufficiently large study primes in the indicated family one has
$$
   w(F)=pr,\qquad w(B)=pr+1,\qquad w(UB)=p+r.                       \tag{1}
$$
In particular the first extraction never vanishes, for the original color as well as for the reference. If the second extraction survives, then
$$
                         w(U^2B)=r+1.                                \tag{2}
$$
It is this last extraction whose specified characteristic-zero projection occurs in the original Rubin quotient. Equation (1) puts the actual intermediate form strictly above that weight.

## Filtration of the CM factor

We use the [Katz theta theorem, *A result on modular forms in characteristic $p$*](https://web.math.princeton.edu/~nmk/old/modformcharp.pdf). Multiplication by the Hasse invariant $A$ of weight $p-1$ preserves Fourier expansions. It has simple zeros precisely at the supersingular points. A nonzero holomorphic form of weight $a$ has filtration congruent to $a$ modulo $p-1$. If $p\nmid w(f)$ then $w(\vartheta f)=w(f)+p+1$. In general this is an upper bound when $\vartheta f\ne0$. All these statements apply after pullback to full level, hence also at the fine $\Gamma_1$ level and for the original nebentype. Passing to a finer prime-to-$p$ level leaves Hasse divisibility unchanged, since it can be tested on the supersingular divisor.

We have $\vartheta F=s$ from the two ideal characters and the norm, including the zero coefficients at indices divisible by $p$. The form $s$ is normalized, of weight $r+2<p-1$ for all sufficiently large $p$. Its filtration is exactly $r+2$. If $p$ did not divide $w(F)$ the exact theta rule would give filtration at least $p+1$ for $s$. Thus $w(F)$ is a multiple of $p$ and is congruent to $r$ modulo $p-1$. It is positive and at most $pr$. The only possibility is $pr$.

## Why multiplication by the fixed Eisenstein series adds one

We record a useful fixed-divisor fact. On a fixed fine modular curve, let $Z$ be a finite set of characteristic-zero noncuspidal geometric points, including all lifts of its images on a coarser level if desired. For every sufficiently large $p$, a prime-to-level Hecke eigenform whose restriction to the supersingular divisor is nonzero cannot have that restriction supported entirely in the reductions of $Z$. The form and its weight can vary with $p$. For the assertion it suffices to be an eigenform for a single suitable prime $\ell$ depending only on $Z$ and the level, at every level component under consideration.

To prove it, fix, for each isogenous pair of underlying elliptic curves in $Z$, an isogeny between them. Choose a good prime $\ell$ coprime to these degrees, the fine level, and the conductors of all the CM orders involved, which is inert in every imaginary CM field on the finite list. Such primes exist by applying Chebotarev to the class of complex conjugation on the compositum of those fields. For any underlying old curve $C$ choose an $\ell$-neighbor $C'$ and the dual $\ell$-isogeny back to $C$. No other subgroup of $C'[\ell]$ gives a quotient isomorphic to an old curve. Otherwise the two steps from $C$ with different middle kernels give a cyclic isogeny of degree $\ell^2$ from $C$ to an old curve $C''$. Composing with a fixed prime-to-$\ell$ isogeny back to $C$ would give an endomorphism of $\ell$-adic degree valuation two that is primitive on the $\ell$-adic lattice. For $\operatorname{End}(C)=\mathbf Z$, it is divisible by $\ell$. For a CM $C$, its norm has valuation twice the valuation of the element in the unramified quadratic local order, so it is again divisible by $\ell$. This contradicts primitivity. The intermediate $C'$ itself is not old: an isogeny of degree $\ell$ to an old curve would yield an endomorphism of odd $\ell$-adic degree valuation in the same way.

There are only finitely many curves and isogenies in this argument. After extension to one number field and removal of finitely many primes, good reduction, distinct geometric points, and the lists of all $\ell$-subgroups and their endpoints specialize as stated. Use a fine $\Gamma_1$ marking of order prime to $\ell$. Given the marked point on $C$, choose its unique prime-to-$\ell$ lift on $C'$ of the same fixed order along the dual isogeny. There is then no determinant-component restriction on $\ell$. If the value of a Hecke eigenform at this supersingular marked $C$ were nonzero and its support there were entirely old, evaluation of $T_\ell$ at $C'$ would have exactly one nonzero summand. Its differential transport and normalization are units at $p$. Its claimed eigenvalue multiple of the form at $C'$ is zero. This proves the fixed-divisor fact. It does not require a bound on the eigenvalue or on the weight.

Apply this to the noncuspidal zeros of the fixed nonzero $E_N$. For all large $p$ their reductions contain every supersingular zero of $E_N$: spread out its finite zero divisor on the fixed proper modular curve, omitting the finitely many primes with vertical divisors or bad reduction. Since $w(F)=pr$, the form $F$ of that very weight has some nonzero supersingular value. It is a Hecke eigenform away from the old level. The fixed-divisor fact gives a supersingular point at which both $F$ and $E_N$ survive. Therefore $A$ does not divide their product. Its filtration is the full weight $pr+1$.

## The two extractions

Starting from $w(B)=pr+1$, the weights immediately before the first $p-1$ applications of $\vartheta$ are congruent modulo $p$ to $1,2,\ldots,p-1$. The exact rule applies successively and yields
$$
                w(\vartheta^{p-1}B)=pr+1+(p-1)(p+1)=p(r+p).
$$
Use $VUB=B-\vartheta^{p-1}B$ on Fourier expansions. The two terms on the right have distinct filtration and can be placed in the same weight by a Hasse power. Their difference has the larger filtration, as is seen on the supersingular divisor at that weight. Furthermore $w(Vf)=p\,w(f)$: in geometric terms this is a $p$th power after an inverse coefficient Frobenius, and the Hasse zeros are simple. This proves the last equality of (1).

For $C=UB$ one always has, when the extracted form is nonzero,
$$
              p\,w(UC)\le w(C)+(p-1)(p+1)=p^2+p+r-1.
$$
This uses the same Fourier identity with the upper theta bound, including the case when one of the theta iterates vanishes. Since $r<p$, one has $w(UC)<p+2$. Its congruence class modulo $p-1$ is $r+1$, by the good-level Hecke formula for $U$ on positive weights at least two. For large $p$, $2<r+1<p-1$, so (2) is forced. Equivalently (2) follows from the known low-weight lift, but the calculation here exhibits the intervening weight and the strict first drop.

A residual Hecke projector from weight $r+1$ cannot be applied as though the first extraction had already reached that weight. Also $U^2B=0$ in the entire old-level space is stronger than vanishing only at the chosen $g$-functional. Even for the reference, whose characteristic-zero functional is nonzero, (1) alone places no upper bound on the depth of that functional.
