# Gaussian depths and all other attained normalizer quotient fields

Let the non-CM elliptic curve $E/\mathbf Q$ have selected Gaussian normalizer levels of product $P>1$ at coefficient primes above $37$. On the same curve take **all or any selection** of levels with a different actual quadratic normalizer quotient. Denote their product by $Q$ and their individual levels by $W_j$, with quotient fields $K_j\ne I=\mathbf Q(i)$. A prime contributes only its selected highest level. Keep the contact products $U,V$ of the [whole Gaussian level](R2119-the-whole-gaussian-level-at-nontriple-positive-contact.md).

**Two small primes.** Every $K_j$ splits at both $5$ and $13$. In particular the actual Gaussian field cannot coexist on the same curve with any other imaginary quadratic normalizer quotient of ordinary class number one.

**An effective bound for all the other levels together.** Use $t=2/3$ in general, $t=1$ if the cubic parts of the selected Gaussian layers generate the same cyclic character subgroup, and $t=2$ if $U=1$. For any fixed $1\le s<\sqrt{\mathrm e}$,
$$
 V\gg_{\epsilon,s}
    \min\!\left\{P^{\,2ts-\epsilon},
          Q^{\,2s(1-2\log s)-\epsilon}\right\}.                  \tag{1}
$$
Thus for example $V\gg_\epsilon\min(P^{2t-\epsilon},Q^{2-\epsilon})$. No bound on the number of distinct $K_j$ is assumed. For a *single* other field $K$ with product $Q_K$ one has the stronger discriminant statement
$$
  |\operatorname{disc}K|\gg_\epsilon
                \min(P^t,Q_K^2)^{2\sqrt{\mathrm e}-\epsilon}.     \tag{2}
$$
Constants and thresholds are effective.

## A nonzero Gaussian trace at split primes

Let $q\ge5$ be split in $I$, with $E$ potentially good. Fix a Frobenius lift at $q$. Pass to the residue-degree-one good model with this lift, taking a common inertia kernel if necessary as in the [binary witness argument](R2118-a-small-odd-three-cycle-and-all-Gaussian-depths.md). Write $a$ for its true integer trace, $|a|\le2\sqrt q$. Write a Gaussian reference Frobenius as $\pi=x+iy$, $x^2+y^2=q$. Both coordinates are nonzero. A Gaussian coefficient cannot equal $q$ because all Gaussian coefficient primes are inert in $I$.

Suppose $a=0$. The [global relative quartic signs](R2119-the-whole-gaussian-level-at-nontriple-positive-contact.md) make the quartic phases at this fixed lift all equal up to sign. According as the reference phase is real or imaginary, put $(u,v)=(x,y)$ or $(y,x)$. At each level $W$, trivial cubic phase gives the trace $\pm2u$ modulo $W$. Nontrivial cubic phase gives a trace of the form $\pm u\pm v\sqrt3$ in the residual comparison, so $W\mid u^2-3v^2$ upon multiplication by the conjugate factor. This latter divisibility also follows from the common Chebyshev formula. Thus
$$
                  P\mid 2u(u^2-3v^2),\qquad P\ll q^{3/2}.
$$
The integer is nonzero because $\sqrt3$ is irrational. If all the cubic parts generate one cyclic subgroup, they are either all trivial or all nontrivial at the same lift. In the former case $P\mid2u$ and in the latter $P\mid u^2-3v^2$, giving $P\ll q$. If $U=1$ all the cubic parts are trivial and $P\le2\sqrt q$. With an absolute $c>0$ small enough this proves $a\ne0$ at every such $q\le Y=cP^t$. For $q\le Y$ at which $E$ has a pole, the Gaussian Tate comparison instead requires $q\equiv1\bmod P$: a split Gaussian Frobenius lies in the nonsplit Cartan, and a Tate matrix with scalar semisimplification modulo $p$ in that Cartan is scalar modulo $p^h$ as well if its two eigenvalues $1,q$ coincide with the triangular Tate action there. More explicitly, an element acting triangularly on a primitive rank-one direct summand and lying in the unramified quadratic Cartan is scalar: a primitive vector is a unit in the rank-one unramified quadratic algebra, so its eigenvalue determines the element. The common Tate twist is a scalar sign. Thus even at higher depths the pole congruence holds.

