# R3124 — A single prime-square Fourier coefficient in the opposite degree-p ray field has the exact original Katz pole and logarithmic height

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-prime-square-fourier-coefficient-in-the-opposite-degree-p-ray-field-has-the-exact-original-katz-pole-and-logarithmic-height.md)。以下保留全部证明正文。

# A single prime-square Fourier coefficient in the opposite degree-p ray field has the exact original Katz pole and logarithmic height

Let $A=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, $f=90$ and let $G$ be the [original marked rational function](../notes/2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). Fix a sufficiently large split prime $p$ on the strong old ray, and put $n=p^2$. Choose generating points $T\in A[\mathfrak p^2]$, $Q=\bar T\in A[\bar{\mathfrak p}^2]$ using complex conjugation. Put $\zeta=e_n(T,Q)$, which is primitive. In $H=(1+p\mathbf Z_p)/(1+p^2\mathbf Z_p)$ write $[u]$ for the class of the principal-unit part of $u$. Define an algebraic group-ring element
$$
 S=\frac1{p^2}\sum_{b,u\in(\mathbf Z/p^2)^\times}\sum_{z\bmod p^2}
                \zeta^{-uz}G(zT+bQ)\,[ub]=\sum_{i\bmod p}s_i[\gamma]^i,
 \qquad \gamma=1+p.                                                      \tag{1}
$$
Its coefficients are conjugate in $L=K(A[\bar{\mathfrak p}^2])^{\mu_{p-1}}$, the degree-$p$ opposite ray field. Their trace is zero. They are integral at all marked $\mathfrak p$-places. There is a fixed positive integer $c_G$ independent of $p$ such that $c_G p s_i$ is globally integral. Moreover **$h(s_i)\ll\log p$** for absolute logarithmic height. At the unique prime $\mathfrak P$ of $L$ over $\bar{\mathfrak p}$, with $\operatorname{ord}_{\mathfrak P}(p)=p$, they satisfy
$$
  \begin{cases}
   \operatorname{ord}_{\mathfrak P}(p s_i)=\lambda+1,&
           \lambda=\lambda(\mathcal K_A^-)<p-1,\\
   \operatorname{ord}_{\mathfrak P}(p s_i)\ge p,&\lambda\ge p-1.
  \end{cases}                                                           \tag{2}
$$
Here $\lambda$ is even and at least two. Thus the exact pole of order $p-3$ of any one $s_i$ is equivalent to the original anticyclotomic degree being two and implies finiteness of the entire usual primary. The [norm-unit Fermat quotient](../notes/2026-12-13-sharp-linear-height-for-the-first-anticyclotomic-norm-unit-and-quadratic-height-for-its-global-fermat-quotient.md) instead has height of order $p^2$. Formula (1) uses a finite additive Fourier transform of a fixed elliptic function and has no multiplicative norm of growing height.

## Galois descent and marked interpolation

A Galois element with division multipliers $(c,d)$ sends $\zeta$ to $\zeta^{cd}$. Reindexing $z'=cz$, $b'=db$, $u'=du$ in (1) sends the whole table to $[d]^{-2}S$. The exponent $-2$ induces an automorphism of $H$; all coefficients thus descend to the indicated field and are a single Galois orbit with multiplicities allowed. The ray character is unramified away from the opposite study prime: old inertia has bounded prime-to-$p$ image, disconnected tame factors have been removed, and the CM reciprocity and class-number-one calculation identify its conductor as $\bar{\mathfrak p}^2$. Thus its opposite local extension is totally ramified cyclic of degree $p$ and conductor exponent two.

At the marked place choose the ordinary multiplicative coordinate carrying $\zeta-1$ to $T$, possible by changing a generator by a $p$-adic unit. The finite additive inversion in (1) is the mass at $u\bmod p^2$ of the bounded measure with transform $G(\iota(v)+bQ)$. In particular it is integral there. At a wild character $\eta$ of $H$, evaluating $[ub]$ gives the connected and opposite weight $\eta$ simultaneously. The opposite transition scalar of the physical measure and the change from the standard opposite generator are units at this specialization. The [physical diagonal theorem](../notes/2026-12-13-the-genuine-anticyclotomic-square-at-inverse-weight-from-one-connected-layer-and-three-opposite-layers-of-elliptic-units.md) therefore identifies $S(\eta)$ with $\mathcal K_A^-(\eta)$ up to units, including at $\eta=1$. In particular $S(1)=0$ and the trace of each coefficient is zero. At each primitive $\eta$ the marked valuation is $\lambda/(p-1)$ if $\lambda<p-1$, and at least one otherwise. The statement also holds over all embeddings at the marked prime, since the Galois changes of generators change the character within the primitive orbit and the scalar by units.

## Moving to the ramified prime

