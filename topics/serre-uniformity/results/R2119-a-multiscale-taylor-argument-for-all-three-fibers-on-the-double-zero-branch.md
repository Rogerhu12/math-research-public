# A multiscale Taylor argument for all three fibers on the double-zero branch

For every sufficiently large actual exceptional pair with trivial binary and ternary classes, write $J=A/B$, $T=A-1728B$ and $H=h(J)$ as in
[elliptic fiber dispersion](R2119-superlinear-dispersion-at-both-elliptic-fibers-including-the-phase-classes.md)
and [true pole dispersion](R2119-beyond-linear-dispersion-of-true-poles-from-the-two-small-levels-alone.md). No congruence on $p$ is imposed.

**Theorem.** For every fixed exponent in the row indicated, the total weight in any one projective residue class of the specified divisor, in one fixed chart, satisfies
$$
            \sum_q v_q(U)\log q\ll_\delta H/p^{1+\delta}.
$$

| $U$ | Range | Primes covered |
|---|---|---|
| $B$ | $0<\delta<1/3$ | all retained pole vectors of the true pole proof |
| $A$ | $0<\delta<3/7$ | all $q\nmid6p$ |
| $T$ | $0<\delta<1/3$ | all $q\nmid6p$ |

For $B$, retained means that the binary residue exponent is nonzero and the ternary pair is not zero. The total excluded pole weight is $O(H/p)$. Each row therefore forces $\gg_\delta p^{1+\delta}$ different primes and that many different vectors on its respective main set with the splitting requirements of the cited results. In particular
$$
                           H\gg_\epsilon p^{7/3-\epsilon}\log p
$$
for every fixed $\epsilon>0$, also for split $p$ in the Eisenstein field.

## 1. A rank estimate from successive log coefficients

We give the argument for fixed algebraic unit series $f_1,\ldots,f_d$ with constant term one in a parameter $z$. Here unit means invertible at $z=0$. Work over a fixed number field unramified at $p$, taking $p$ large enough for all the series coefficients to be integral there. Write
$$
       \sum_\nu a_\nu\log f_\nu(z)=\sum_{i\ge1} \ell_i(a) z^i,\qquad
               F_a(z)=\prod_\nu f_\nu(z)^{a_\nu/p}.
$$
Suppose finitely many rows through $M$ span the dual $d$-space, hence still do so on reduction for all sufficiently large $p$. Let $\mathcal A$ be a box subset of integer vectors distinct modulo $p$, of length $\le L$ in sup norm. Fix one prime above $p$. We take jets through degree $n_*<p$ and adjoin compatible roots of $p$ of orders dividing $M!$. In this section assume $n_*\ge M$.

If $S\subset\mathcal A$ is nonempty and its first $i-1$ log rows are constant on reduction, choose $a_0\in S$. At scale $z=p^{1/i}x$ all relative series $F_{a-a_0}$ for $a\in S$ are integral on the truncation and reduce to
$$
                        \exp(\overline{\ell_i(a-a_0)}x^i).       \tag{1}
$$
Indeed rows below $i$ have the factor $p$ by unramifiedness, and higher rows beyond $i$ gain positive valuation after division by $p$. All log and exponential denominators used through degree $n_*$ are units. The expression in (1) is a truncated series.

We claim the following for $1\le i\le M$. For each $1\le s\le |S|$ with $C_i s\le n_*$, relative monomials with exponents sums of at most $M-i+1$ differences of members of $S$ have linear combinations at scale $i$, integral through $n_*$, whose reductions span dimension at least $2^{-(M-i+1)}s$ on degrees through $C_i s$. Here one can take $C_{M+1}=1$ and $C_i=4(i+1)(C_{i+1}+1)$. The combinations are over the local field; their coefficients need not be integral. At step $M+1$ a common fiber is a singleton by the spanning hypothesis, and the constant suffices.

For the induction let $N$ be the number of distinct reduced values of $\ell_i$ on $S$, take $N'=\min(N,s)$ such values with one representative each, and put $j=\lfloor s/N'\rfloor$. Then $s/2\le N'j\le s$. A largest fiber $S'$ has at least $j$ members. Inside it use step $i+1$ with parameter $j$, giving independent reductions through degree $D=C_{i+1}j$. At the terminal singleton simply use $1$.

