# A growing Cartan angle excludes positive reciprocal mass of split trace-zero primes

## An angular sparsity lemma for imaginary quadratic fields

**Lemma (proved).** Fix $0<\alpha<\beta$ and $A>0$. Let $Y\to\infty$, let $K$ be imaginary quadratic, and let $\nu$ be a finite-order Hecke character of $K$ of order $h$, where
$$
                |D_K| N\mathfrak f(\nu)\le Y^A,\qquad h\to\infty .
$$
One may vary both $K$ and $\nu$ with $Y$. Fix a single value $v$ of $\nu$ for each member of the sequence. The split rational primes $Y^\alpha<q<Y^\beta$ for which one unramified prime ideal $\mathfrak q\mid q$ has $\nu(\mathfrak q)=v$ have reciprocal sum $o(1)$. The same holds for a union of boundedly many values or cosets of a subgroup whose index tends to infinity, by applying the character of the corresponding quotient. No uniform lower rate of growth of $h$ is required.

Suppose to the contrary that these primes have reciprocal sum at least $\delta>0$ on a subsequence. Delete the rational primes dividing $D_K N\mathfrak f(\nu)$ at cost $O_A(Y^{-\alpha}\log Y)$. For each remaining prime choose one qualifying ideal and put $z=Y^{\alpha/2}$, decreasing the exponent to $\min(\alpha/2,1/100)$ if necessary. Choose a fixed integer $k$ sufficiently large in terms of $\alpha,\beta,A$. Products of $k$ ideals at distinct selected rational primes have norms in $[Y^{k\alpha},Y^{k\beta}]$, are $z$-rough, and all have character $v^k$. Their reciprocal norm mass is at least $\delta^k/(2k!)$ eventually. Indeed the sum of reciprocals of all primes in the original interval is bounded in terms of $\alpha,\beta$, and a repeated prime saves $Y^{-\alpha}$ in the ordered product sum. Unique ideal factorization bounds the multiplicity by $k!$.

We give the uniform upper bound. Use prime blocks $z^{2^{-j-1}}<l\le z^{2^{-j}}$, $j=0,1,\dots$, ending once the upper endpoint is below two. On block $j$ take the ordinary alternating inclusion-exclusion sum through even order $2j+4$ of the divisibility conditions $l\mid n$. The product $U(n)$ of these upper sums is nonnegative and is one on $z$-rough integers. It has the form
$$
              U(n)=\sum_{d\mid n}\lambda_d,\quad |\lambda_d|\le1,
              \quad d\le z^{C_0},\quad C_0=\sum_{j\ge0}(2j+4)2^{-j}.
$$
The $d$ are squarefree. The character projector for $\nu=v^k$ on ideals prime to the rational deletion is $h^{-1}\sum_{0\le j<h}v^{-kj}\nu^j$. Choose a nonnegative smooth dyadic partition, or a finite-overlap sum of majorants, covering the above range, supported in $[Y^{k\alpha}/2,2Y^{k\beta}]$, with sum uniformly bounded. Apply the projector to the reciprocal-norm sum majorized by these cutoffs and $U(N\mathfrak a)$.

For the principal term the count at each rational norm $n$ is at most $\tau(n)$. Its total harmonic weight before multiplying by $1/h$ is $O_{\alpha,\beta,k}(1)$. Indeed put $\sigma=1+1/\log Y$. On this range $n^{-1}\ll_{\beta,k}n^{-\sigma}$. Under the probability proportional to $\tau(n)n^{-\sigma}$ the events $l\mid n$ are independent with probabilities $g(l)=2l^{-\sigma}-l^{-2\sigma}$. On every block $\sum g(l)\le C_1$ and $\prod(1-g(l))\ge c_1>0$ by the elementary Mertens bound, uniformly also for the last finite blocks. The upper Bonferroni truncation differs from this product by at most $C_1^{2j+5}/(2j+5)!$. Hence
$$
 \sum_{n\ge1}\frac{\tau(n)U(n)}{n^\sigma}
       \ll \zeta(\sigma)^2\prod_{l\le z}(1-l^{-\sigma})^2
       \ll_{\alpha}1.
$$
For the last estimate replace $l^{-\sigma}$ by $1/l$ in the logarithm of the product; the cost is $O((\log Y)^{-1}\sum_{l\le z}\log(l)/l)=O(1)$.