Let $\tau(\eta)=\sum_{u\bmod n}^{\times}\eta(u)\zeta^u$ and extend a primitive $\eta$ by zero on nonunits. The ordinary Gauss calculation in (1) gives
$$
 S(\eta)=\frac{\tau(\eta)}{p^2}
       \sum_{z,b\bmod n}^{\times}\eta(b/z)G(zT+bQ),
$$
since $\eta(-1)=1$. Complex conjugation on the geometric summands interchanges $T,Q$, inverts the character values, and sends $G$ to a fixed sixth root times $G$. For the last assertion conjugate its sum of completed zeta translates: the lattice is conjugation-stable, $\bar\Omega/\Omega\in\mu_6$, and $t(\bar d)=\overline{t(d)}$. Replacing the summation index by $(\bar\Omega/\Omega)\bar d$ introduces only the constant marking unit. Interchanging $z,b$ then restores $\eta(b/z)$. Hence the geometric double sum has equal valuations at paired conjugate places. The Gauss sum belongs to $\mathbf Q(\mu_{p^2})$, which has just one prime above $p$, and has valuation one there by its product with the inverse-character Gauss sum. This proves the same primitive valuations of $S(\eta)$ at the opposite place. Since the augmentation is zero, finite Fourier inversion gives $p s_i$ integral there. At every place away from $p$ a fixed $c_G$ clears the denominators of all $G(zT+bQ)$: their reductions avoid the old pole sections, with bounded vertical clearance on a potentially good model at the finitely many old primes. Formula (1) proves the claimed global integrality.

We spell out the loss and the shift when passing from resolvents to one actual coefficient. After extending the opposite local base to the completed maximal unramified integers $I$, its totally ramified cyclic conductor-two degree-$p$ layer is $I[\zeta_{p^2}]^{\mu_{p-1}}$. Indeed local reciprocity identifies the two inertia characters up to automorphism of the order-$p$ quotient of the principal units. The possible unramified twist disappears over that base. Set $a=\sum_{d\in\mu_{p-1}}\zeta_{p^2}^d$. Its wild translates have trace zero. The tame-trivial analogue of [the integral primitive transform](../notes/2026-12-13-one-physical-elliptic-unit-logarithm-generates-the-integral-primitive-cyclotomic-reading-at-every-wild-depth.md) says that $a$ generates the full integral trace-zero lattice over $I[C_p]$, with only the norm relation. Here are the filtration details. In the characteristic-$p$ additive group ring with generator $1+t$ of order $p^2$, the span of primitive powers $(1+t)^u$ has one possible leading monomial of each degree $j\not\equiv p-1\bmod p$. This follows by using the first digit $1,\ldots,p-1$ and all remaining digits in $(1+t)^p$. Tame averaging keeps exactly the degrees divisible by $p-1$. Modulo the cyclotomic truncation $t^{p(p-1)}$ these become the orders $0,2,3,\ldots,p-1$ in the degree-$p$ field. Before truncation the tame-invariant primitive span is the regular wild cyclic module generated by the orbit sum $a$. Every valuation submodule is a power of its augmentation ideal, so these orders occur successively under powers of $\sigma-1$, for any generator $\sigma$. The $p-1$ surviving terms and saturation of the integral trace kernel prove the lattice assertion by Nakayama.

Choose the generator so that its translates order $s_i$; this may rescale the primitive character by a unit exponent. Since $p s_0$ lies in the integral trace-zero lattice, write it as $B(\sigma-1)a$ with $B$ integral of degree at most $p-2$. The resolvent of $a$ at each primitive character has valuation one, since it is a primitive Gauss sum of conductor $p^2$. The coefficient resolvents just computed show
$$
 v_p B(\eta(\sigma)-1)=v_p S(\eta')
$$
for a uniformly relabeled primitive $\eta'$. If $\lambda<p-1$, this is $\lambda/(p-1)$, so the first unit coefficient of $B$ has index $\lambda$. If all the valuations are at least one, then every coefficient of $B$ is divisible by $p$, by its degree bound and the distinct fractional valuations of the monomials of degree at most $p-2$. The listed filtration of $a$, and $\lambda\ge2$, now give (2).

## Archimedean size

In the fixed complex metric every argument among the $p^2$-division points lies at distance $\gg p^{-2}$ from the old poles. Since they are simple, every conjugate of every value $G$ in (1) has modulus $O(p^2)$. The number of terms and the rational denominator in (1) are polynomial in $p$; for example $|s_i|\ll p^5$ at every complex embedding, by counting $p(p-1)^2$ choices for $(u,b)$ at each fixed wild label and $p^2$ for $z$. The global integrality of $c_G p s_i$ therefore implies the logarithmic-height estimate. These bounds do not force the maximal allowed pole $p-3$ at infinitely many different study primes.