**Rescaling fact.** After changing from scale $i+1$ to $i$, the local span of the chosen combinations has integral representatives giving the same number of independent reduced **polynomials** of degree at most $D$, through the full truncation. Indeed the change multiplies the coefficient in degree $h$ by $\beta^h$ with $v(\beta)=1/i-1/(i+1)>0$. Before this change, every combination with primitive integral coefficient vector has a unit in the prefix through $D$, by the independence there. Afterwards some prefix entry has valuation $\le Dv(\beta)$ and every later entry has strictly higher valuation. This property comparing the two minima is unchanged by any nonzero scalar. The intersection of the rescaled span with the integral truncated module is saturated, hence its reduction has full dimension (extend a basis over the DVR by Smith form). The comparison shows the reduced tail vanishes, proving the fact.

Multiply these polynomials, using the corresponding integral series, by the $N'$ columns (1) from the representatives. They are independent through degree $C_i s$. To check this, even the families
$$
                     x^h\exp(c x^i),\qquad 0\le h\le D
$$
for the $N'$ distinct $c$ are independent there. Group exponents modulo $i$ and set $u=x^i$. In each group one needs only $u^a\exp(cu)$ through $a\le\lfloor D/i\rfloor$. Through degree $N'(\lfloor D/i\rfloor+1)-1$ in $u$ the full rectangular family is nonsingular, since multiplying rows by factorials gives the transpose of polynomial derivative evaluation with these multiplicities. The kernel vanishes by divisibility and all factorials are units. The original required degree is at most $N'(D+i)$, bounded by $C_i s$. This proves the independence and the inductive claim, since there is just one additional difference in each product.

## 2. Filling the initial orders

The claim at $i=1$ uses all of $\mathcal A$. Suppose $|\mathcal A|\ge n_*$ and let $\mathcal D$ be the ordinary orders of the nonzero reduced series at this scale in the integral part of the local span of all the indicated monomials. Include zero (use the constant). For every $2C_1\le n\le n_*$,
$$
                         |\mathcal D\cap[0,n]|\ge c n             \tag{2}
$$
for an absolute $c>0$ depending on the fixed rows only. In fact use $s=\lfloor n/C_1\rfloor$ in the claim and take row echelon pivots in increasing order of degree.

For an ordinary center where some difference of exponents has nonzero first row on reduction, order one occurs by subtracting the constant. Then $\mathcal D$ has positive lower density on *every* positive prefix, measured by $|\mathcal D\cap[1,n]|/n$, by decreasing the fixed constant. Bounded sums of $\mathcal D$ cover $[0,n_*]$. Here is an elementary finite version of the sumset argument. If $P,Q$ contain zero and have positive-prefix densities bounded below by $a,b$, then $P+Q$ has lower bound $a+b-ab$ on these prefixes. Between each consecutive pair of elements of $P$ starting at zero, use translations of $Q$ from the left endpoint to fill at least a proportion $b$ of the missing integers, also in the final gap to $n$. Iteration reaches a density greater than $1/2$ in a bounded number of sums. Two copies then cover each $n$ by intersecting the set with its reflection about $n/2$ inside $[0,n]$. Taking products accordingly, we obtain independent reduced series of every order through $n_*$. The products require exponents of norm only $O(L)$ and are combinations of original monomials. Their reduction proves full rank in characteristic zero.

At the cusp all first rows are zero, so instead start the claim at $i=2$ with $S=\mathcal A$. This gives (2) with another absolute constant at scale $p^{1/2}$. We require orders two and three there. For the pole chart use the notation of the true pole proof, so the first two nonzero log rows are
$$
      \ell_2(a)=(1-\omega)a_1+(1-\omega^2)a_2,\qquad
                         \ell_3(a)=-b_0 a_3,\quad b_0\ne0 .
$$
Choose zero in the box, and assume two exponent vectors have independent pairs $(\ell_2,\ell_3)$ on reduction. Order two is immediate. If some two distinct box vectors give the same reduced $\ell_2$, their difference $h$ has nonzero third coordinate on reduction in our application. In this case
$$
                  p^{-1/2}\big(F_h(\sqrt p\,x)-1\big)
                                       \equiv \ell_3(h)x^3
$$
on reduction through the full truncation: the quadratic coefficient has valuation at least one, and all log terms of degree four or higher have valuation at least one before division. We allow this additional difference among the columns. Thus order three is available too.

