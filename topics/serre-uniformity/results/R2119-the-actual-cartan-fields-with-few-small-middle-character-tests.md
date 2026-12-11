# The actual Cartan fields with few small middle-character tests

Let $p\equiv3\bmod4$ be sufficiently large. Use the [middle-character detectors](R2119-many-small-primes-detecting-one-and-the-same-middle-character.md) at $3<\ell\le\sqrt p$. For a quadratic field of fundamental discriminant $D$ count those detectors which split or ramify in this field. There is an absolute $\rho>0$ such that, with $n=\lfloor p^\rho\rfloor$, the number $B_p(Y)$ of discriminants with $|D|\le Y$ and fewer than $n$ such tests satisfies
$$
 \begin{array}{ll}
 B_p(p^A)\le p^{o_A(1)} &\text{for every fixed }A>0,\\
 B_p(Y)\le Y^{1/2} & (p\le Y\le\exp(p^{2\rho})),\\
 B_p(Y)\ll Y\exp(-c n) & (Y\ge\exp(p^{2\rho}))
 \end{array}                                                            \tag{1}
$$
for an absolute $c>0$. These conclusions hold for fields of either sign, with ineffective thresholds.

For the application use the [full denominator matrix](R2119-the-middle-character-with-all-denominator-corrections-including-negative-one-primes.md). Write $Q$ for the complete set of poles of $J$ whose orders are not divisible by $p^2$ and $t=|Q|$. For $1\le t\le n/4$ and any actual Cartan field outside the above exceptional set, $Q$ lies in a Chebotarev condition of relative density at most $p^{-n/5}$, for **every** prescribed sign pattern $q\equiv\pm1\bmod p$. The condition may be chosen simultaneously for all the nonexceptional fields with $|D|\le p^A$, at cost at most $2p^A$ in the bound. For larger ranges one may count pairs consisting of a field and an ordered pole tuple. Among $0<|D|\le Y$ fundamental and the indicated tuples, the relative upper proportion passing these necessary tests is
$$
                       \ll B_p(Y)/Y+p^{-n/5}                             \tag{2}
$$
for $Y\ge p$, with $p,Y,t$ fixed as the tuple bound tends to infinity. This last claim uses the ordinary positive density of fundamental discriminants, which follows already from odd squarefree integers by taking one of the two signs. There is no independence assumption on fields and poles in a putative counterexample.

## 1. Many squarefree products of detecting primes

Set $X=\sqrt p$, $\chi=(\cdot/p)$ and $a(m)=(1*\chi)(m)$, the nonnegative ideal count for $\mathbf Q(\sqrt{-p})$. Write $L_1=L(1,\chi)$. We first produce an absolute $b\in(0,1/100)$ and a set $\mathcal A$ of squarefree $m\le X$ supported on detecting primes $\ell>z=p^b$, such that
$$
                            |\mathcal A|=X p^{-o(1)}.                   \tag{3}
$$
We include the sieve details to keep a fixed positive power in the lower cutoff.

By (5) of the middle-character theorem, for $p^{3/8}\le y\le X$ the summatory function of $a$ equals $y L_1+O(y p^{-c_0})$ for some absolute $c_0>0$. For every squarefree $d\le p^{1/16}$ the local Euler factors give
$$
        \sum_{m\le X,\ d\mid m}a(m)= X L_1 g(d)
                  +O\left(Xp^{-c_0}\frac{3^{\omega(d)}}d\right),
        \qquad g(\ell)=\frac{1+\chi(\ell)}\ell-\frac{\chi(\ell)}{\ell^2},    \tag{4}
$$
where $g$ is multiplicative and $\omega(d)$ counts prime factors. Indeed restriction to positive valuation at $\ell$ multiplies the Dirichlet series by
$(1+\chi(\ell))\ell^{-w}-\chi(\ell)\ell^{-2w}$. All resulting arguments $X/(de)$ with $e\mid d$ are at least $p^{3/8}$. The sum of the errors in (4) is $\ll Xp^{-c_0}\log^3(2p)$ by the elementary triple divisor bound.

Here is an elementary lower sieve. Group primes $\ell\le z$ in the disjoint intervals
$$
             z^{2^{-j-1}}<\ell\le z^{2^{-j}},\qquad j=0,1,\ldots
$$
omitting empty intervals. The sum of $g(\ell)\le2/\ell$ in each interval is bounded by an absolute $C$ by Mertens' estimate. Each $g(\ell)\le3/4$, so the product of $1-g(\ell)$ in an interval is bounded below by a positive absolute constant $c_1$. With $m$ fixed let $I_j$ indicate no prime from the interval dividing $m$. Take $U_j$ the inclusion-exclusion sum through degree $k_j=2(M+j)$ and $V_j$ the unsigned term of degree $k_j$, in the variables $1_{\ell\mid m}$. Bonferroni gives $0\le U_j-I_j\le V_j$. Therefore
$$
               \prod I_j\ \ge\ \prod U_j-\sum_j V_j\prod_{i\ne j}U_i .   \tag{5}
