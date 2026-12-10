# A fixed prime support and an all-size quadratic bound for the numerator ideals of the original Hankel matrices

Use the physical ratio $R_k=h_k(s_{225})/h_k(a_{5625}/a_{5625}(0))$ and the $B=(x\sigma^2)^{45}$ ratio of [the integer Hankel numerator ideal, (1)–(5)](2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md). All fixed normalization primes are omitted. Fix $90\mid L$. Write $J_m(L)$ for the integral numerator ideal of that source with the same increasing nonnegative integer row and column indices and the additional restriction
$$
                           x_i+y_j\ge 2m .
$$
This simply shifts the available Hankel window by an amount linear in its size. The $89$ anti-diagonal proof still gives a nonzero witness within weights $O(Lm)$. We obtain the following results with $m$ tending to infinity for a **fixed** prime and stride.

* At a native $p$ with $p-\chi_K(p)\mid L$, finite whole usual primary group implies $v_pJ_m(L)=0$ for every $m$. Infinite group implies
$$
             v_p J_m(L)\ \ge\ (1+v_p L)m^2-O_p(m\log(2m))             \tag{1}
$$
for all $m$, with no condition $2m<p$. This holds for both reduction types on the physical ratio and at inert primes on the $B$ ratio.
* There is a finite set $\mathcal P(L)$ of rational primes supporting **all** $J_m(L)$ simultaneously, at either ratio, and
$$
    \sum_{q\in\mathcal P(L)}\log q\ \ll\
                       \sum_{g\mid L}g\log(2g) .                       \tag{2}
$$
The right side has no dependence on $m$. A description by fixed positive Hermite values is given below. This concerns the numerators of the determinantal ideals; the rational Hankel entries can have denominators at other primes.
* Uniformly in $m,L$ (outside the same fixed normalization set),
$$
      \frac{\log\operatorname{Norm}J_m(L)}{[F:\mathbf Q]}
                        \ll Lm^3\log(2Lm).                            \tag{3}
$$
Thus defining the liminf of the left side divided by $m^2$ makes sense as an extended nonnegative real number, over one finite prime support for fixed $L$. Formula (1) gives a lower bound from each bad native place on that scale. Formula (3) does not assert a finite upper bound for that liminf after the division.

## The integer Vandermonde factors and the ordinary inner ball

At a native infinite-primary place set $\tau=1+v_pL$ and $a=\tau-1/(p-1)$. For $f_L(s)=R_{Ls}/s^2$ the analytic part has a series $\sum_j c_j s^j$ with
$$
               v_p c_j\ge (j+2)\tau-v_p((j+2)!)
                         \ge a(j+2).
$$
This follows for the inert graph in its true ratio coordinate, and for the ordinary physical pair after restricting the two actual integral measures to the units. On the ordinary side the discarded entry has valuation at least $Ls-2v_p(s)$, by (5) of the linked proof with its rank-zero unit denominator. The split native order of the analytic part before dividing by $s^2$ comes from the original two Euler factors and the mixed-height comparison. At an inert prime there is no discarded entry.

For an $h$-row minor of the analytic part, expand its matrix on the two monomial bases in $x$ and $y$. Its coefficient at $x^u y^v$ has valuation at least $a(u+v+2)$. By Cauchy–Binet the surviving monomial determinants have distinct exponents on each side, so their coefficient determinant has valuation at least $a h(h+1)$. In addition
$$
 \det(x_i^{u_j})\ \text{is divisible by}\
       \prod_{i<j}(x_j-x_i),\qquad
 \prod_{i<j}(x_j-x_i)\ \text{is divisible by}\ \prod_{j=0}^{h-1}j! .
$$
The first assertion is division of an alternating polynomial by the integral Vandermonde. For the second, the determinant on the binomial-polynomial basis of degrees $0,\ldots,h-1$ is integral at all the chosen integer arguments and equals the Vandermonde divided by the stated factorials. The second monomial determinant gives the same factor using the $y$'s. Thus the analytic minor has valuation at least
$$
           a h(h+1)+2\sum_{j=0}^{h-1}v_p(j!)
               \ \ge\ \tau h^2-O_p(h\log(2h)).                       \tag{4}
$$
Indeed the digit sum of any $j\le h$ is at most $(p-1)(1+\log_p h)$, and hence the leading $h^2/(p-1)$ from the two Vandermondes pays the entire factorial slope in $a$. The argument applies first to polynomial truncations and then to their convergent determinants. Use value one for an empty minor.

In the ordinary case, $s\ge2m$ gives
$$
          Ls-2v_p s\ \ge\ (L-2/p)s\ \ge\ 2m\tau .