In this case use the sumset argument on $\mathcal D\cup\{1\}$. For any order $a$ in this enlarged set one can produce order $2a$ by squaring, using the available order two for $a=1$. It follows that *all even* orders through $n_*$ occur in bounded products. Multiplying also by an order-three series gives all odd orders starting at three, truncated as necessary. This proves the full possible rank (no linear row) in the case of a repeated value. If all the $\ell_2$ values are distinct, the many-color proof in Section 3 of the true pole theorem works directly through order $2k+1$ with $k=\lfloor n_*/4\rfloor$. It uses the two independent shifts above and more than $2k+1$ distinct values. This proves the required rank through an absolute positive fraction of $n_*$ in that case too.

## 3. Applying the argument to actual points

Use the fixed units from the two cited proofs, with $d=3$ at a pole and at $1728$, $d=4$ at zero. The spanning condition through some fixed $M$ holds: the logarithmic differentials are independent by their residues at the cusps. More explicitly, pull the two lists to one connected component of the full marked curve and evaluate the orders at the cusps. The valuation rows used in (2) of the elliptic fiber proof and (4) of the true pole proof are among these rows up to nonzero common scaling of each row, using the compatible markings (and conjugating any fixed coefficients as necessary). Alternatively the full geometric product action on the level-two and level-three labels is $S_3\times A_4$ by reduction of $\mathrm{SL}_2(\mathbf Z)$ modulo six. Hence the two cusp projections vary independently, giving the direct sum on cusp differences. Pullback to the chosen local parameter is injective for rational differentials in characteristic zero. So the log coefficient rows span, and a fixed nonzero minor suffices.

For the desired $\delta$ set
$$
 L=\lfloor p^{(1+\delta)/(d-1)}\rfloor,\qquad
                 n_*=\lfloor c_1 L p^\delta\rfloor.
$$
Here $n_*=o(p)$ in all the stated ranges. Use $\mathcal A=\Lambda\cap[-L,L]^d$ in each chart, where $\Lambda$ is the single residue congruence from the cited proofs. By pigeonholing differences,
$|\mathcal A|\gg L^d/p\asymp Lp^\delta$, enough for sufficiently small fixed $c_1$; reduction is injective on this box. At the ordinary local parameters above $0,1728$ choose a nonzero member of $\mathcal A$. The first slopes are rationally independent by the elliptic fiber proof, so their conjugate rows span, also modulo $p$ for large $p$. Choose a prime where the first row on this member is nonzero. At the pole take a prime where $(1-\omega,1-\omega^2)$ is independent of the two ternary residue coordinates, as in the true pole proof. Thus on the residue plane the pair $(\ell_2,\ell_3)$ has rank two. The reduced box spans the plane because $|\mathcal A|/L\to\infty$ and any line meets it at most $2L+1$ times. In particular distinct vectors with equal reduced $\ell_2$ have different third coordinates. This verifies every hypothesis used above.

For clarity the nonvanishing and summation use **only** the characteristic zero rank on exponents of length $O(L)$ in $\Lambda$, not the heights of the local linear combinations. Translate the exponents by a sufficiently large constant multiple of one lattice vector of length between $L$ and $2L$. By the true pole rows the translated monomials at the point all have valuation at least $Ln_l/p$ at some place over each true pole $l$. The translated series retain full rank by multiplication by an invertible series, with no linear term in the cusp case. Solve for a linear combination with constant term one supplied separately and vanishing to order $\gg n_*$. As in §§5–6 of the true pole proof its joint coefficient height is $O(n_*^2\log p)$. Whenever
$$
                              n_*^2\log p=o(LH/p),                \tag{3}
$$
the displaced valuations and $\log B\sim H$ imply the actual value is nonzero, of height $O(LH/p)$. At all primes in the chosen projective class the evaluated monomials equal the centered series since their residues are one, and the series are integral at those primes. The product formula in bounded degree now gives the asserted bound for the **sum** as in §3 of the elliptic fiber proof.

For $B$ the earlier theorem supplies $H\gg p^{2+\delta_0}\log p$ with any $\delta_0<1/4$ positive. Condition (3) follows for $(5/2)\delta<1/2+\delta_0$. This conclusion for $B$ implies $\gg p^{1+\delta}$ retained primes, each costing at least $p\log(p-1)$, hence that same height estimate with $\delta_0$ replaced by $\delta$. Iterating with strict inequalities reaches every $\delta<1/3$. With this bound available, (3) for the other rows follows from
$$
                    (1+\delta)/(d-1)+2\delta<4/3 ,
$$
giving precisely the two asserted open ranges. None of these arguments gives a bound independent of $p$ on the number of vectors realized.
