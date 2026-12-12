# Nonproportional rows and bounded rank for the translated dual ideals

**Theorem (proved).** In the setting of [the seven-sixteenths bound](R2119-two-short-linear-forms-on-the-full-connecting-ideal-and-seven-sixteenths.md) suppose $P=D^{\theta+o(1)}$ along a sequence with $P\ge D^{2/5}$, $D\to\infty$. Fix
$$
            \frac14<\beta<2\theta-\frac12,\qquad
            \delta=\theta-\frac14-\frac{\beta}{2}>0 .
$$
Use $\mathcal S$, $I_C$ and $r$ of [the common value theorem](R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md). For any fixed $m\ge2$ there are distinct classes $C_1,\dots,C_m$ and a collection of $D^{\beta-o(1)}$ primitive integral ideals $b$ of norm at most $D^\beta$ for which $C_j/[b]\in\mathcal S$ for every $j$. Take balanced inverse ideals $a_j$ as below. Generators
$$
                     (z_{jb})=a_j b I_{C_j/[b]}                    \tag{1}
$$
can be chosen with the following properties, after a further restriction still leaving $D^{\beta-o(1)}$ columns.

* The columns in $K^m$ lie in a rational vector space of dimension $t$ and span a $K$-space of dimension $s$, where $t$ is their actual rational rank. Each two rows are nonproportional over $K$, even on any subcollection of $D^{\beta-o(1)}$ columns.
* We have $2\le s<t\le2s$ and
$$
        \beta\le (2\theta-t\delta)\frac{t-s+1}{t},
          \qquad 3\le t\le (2\theta-\beta)/\delta .                 \tag{2}
$$
The estimates are along constant-rank subsequences. In particular one can impose arbitrarily many pairwise nonproportional rows while the column ranks are bounded independently of their number.

## 1. Common columns with one residue pattern

Put $B=D^\beta$. The number of primitive integral ideals of norm at most $B$ is $D^{\beta-o(1)}$. Indeed (3) of the common value theorem works above $D^{1/4+\epsilon}$ for any fixed $\epsilon>0$, by taking the Burgess parameter sufficiently large and an intermediate cutoff strictly between exponents $1/4$ and $1/4+\epsilon$. Remove integer multiples by Möbius inversion $\sum_{l\le\sqrt B}\mu(l)A(B/l^2)$. For $l\le D^\nu$ with sufficiently small fixed $\nu>0$ use that estimate, and for the rest use $A(t)\ll t\log(2t)$. This gives main term $B L(1,\chi_K)/\zeta(2)$ with power-saving absolute error relative to $B$. All these primitive ideals are prime to $P$ since the primes of $P$ are inert. Their classes are distinct: the product of one with the conjugate of a second in its class would be principal of norm $\le B^2<D/4$. Its generator would be rational, forcing the two primitive ideals equal.

Fix $0<\nu<\beta/5$. We may require $Nb\ge D^{\beta-\nu}$ and $N\gcd(b,(D))\le D^\nu$. For any fixed integral ideal $M$ of polynomial norm, at most $D^{\beta-\nu+o(1)}$ of the $b$ have $N\gcd(b,M)>D^\nu$, by summing the ideal counting bound over divisors of $M$. The same saving applies to the lower cutoff.

There are $h=D^{1/2+o(1)}$ ordinary classes. Each column $b$ admits $|\mathcal S|=D^{1/2-o(1)}$ possible row classes $C$ with $C/[b]\in\mathcal S$. For a row take $a$ of minimal integral norm in $C^{-1}$, primitive and prime to $P$. Discard those of norm below $D^{1/2-o(1)}$, with a subpower cutoff chosen so that the discarded count is $o(|\mathcal S|)$ by the ideal counting bound. In detail, the number below $V$ is at most $O(V\log(2V))$, so one can take $V=|\mathcal S|/\log^3(2D)$. By Minkowski $Na\ll\sqrt D$. In a reduced basis of $a$ both lengths are $D^{1/4+o(1)}\sqrt{Na}$: the lower bound follows by applying minimality in the inverse class to $(z)a^{-1}$, $0\ne z\in a$, and the upper bound by the covolume. Minimal norms in inverse classes agree by conjugation. Thus the two integral coordinates of $z_{jb}$ in such a basis of $a_j$ have absolute values at most
$$
                     W=D^{1/4+\beta/2+o(1)}.                       \tag{3}
$$

In selecting ordered $m$-tuples of rows discard also repetitions and pairs whose class difference is the square of a class with an integral representative of norm $\le D^{0.38}$. This removes at most $D^{0.38+o(1)}$ choices after fixing any one row. Counting admissible tuples for each column and dividing by $h^m$ gives one tuple having $D^{\beta-o(1)}$ common columns.

In this selection we also exclude incidences $(C,b)$ with
$
        N\gcd(b,\overline{I_{C/[b]}})>D^\nu
               \quad\text{or}\quad N\gcd(b,\bar a)>D^\nu .
$
For the first test fix $I$ and sum the preceding divisor bound over $I\in\mathcal S$, each $I,b$ determining $C$. For the second fix the row. Thus we lose at most $D^{1/2+\beta-\nu+o(1)}$ incidences, each spoiling at most $m h^{m-1}$ tuples. This leaves the preceding common-column count intact.

