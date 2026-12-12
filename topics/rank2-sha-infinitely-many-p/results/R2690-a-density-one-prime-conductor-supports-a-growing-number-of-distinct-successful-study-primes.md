# R2690 — A density-one prime conductor supports a growing number of distinct successful study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-density-one-prime-conductor-supports-a-growing-number-of-distinct-successful-study-primes.md)。以下保留全部证明正文。

# A density-one prime conductor supports a growing number of distinct successful study primes

Fix the curve of R2. For a large study prime $p$ write $S_p=\operatorname{Sel}_p(E/\mathbb Q)$, $s_p=\dim_{\mathbb F_p}S_p$, $R=\operatorname{rank}E(\mathbb Q)$, $d_p=\operatorname{corank}\Sha(E/\mathbb Q)[p^\infty]_{\rm div}$, $f_p=s_p-R-d_p$. For $p^n\mid q-1$ use the unique degree-$p^i$ subfield of $\mathbb Q(\mu_q)$ at each $i\le n$, with its faithful trace kernel $A_{i,p}$ and full trace kernel $C_{i,p}$. Say that the pair $(p,q)$ succeeds if $q$ is silent on $E[p]$ and its symmetric first lifting form from R2686 is nondegenerate on the rational point Kummer subgroup, on the image of the inverse-limit Selmer group, and on all of $S_p$.

In particular a success gives simultaneously, for **every** $1\le i\le v_p(q-1)$,
$$
 E(L_{i,p})=E(\mathbb Q),\qquad
 \Sha(A_{i,p})[p^\infty]\simeq(\mathbb F_p)^{s_p},\qquad
 \Sha(C_{i,p})[p^\infty]\simeq(\mathbb Z/p^i)^{s_p}.
$$
The action of $\pi_i$ on the faithful group is zero. The full group has the pointwise fixed and orthogonal point and inverse-limit summands of R2686. The finite number of conductor primes ramified in the field of definition of $E(\mathbb Q^{\rm ab})_{\rm tors}$ is omitted throughout.

1. For any finite set of distinct sufficiently large study primes $p$, and any prescribed depths $n_p\ge1$, among $q\equiv1\bmod\prod_p p^{n_p}$ the success indicators are exactly independent in natural density. Their individual probabilities are
   $$
      b_p=\left(1-\frac p{p^2-1}\right)
            P_{R,p}P_{d_p,p}P_{f_p,p},\qquad
      P_{j,p}=\prod_{a=1}^{\lceil j/2\rceil}(1-p^{1-2a}).
      \tag{1}
   $$
   More generally, one can specify any individual silent residual Frobenius conjugacy classes and any orientation-invariant conditions on the symmetric forms, with their joint density the product of the individual densities. Over the simultaneous cyclotomic field the oriented matrix distributions also multiply.
2. Write $\log_j$ for $j$-fold iterated natural logarithm, and take $X$ sufficiently large. For all but $o(\pi(X))$ rational primes $q\le X$, **every** prime divisor $p$ of $q-1$ in
   $$
                 \log_3 X\ \le p\le\ (\log_2 X)^{1/9}             \tag{2}
   $$
   succeeds, and the number of such distinct divisors is $(1+o(1))\log_4 X$ in probability. One can restrict the count to the density-one ordinary nonanomalous study primes of R2670 with the same asymptotic. In particular for every fixed $k,B$ the rational conductors supporting at least $k$ successful distinct study primes above $B$ have natural density one. The statement involves a single actual rational prime conductor for each tuple, with its unique cyclotomic subfields. Neither a single fixed $q$ containing infinitely many distinct study primes nor a common bound on $s_p$ is used.
3. As a deterministic existence consequence, given any $k$ and any finite set of excluded primes, there exist distinct large study primes $p_1,\ldots,p_k$ outside the set and positive-density rational conductor primes $q$ on which any prescribed flag and radical conditions of positive density occur together, at arbitrary prescribed finite depths. The unknown $d_p$ may vary from one component to another.

