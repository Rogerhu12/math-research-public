# R2703 — One prime Hecke index simultaneously separates any finite set of the actual ordinary projection stages

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-prime-hecke-index-simultaneously-separates-any-finite-set-of-the-actual-ordinary-projection-stages.md)。以下保留全部证明正文。

# One prime Hecke index simultaneously separates any finite set of the actual ordinary projection stages

Let $B=E_{2025}$ and use the original integer weights $w(a,b)$ and norm-one products $Q_N$ on the strong $720$-ray as in [the actual ordinary projection](../notes/2026-12-11-a-uniform-weight-two-projection-of-the-entire-old-logarithmic-table-and-its-classical-first-tests.md). Fix any finite list of distinct pairs $(p,k)$ of its sufficiently large split strong-ray study primes and nonnegative integers. There is a positive-density fixed Chebotarev family of **prime** output indices $q$, with $a_q(B)$ a unit at every listed $p$, on almost all of which the following statements hold simultaneously.

Put $h=k+2$, $P=p^h$, and set
$$
           J_{p,k}(q)=Q_{Pq}\,Q_{Pq/p^2}/Q_{Pq/p}^{\,2}\in K^1 .
$$
At each such $q$, these actual inputs to the projection are multiplicatively independent modulo torsion, even though they use the **same** prime Hecke index. For each $P$ there are $\gg_{P}q/\log^2 q$ exterior split primes $\ell$ with a valuation of $J_{p,k}(q)$ equal to a fixed nonzero integer $D$ independent of $p,k$. They can be chosen above every smaller top index $P'q$ in the list and above both lower input indices for $P$. This is a triangular statement over the entire list.

For a fixed listed study prime $p$, the corresponding ordinary coefficient readings at this single $q$ satisfy
$$
 \frac{[x^q]\,U_p^k(U_p^2-1)H_p}{a_q(B)}
    =\frac{\log_p J_{p,k}(q)}{a_q(B)\log_p(1+p)}
    \equiv 6u_{B,p}^{\,k+2}\Lambda_p^*\pmod{p^{k+1}}.             \tag{1}
$$
In particular, for distinct listed $k$ at the same $p$ the left sides are linearly independent over $\overline{\mathbf Q}$ under the chosen $p$-adic embedding. Here $u_{B,p}$ is the ordinary root of $B$ and $\Lambda_p^*$ is the unshifted ordinary scalar. The earlier [finite logarithmic coefficients](../notes/2026-12-11-many-independent-finite-logarithmic-coefficients-on-the-unit-support-of-the-ordinary-limit-form.md) gave quantitative families with squarefree output indices and increasing intervals when comparing stages. We keep the output prime and compare the stages at the very same index; constants here may depend on the full fixed list.

## The two possible active old norms

Write $K=\mathbf Q(\sqrt{-3})$, $M=720$. By [the first active ordinary coefficient](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md) and the first section of the finite logarithmic coefficients, one can fix
$$
             a_0=12\ \ {\rm or}\ \ 4\sqrt{-3},\qquad A=N(a_0)=144\
                         {\rm or}\ 48,
$$
and a prime element $\beta_0$ above the corresponding prime $577$ or $673$, with $w(a_0,\beta_0)\ne0$. In both cases $N\beta_0=721-A$. All elements of norm $A$ are associates of $a_0$, since its prime factors lie over the inert prime two or the ramified prime three. On this shell summing over the independent unit multiples of $a_0,\beta_0$ gives $36w(a_0,\beta_0)$ in the valuation at $(\beta_0)$, as proved there.

For a top index $P$ impose
$$
                           Pq=\ell+A r                               \tag{2}
$$
with all three indices $q,\ell,r$ prime, $\ell$ having a generator $\rho\equiv\beta_0\bmod M$ and $r$ splitting completely in the $M\mathcal O_K$ ray field over $K$. Choose a fixed interval $a_P<\ell/q<b_P<P$ with $a_P>P/2$, $a_P>P/p$ and $a_P>P'$ for every listed $P'<P$. All listed top indices are distinct by unique factorization. These interval choices make $r\asymp_P q$ and are possible for every member of the finite list.

Then $\ell$ cannot divide any nonzero coordinate norm in a smaller top shell or either lower shell for $P$. In the top shell the only positive norm divisible by $\ell$ is $\ell$ itself. In the product definition $Q_N=\prod b^{w(a,b)}$ it occurs at the marked prime only for $b$ a unit multiple of $\rho$. The other coordinate has norm $Ar$; since $r\nmid A$, its elements are the two disjoint associate sets $a_0\sigma\mu_6$ and $a_0\bar\sigma\mu_6$ for a generator $\sigma$ over $r$ congruent to one modulo $M$. Consequently the marked valuation of $Q_{Pq}$ is exactly
$$
                             D=72w(a_0,\beta_0)\ne0,