For each $a_j,b$ choose a twelfth root of $\Phi(a_j),\Phi(b)$ modulo $P$ in $\mathcal O_K/P$, denoted by $A_j,B_b$. These exist by the actual diagonal characters at local Frobenius lifts, multiplied over the ideal factorization. By §3 of the common value theorem one has $I=(z)\mathfrak b$, $\mathfrak b$ prime to $P$, with $z\equiv r\sqrt{-D}\lambda$ and $\lambda^{12}=\Phi(\mathfrak b)^{-1}$. Take a generator of $a_j b\mathfrak b$ and multiply by $z$. The principal relation for $\Phi$ gives
$$
             z_{jb}\equiv r\sqrt{-D}\,\xi_{jb} A_j B_b\pmod P,
                     \qquad \xi_{jb}^{12}=1 .
$$
No division by $r$ occurs. Pigeonhole the tuple of roots across the fixed rows at a cost of at most $12^{m\omega(P)}=D^{o(1)}$. Now the reduced integral coordinate columns modulo $P$ are obtained by a **single** linear map from the two coordinates of $B_b$ since all $a_j$ are prime to $P$.

## 2. Excluding fixed ratios on large subcollections

Suppose two rows are proportional on $D^{\beta-o(1)}$ columns. Then the ideal ratios $I_{C_i/[b]}/I_{C_j/[b]}$ are fixed. Write the norm ratio in lowest terms as $u/v$. For any such column the two norms are $gu,gv$, both congruent to $Dr^2\bmod P$. Thus $(g,P)\le r^2$, and if $u\ne v$ we get $\max(u,v)\ge P/r^2$. Also $g$ is restricted to one residue modulo $P$ by a Bézout combination of $u,v$. The number of choices is at most $1+D^{1+o(1)}/P^2$. Each norm allows $D^{o(1)}$ columns by the divisor bound and distinct classes. This contradicts $\beta>1/4$ since $1-2\theta\le1/5$.

If $u=v$, the ratio is $J/\bar J$ for a primitive integral ideal $J$ supported on split primes, coprime to its conjugate. This follows by taking positive exponents in the norm-one ideal factorization. Its norm divides every numerator norm. It is prime to $P$. The number of possible numerator norms is at most $1+D^{1+o(1)}/(P NJ)$, by the fixed residue modulo $P$. Thus $NJ\le D^{1-\theta-\beta+o(1)}<D^{0.38}$. The difference class is $[J]^2$, excluded in §1.

## 3. Rational and quadratic ranks

Restrict further to a subset of $D^{\beta-o(1)}$ columns of minimal $K$-rank $s$. Equivalently pass to a subsequence realizing the smallest possible constant rank with this many columns. Every proper $K$-subspace of their span now contains at most $D^{\beta-\epsilon_0}$ columns for some $\epsilon_0>0$ uniformly for sufficiently large $D$, since otherwise a subsequence lowers $s$. This finite descent is possible since $m$ is fixed. We have $s\ge2$ and $s\le t\le2s$.

Let $\Gamma$ be the integral lattice generated by the chosen columns in the $2m$ coordinates of (3). All $t$-row minors of $t$ columns are divisible by $P^{t-2}$: modulo $P$ the matrix factors through a free rank-two module, so expand a lift of that factorization plus $P$ times an integral matrix. This gives covolume at least $P^{t-2}$ in the real span, by the same divisibility on a lattice basis. A reduced lattice basis $v_1,\ldots,v_t$ in increasing order of length has product of lengths $\ll_m\operatorname{covol}\Gamma$, with each length $O_m(W)$ by the spanning columns. These are the usual successive minima basis bounds in fixed dimension, also obtained by recursively lifting a reduced basis of the orthogonal projection along a shortest primitive vector and reducing the parallel component by rounding. By the cofactor formula the coordinate bounds of any chosen column in this basis are $H_i\ll_m W/|v_i|$, with $H_i\ge1$ in decreasing order and
$$
                        \prod_i H_i\le D^{2\theta-t\delta+o(1)}.     \tag{4}
$$

There is a nonzero $K$-linear functional on the $K$-span killing $v_1,\ldots,v_{s-1}$. Take it with algebraic integer coefficients of polynomial size, by solving the linear equations with minors using the ideal-coordinate identifications of §1 and extending to the ambient space. For example extend a maximal independent sublist of the first $s-1$ vectors by basis vectors of $\Gamma$ to $s$ independent vectors over $K$, take a nonzero $s$-row minor, and replace the last column by the argument. The basis entries in $K$ are integral of polynomial size by (3) and the reduced ideal bases. The functional on a column is an algebraic integer in $b$ by (1). Except for the excluded proper subspace it is nonzero, so each value allows at most $D^{o(1)}$ possible ideal divisors $b$ by the norm bound. There are at most $O_m(\prod_{i\ge s}H_i)$ values. This proves the first inequality of (2) by (4) and monotonicity. Counting all coordinate tuples gives the second upper bound in (2).

Finally suppose $s=t$. Take a nonzero $t$-row determinant $M$ of the $K$-independent basis vectors $v_i$ viewed in $K^m$. This is integral of polynomial norm. For every column, $b$ divides $M$ times each of its rational integer coordinates in this basis by Cramer's rule and (1). Choose a column with $N\gcd(b,(M))\le D^\nu$, using the fixed ideal bound in §1. Remove this gcd from $b$ and then remove every ramified factor, leaving an ideal $b'$ of norm at least $D^{\beta-3\nu}$. Indeed a primitive ideal has ramified exponents at most one. The ideal $b'$ divides each rational integer coordinate, hence so does $\overline{b'}$. Since the $v_i$ are integral in every row, $\overline{b'}$ divides every $z_{jb}$. But $\overline{b'}$ is coprime to $b$ by primitivity and the removal of ramified factors. Thus $b'$ divides $\bar a_j\overline{I_{C_j/[b]}}$. By the two incidence exclusions its norm is at most $D^{2\nu}$, a contradiction. This proves $s<t$.