4. There is a wider conductor range for the actual point pairing. Fix $t$ independent of $p$ and choose a $t$-dimensional subspace $W_p\subset S_p$ for each eligible $p$, for example the two-dimensional point Kummer subspace at all large $p$. Write $a_t=4+2t+t(t+1)/2$ and take any $0<c_t<1/(3a_t)$. For almost all prime conductors $q\le X$, at every eligible $p\mid q-1$ with
   $$
                    \log_3 X\le p\le(\log X)^{c_t}
   $$
   there is silence and the actual first lifting pairing restricted to $W_p$ is nonsingular. For the rational points, these primes number $(1+o(1))\log_3 X$ in probability. One may take $c_2=1/40$. This larger range tests the selected subspace; other directions of the full form are controlled in (2).

## The minimal governing groups and independence

Only the corrected cochains of R2686 are used. Let $K_p=\mathbb Q(E[p])$. The minimal governing field $D_p$ records the matrix on $V=E[p]$, all the $s_p$ cocycle rows $x$, and the entries $f_{x,t}$ of (4) in that note. This is well defined as a Galois quotient: the coordinate of a product is determined by the two coordinate lists using the cocycle identity and $df=e(x\cup t)$, with coefficient action through the displayed matrix and its determinant. The identity list is the common kernel and inverses obey the same law. The cochains factor through $G_{\mathbb Q,\{p,389,\infty\}}$, so $D_p$ is unramified outside $p,389$ at finite places.

Let $N$ be the kernel over $K_p$, and $Z$ the subgroup with every cocycle row zero inside $N$. Then $N/Z=\operatorname{Hom}(S_p,V)$: absolute irreducibility and the central $-I$ argument of R2678 give this precise image. The residual central coordinates on $Z$ lie in $\operatorname{Sym}^2(S_p^*)\otimes\mu_p$ and determine the element, by minimality and the transpose relation in (4) of R2686. The commutator formula of that note spans **every** such symmetric coordinate, including the diagonal, and any two lifts of given rows have the same commutator. Hence
$$
         [N,N]=Z\simeq\operatorname{Sym}^2(S_p^*)\otimes\mu_p .
      \tag{3}
$$
It is central in $N$ by the product law, and $N$ is a $p$-group. Let $\Gamma_p=\operatorname{Gal}(D_p/\mathbb Q)$ and $\Gamma_p^0=\operatorname{Gal}(D_p/\mathbb Q(\mu_p))$. The group $\Gamma_p^0$ is perfect. Its quotient by $N$ is the perfect $\mathrm{SL}_2(\mathbb F_p)$ for $p\ge5$. On $N/Z$ that group acts as copies of the standard representation, in particular by $-1$ through $-I$. Thus $[\Gamma_p^0,N]$ surjects onto $N/Z$; it contains $[N,N]=Z$. It contains all of $N$, and the commutator subgroup of $\Gamma_p^0$ maps onto the full perfect quotient, proving the claim. In particular the full abelian subfield of $D_p$ is exactly $\mathbb Q(\mu_p)$.

For a finite collection of distinct $p$ let $F=\mathbb Q(\mu_{\prod p^{n_p}})$. The preceding abelianization shows $D_p\cap F=\mathbb Q(\mu_p)$, hence $\operatorname{Gal}(D_pF/F)=\Gamma_p^0$. Every simple quotient of this last group is nonabelian since it is perfect. The normal $p$-subgroup $N$ dies in any nonabelian simple quotient, so the sole possible simple quotient up to isomorphism is $\mathrm{PSL}_2(\mathbb F_p)$. Its order distinguishes the primes under consideration. Thus these finite Galois extensions of $F$ are jointly linearly disjoint: a common nontrivial quotient of a new group and a product of old ones would have a simple quotient of both. A nonabelian simple quotient of a product is a quotient of one factor, because the factor images are commuting normal subgroups. Induction proves the full direct product. Chebotarev over $F$ and the exact counts in R2686 give assertion 1. The sum of reciprocal powers gives
$$
      1-b_p\le 4p/(p^2-1),
      \tag{4}
$$
uniformly in all three flag ranks.

## A bound on the size and ramification of the governing field

