# Inverse character pairs give one rational norm with the exact original marked valuations for arbitrarily large moving conductors and a simultaneous complex bound

Let $\mathcal P$ be any nonempty finite set of sufficiently large ordinary primes for $A:y^2=x^3+225$, avoiding the fixed numerators and denominators of $J_6,J_{12}$. Use the same original $G_0$, $J_n=\partial^nG_0(O)$, old character $t$, and first-layer resolvents $Z_{r,\chi}$ as in the [complete external tame norm](2026-12-13-a-whole-tame-norm-at-one-fixed-external-conductor-has-exactly-the-original-central-slope-at-every-ordinary-prime-and-exponential-decay-in-every-complex-embedding.md). The new split conductor $q=\lambda\bar\lambda$ can vary without any upper bound relative to the weight or study precision; take $q$ sufficiently large depending on $\mathcal P$ and different from its members. Write $H=(\mathcal O_K/\lambda)^\times/\mu_6$, $h=(q-1)/6$ and take any generator of $A[\lambda]$ for the evaluations. We construct $V_{q,n}^{\mathcal P}\in K^\times$ with positive rational norm $H_{q,n}^{\mathcal P}$. For $n\ge12$ a positive multiple of six,
$$
       |\log V_{q,n}^{\mathcal P}|\ll_{\mathcal P}
               q(\sqrt q-1)^{-n-1}                                    \tag{1}
$$
at both complex embeddings, using the logarithm near one. At each $p\in\mathcal P$ with $p(p-1)\mid n$, with no condition on the other members of $\mathcal P$,
$$
                v_p H_{q,n}^{\mathcal P}=4v_p J_n.                     \tag{2}
$$
This is an equality of actual valuations, uniform in every allowed $q$, at the original uncorrected moment. No finite Euler product is deleted. In particular even a fixed admissible $n$ allows $q\to\infty$ in (1) while keeping (2) exactly. The corrections use only products of opposite characters at the fixed weights zero, six and twelve, $J_{n+6}$, and old integers specified below. There is no denominator from the order of the tame quotient.

## The algebraic corrections

Put $W_{r,\chi}=Z_{r,\chi}Z_{r,\chi^{-1}}$. These products are individually independent of the marking generator and transform by permutation under coefficient conjugation. For each $\mathfrak p=(\pi)$ above the primes of $\mathcal P$, choose an ordinary integer $a_{\mathfrak p}$ congruent to $\pi/(p\,t(\pi))$ modulo $\mathfrak p$. This expression is integral at the specified prime since $\pi/p=1/\bar\pi$. Choose $e_{\mathfrak p}\in\mathcal O_K$ equal to one modulo $\mathfrak p$ and zero at every other prime in this fixed set. For $\chi\ne1$ set
$$
 \begin{split}
 C_{0,\chi}&=W_{0,\chi}\sum_{\mathfrak p}e_{\mathfrak p}
       (1-a_{\mathfrak p}\chi(\pi))(1-a_{\mathfrak p}\chi(\pi)^{-1}),\\
 C_{6,\chi}&=W_{6,\chi},\qquad C_{12,\chi}=W_{12,\chi}.
 \end{split}
$$
For $r=0,6,12$ define
$$
 B_{n,r,\chi}=
 \begin{cases}
    W_{n+r,\chi}+(J_{n+6}/J_6)^2(1-C_{r,\chi}),&\chi\ne1,\\
    J_{n+r}^2,&\chi=1.
 \end{cases}                                                          \tag{3}
$$
At the trivial character this removes exactly the known old scalar $\lambda^{n+r+1}/t(\lambda)-1$ from each resolvent; this identity follows from the original distribution at the conductor $q$. With $k_n=(n+6)!^2/(n!(n+12)!)$, put
$$
       V_{q,n}^{\mathcal P}=k_n^{2h}
           \prod_{\chi\in\widehat H}
                      \frac{B_{n,0,\chi} B_{n,12,\chi}}{B_{n,6,\chi}^2},
       \qquad H_{q,n}^{\mathcal P}=N_{K/\mathbf Q}V_{q,n}^{\mathcal P}.
$$
All products descend by the preceding marking invariance and Galois permutation. Formula (3) defines a product over characteristic-zero characters even if $p\mid h$; it makes no assertion that a trivial-character idempotent is integral at such a prime.

