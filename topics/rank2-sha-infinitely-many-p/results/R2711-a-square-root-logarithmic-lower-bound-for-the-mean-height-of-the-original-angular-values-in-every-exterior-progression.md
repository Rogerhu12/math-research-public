# R2711 — A square-root logarithmic lower bound for the mean height of the original angular values in every exterior progression

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-square-root-logarithmic-lower-bound-for-the-mean-height-of-the-original-angular-values-in-every-exterior-progression.md)。以下保留全部证明正文。

# A square-root logarithmic lower bound for the mean height of the original angular values in every exterior progression

Use the original norm-one representative $W_q$ of $Z_q^2$ for the coefficient-$225$ curve on the strong ray $q=\pi\bar\pi$, $\pi\equiv1\bmod M\mathcal O$, with $M=720$ and $\mathcal O=\mathbf Z[\mu_3]$. For any fixed $H$ prime to $30$ and any $u$ prime to $H$, restrict also to $q\equiv u\bmod H$. On this family the mean over $q\in[X,2X]$ satisfies
$$
                      \mathbb E_{X,H,u}h(W_q)
                                \gg_{H,u} X/\sqrt{\log X}.           \tag{1}
$$
More precisely the exponent $1/2$ of the logarithm in the denominator may be replaced by $1-\gamma_*$ as specified below. This is a mean lower bound on the prescribed progression. The [large-prime-divisor theorem](../notes/2026-12-12-many-large-split-prime-divisors-of-each-genuine-angular-lift-on-density-one-exterior-avoidance-subrays.md) gives a different, relative density-one assertion at scale $q/\log q$ on a subfamily. Here the gain comes from allowing all complementary norm coefficients in one actual exterior valuation and extracting one irreducible Hecke summand from them.

## The coefficient of a single large exterior prime

Put $K=\mathbf Q(\sqrt{-3})$ and $N=N_{K/\mathbf Q}$. By [the first active logarithmic coefficient](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md) fix a pair $(a_0,\beta_0)$ for which $w(a_0,\beta_0)\ne0$. The possibilities are $a_0=12$ or $4\sqrt{-3}$, $A=Na_0=144$ or $48$, and $\beta_0$ a prime element of norm $721-A$. Every element of norm $A$ is an associate of $a_0$; its ideal is supported at the inert prime two and the ramified prime three. For $n$ prime to $M$ define the integer
$$
                 T(n)=\sum_{Nv=n}\ \sum_{\varepsilon\in\mu_6}
                                      w(a_0v,\varepsilon\beta_0).    \tag{2}
$$
In particular $T(1)=36w(a_0,\beta_0)\ne0$ by the active-shell computation. The zero extension of the old table gives $T(n)=0$ unless
$$
                        A n+N\beta_0\equiv1\bmod M.                 \tag{3}
$$

Suppose $q=\ell+A n$ with $q/2<\ell<q$, where $\ell$ has a generator $\rho$ congruent to $\beta_0\bmod M$. In the genuine product $Q_q=\prod b^{w(a,b)}$ over $Na+Nb=q$, the only positive coordinate norm $Nb$ divisible by $\ell$ is $\ell$. At $(\rho)$ one must have $b=\varepsilon\rho$, giving exactly the inner sum of (2). In the complementary norm $A n$ the old ideal is forced, so $a=a_0v$ with $Nv=n$. The full oriented valuation is therefore
$$
                              v_{(\rho)}Q_q=T(n).                   \tag{4}
$$
We use $h(Q_q)=3h(W_q)$ from [the two-character height bound](../notes/2026-12-12-a-logarithmic-power-saving-in-the-mean-height-of-the-original-angular-product-from-both-five-adic-characters.md).

## Recovering one irreducible summand by fixed Hecke translations

Fourier expansion of (2) in its prime-to-$M$ unit argument gives
$$
                               T(n)=\sum_\chi c_\chi r_\chi(n),
 \qquad r_\chi(n)=\sum_{N\mathfrak a=n}\chi(\mathfrak a).
$$
The global units retain only ray class characters; merge conjugate pairs, for which the coefficients $r_\chi$ agree. Each remaining $\chi/\chi^c$ has order $d=2$ or $6$ by the angular calculation in the two-character height bound. There is at least one nonzero coefficient by $T(1)\ne0$. For such a $\chi$ put $\gamma_\chi=\cot(\pi/(2d))/d$, and set $\gamma_*=\max_{c_\chi\ne0}\gamma_\chi$. Thus $\gamma_*$ is either $1/2$ or $(2+\sqrt3)/6$. Choose a maximizing $\chi_*$. All assertions hold for any fixed active row.

To preserve the given exterior progression let $L$ be a power of $\operatorname{rad}(H)$, with $L=1$ if $H=1$. Choose the common exponent even and divisible by twice the orders of all old characters. Then every $r_\chi(L)$ is nonzero. At an inert prime its even-power value is one. At a split prime, for exponent $e$ as chosen, the sum of the $e+1$ terms is $e+1$ when the two local eigenvalues agree and one when they differ. Hence $T(Ln)$ has the same active constituents on $(n,LM)=1$.

For any two remaining different characters modulo conjugation their values $r_\chi(v)$ differ at some split prime $v$ outside any fixed finite set. Indeed the functions $\chi+\chi^c$ are distinct by orthogonality on the old ray class group. A class distinguishing them is realized by a degree-one prime ideal, and the two primes over $v$ give the indicated trace. Choose a different such $v$ for $\chi_*$ and each competitor. Multiplying the commuting factors $T_v-r_\chi(v)$, where $T_v$ acts by $n\mapsto vn$ at indices prime to $v$, removes the competing constituents and gives a nonzero scalar on $\chi_*$. Because the chosen primes are distinct every term acts by a squarefree product $b$ of them. Consequently there is a fixed finite set $\mathcal B$ of positive integers such that on $(n,LM\prod b)=1$
$$
                         |r_{\chi_*}(n)|
                         \ll\sum_{b\in\mathcal B}|T(Lbn)|.           \tag{5}