$$
with no other terms, and the same is true for $J_{p,k}(q)$. This also explains why a single signed old constant suffices for all the stages.

## A common base prime ray

We give the compatibility for (2), since using different base Chebotarev families would not yield simultaneous assertions. Require $q$ to split completely in the ray field of a sufficiently divisible fixed modulus including $M$ and all the listed $p$. Then on its strong ray a primary generator is one at the listed $p$, so the CM trace $a_q(B)$ is two modulo each $p$. We may additionally require $q\equiv1$ modulo any common fixed integer used below.

For each $P$, the desired old classes in (2) are compatible on the maximal abelian subfields over $\mathbf Q$. To see this even if one uses a larger old cyclotomic modulus $D_0$ supported at $2,3,5$, choose an old local lift of $\beta_0$ with norm $P-A\bmod D_0$ and unchanged residue modulo $M$. This is possible since $P\equiv1\bmod720$ and $N\beta_0\equiv1-A\bmod720$. At $2,5$ the quadratic extension is unramified and the norm on successive principal-unit quotients is the surjective residue trace; at three the trace on rational principal units is multiplication by two and their squaring is invertible. Thus one can correct the old unit norm one precision at a time. Combining with the identity elsewhere gives a compatible ray extension for $\rho$. In particular its desired old Artin class and the prescribed norm residue agree on the old maximal abelian subfield: the local residue lift can equivalently be represented by a prime element in the corresponding enlarged ray class, by the ray class theorem. At these old places take $r\equiv1$ and $q\equiv1$ in the cyclotomic modulus. At any other prime power dividing the common modulus, with $q\equiv1$ chosen, select unit classes for $r$ and $\ell=Pq-Ar$. If that prime divides $P$, then $A$ is a unit. Otherwise, away from $2,3,5$, at most two residue classes for $r$ must be excluded. The $r,\ell$ Chebotarev conditions use only the old $720$-ray field, so these extra residues are free. Chinese remaindering makes all choices compatible independently for each $P$ with the same rational progression for $q$.

More explicitly one can take a common modulus $L$ divisible by $A$ and sufficiently large multiples of all the above conductors, use
$q=1+ALt$, $\ell=\ell_*+ALx$ and $r=(P-\ell_*)/A+L(Pt-x)$, and choose $\ell_*=P-Ar_*$ with the required fixed residues. The primes dividing $L$ can be made to contain every prime divisor of $P$ and $A$. The base condition on $q$ is then complete splitting in its fixed ray field together with this same rational progression, a positive-density family. For each $P$, apply the conditional second-moment proof of [the large prime divisors at prime index](../notes/2026-12-12-many-large-split-prime-divisors-of-each-genuine-angular-lift-on-density-one-exterior-avoidance-subrays.md), with the coefficient $P$ on $q$ in (2). The only change at an unramified sieve prime outside $L$ is that the two forbidden residues for $\ell$ are $0,Pq$ instead of $0,q/m$. They are distinct for a prime-to-that-place value of $q$. Thus the prime-pair moments again factor conditionally for two independent pairs by [Frei, König and Tinková, Theorem 1.4](https://arxiv.org/abs/2408.17441). Each fixed $P$ has $\gg_P q/\log^2q$ such pairs for almost every $q$ on this common base family. Taking the intersection of the finitely many density-one subsets proves the simultaneous assertion.

## The actual ordinary logarithms

Apply a largest-top-index valuation to any putative multiplicative relation among the $J_{p,k}(q)$. Its value is $D$ on that term and zero on all smaller terms, proving independence by descending induction. Each $Q_N$ is a local unit at every strong-ray study place by [the global sequence, §1](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). A rational relation among their $p$-adic logarithms would therefore give a root of unity after clearing denominators, contradicting independence. [Brumer's theorem on $p$-adic logarithms](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784) upgrades the independence of these logarithms to $\overline{\mathbf Q}$-linear independence. At a fixed study place dividing by the two common nonzero normalizations in (1) preserves it. Identity (1) is exactly the uniform weight-two projection at the prime index $q$; its congruence modulus has not been reduced.

Thus the finite logarithmic approximants are independent at one common prime Hecke index even when arbitrarily many distinct depths have been prescribed in advance. The present theorem is a finite-list assertion with no uniform bound on the least such $q$. Independence in characteristic zero does not decide whether the shared limiting scalar $\Lambda_p^*$ vanishes, and infinitely many successful study primes remain to be proved.