$$
Here $v_p(s)\le s/p$ for all positive integers and $L\ge(p-1)p^{v_pL}$. On expanding the actual determinant, a term using $j$ ordinary errors contains an analytic minor of size $m-j$. By (4) its valuation is at least $\tau(2mj+(m-j)^2)-O_p(m\log(2m))$. This proves (1). In the finite-primary case the native ratio divided by $s^2$ has a nonzero simple-pole term as $s$ tends $p$-adically to zero. Taking the middle anti-diagonal sum to be a sufficiently large $p$ power leaves all other offsets bounded and the middle uniquely dominant, also when some offsets are divisible by $p$. The size restriction $s\ge2m$ is satisfied. This proves the finite-primary assertion in every size. These arguments concern the whole usual primary group in the equivalences of the linked proof.

## One nonzero angular value excludes a prime in every size

Let $c_0=90\cdot89^{t_0}$ be the fixed integer of the [sparse-window comparison, (3)–(5)](2026-12-10-a-growing-rank-for-the-actual-theta-ratios-on-short-windows-of-any-six-divisible-stride.md). The nonzero linear coefficient of both original ratios at $89$ guarantees, after fixing $t_0$ once, that for every divisor $g$ of $L$ the three numbers
$$
                    h_{c_0g}(U),\quad h_{c_0g}(V),\quad h_{c_0g}(B)
                                                                        \tag{5}
$$
are nonzero algebraic integers outside the fixed set. Their heights are $O(g\log(2g))$. For a good prime $q$ take $r=q-\chi_K(q)$ and $g=\gcd(L,r)$. In its group include in $\mathcal P(L)$ the primes $q\le 2c_0g+20$ and all $q$ for which at least one value in (5) vanishes at some place over $q$. By $q\equiv\pm1\bmod g$ the first list in this group has bounded cardinality and log weight $O(\log(2g))$; the true heights bound the weight of the second by $O(g\log(2g))$. Fixed normalization primes can be included. This proves (2) for this finite set.

For every other $q$ the low angle $i=c_0g$ is smaller than $r$ and has nonzero numerator and denominators modulo $q$. The original ordinary positive moment congruence and the inert corrected exponential congruence show that $R_n$ is a local **unit** for every $n\equiv i\bmod r$, $n>0$. These are (4)–(5) of [the full degree-ninety pencil](2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md). At an inert prime the common factor is $b!c^{-b}/n!$ for $n=rb+i$, with $v_qc=-1$; the error bound $j-\lfloor(jr+i)/(5(q-1))\rfloor\ge1$ allows every $b$. Thus this statement uses the actual ratios even when the individual raw derivatives are both divisible by $q$.

Use the **same level for every matrix size** and set its row and column step to $e=r/g$, which is prime to $q$. Choose the central sum $h_0$ with
$$
         L h_0\equiv i\bmod r,\qquad q^b\mid h_0,\qquad
         h_0>(m-1)e+2m
$$
by the Chinese remainder theorem. The first congruence is solvable modulo $e$. Every sum $h_0+(i'+j'-m+1)e$ now lies in the same angular class after multiplication by $L$. All numerator ratios are consequently units. The valuations of the off-diagonal denominators are bounded in terms of $m,q$ as $b$ tends to infinity: their valuations are eventually $2v_q(i'+j'-m+1)$ because $e$ is a unit. The middle entries have valuations at most $-2b$, in disjoint rows and columns. The anti-diagonal is the unique term of least valuation for sufficiently large $b$. A negative determinant valuation excludes $q$ from the entire numerator ideal in that size. This works for every $m$, including $m\gg q$. It justifies the simultaneous support in (2) using one seed per divisor, instead of multiplying local choices for distinct primes.

## Global cost of a common finite rectangle

To see (3) choose the $89$-adic root $89^\ell$ larger than $3m$ and large enough for the known nonzero simple coefficient to dominate its bounded analytic tail. Use the fixed common multiplier $c_0$ on the integer row and column lists if necessary. The minimal such power is $O(m)$ with an absolute constant for the two fixed original references. The resulting anti-diagonal determinant has sums at least $2m$, all in a fixed interval of length $O(m)$, and weights at most $O(Lm)$. It is nonzero at $89$. The archimedean determinant bound uses $m!$ products of at most $m$ entries. For a common global denominator one may use the product, over the $2m-1$ different sums $t$, of $(t^2 h_{Lt}(W))^m$, with $t$ including its fixed common multiplier. The field-normalized heights of each denominator and numerator derivative are $O(Lm\log(2Lm))$. Clearing this one common product produces a numerator of height $O(Lm^3\log(2Lm))$, including the finitely many fixed denominator places and the factor $m!$. Since $J_m(L)$ divides the numerator ideal of this particular determinant, every finite place is included in (3).

The lower bound from a fixed bad native prime in (1) has order $m^2\log p$. The global witness here has height of order at most $Lm^3\log(2Lm)$. A global estimate on the same true ideals at the quadratic scale, sufficiently precise to distinguish the native places, would give further information. The slope in (1) by itself provides no such upper bound.