For a nonprincipal $\xi=\nu^j$, write $a_\xi(n)$ for its ideal coefficients, zero on norms meeting the deleted rational primes. Their Dirichlet function is the primitive Hecke function with those local factors removed. At $\Re s=1/2$ its bound is $\ll_A Y^{C_A}(2+|\Im s|)^{C_2}$, uniformly in $j,K$. This follows from the finite-order quadratic-field Hecke functional equation and convexity, degree two, bounded infinity type and $|D_K|N\mathfrak f(\xi)\le Y^A$. Each deleted Euler inverse is bounded by four, their product by $Y^{o(1)}$. The same argument permits any additional rational deletion of polynomial product. To impose $d\mid n$, multiply the Dirichlet function by
$$
                 \prod_{l\mid d}(1-L_l(s,\xi)^{-1})
$$
with local factor one at deleted primes. Indeed each factor selects positive exponents at its prime. On the central line its absolute value is at most $3^{\omega(d)}d^{-1/2}$ since each inverse Euler polynomial has degree at most two and roots of reciprocal absolute value at most one in the rational norm variable. For a smooth dyadic cutoff $w(n/X)$, Mellin inversion now gives
$$
    \left|\sum_{n}\frac{a_\xi(n)}n U(n)w(n/X)\right|
       \ll_w X^{-1/2}Y^{C_A}z^{C_0/2+o(1)} .
$$
We used the conductor bound with the harmless polynomial in the vertical coordinate absorbed by rapid Mellin decay; the finite polynomial in $d$ commutes with inversion. There is no pole. Taking $k\alpha$ sufficiently large makes this $O(Y^{-2})$ for every block. There are $O_{\alpha,\beta,k}(\log Y)$ blocks and the character projector is an average, so the total nonprincipal error tends to zero independently of $h$. The upper bound $O(1/h)+o(1)$ contradicts the fixed product lower bound.

## The actual nonsplit angle at arbitrary depth

Let $E/\mathbf Q$ be non-CM. Let $r^h$ for $r>37$ be an attained nonsplit-normalizer level, $K$ its actual quadratic rotation field, and assume $|D_K|r^{2h}\le Y^A$, $r^h\to\infty$. Then the rational primes $q\ne r$ in the above interval split in $K$ at which some degree-one good model has integer trace zero have reciprocal sum $o(1)$. This also holds when $r$ itself does not grow.

Indeed use the diagonal character at depth $h$ in [R2118, §4](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md), before any doubling of the attained depth. Its twelfth power $\Phi$ is a character on ideals prime to $r$, with $\Phi((z))=z^{12}\bmod r^h$ for $r$-units in $K$, after choosing the identification. These local character facts use no class number restriction. Compose $\Phi$ with projection to
$$
             (\mathcal O_K/r^h)^\times/(\mathbf Z/r^h)^\times .
$$
Since $r$ is inert this group is cyclic of order $(r+1)r^{h-1}$ by the residue-field decomposition and the logarithm on principal units. Embed it faithfully into the unit circle. This gives a finite-order Hecke character $\nu$ with conductor dividing $r^h\mathcal O_K$ and order at least $(r+1)r^{h-1}/12$ already by its values on principal ideals.

At a split prime $q$ as in the assertion choose the degree-one good-model Frobenius. Its invertible Cartan matrix has projective square one by Cayley–Hamilton, so $\nu(\mathfrak q)=1$ at the associated prime ideal above $q$. The lemma applies.

In particular take a noncube sequence at $VT=P^{2+o(1)}$ with $P\to\infty$, and set $Y=P$. Retain the bounded set of positive-weight fields from [the bounded-rank theorem](R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition.md). For each of them the largest constituent $r^h$ tends to infinity since a bounded set of prime powers has bounded product at distinct primes. Also $|D_K|\ll V$. In every fixed power interval strictly below the short true-trace cutoff in that theorem, mixed sign patterns have reciprocal mass $o(1)$. Indeed one negative field forces the genuine common trace to be zero and one positive field allows the application just proved. The primes of $6VTP$ cost negligible reciprocal mass there and true poles cost $P^{-1/2+o(1)}$ as in §2 of the bounded-rank theorem. Thus only the identity and simultaneous complex conjugation can have positive limiting prime mass on this range.
