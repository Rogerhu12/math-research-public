# All admissible receivers in the single-factor estimates

Use [the improved single-factor estimate](R2119-an-error-of-order-one-over-the-exceptional-prime-for-a-single-receiving-factor.md) for a sufficiently large exceptional pair, with its notation. Replace the prime class $\mathcal T$ by
$$
           \mathcal A=\{t\ne p:\ E\text{ has good reduction at }t,\quad
                  t\not\equiv\pm1\bmod p,\quad q_p(t)\ne0\}.
$$
Here $q_p(t)=(t^{p-1}-1)/p\bmod p$. This set has natural density $(p-3)/p$ among rational primes by counting unit classes modulo $p^2$. Put
$$
                   c=\frac{k}{|N|}-\frac{866}{p+1}
                                  \ \ge\ \frac12-\frac{866}{p+1}.
$$

**Theorem.** For every $\varepsilon>0$, the proportion among $t\in\mathcal A$ up to $X$ satisfying
$$
                      \frac{\dim Q_{t,m}}{[K_m:\mathbf Q]}<c-\varepsilon
$$
is below $\varepsilon$ for all sufficiently large $X,m$ independently. For every given infinite set of indices $\mathcal I$, a relative natural density-one set of $t\in\mathcal A$ satisfies
$$
              \limsup_{\substack{m\to\infty\\m\in\mathcal I}}
                    \frac{\dim Q_{t,m}}{[K_m:\mathbf Q]}\ge c .
$$
Both assertions hold also within any fixed positive-density subset of $\mathcal A$. In particular no condition of splitting in $K_1$ or of having nonzero first principal Frobenius digit is needed.

## 1. Partition into bounded initial data

For an element $\sigma$ of the absolute Galois group write $g$ for its image in $\Delta=\varprojlim\Delta_m$, $g_1$ for the image in $N=\Delta_1$, and $f$ for the order of $g_1$. Then $p\nmid f$. Write $e\ge1$ for the index such that
$$
                             g^f\in P_e\setminus P_{e+1}
$$
in the projective principal groups, with $e=\infty$ when $g^f=1$. For any integer $b\ge h$, the primes with $e\ge b$ have upper density at most $p^{h-b}$. Indeed, from level $j$ to $j+1$ for $j\ge h$, each element has $p^3$ lifts by §1 of [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md). If its $f$-th power is trivial at level $j$, varying the lift changes the next digit of that power by the image of
$$
                         \sum_{i=0}^{f-1}\operatorname{Ad}(g_1)^i
$$
on the trace-zero matrices. This has rank at least one since $g_1$ has a nonzero trace-zero centralizer and the sum acts by $f$ on it. For a nonscalar matrix representative one may subtract half its trace, and for the identity take any nonzero vector. At most $p^2$ lifts can continue to have trivial $f$-th power. Induction and Chebotarev give the bound.

For each finite $e$ fix one attained conjugacy class on the compositum of $K_{e+1}$ with the field of [the local second-layer calculation](R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level.md) prescribing this $e$ and an admissible residue. Both $e$ and $f$ are constant there. Write $\mathcal T'$ for the resulting primes and take $u\in\mathcal T'$. At height $m\ge e+1$ every residue degree over a receiver in this class is
$$
                                   f p^{m-e}
$$
by the principal power rule. Thus requiring characters to split at all places over a receiver costs at most $|N|a_m/(f p^{m-e})=O_e(s^2)$ uniformly over the class, where $s=p^{m-1}$.

## 2. The rational matrix on one class

The cochain formula (3) and the comparison (4) in §1 of [the simultaneous splitting calculation](R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs.md) hold on the simultaneous splitting domain for $t,u\in\mathcal T'$. The local characters and lifts at both receivers are zero, even when the residue field contains $\mu_p$. Over $p$ the required comparison is fixed by the chosen class. The splitting of the rational primes in $K_1$ was only used there in the count of places.

Use [the matrix of fractions](R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields.md), with the following changes. For a rational Frobenius representative $\sigma$ at $t$ use representatives
$$
                   \sigma_v=d\sigma^f d^{-1},
                            \qquad d\in N/\langle g_1\rangle
$$
over $K_1$, choosing lifts for the cosets. Do the same at $u$. Work for $m,i\ge\max(h,e+1)$. In §3 there the denominators $T_v=\bar\sigma_v^{-1}-1$ now satisfy
$$
                                1\le \nu(T_v)\le p^{e-1}.
$$
In fact an element with first nonzero digit at $e$ has in the ordered group coordinates either an axis exponent of exact valuation $e-1$ or a plane exponent of exact valuation $e-h$ when $e\ge h$. The corresponding pure power of a generator minus one has weight $p^{e-1}$ with nonzero coefficient, by the binomial expansion in characteristic $p$. The denominator sets are compact and avoid zero. The scalars $\lambda_v$ there are unchanged, since the valuation of the rational prime is one in the unramified local extension and the unramified test character has value one on the local Frobenius. All the Shapiro and primitive arguments use these local Frobenius elements. Thus (1) there holds with error degree at least $s-p^{e-1}$.

For the distribution in §4 there, use commutator products $\kappa$ on the subgroup fixing $K_i$ and the local comparison field, which also fixes the prescribed data. Modulo level $i$ all values of $A$ on these products and their conjugates are zero. The change from $\sigma$ to $\kappa\sigma$ at the place indexed by $d$ inserts the $f$ factors
$$
                  d\sigma^j\kappa\sigma^{-j}d^{-1}\qquad (0\le j<f)
$$
before the original element. Hence it preserves the input $b_v=A(\sigma_v)$ and the image $\bar\sigma_v$ at this level, and the increments of $H$ add by (3) there. The dot product over the regular coordinates at each factor sums the transported wedge over $\Gamma_i$. The transports of the $f$ factors and all the coset representatives give every element $d g_1^j$ of $N$ once. This yields exactly the whole trace over $\Delta_i$. The remainder of the invariance proof, including the multiplier killing the bounded restriction kernel, is unchanged. In particular the limit distribution for $\mathcal T'$ has the translations (2) there.

## 3. Passing to all primes

For fixed $\mathcal T'$ the proof of [the single-factor theorem](R2119-near-half-the-degree-for-a-single-receiving-factor-uniformly-in-the-prime-count-and-the-tower-height.md) and its improved estimate now applies. Indeed the bound for the number of equations ensuring splitting at $t$ still allows a multiplier in degree $O_e(s^{2/3})$ on each row. In §1 of the improved estimate the normalized error degree is now at least
$$
                         s-p^{e-1}-2\max_j \nu(D_{jj})\longrightarrow+\infty
$$
with $D$ the diagonal of normalizers there. The leading codimension and rank constants are independent of $e,f$. This proves both assertions within the fixed class.

For each $b$ the classes with $e<b$ form a finite list, so the exceptional sets for the second assertion have density zero on their union. For the first assertion both height and counting thresholds can be maximized over that list, using any smaller positive error. The remaining tail $e\ge b$ has relative upper density tending to zero by §1. This proves both assertions on $\mathcal A$. Finally a fixed positive-density subset permits the same conclusions by bounding its exceptional counts by the counts on $\mathcal A$, decreasing the error used there as necessary.
