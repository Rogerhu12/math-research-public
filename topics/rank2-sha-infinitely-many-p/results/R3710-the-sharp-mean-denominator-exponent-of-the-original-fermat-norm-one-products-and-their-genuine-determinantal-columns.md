# R3710 — The sharp mean denominator exponent of the original Fermat norm-one products and their genuine determinantal columns

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-sharp-mean-denominator-exponent-of-the-original-fermat-norm-one-products-and-their-genuine-determinantal-columns.md)。以下保留全部证明正文。

# The sharp mean denominator exponent of the original Fermat norm-one products and their genuine determinantal columns

Let $W=W_q$ be the fixed norm-one product of [the all-depth theorem](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md), with $q=19$ or $37$, $K=\mathbf Q(\omega)$ and $\delta=\omega-\bar\omega$. Set $W(n)=1$ off $n\equiv1\bmod3$. Write $h$ for absolute logarithmic Weil height. Then
$$
 X^2(\log X)^{-1/3}\ll_q\sum_{X\le n\le2X}h(W(n))
 \ll_q X^2(\log X)^{-1/3}(\log\log X)^{2/3}.                           \tag{1}
$$
Both parts of (1) hold for the reduced rational denominator of a genuine determinant. Fix any distinct increasing row indices $i_1,\ldots,i_k$ prime to $3q$, and fix $k-1$ columns of [the original matrix](../notes/2026-12-14-a-fixed-full-rank-matrix-of-original-fermat-norm-one-products-with-four-native-divisibility-digits-per-inert-row-factor.md) whose leading $(k-1)$-minor is nonzero. Denote its determinant with last column $m$ by $D(m)$, taking the empty minor as one. Then
$$
 X^2(\log X)^{-1/3}\ll \sum_{\substack{X\le m\le2X\\m\equiv1\ (3),\ q\nmid m}}
           \log\operatorname{den}D(m)
 \ll X^2(\log X)^{-1/3}(\log\log X)^{2/3}.                              \tag{2}
$$
Here $\operatorname{den}0=1$. Constants in (2) may depend on all fixed indices and columns. For a positive proportion of these $m$, the determinant is nonzero with $\log\operatorname{den}D(m)\gg X/\log X$, and simultaneously every entry of the moving column has height $O(X(\log X)^{-1/3}(\log\log X)^{2/3})$. All these assertions are unconditional. The prior [finite integral depletion](../notes/2026-12-14-all-actual-split-denominator-primes-of-the-original-fermat-products-admit-finite-integral-depletion-with-a-nonzero-native-multiplier.md) removes prescribed primes. Here the sums include every finite place and measure the reduced denominators after cancellation.

## Valuations of the full quaternion product

Let $\chi$ be its cubic character on the first split factor at $q$, trivial on the six units, and set $\chi(0)=0$. For $C=\chi,\bar\chi$ define the normalized theta series
$$
 F_C=\frac16\sum_{a\in\mathcal O_K\setminus\{0\}} C(a_1)Q^{Na}
       =\sum_{u\ge1} b_C(u)Q^u.
$$
These are cuspidal weight-one theta series of a character whose conductor and its conjugate are distinct. As $K$ has class number one, the coefficients are multiplicative and $|b_C(u)|\le d(u)$. At an inert rational prime $s$ they vanish. At a split $s=\pi\bar\pi\ne q$ they equal $C(\pi_1)+C(\bar\pi_1)$, of absolute value two or one according as $\chi((\pi/\bar\pi)_1)$ is trivial or nontrivial. The character of this ratio has order three on the split ray group by CRT. Among degree-one prime ideals its three values are equidistributed by the fixed ray class prime ideal theorem. Each rational split prime occurs twice, with inverse ratios. The mean prime coefficients of $|b_C|$ and $|b_C|^2$ are therefore $2/3$ and $1$. The fixed-ray prime number theorem gives a bounded error after subtracting these multiples of $\log\log Y$ from the reciprocal prime sums. Wirsing's nonnegative multiplicative mean value theorem now gives, for fixed $0<c<d$ and any fixed $A$,
$$
 \sum_{\substack{cY<u<dY\\ (u,A)=1}} |b_C(u)|\asymp_{A,c,d,q}
 Y(\log Y)^{-1/3},\qquad \sum_{u\le Y}|b_C(u)|^2\ll_q Y.               \tag{3}