$$
On independent Bernoulli variables of parameters $g(\ell)$, $\mathbf E U_j\ge c_1$ and $\mathbf E V_j\le C^{k_j}/k_j!$. Choose $M$ so large that $\sum_j C^{k_j}/(c_1 k_j!)<1/2$. The expectation of the right side is at least half of $\prod_{\ell\le z}(1-g(\ell))\gg(\log z)^{-2}$, using $1-g(\ell)=(1-1/\ell)(1-\chi(\ell)/\ell)$.

Choose $b$ so small that $b\sum_{j\ge0}k_j2^{-j}<1/16$. Every monomial in (5) then has squarefree product in the range of (4), with coefficient at most $1+O(\log\log p)$ in absolute value since the intervals are disjoint. By (4) the weighted count left after sieving is $\gg X L_1/(\log p)^2$. The error is negligible by Siegel's bound $L_1\gg_\epsilon p^{-\epsilon}$, as used in the middle-character theorem.

Removing multiples of squares $\ell^2$ above $z$ (with $\ell>z$) costs $O(Xp^{o(1)}/z)$ since $a(m)\le\tau(m)\le p^{o(1)}$. At squarefree $m$ with positive weight every prime factor splits in $\mathbf Q(\sqrt{-p})$. By (4) of the middle-character theorem the sum of reciprocals of split primes in $(z,X]$ which fail to detect is $\ll_b z^{-2/5}$ by dyadic summation. Their multiples cost $O_b(Xp^{o(1)}z^{-2/5})$. This proves (3) on removing the weights. Each member has at most $1/(2b)$ prime factors, all larger than $z$.

## 2. Amplification over the discriminants

Set $\rho=b/200$. For every discriminant counted by $B_p(Y)$ the primitive quadratic character $\chi_D$ satisfies
$$
                \sum_{m\in\mathcal A}\mu(m)\chi_D(m)
                                      \ge |\mathcal A|/2.               \tag{6}
$$
Indeed all factors except at most $n$ possible primes have value $-1$ on the prime. The offending multiples number at most $nX/z=o(|\mathcal A|)$, uniformly in $D$. This includes primes dividing $D$.

Raise the sum to power $k\ge1$ and write its coefficients as $b_j$, $j\le X^k$. Each ordered factorization of $j$ among $k$ positions is obtained by distributing at most $k/(2b)$ prime factors with multiplicities among those positions. Thus
$$
                      \sum_j |b_j|^2\le k^{k/(2b)} |\mathcal A|^k
$$
by the bound on the maximum coefficient and the sum of absolute coefficients. The ordinary multiplicative large sieve now gives
$$
              B_p(Y)\ll (Y^2+X^k)
                         \left(\frac{4 k^{1/(2b)}}{|\mathcal A|}\right)^k . \tag{7}
$$
For details, write $S(x)=\sum b_j e^{2\pi i jx}$. For each primitive character of conductor $q$ its sum against the $b_j$ is the inner product of the values $S(a/q)$ at the reduced residues with the character vector, up to conjugation and division by a Gauss sum of magnitude $\sqrt q$. Character orthogonality bounds the sum of squared magnitudes over primitive characters by $\sum_{a\bmod q}^*|S(a/q)|^2$. The reduced fractions through $Y$ have circular spacing at least $Y^{-2}$. Integrating $|S|^2$ over disjoint intervals of this length centered there bounds their sum of point values of $|S|^2$ by $Y^2\int |S|^2+2\int |S S'|$. Parseval and Cauchy–Schwarz give $\ll(Y^2+X^k)\sum|b_j|^2$. Together with (6) this is (7).

For $Y=p^A$ use fixed $k\ge4A$. Equation (3) gives the first bound in (1). For $p\le Y\le\exp(p^{2\rho})$ take $k=\lceil4\log Y/\log p\rceil$, so $Y^2\le X^k$, $k\le 5\log Y/\log p$ and $\log k\le(2\rho+o(1))\log p$. Thus (7) gives
$$
              \log\max(1,B_p(Y))\le(5\rho/b+o(1))\log Y ,
$$
more than sufficient for the second bound.

Finally take any $8n$ of the detecting primes of §1 (there are enough by the middle-character theorem). Their product is at most $p^{4n}<\exp(p^{2\rho})$ for large $p$. In a full residue system for the product the events $(D/\ell)=-1$ are independent and each has probability at most $1/2$. The probability that fewer than $n$ of the primes fail that event is $\ll\exp(-cn)$, for example by the binomial bound $\sum_{j\le n}\binom{8n}j 2^{-8n}$. Counting whole periods plus a final interval by one additional period for each sign of $D$ gives the last bound of (1), even before restricting to fundamental discriminants.

## 3. Applying the result to the original support

For each nonexceptional $D$ choose $n$ noninert detectors once and for all. In the full denominator matrix use those prescribed indices, so the necessary condition on the support has relative density at most
$$
                      p(p-1)^t (6/\sqrt p)^n\le p^{-n/5}
$$
for $1\le t\le n/4$ and sufficiently large $p$. The union bound gives the asserted uniform condition for polynomial discriminant ranges. Summing the counts over the finite list through $Y$, allowing every tuple for each exceptional field, proves (2).

These estimates still allow the actual field to lie in a small exceptional list. They also allow an individual support inside a thin condition, and they impose no exclusion for $t=0$ or for an unrestricted large $t$.
