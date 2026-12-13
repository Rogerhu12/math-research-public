# R3296 — Almost all height in each primitive Miller shift is squarefree and its rational primes read the original cyclotomic Frobenius digit

**状态：已证明（以文内引用的 sharp higher abc 定理为输入的推论；单列该外部依赖）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-almost-all-height-in-each-primitive-miller-shift-is-squarefree-and-its-rational-primes-read-the-original-cyclotomic-frobenius-digit.md)。以下保留全部证明正文。

# Almost all height in each primitive Miller shift is squarefree and its rational primes read the original cyclotomic Frobenius digit

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and take the original strong ordinary split study ray with its usual finite exclusions. Write $N=p^b$, $F=K(A[N])$, and let $Y_b\in A(F)$ be the integer [Stickelberger numerator of the fixed descending graph](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md). Put $t_b=\min(b,k_p)$ with $k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty]$, allowing infinity. Choose a generator $S$ of the CM torsion line dual to the active Kummer line of $Y_b$. The convention is $S\in A[\bar\pi^b]$ in the [one-sided Miller comparison](../notes/2026-12-13-one-cyclotomic-miller-product-of-the-original-graph-and-two-fixed-rational-point-values-give-the-same-unramified-kummer-radical.md).

Let $W_0=[N](0,15)$, a nonzero rational point of order three. Fix a sufficiently large positive integer $m$, independently of $p,b$, and omit its prime divisors. Take a function $f_S$ on $A/F$ with divisor $N[S]-N[O]$ and form the number
$$
                 x=\frac{f_S(W_0+[m]Y_b)}{f_S(W_0)}\in F^\times .
$$
For every primitive $N$th root $\zeta\in F$, let $\mathcal P_\zeta$ consist of primes $\mathfrak q$ of $F$ away from $30p$ with $\operatorname{ord}_{\mathfrak q}(x-\zeta)=1$. Then, as $N\to\infty$, uniformly in the primitive angle,
$$
 \frac{1}{[F:\mathbf Q]}\sum_{\mathfrak q\in\mathcal P_\zeta}\log N\mathfrak q
                  =(1+o(1))h(x),\qquad
              h(x)\asymp_A N\widehat h_A([m]Y_b).                         \tag{1}
$$
The sets $\mathcal P_\zeta$ are pairwise disjoint. For every rational prime $q$ under one of them,
$$
                 q^{p-1}\equiv1\pmod {p^{1+t_b}} .                        \tag{2}
$$
In particular if the original usual primary is infinite, all these rational primes belong to the $p-1$ Teichmüller classes modulo $p^{b+1}$. A prime violating this last condition at any one depth proves that the usual primary is finite.

Let $\mathcal Q$ be the set of rational primes under the union. For absolute positive constants after fixing this curve and its normalizations,
$$
 \sum_{\substack{q\in\mathcal Q\\q>c\,N p^{t_b}h(x)}}\log q\gg N h(x).    \tag{3}
$$
In the infinite case this forces rational prime factors exceeding a constant times $N^3\widehat h_A([m]Y_b)$. The result controls the support and its size, while the decision between finite and infinite still requires a prime outside the last set of congruence classes.

## Uniform height and the divisor outside the study primes