For $q=5$ both coordinate choices have absolute values $1,2$, and the two possible quadratic factors have absolute values $11,1$. For $q=13$ the coordinate magnitudes are $2,3$, with quadratic factors $23,3$. None of the possible nonzero factors is divisible by a coefficient prime above $37$. Neither prime can be a pole. Thus the trace is nonzero at every Frobenius lift there and has magnitude less than $37$. If a $K_j$ were inert, or ramified, a lift outside its Cartan could be chosen, forcing zero trace modulo its coefficient prime. This proves the asserted splitting. In the list of nine class-number-one imaginary quadratic fields, the discriminants for which $5$ splits are $-4,-11,-19$. The symbol at $13$ is negative for the last two.

At a general potentially good $q\le Y$ split in $I$, every outside-Cartan $W_j$ with $q$ unramified in $K_j$ divides this same nonzero $a$. If $q$ itself were a coefficient prime of any selected other layer, the degree-one good model would be supersingular over $\mathbf F_q$ and its trace would be zero for $q>37$, already excluded. Therefore
$$
                 \sum_{j:\ (\operatorname{disc}K_j/q)=-1}
                       \log W_j\le\log(2\sqrt q).                \tag{3}
$$

## The weight of the negative quadratic signs

Each quadratic normalizer character has discriminant magnitude at most $24V$. At $q\ge5$ different from its coefficient prime, potentially multiplicative inertia reduces to scalars since the exceptional image has order prime to that coefficient. At a potentially good prime the tame inertia orders $1,2$ are scalar and orders $3,6$ have projective image of order three, necessarily in the Cartan. Only the order-four case can ramify the quotient. It has $v_q(j-1728)>0$ odd by the tame good-model discriminant and $c_6$ formula. At its own coefficient the exceptional prime-to-coefficient image of inertia is tame cyclic with projective order greater than two by the supersingular inertia bound for coefficients above $37$, hence in the Cartan. Quadratic fundamental discriminants have dyadic part at most eight and triadic part at most three.

Pull the quadratic character of $K_j$ back to Gaussian ideals by the rational norm. Its primitive part is nonprincipal as $K_j\ne I$. On every ideal prime where the primitive part is ramified assign the value $+1$, extending completely multiplicatively; one may likewise assign $+1$ at the primes above $2,3$ throughout. Denote this function by $e_j$. On split odd rational primes outside the stated fixed set and unramified in $K_j$ it is the original sign. On inert Gaussian primes it is one, as their norms are rational squares, with the assigned value at a common ramified prime. For a Gaussian integral ideal $\mathfrak a$ define
$$
               d(\mathfrak a)=\sum_{j:e_j(\mathfrak a)=-1}\log W_j.
$$
Then $0\le d\le\log Q$ and $d(\mathfrak a)\le\sum_{\mathfrak p\mid\mathfrak a}d(\mathfrak p)$, since a negative sign of a product needs at least one negative factor. Equation (3) bounds $d(\mathfrak p)$ at good-model split primes at most $Y$. Prime divisors of $\mathfrak a$ are counted distinctly in this inequality.

Fix a nonnegative nonzero smooth $h$ supported in $(1/2,1)$ and put probability on ideals proportional to $h(N\mathfrak a/X)$. For every $\delta>0$, if $X\ge V^{1/2+\delta}$,
$$
                   \mathbf E_X[d]=(\tfrac12+o(1))\log Q         \tag{4}