$$
Indeed the prime-power tails in its Euler products converge absolutely since $|b_C(s^j)|\le j+1$. One may first omit the finitely many small primes to meet the uniform exponential prime-power growth hypothesis and restore them by their convergent local series. See [E. Wirsing, Math. Ann. 143 (1961), 75–102](https://doi.org/10.1007/BF01351892).

Fix a split prime $s$ and $\lambda=(\pi)$ above it. Insert $v_\lambda(a/\bar a)$ in the definition of $F_C$, giving $F'_{C,\lambda}$. Counting the marked occurrences of $\pi$ and $\bar\pi$ separately gives the exact formal identity
$$
 F'_{C,\lambda}=\sum_{j\ge1}\big(C(\pi_1)^j-C(\bar\pi_1)^j\big)F_C(Q^{s^j}).
                                                                            \tag{4}
$$
It holds also at $s=q$ with one scalar zero. Set $M(F,H)=-FH+3(F^{9\mid}H+FH^{9\mid})$, where $9\mid$ retains the coefficients of index divisible by nine. For the undifferentiated theta it is $F_C^{9\mid}=C(3)F_C(Q^9)$, and it commutes with split dilation. Put
$$
 J_C=M(F_{\bar C},F'_{C,\lambda})-M(F'_{\bar C,\lambda},F_C).
$$
Then the whole valuation series is
$$
 \sum_{n\ge1} v_\lambda W(n)Q^n
    =\frac{36}{\delta}\Pi_1(U_q+1)(J_\chi-J_{\bar\chi}),               \tag{5}
$$
where $\Pi_1$ retains the $1\bmod3$ indices and $U_q$ extracts indices divisible by $q$. Indeed $M$ installs exactly $2\phi$ and the difference differentiates $b\bar a/(\bar b a)$ with respect to its valuation. The upper-unit patch contributes $U_q$ with nonzero kernel slope $-b_1/a_1$. Left $J$ carries the missing zero-upper-row patch bijectively to the upper-unit patch with zero lower row. Stripping the common factor above $\bar{\mathfrak q}$ there divides the norm by $q$ and preserves the ratio and its color. This supplies the extra one, including indices divisible by $q$. For the identical two-patch argument with local logarithms see [the weight-two derivative](../notes/2026-12-14-one-fixed-weight-two-ell-adic-form-retains-the-original-fermat-supercongruences-after-complete-split-prime-depletion.md). The two normalizations by $1/6$ account for 36.

## Summing over all denominator primes

Since $W$ has norm one and its archimedean modulus is one,
$$
                 2h(W(n))=\sum_{s\ {\rm split}} |v_\lambda W(n)|\log s.
$$
For $F,H$ amongst the fixed cusps $F_C(z),F_C(9z)$ consider coefficients of $F(Lz)H(z)$, $L=s^j$. For $L\le C_q X$, integrate the absolute square on $\operatorname{Im}z=1/X$. The global bound $\sqrt{\operatorname{Im}z}|H(z)|\ll_q1$ follows by cuspidality at every cusp. Parseval and (3) for $F$ bound the other square integral by $O_q(X/L)$, using exponential decay when the index is larger than $X/L$. This gives
$$
       \sum_{n\le C_qX}|a_n(F(Lz)H(z))|\ll_q X^{3/2}/\sqrt L.
$$
The same argument applies with fixed extractions in (5), by summing over all original indices up to $C_q X$. Terms with $L>C_qX$ give zero. Summing the estimates for $s\le X/\log X$ and $j\ge1$, with weights $\log s$, gives $O_q(X^2/\sqrt{\log X})$ by partial summation and the elementary prime upper bound.

For $s>X/\log X$, only $j=1$ contributes for large $X$. For each fixed index $u$ of the dilated factor, the sum of absolute coefficients from the other factor is $O_q(X/(\log X)^{1/3})$ by (3). The primes that can appear have $s\le C_q X/u$, so their total logarithmic weight is $O_q(X/u)$. Here $u\le C_q\log X$. Partial summation in (3) gives
$$
 \sum_{u\le C_q\log X}\frac{|a_u(F)|}{u}
       \ll_q (\log\log X)^{2/3}.
$$
Combining the bounds proves the upper half of (1). The upper half of (2) follows by height subadditivity for the finitely many entries and the determinant expansion. Indeed the moving entries are $2-R_j-R_j^{-1}$, with $R_j=\prod_{d\mid j}W(d^2m)^{\mu(j/d)}$, and the sum of the heights at each fixed dilation is bounded by the same estimate up to a fixed constant. Fixed multiplicative and additive constants in the linear cofactor expansion cost $O(X)$.

## A full interval of exclusive split poles

Write $i=i_k$. Take $B$ in $[cX,dX]$, with fixed sufficiently small $0<c<d$, and take rational split primes $\ell$ in a fixed interval of length $\asymp_i X$ close to $3qi^2X/2$. The intervals can be chosen so that
$$
   m=(\ell+3B)/(qi^2)\in[X,2X],\quad \ell>qi^2m/2,\quad
   \ell>q(i-1)^2m.                                                       \tag{6}
$$
Restrict $(B,3qi)=1$ and $b_\chi(B)\ne0$. At norm $qi^2m$, a factor with nonzero valuation above $\ell$ has unordered coordinate norms exactly $\{\ell,3B\}$. The old scalar is $2\phi=-1$, since $v_3(3B)=1$. For $\ell=N\pi$, put $t=\chi(-\delta_1/\pi_1)\chi(B)^2$. At a choice of $\pi$ with $t\ne1$ the actual valuation is
$$
             |v_{(\pi)}W(i^2m)|=144\,|b_\chi(B)|.                       \tag{7}
$$
To verify this, every element of norm $3B$ is $\delta b$ with $Nb=B$. Summing its color at $a=\pi$ gives $6(\chi(-\delta_1/\pi_1)b_\chi(B)-\text{complex conjugate})/\delta$. For $(B,q)=1$ conjugating the generator permutes the sum and gives $b_\chi(B)=\chi(B)\overline{b_\chi(B)}$. Thus $b_\chi(B)/\chi(B)^2$ is a rational algebraic integer. As $t=\omega$ or $\omega^2$, the absolute color sum is $6|b_\chi(B)|$. Six unit rotations of $\pi$ preserve both signs. At $a=\bar\pi$ conjugate the second coordinate as well. The product of the two slopes is $3B/\ell=-1\bmod q$, a cube, so conjugation reverses the cubic color and the valuation of $b\bar a/(\bar b a)$. Interchanging the two norms inverts the slope up to a cube and reverses that valuation as well. Hence all four orientation sums have the same sign, proving (7).

There are $\gg_{q,i}X/\log X$ choices of $\ell$ for each such $B$. Fix the residue of $B$ modulo $3q^2i^2$. Prescribe the first component of $\pi\bmod q$ to make $t\ne1$ and the second so that its norm is $-3B\bmod q$. Lift to norm $qi^2-3B\bmod q^2$. At each prime power of $i^2$ choose a unit with norm $-3B$ there; the quadratic algebra is split or unramified, so the unit norm is onto. CRT and the prime ideal theorem on these finitely many fixed ray classes give the assertion in the fixed interval, counting a rational prime at most twice. Then $m$ is an integer, $m\equiv1\bmod q$, and $m\equiv1\bmod3$. For large $X$, $\ell$ avoids every prime dividing fixed entries' denominators and the preceding nonzero leading minor's numerator. By (6), every earlier row at $m$ and every proper dilation dividing the last row is $\ell$-integral. Exactly the last entry has a pole, the cofactor there is a unit, and
$$
                 v_\ell D(m)=-144|b_\chi(B)|.                            \tag{8}
$$
The pair $(m,\ell)$ determines $B$. Therefore summing (8) over these pairs never repeats any prime in a given denominator. Summing (3) over the chosen interval proves the lower half of (2). The identical calculation of (7) at $i=1$ gives the lower half of (1).

## Many nonzero columns with controlled height

For this last assertion restrict $B$ to primes $r$ congruent to one modulo $3q^2i^2$. They split in $K$ and $|b_\chi(r)|\ge1$. The available $\ell$ belong to a fixed ray progression; write $N(m)$ for the number of pairs $(r,\ell)$ in the above boxes producing $m$. The two prime number theorems give $\sum_m N(m)\gg X^2/(\log X)^2$. The dimension-two upper-bound sieve gives uniformly for $L=qi^2m\asymp X$
$$
 N(m)\ll_{q,i}\frac{X}{(\log X)^2}
            \prod_{\substack{v\mid L\\v>3,\ v\ {\rm prime}}}(1+C/v).
$$
Indeed for the two linear forms $r,L-3r$ the number of excluded residues modulo each prime $v>3$ is two if $v\nmid L$, one otherwise. Dropping the finite ray constraints only enlarges this upper bound. One may apply the Selberg upper sieve at level $X^{1/10}$, omitting primes two and three. See [H. Siebert, *Montgomery's weighted sieve for dimension two*](https://gdz.sub.uni-goettingen.de/fulltext/PPN362162050_0082/00000331?_format=xml). The squared singular factor has bounded mean since expanding over squarefree divisors gives an Euler product $\prod_v(1+O(v^{-2}))$. Consequently $\sum_m N(m)^2\ll X^3/(\log X)^4$. Cauchy–Schwarz now gives $N(m)\gg X/(\log X)^2$ for a positive proportion of all $m$ in the interval. Each such $\ell$ contributes at least $144\log\ell$, proving the claimed lower bound for those columns. The simultaneous upper bounds follow by Markov's inequality applied to the finitely many row sums already estimated, increasing the fixed constants to retain a positive proportion.

The estimates control the full height, including its finite-place part, and leave a factor $(\log\log X)^{2/3}$ between the two means. The fixed-row constants and the observed polar contribution leave open the selection of an unbounded sequence of square determinants with log denominator below the threshold $(3/2)k\log k$. No infinitude of study primes follows from (1) or (2).