We supply uniform estimates because fixed-field Chebotarev without a conductor cutoff does not give assertion 2. For a Galois field $K/\mathbb Q$ of degree $h$ ramified at finite primes from a set $U$, the usual different bound gives
$$
             \log |\operatorname{disc}K|
                \le h\sum_{\ell\in U}(\log\ell+\log h).
      \tag{5}
$$
Indeed the local different exponent is at most $e-1+e\,v_\ell(e)$ after removing the unramified part, and summing the local exponents times residue degrees gives (5). In particular $K_p$ has degree $h<p^4$ and $\log|\operatorname{disc}K_p|\ll p^4\log p$, since $U\subset\{p,389\}$.

Minkowski's ideal-class bound gives an integral ideal of norm at most $2^h\sqrt{|\operatorname{disc}K_p|}$ in every class. For $Y\ge1$, the number of such ideals of norm at most $Y$ is bounded by $Y^2\zeta_{K_p}(2)\le Y^2\zeta(2)^h$, by the Euler factors. Therefore $\log\#\operatorname{Cl}(K_p)\ll p^4\log p$. After restriction to $K_p$, $S_p$ injects into the direct sum of two copies of $H^1(G_{K_p,U},\mathbb F_p)$ by the central scalar argument. Here $U$ upstairs contains primes over $p,389$ and the infinite places. Since $\mu_p\subset K_p$, the Kummer calculation bounds the dimension of either copy by the $U$-unit rank plus one plus $\log_p\#\operatorname{Cl}(K_p)$. The unit and place counts are $O(h)$. Consequently
$$
                          s_p\ll p^4 .
      \tag{6}
$$
This rough upper bound requires no hypothesis on the original divisible rank.

Minimality, or (3), bounds $[D_p:\mathbb Q]$ by $p^{4+2s_p+s_p(s_p+1)/2}$. With $h_p=[D_p:\mathbb Q]$ and $\Delta_p=|\operatorname{disc} D_p|$, equations (5)–(6) give
$$
       \log h_p\ll p^8\log p,\qquad
       \log\Delta_p\le h_p(\log(389p)+2\log h_p).
       \tag{7}
$$
The absence of any auxiliary ramification in R2686 is essential in the second inequality.

## The uniform prime count

Use Lagarias–Odlyzko, Theorem 1.3. For a Galois extension of degree $h$ and absolute discriminant $\Delta$ the unconditional Chebotarev bound applies as soon as $\log X\ge 10h(\log\Delta)^2$. For a conjugacy class $C$ the contribution of a possible exceptional zero to the error in counting its primes is at most $(|C|/|G|)\operatorname{Li}(X^\beta)$ with $\beta<1$. The remaining error is at most a constant times $X\exp(-c\sqrt{(\log X)/h})$ for an absolute $c>0$. We use only an upper bound and thus keep the exceptional contribution under the main-term bound, with no zero-free assumption. Summing over classes costs at most $h$ copies of the remaining error.

For $p\le Y=(\log_2 X)^{1/9}$, (7) gives $h_p=(\log X)^{o(1)}$ uniformly. Also $\log\Delta_p=(\log X)^{o(1)}$, so the required range inequality holds uniformly for large $X$. The failure subset of $\Gamma_p$ consists of Frobenius elements of determinant one whose matrix is nonsilent or whose form fails one of the three nondegeneracy tests. It is a union of conjugacy classes by R2686. Its fraction in $\Gamma_p$ is $(1-b_p)/(p-1)\ll p^{-2}$ by (4). Consequently
$$
 \#\{q\le X:q\text{ prime},\ p\mid q-1,\ (p,q)\text{ fails}\}
 \ll p^{-2}\operatorname{Li}(X)
       + h_p X\exp(-c\sqrt{(\log X)/h_p}).
       \tag{8}
$$
There are only fixed finite exclusions on $p$ from the large-image and bad-reduction hypotheses. Excluding the fixed conductor primes of the abelian torsion field adds at most a fixed number in an individual count. Summing (8) over $\log_3 X\le p\le Y$ gives $o(\pi(X))$: the inverse-square tail tends to zero, and after summation the exponential errors are smaller than any fixed inverse power of $\log X$ times $X$. Thus all the indicated prime divisors succeed simultaneously outside an exceptional set of prime conductors of relative size tending to zero.