$$
uniformly and effectively as $X$ grows. Indeed the centered quadratic norm-character Burgess bound in the [quadratic comparison](R2119-quadratic-and-cubic-differences-on-the-same-gaussian-levels.md) saves a power for the primitive part at lengths $\ge V^{1/2+\delta/2}$. Replacing its zeros by $+1$ convolves with Euler geometric series supported at the prime ideals dividing $6V$; changing any nonzero values at a fixed prime introduces one more bounded Euler numerator there. In the convolution, norms at most $X^\gamma$ preserve the power saving if $\gamma>0$ is sufficiently small. For the remaining terms sum trivially and use, for fixed $0<c'<1/2$,
$$
 \sum_{\substack{N\mathfrak b>X^\gamma\\
                 \mathfrak p\mid\mathfrak b\Rightarrow\mathfrak p\mid6V}}
 \frac1{N\mathfrak b}
 \le X^{-c'\gamma}\prod_{\mathfrak p\mid6V}
              (1-(N\mathfrak p)^{-1+c'})^{-1}
 \ll_{\tau,c'}X^{-c'\gamma}V^\tau .
$$
The product bound follows by treating a fixed set of small primes separately and bounding the logarithm of each remaining factor by an arbitrarily small multiple of $\log N\mathfrak p$. Thus each filled character mean is $o(1)$ uniformly; multiplying by $\log W_j$ and adding yields (4) without a character-count loss.

Let $Z=\min(X,Y)$. For each prime ideal, the probability that it divides the random ideal equals
$$
          \frac1{N\mathfrak p}
         +O_h\left(\frac{\sqrt{X/N\mathfrak p}+1}{X}
                     +\frac{1}{\sqrt X N\mathfrak p}\right)
                 \quad (N\mathfrak p\le X),
$$
by the centered Gaussian lattice count. By the prime ideal theorem and Mertens' formulas in the fixed Gaussian field, summing these errors with unit weights costs $O_h(1/\log X)$, and with weights $\log N\mathfrak p$ costs $O_h(1)$. The expected contribution at prime norms at most $Z$ away from poles is at most $\tfrac12\log Z+O_h(\log\log(3X))$ using (3). Pole primes at most $Z$ have reciprocal mass $O((1+\log Z)/P)$ by $q\equiv1\bmod P$, with at most two ideals per rational prime. The expected contribution of norms in $(Z,X]$ is at most $\log Q\{\log(\log X/\log Z)+o(1)\}$ for $Z$ growing as a fixed power of $X$ or larger. Consequently
$$
 \left(\frac12-\log\frac{\log X}{\log Z}-o(1)\right)\log Q
                   \le \frac12\log Z+O_h(\log\log(3X)).          \tag{5}
$$
Here the pole error is $o(\log Q)$ as $P\to\infty$, since $Z\le cP^2$. Effective constants cover bounded $P$ in (1).

For (1), choose $X=(2V)^{1/2+\delta}$ with $\delta$ sufficiently small in terms of the displayed tolerance. If $X>Y^s$ the first alternative in (1) follows directly. If $X\le Y$, (5) gives $\log Q\le(1+o(1))\log X$. Otherwise put $u=\log X/\log Y\in[1,s]$. Equation (5) gives
$$
        \log Q\le(1+o(1))\,
                \frac{\log X}{u(1-2\log u)}
             \le(1+o(1))\frac{\log X}{s(1-2\log s)} .
$$
The second inequality uses that $u(1-2\log u)$ decreases on $[1,\sqrt{\mathrm e}]$. This gives the second alternative after adjusting $\delta$. If $V$ stays bounded, use a sufficiently large fixed $X$ (in terms of the desired tolerance and bound for $V$), which bounds $Q$ once $P$ is sufficiently large. Equivalently impose a fixed sufficiently large lower cutoff on $X$ in the formula above. This handles the bounded range uniformly.

## A single moving field

For one $K$ and product $Q_K$, at split Gaussian primes at most $Z_0=c'\min(P^t,Q_K^2)$ the filled sign must be positive, apart from poles, by (3) with just one field. Inert Gaussian prime ideals have sign one. Repeat the preceding expectation argument for the single character at length $X=(2|\operatorname{disc}K|)^{1/2+\delta}$, where (4) now uses its own conductor. The entire small-prime contribution in (5) vanishes apart from the pole error. If $X\le Z_0^s$ with fixed $1<s<\sqrt{\mathrm e}$, the upper bound would give $1/2\le\log s+o(1)$, a contradiction for large parameters. Letting $s$ approach $\sqrt{\mathrm e}$ gives (2). All these inequalities concern the actual quotient fields of the same curve; they allow the binary sign field and all contact radicals to vary.

## The corresponding result for an Eisenstein quotient

The weighted calculation applies with $\mathbf Q(\sqrt{-3})$ in place of $I$. Suppose $P_M$ is the product of the selected Eisenstein levels and the other product $Q$ now ranges over all different quotient fields. Let $B$ be the largest subproduct with one and the same actual cubic character in the oriented Eisenstein comparison. Take
$$
                Y=c\max\{P_M^{2/3},B^2\}.
$$
If a subproduct $B'$ has a common nontrivial cubic kernel (the actual characters may be mutual inverses), $c B'$ may also be included in the maximum. Then (1) holds with $P^{2ts-\epsilon}$ replaced by $(Y/c)^{2s-\epsilon}$, and (2) holds with $P^t$ replaced by $Y/c$.

Indeed, for a split prime write $\pi=(u+v\sqrt{-3})/2$ with $u,v$ integers. At a zero trace the eigenvalue condition gives $\mu_j^6\pi^6=-q^3$, so $(\pi/\bar\pi)^3=-\mu_j^{-6}$. The actual phases have common sixth power by the [Eisenstein quartic and cubic comparison](R2119-the-combined-contact-mass-across-all-eisenstein-depths-with-an-actual-fourth-order-part.md). All levels therefore divide either $u(u^2-3q)$ or $v(u^2-q)$, since $\sqrt{-3}$ is a unit at the coefficient primes. These are nonzero integers of magnitude $O(q^{3/2})$ at a split prime $q\ge5$. On a class of identical actual cubic characters, absorb the common value $\beta\in\mu_3\subset\mathbf Q(\sqrt{-3})$ into $\pi'=\beta\pi$. The quartic phases $\alpha_j$ differ only by sign. If their common square is $+1$, zero trace requires every level in the class to divide $\pi'+\bar\pi'$. If the square is $-1$, each must divide $(\pi'-\bar\pi')/\sqrt{-3}$, again a rational integer. Both witnesses are nonzero and $O(\sqrt q)$. For a common cubic kernel, the values at the chosen lift are either all one or belong to the two nontrivial possibilities. In the latter case there are at most two such linear trace factors, and their product is $O(q)$; the levels therefore give $B'\ll q$. This proves the stated interval. The elementary pole congruence, the assignment of value $+1$ at ramified primes, the centered norm-character bound, and the ideal-count expectation all apply on the fixed Eisenstein base as well. For clarity, the Eisenstein norm-character sum also follows by Dirichlet's hyperbola method from the convolution of the primitive rational quadratic character with its product by $\chi_{-3}$, with uniformly bounded local adjustments at $2,3$. Both characters are nonprincipal when the other quotient field differs from the Eisenstein base.

## An unbounded single level removes the relative-size condition

For either special base, the whole product of levels with other quotient fields satisfies the stronger effective conclusion
$$
             Q\ll_\epsilon V^{1/2+\epsilon}                         \tag{6}
$$
as soon as one selected level $W$ of the special base exceeds a constant depending only on $\epsilon$. Equivalently one may assume the product of the selected special-base levels exceeds a possibly larger such constant: the product of all distinct prime-power levels at most a fixed bound, counting at most one per prime, is bounded. No comparison of the sizes of $W$ and $V$ is required.

For the Gaussian base the zero-trace condition at a split potentially good prime places $(x,y)$ in one of a bounded number of lattices: either one coordinate vanishes modulo $W$, or $W$ divides $x^2-3y^2$ or $y^2-3x^2$. Each quadratic congruence on primitive prime-norm coordinates reduces to at most two lines modulo $W$. Indeed a coefficient prime dividing both coordinates cannot occur, and if a denominator in the slope formula were noninvertible the other coordinate would also vanish. In any of the resulting lattices every nonzero vector has squared length $\gg W$, as its nonzero value under the corresponding indefinite quadratic form is divisible by $W$. The scalar-coordinate lattices are the rectangular ones treated by the [quadratic Gaussian comparison sieve](R2119-quadratic-and-cubic-differences-on-the-same-gaussian-levels.md). The actual nonzero prime-norm points have both coordinates nonzero there.

For the Eisenstein base, from $4q=u^2+3v^2$, the two quadratic factors $u^2-q$ and $u^2-3q$ become $3(u^2-v^2)/4$ and $(u^2-9v^2)/4$. Thus all zero-trace points lie on one of the fixed linear congruences
$$
                 u=0,\quad v=0,\quad u=\pm v,\quad u=\pm3v
                         \pmod W.
$$
These are rectangular lattices up to one of finitely many fixed rational changes of coordinates; the parity condition on $u,v$ just restricts a fixed lattice. The line itself contains no split prime norms $q\ge5$ on any such direction, by the displayed norm formula (on $u=\pm v$ the norm is a square, and on $u=\pm3v$ it is three times a square). Thus the rectangular-lattice upper-sieve proof applies, with the fixed positive definite Eisenstein norm in place of the Gaussian norm. At a rational prime split in the base the two removed lines modulo that prime give density $2/\ell+O(1/\ell^2)$, and at an inert prime a primitive norm zero has density $O(1/\ell^2)$. This is the same dimension-one sieve, and away from the fixed changes of basis and the coefficient prime the lattice count is unchanged in order of magnitude. More explicitly the count within a fixed disk of squared radius $H$ in a coset of $d$ times one such lattice is its area main term plus $O(1+\sqrt H/d)$, by summing the lengths of parallel bounded-variation chords. For the balanced lattices the error is smaller. Thus the upper-sieve bounds of the [slowly growing level argument](R2119-separating-two-cubic-kernels-on-slowly-growing-gaussian-levels.md) give, for every fixed $\delta>0$,
$$
 \sum_{\substack{X^\delta<N\mathfrak p\le X\\
                \mathfrak p\ {\rm split,\ possible\ zero\ trace}}}
        (N\mathfrak p)^{-1}\ll_\delta W^{-1}+o_\delta(1).
$$
The bound is uniform in $W$; for the rectangular case $W\gg\sqrt H$ leaves no off-line points in a dyadic disk. The single coefficient prime may be omitted from the upper sieve at bounded loss. The same harmonic contribution from split pole primes is $O_\delta(1/\varphi(W))+o_\delta(1)$. If $W\ge X^{\delta/2}$ use the elementary sum over $q\equiv1\bmod W$. Otherwise the Brun–Titchmarsh inequality applies on the full interval $q>X^\delta>W^2$, followed by partial summation.

Take $X=(2V)^{1/2+\epsilon'}$ with $\epsilon'>0$ small and restrict the positive smooth ideal measure to ideals with no prime ideal factor of norm below $z=X^\delta$. The dimension-one fundamental lemma and the power-saving estimates for each filled quadratic character, with an ideal-divisibility condition shortening $X$ by $N\mathfrak d$, give
$$
       \mathbf E_{\rm rough}[d]=(\tfrac12+O(\rho))\log Q
$$
for any fixed $\rho>0$, taking $\delta$ sufficiently small depending on $\epsilon',\rho$ and then $X$ large. In detail one applies the upper and lower sieve weights to each nonnegative sequence $h(N\mathfrak a/X)(1-e_j(\mathfrak a))$ and to $h(N\mathfrak a/X)$. Their main local densities are $1/N\mathfrak p$: the ordinary ideal count supplies the same main term to both, and the filled character errors save a power uniformly up to level $X^\gamma$ for a fixed $\gamma>0$. Taking $\gamma/\delta$ large gives the relative error, exactly as in the linked two-kernel proof. The rough mass is $\asymp X/\log z$.

The rough ideals containing any of the indicated exceptional primes have relative mass $O(\delta)+O_\delta(1/\varphi(W))+o(1)$. Indeed rough cofactors of norm at most $X/N\mathfrak p$ number $O(1+X/(N\mathfrak p\log z))$ by the elementary dimension-one upper sieve, also when that cofactor bound is below $z$. Sum the second term using the harmonic estimates, and bound the first by the total number $O(X/\log X)$ of prime ideals. On every remaining rough ideal (3) and its Eisenstein version give
$$
              d(\mathfrak a)\le\tfrac12\log X+O(1/\delta),
$$
because the ideal has at most $1/\delta$ prime factors counted with multiplicity, and inert base primes contribute zero. On discarded ideals use $d\le\log Q$. First fix $\epsilon'$ and $\rho$, then a sufficiently small $\delta$, and finally a sufficiently large lower threshold for $W$. It follows that $\log Q\le(1+O(\rho))\log X+O_\delta(1)$ with the errors arbitrarily small. This proves (6). For bounded $V$ use a sufficiently large fixed lower cutoff on $X$ as in (1).

For an original curve with a Gaussian level above the threshold in (6), remove the selected coefficient primes of **all** quotient fields from $UVS$, with $S$ the odd pole support outside six. If $R$ is the remaining radical, one obtains
$$
          R\gg_\epsilon(PQ)^{1/5-\epsilon}.
$$
To see this, the [inactive external bound](R2119-balanced-norm-ideals-at-the-imaginary-dyadic-cubic.md) gives $R\gg P^2/Q$ when $U=1$, while (6) gives $R\gg_\epsilon Q^{1-\epsilon}/P$ since $V$ is squarefree. Taking the larger of the two bounds gives the exponent $1/5$, with their unperturbed exponents equal when $Q=P^{3/2}$. If $U>1$, put $A=\exp(2/3)+\sqrt{\mathrm e}$. The [centered Gaussian contact estimate](R2119-centered-gaussian-character-sums-and-the-full-external-contact-radical.md) improves the first bound to $P^{A-1-\epsilon}/Q$. Balancing now at $Q=P^{A/2}$ gives the stronger exponent $(A-2)/(A+2)-\epsilon$. The two contact supports are disjoint, and deleting any collection of coefficient primes costs at most its product of levels.

## The class-number-one CM labels

More generally the following small-prime test applies whenever the oriented residual character of a class-number-one imaginary quadratic label $K$ satisfies the unramified principal-ideal comparison $\lambda^{12}(\mathrm{Fr}_{\mathfrak q})=\pi^{12}$ at the indicated split primes, where $\pi$ generates $\mathfrak q$. This is the single-layer input needed from the class-number-one twelfth-power comparison, and no uniform-depth lifting of it is used here. The coefficient $p>37$ is inert in its CM label. If the original good-model trace vanishes modulo $p$ at $q=N\mathfrak q$, its determinant $q$ gives $\lambda^2=-q$ there. Therefore $\pi^{12}=q^6$ modulo the coefficient and $\pi^6-\bar\pi^6=0$ modulo that prime. With $u=\pi+\bar\pi$ its factorization is
$$
     \pi^6-\bar\pi^6=(\pi-\bar\pi)u(u^2-q)(u^2-3q).
$$
The unit choice in $\pi$ does not affect the vanishing because units in the nine fields have order dividing twelve. At the following primes the only possible prime factors of $N(\pi-\bar\pi)$ above $37$ are ramified in $K$, and so cannot be its inert coefficient. All the rational factors in the table have prime factors at most $37$. Each $q\le17$ is potentially good on $E$, since a pole would require $q\equiv\pm1\bmod p$. Thus every other actual quotient on that same curve must split at $q$ by the Frobenius-lift argument above.

| $\operatorname{disc}K$ | $q$ | $\pi$ | $u$ | $u^2-q$ | $u^2-3q$ |
|---:|---:|:---|---:|---:|---:|
| $-3$ | $7$ | $2+\sqrt{-3}$ | $4$ | $9$ | $-5$ |
| $-3$ | $13$ | $1+2\sqrt{-3}$ | $2$ | $-9$ | $-35$ |
| $-4$ | $5$ | $1+2i$ | $2$ | $-1$ | $-11$ |
| $-4$ | $13$ | $2+3i$ | $4$ | $3$ | $-23$ |
| $-7$ | $2$ | $(1+\sqrt{-7})/2$ | $1$ | $-1$ | $-5$ |
| $-8$ | $3$ | $1+\sqrt{-2}$ | $2$ | $1$ | $-5$ |
| $-8$ | $11$ | $3+\sqrt{-2}$ | $6$ | $25$ | $3$ |
| $-11$ | $3$ | $(1+\sqrt{-11})/2$ | $1$ | $-2$ | $-8$ |
| $-19$ | $5$ | $(1+\sqrt{-19})/2$ | $1$ | $-4$ | $-14$ |
| $-43$ | $11$ | $(1+\sqrt{-43})/2$ | $1$ | $-10$ | $-32$ |
| $-67$ | $17$ | $(1+\sqrt{-67})/2$ | $1$ | $-16$ | $-50$ |

These split requirements distinguish every pair in the nine-field list. For $-3$, the $7$-split labels are $-3,-19$, and $13$ is inert for $-19$. The Gaussian case was checked above. Only $-7$ splits at two. Only $-8,-11$ split at three, and $11$ ramifies for $-11$. Among $-19,-43,-67,-163$, only $-19$ splits at five. Among the last three, only $-43$ splits at eleven. Finally $17$ is inert for $-163$ and split for $-67$. Thus among labels satisfying the stated class-number-one comparison at these primes, at most one occurs on any given curve. This test is independent of the number of levels sharing a label.