Each $Y_b$ is nontorsion by the [occupation of the faithful conductor shell](../notes/2026-12-13-every-integral-lift-of-the-fixed-curve-stickelberger-division-has-large-fourier-mass-on-each-genuinely-occupied-conductor-shell.md): on that shell $X_b$ has nonzero projections, and at least one has nonzero Stickelberger multiplier. All $Y_b$ belong to $A(K^{\rm ab})$, where [Baker's theorem](https://doi.org/10.1155/S1073792803212083) gives a fixed positive lower bound for nontorsion heights. The [Miller radical height theorem](../notes/2026-12-13-the-exact-miller-radical-on-the-original-division-fiber-has-canonical-height-up-to-an-absolute-additive-constant.md) gives
$$
                |h(x)/N-\widehat h_A([m]Y_b)|\le C_A .
$$
Choose $m$ large enough to make the height on the right-hand side of the comparison at least $2C_A+1$ for every level. This proves the second assertion in (1), in particular $h(x)\gg N$.

At every good $\mathfrak q\nmid 30p$, the valuation of $x$ is a multiple of $N$. Indeed local intersection with $[S]-[O]$ gives integral multiplicities on the smooth model. The vertical scalar in the principal-divisor formula for $f_S$ cancels on taking the ratio. Both evaluation points are defined over $F$ and avoid the divisor. Thus the normalized sum of $\log N\mathfrak q$ over good places at which $x$ has a nonzero valuation, with multiplicity discarded, is at most $2h(x)/N$.

The field bounds needed below are
$$
                [F:\mathbf Q]\ll_A N^2,\qquad \log\operatorname{rd}(F)\ll_A\log(2N).
$$
Indeed the ordinary CM image over $K$ lies in $(\mathcal O_K/N)^\times$. By the CM character formula the torsion field has conductor dividing the product of a fixed ideal with $N\mathcal O_K$: a principal generator congruent to one modulo this product acts trivially. The conductor-discriminant formula for this abelian extension bounds its logarithmic root discriminant by the logarithm of the ray modulus norm plus a constant.

## The verified varying-field input

For any number field $F$, write $R_F(a,1-a,-1)$ for the sum of $\log N\mathfrak q/[F:\mathbf Q]$ over the prime ideals at which the three valuations differ, each prime counted once. For any fixed $\epsilon,u>0$ the applicable uniform inequality is
$$
 h(a:1-a:-1)
 \le (1+\epsilon) R_F(a,1-a,-1)
       + C_{\epsilon,u}[F:\mathbf Q]^u(1+\log\operatorname{rd}F).        \tag{4}
$$
Here $a\ne0,1$. Use the independently compared declaration
`OAI.NumberTheory.Vojta.Unbounded.sharp_higher_abc` with $n=2$, relative degree bound $1$, both fields equal to $F$, and the three displayed coordinates. The exceptional polynomial is exactly $1$, the relative ramification charge is zero, and the base cost is exactly the one displayed. The [pinned solution](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/SharpHigherAbc.lean) has Git blob `2d647d21bcbf2b213c548f38fda97186ba37f49f`. The [independent verification record](https://math.mit.edu/~drew/abc/#SharpHigherABC) prints the precise hypotheses and the definitions of height, radical and base cost. The solution's import closure contains 883 modules beyond the standard dependencies. Both Comparator versions and the independent kernels accepted this entry. The fixed-field version with an unspecified field-dependent constant would be insufficient here.

Apply (4) to $a=x/\zeta$; it has height $h(x)$ and differs from both $0$ and $1$. At finite places outside the zeros and poles of $a$, the radical counts exactly the positive valuations of $1-a$. The total contribution to the radical at primes over $30p$ is $O(\log(2p))$. Write $R^+$ for the truncated positive contribution of $1-a$ away from these primes. Taking, for example, $u=1/8$ gives
$$
 \frac{h(x)}{1+\epsilon}
        \le R^+ +2h(x)/N + O_{\epsilon,A}(N^{1/4}\log(2N)).
$$
The positive valuations with full multiplicities sum to at most $h(1-a)\le h(x)+\log2$ in this normalization. The positive contribution from exponent exactly one is at least $2R^+-h(1-a)$, since each exponent at least two has $2-v\le0$. This proves the lower bound in (1) by first fixing an arbitrary $\epsilon>0$ and then taking $N$ sufficiently large. The upper bound is $h(x)+\log2$. Each bound is uniform in $\zeta$. Distinct $p$-power roots of unity have distinct reductions away from $p$, proving disjointness.

## The Frobenius digit and the rational-prime estimate

By Tate evaluation, replacing the degree-zero divisor or multiplying $Y_b$ by $m$ prime to $p$ preserves the order of its Kummer character. The above one-sided comparison gives this order precisely $p^{b-t_b}$. At a prime $\mathfrak q\in\mathcal P_\zeta$ the local character of $F(x^{1/N})/F$ is unramified. On arithmetic Frobenius its value, under the convention $\beta\mapsto\operatorname{Fr}(\beta)/\beta$, is
$$
              \bar x^{(N\mathfrak q-1)/N}
                   =\bar\zeta^{(N\mathfrak q-1)/N}                       \tag{5}
$$
in the residue roots of unity. The exponent is integral since $\mu_N\subset F$. Primitivity now forces $p^{b+t_b}\mid N\mathfrak q-1$. Write $N\mathfrak q=q^f$. The field $F$ is normal over $\mathbf Q$ and its subgroup over $K$ has exponent dividing $(p-1)p^{b-1}$. On passing to the index-two group over $\mathbf Q$, the $p$-part of $f$ is still at most $p^{b-1}$. For $q\ne p$, lifting exponents in $q^{(p-1)f}-1$ therefore gives
$$
 b+t_b\le v_p(q^{(p-1)f}-1)
       =v_p(q^{p-1}-1)+v_p(f)\le v_p(q^{p-1}-1)+b-1 ,
$$
which proves (2). The congruence has precisely $p-1$ classes modulo $p^{1+t_b}$.

In (1) sum over the $\varphi(N)$ primitive angles. For each rational $q$ the total contribution from all its prime ideals and all angles is at most $\log q$, since $\sum_{\mathfrak q\mid q}f_{\mathfrak q}/[F:\mathbf Q]\le1$. Thus $\sum_{q\in\mathcal Q}\log q\gg Nh(x)$. Put $M=p^{1+t_b}$. At $Z=cNp^{t_b}h(x)$, we have $Z/M=cNh(x)/p\gg cN$, since $p\le N$ and $h(x)\gg N$. Also $\log Z/\log(Z/M)$ stays bounded for sufficiently large $N$, since $M\le N^2$. The Brun–Titchmarsh inequality on the $p-1$ permitted classes consequently bounds their total $\log q$ up to $Z$ by $C Z/p^{t_b}$. Choosing a sufficiently small fixed $c>0$ leaves the lower bound asserted in (3). [Montgomery and Vaughan, *The large sieve*, Theorem 2](https://doi.org/10.1112/S0025579300004708).