$$
When there are no competitors use $b=1$.

For each fixed set of excluded primes and each fixed $c>0$,
$$
 \sum_{\substack{cX\le n\le2cX\\n\ {\rm avoiding\ the\ set}}}
                 |r_{\chi_*}(n)|\gg_c X(\log X)^{\gamma_*-1}.      \tag{6}
$$
Here avoidance means that none of those primes divides $n$. We give a short lower bound proof. The prime harmonic sum of $|r_{\chi_*}(v)|/v$ is $\gamma_*\log\log y+O(1)$, by the fixed ray prime ideal theorem as in the two-character height bound. Use the squarefree Euler product of $1+|r_{\chi_*}(v)|/v$ up to $X^\eta$, omitting the fixed excluded set. This product is $\gg_\eta(\log X)^{\gamma_*}$. With its normalized positive weights the mean of $\log m$ is at most $2\sum_{v\le X^\eta}\log(v)/v\le 3\eta\log X$ for large $X$. Choosing $\eta$ sufficiently small retains at least half the weight with $m\le X^{1/3}$. For every such $m$ take a prime $r\in[cX/m,2cX/m]$ completely split in the old ray field, outside the excluded primes. The prime ideal theorem gives $\gg_c X/(m\log X)$ choices uniformly in that range, and $r_{\chi_*}(r)=2$. For large $X$, this $r>m$ is the unique prime factor of $n=mr$ greater than $X^{1/2}$. Multiplicativity now gives (6).

## A binary Chebotarev difference with the correct local conditions

We recall the binary clause of [Kane, Theorem 2](https://cseweb.ucsd.edu/~dakane/chebGold.pdf). For fixed Galois extensions over $\mathbf Q$ and specified Frobenius classes for two primes $q,\ell$, the asymptotic with archimedean and local factors for $q-\ell=N$ holds with error $O_B(X/\log^B X)$ outside $O_B(X/\log^B X)$ possible integers $N$, for every fixed $B$. Its coefficients can have opposite signs. Apply it at the two cutoffs $2X$ and $X$. For $0<N<X/4$ the difference imposes exactly $X<q\le2X$, and then automatically $\ell>q/2$. The archimedean length difference is $X$ for every such $N$.

Use complete splitting for $q$ in the old $M\mathcal O$ ray field, also prescribing its rational progression modulo $H$ by the cyclotomic compositum. This yields a single conjugacy class. Indeed the old field ramifies only at $2,3,5$; its intersection with $\mathbf Q(\mu_H)$ is everywhere unramified at finite places and so is $\mathbf Q$. For $\ell$ prescribe the conjugacy class in the old ray field giving a generator $\rho\equiv\beta_0\bmod M$. For
$$
                       N=A L b n,\qquad T(Lbn)\ne0,
$$
the finite local factor in Kane's theorem is bounded below by a fixed positive constant. Here are the compatibility details. At $2,3,5$ require $q\equiv1$ modulo the power in the common abelian conductor and $\ell\equiv1-N$ there. This residue for $\ell$ is the norm of a unit congruent to $\beta_0\bmod M$: condition (3) provides agreement up to $M$ and the norm on higher principal units is onto at the unramified primes two and five by the residue trace. At three, squaring rational principal units corrects each higher digit. Such a local lift gives a ray class in an enlarged modulus; its primes verify compatibility of the rational residue with the old Artin class on the maximal abelian subfield. At primes over $H$, $N$ is divisible by each rational prime involved, so any unit lift of the prescribed $q$ residue has $q-N$ also a unit. These residues have no constraint from the old field. All the finite choices combine by Chinese remaindering, giving at least one pair in Kane's abelian factor. Outside this fixed conductor, the factors for $q-\ell=N$ equal $1-(v-1)^{-2}$ if $v\nmid N$, and $v/(v-1)$ otherwise. The product is bounded below because two is already in the old modulus (one may enlarge the finite abelian modulus to include the old primes). This proves the uniform lower bound.

Choose $c>0$ so small that $A L b(2cX)<X/4$ for every $b$. For all but $O_B(X/\log^B X)$ indices $n\in[cX,2cX]$, the binary assertion at the two cutoffs applies simultaneously to all the fixed shifts $N=A L b n$. At the active shifts the logarithmically weighted number of pairs is $\gg X$, hence there are $\gg X/(\log X)^2$ pairs. The omitted $n$ carry negligible weight in (6): $|r_{\chi_*}(n)|^2\le d(n)^2\le d_4(n)$, so Cauchy–Schwarz and the elementary divisor sum give $O_B(X(\log X)^{(3-B)/2})$.

For each surviving $b,n$ and each such pair, (4) gives the contribution $|T(Lbn)|\log\ell/2$ to $h(Q_q)$. For a fixed $q$ and marked rational prime $\ell$, the difference $q-\ell$ determines $bn$; its multiplicity among our pairs $(b,n)$ is bounded by $|\mathcal B|$. Thus summing these nonnegative contributions is legitimate up to a fixed factor. Use (5) and (6), and divide by the $\asymp_{H,u}X/\log X$ primes in the base family. This gives
$$
                         \mathbb E_{X,H,u}h(W_q)
                              \gg_{H,u}X(\log X)^{\gamma_*-1},
$$
proving (1). We used the absolute values of complete signed valuations on exterior primes larger than $q/2$. Detecting the order of the same elements modulo their own varying primes remains a separate step.