It remains to count the prime divisors in that moving interval. Let $\mathcal I$ denote the primes in (2) and put
$$
             N(q)=\sum_{p\in\mathcal I}{\boldsymbol 1}_{q\equiv1\bmod p},
       \qquad \mu=\sum_{p\in\mathcal I}\frac1{p-1}.
$$
By the reciprocal-prime theorem $\mu=(1+o(1))\log_4 X$: the upper endpoint gives $\log_4 X+O(1)$ and the lower endpoint subtracts only $\log_5 X+O(1)$. For $q$ uniform over the primes up to $X$, the Siegel–Walfisz theorem in moduli $p$ and $p p'$ for $p\ne p'$ in this range gives
$$
          \mathbb E N=\mu+o(1),\qquad
          \mathbb E (N-\mu)^2\le \mu+o(1).
       \tag{9}
$$
Indeed distinct terms have the product main term by Euler's totient formula, and the diagonal variances are at most the means. After normalization by $\pi(X)$ the error for each progression can be taken $O((\log X)^{-A})$ for any fixed $A$, sufficient for the $O(Y^2)$ pairs. Replacing $\operatorname{Li}(X)/\pi(X)$ by one satisfies the same error bound. Chebyshev's inequality proves the claimed concentration. If the primes in $\mathcal I$ are restricted to the density-one ordinary nonanomalous set, partial summation shows the omitted reciprocal sum is $o(\log\log Y)$. The same second moment proves the stated asymptotic for the restricted count. Together with (8) this proves assertion 2 and hence its fixed-$k$ consequence; the precise simultaneous prescriptions in assertion 3 follow from the direct product calculation.

For assertion 4 take the minimal field recording just the $t$ rows and their corrected pairwise cochains for a basis of $W_p$. It still contains $K_p$, is unramified outside $p,389$, and has degree at most $p^{a_t}$. The proof of R2686 by translation and commutators on these rows makes its symmetric matrix uniform conditional on silence. The silent and nondegenerate probability is $(1-p/(p^2-1))P_{t,p}$, so the unrestricted failure fraction with $p\mid q-1$ is again $O(p^{-2})$, uniformly in the chosen subspace. For $Y_t=(\log X)^{c_t}$ estimate (5) gives
$$
 h_p(\log\Delta_p)^2 \ll_t Y_t^{3a_t}(\log Y_t)^2=o(\log X).
$$
The residual exponential error after summation is negligible, since $h_p\le(\log X)^{a_t c_t}$ with $a_t c_t<1/3$. Use (8) with the smaller governing field. The same second moment (9) applies: $Y_t^2$ is bounded by a fixed power of $\log X$, so the Siegel–Walfisz saving can exceed that power. When $W_p$ is the point space and every large $p$ is eligible, the mean for this new interval is $(1+o(1))\log_3 X$. This proves the point assertion. The same proof works for any eligible subset with reciprocal density one.

Thus a single actual prime conductor on a density-one set exhibits the original *point* contribution for many different, simultaneously growing study primes, and the calculated entire faithful and augmentation groups for a still growing subset. Their ranks in these formulas are the actual $s_p,R,d_p,f_p$ of the base. Their simultaneous realization across distinct primes preserves these unknown original divisible directions, so finiteness on the original curve does not follow from the density calculation alone.

Primary references: J. C. Lagarias and A. M. Odlyzko, [*Effective versions of the Chebotarev density theorem*](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf), Theorem 1.3; J.-P. Serre, [*Quelques applications du théorème de densité de Chebotarev*](https://www.numdam.org/articles/10.1007/BF02698692/), especially the discriminant bounds in §1; A. Walfisz, [*Zur additiven Zahlentheorie II*](https://doi.org/10.1007/BF01218882), Math. Z. 40 (1936), 592–607, for the uniform prime number theorem in logarithmic-size moduli. The actual Selmer forms and local conditions are those proved in R2678, R2682 and R2686.