## Every nontrivial entry is a unit after the same marked scaling

At any chosen $\mathfrak p$ and every overlying coefficient place, $q$-division is étale and the finitely many germs of the original function at the translated points are integral. For $p-1\mid n$, $n>0$, the ordinary marked moment identity reduces on $\mathbf Z_p^\times$ using $x^n\equiv1\bmod p$, and on $p\mathbf Z_p$ using $x^n\equiv0\bmod p$. In the notation of the preceding note this gives, for $\chi\ne1$,
$$
   u_p^{-n}Z_{n+r,\chi}\equiv
         \left(1-\frac{\pi^{r+1}\chi(\pi)^{-1}}{p\,t(\pi)}\right)
                         Z_{r,\chi}\pmod p .
$$
Here $u_p$ is the common ordinary unit differential marking. This is the finite congruence version of the unit-restriction formula, obtained by summing the $p$ connected translations at the prime-to-$p$ point. It works over ramified coefficient rings as well. The Euler multiplier is congruent to one for $r=6,12$. The analogous unshifted congruence gives $u_p^{-n}J_{n+6}/J_6\equiv1\bmod p$. It follows directly from (3) that
$$
                    u_p^{-2n} B_{n,r,\chi}\equiv1\bmod p
                             \qquad(\chi\ne1,\ r=0,6,12).              \tag{4}
$$
In particular all these entries are units. The only remaining valuation at each marking equals
$$
       2h\,v_p k_n+2v_p J_n+2v_p J_{n+12}-4v_p J_{n+6}.
$$
When $p\mid n$ and $p>12$, $k_n=\prod_{i=1}^6(n+i)/\prod_{i=7}^{12}(n+i)$ is a unit. Also $J_{n+6},J_{n+12}$ are units by the same ordinary comparison to $J_6,J_{12}$. Both primes of $K$ over $p$ occur in the calibration, so taking the rational norm proves (2).

## All archimedean bounds with no upper restriction on the conductor

The genuine absolutely convergent Euler product gives, uniformly over all characters and all $l\in6\mathbf Z$ with $l\ge6$,
$$
             |Z_{l,\chi}|\asymp l!\, |f\lambda/\Omega|^{l+1},
 \qquad     |J_l|\asymp l!\, |f/\Omega|^{l+1}.
$$
The original complex grid with only fixed simple poles gives $|Z_{0,\chi}|\ll q$. Consequently $|C_{0,\chi}|\ll_{\mathcal P}q^2$ and $|C_{r,\chi}|\ll q^{r+1}$ for $r=6,12$. Comparing the correction in (3) with $W_{n+r,\chi}$ by the displayed bounds shows a relative difference
$$
                 O_{\mathcal P}((n+6)^{12}q^{1-n})
$$
for each nontrivial entry, uniformly in $n,q$. There are at most $q$ entries in each weight. For every $n\ge12$ their aggregate $O_{\mathcal P}((n+6)^{12}q^{2-n})$ is absorbed in the right side of (1) when $q$ is sufficiently large, uniformly in $n$. In particular no modified factor vanishes. The replacement at $\chi=1$ has multiplicative effect on the balanced three-weight product
$$
 \frac{(\lambda^{n+7}/t(\lambda)-1)^4}
      {(\lambda^{n+1}/t(\lambda)-1)^2(\lambda^{n+13}/t(\lambda)-1)^2}
                         =1+O(q^{-(n+1)/2}).
$$
The unmodified balanced product of the $W$'s is the square of the complete balanced product of the original $Z$'s. Orthogonality in its Euler logarithm bounds the full contribution by $O(q(\sqrt q-1)^{-n-1})$: only prime powers with an associate $1+\lambda v$, $v\ne0$, survive. This proves (1) at both embeddings.

For example, hold fixed $n$ divisible by all the indicated $p(p-1)$. Then (1) also forces the reduced rational denominators to grow without bound as $q$ runs through sufficiently large split primes: the valuations in (2) are positive by the native rank-two bound, so the rational norms differ from one. The argument fixes the marked valuations while the exterior support can grow. It does not force the original marked valuation to be at most three at new study primes.
