# R57.436. Removing a common theta factor while retaining arbitrary selected diagonal columns

Use the primes of R435, enlarging the normal field by a fixed finite extension below and still taking Frobenius equal to complex conjugation at a chosen place. We construct symmetric lifts of all four rows and give a determinant bound with the following features.

* The rows may all use the same pole factor. After its removal they are integral in the two elliptic coordinates.
* **Any** subset of the diagonal columns can be retained exactly. No congruences for the omitted columns or the axes are needed.
* The loss counts unordered pairs and uses the full residue group of order $p^2-1$.

## 1. A balanced lift

Use the notation $x_i,y_i$ and the marks of R434. In R431 (5), after absorbing the lattice scalings into the constants, replace each product by
$$
   \frac1{160}\sum_{\xi^{160}=1}
       \prod_i\Theta_{P_i,Q_i}(d x_i X,d y_i Y),
                \qquad d=\xi\sqrt{\delta_{\mathfrak a}}.              \tag{1}
$$
Then average the entire expression with its variable swap to get $F_e$. A coefficient of total degree $160t$ receives the factor $\delta_{\mathfrak a}^{80t}$, all other degrees vanish. In particular
$$
          [X^jY^j]F_e=
       \begin{cases} C_e(j/2)/(j!)^2&80\mid j,\\0&80\nmid j.\end{cases} \tag{2}
$$
The two signs of the root give identical averages. Include these finitely many algebraic scalars in the normal field. Fix a symmetric reference $U(X,Y)=\Theta_{P,P}(X,Y)/\Theta_{P,P}(0,0)$ on the same lattice with $P$ a fixed point of odd order greater than one. It is symmetric directly by the translated theta formula and has constant 1.

Write $\lambda$ for R432's elliptic logarithm. Call a series elliptically integral here when it is integral on substituting $\lambda(T),\lambda(V)$ for $X,Y$, over the integer ring of a common local extension. For $a\in\mathcal O_{K_p}^\times$, let
$$
             S_a f(X,Y)=f(aX,\bar a^{-1}Y)
$$
using local conjugation. Then
$$
       F_e/U,\qquad S_a U/U
                \quad\text{are elliptically integral}.               \tag{3}
$$
Consequently the module $\mathcal M$ of series divisible by $U$ with elliptically integral quotient is stable under all $S_a$, since Gaussian local multipliers act integrally on the formal group by approximation. It is also stable under swapping.

Here is the proof of (3). All slopes in (1) are in $K_p$, since Frobenius is complex conjugation of order two. The pairing $\sum\overline{d x_i}\,d y_i=1$ by (3) of R434 with complex conjugation in place of its other involution, and $\bar d d=1$. The same pairing for $S_aU$ or $U$ is 1. In a quotient take the difference of pairings. Approximate all numerator slopes by Gaussian integers. If the approximating pairing is $1+c$, compensate by multiplying by the extra factor $\Theta_{P,P}(-\bar c X,Y)/\Theta_{P,P}(0,0)$. The signed pairing is now exactly zero, including the denominator. The fixed-cover proof in R434 §2 applies to this quotient as well. Period multipliers cancel, all arguments at zero have fixed nonzero marks and nonzero sums, and the value at zero is a fixed unit outside finitely many primes. The same proof allows a zero first slope for the compensating factor. Thus the quotient with that factor is elliptically integral. Passing to the limit, the extra factor becomes $\Theta_{P,P}(0,Y)/\Theta_{P,P}(0,0)$, itself elliptically integral by the same cover proof with zero pairing, with integral inverse. This proves (3).

## 2. Exact completion at any set of columns

Let $J\subset[0,H]\cap\mathbf Z$ be nonempty, $H=\max J$. For $0\le s\le r\le H$ other than the selected pairs $(j,j)$, define
$$
 b_{rs}=\sum_{\substack{j\in J\\ r-ps\equiv(1-p)j\bmod(p^2-1)}}
              \big(1+\min(v_p(r-j),v_p(s-j))\big).
$$
Use $v_p(0)=+\infty$. Put $c_{rr}=b_{rr}$. For $r>s$ let
$$
 c_{rs}=\min\left(b_{rs},
      \begin{cases}1+v_p(r-s)&p-1\mid r-s,\\0&\text{otherwise}.\end{cases}\right),
 \qquad C_p(J)=\sum c_{rs}
$$
with the sum over the unselected pairs above. For any $|J|$ symmetric functions $f_i\in\mathcal M$,
$$
        v_p\det\big([X^jY^j]f_i\big)_{i,j\in J}\ge-C_p(J).            \tag{4}
$$
The subscripts on the rows are arbitrary. In particular there is **no** requirement that $J$ start at zero.

To prove this, keep the full square of coefficients through $(H,H)$, using one column per unordered pair. A square matrix of coefficients of any symmetric rows of $\mathcal M$ has integral determinant. Indeed multiplication of every row by $U^{-1}$ is triangular with unit diagonal in increasing total degree. Substitution of the two elliptic logarithms has the same property. Both transformations are well defined in the quotient by $X^{H+1},Y^{H+1}$ and preserve symmetry. The transformed matrix has integral entries by definition.

We fill all unselected columns with rows vanishing on the selected columns. Write $w=\lambda^{-1}$. For an unselected pair $(r,s)$ take
$T_{rs}=w(X)^r w(Y)^s U(X,Y)\in\mathcal M$.
Choose $a=\omega(1+p\alpha)$, where $\omega$ has order $p^2-1$ and $\alpha,\bar\alpha$ reduce to an $\mathbf F_p$-basis, for instance $\alpha=1+i$. Set
$$
               P(Z)=\prod_{j\in J}(Z-(a/\bar a)^j).
$$
The row $P(S_a)T_{rs}$ belongs to $\mathcal M$, and is identically zero on all selected columns by their exact eigenvalues. Its first monomial is $X^rY^s$ with multiplier $P(a^r\bar a^{-s})$. That multiplier has valuation exactly $b_{rs}$. Indeed reduction gives the displayed congruence defining the sum. When it holds, the valuation of the difference is
$$
 v_p\big((r-j)\log(1+p\alpha)-(s-j)\log(1+p\bar\alpha)\big)
        =1+\min(v_p(r-j),v_p(s-j)),
$$
by independence of the reduced basis after removing the common power of $p$. The two differences cannot both be zero.

For $r>s$ we can instead take $(S_d-1)T_{rs}$ with a rational integer $d$ primitive modulo $p^2$, killing every diagonal column at the alternative cost displayed above by the order modulo $p$ and lifting the exponent. Take the cheaper row, then add its swap for $r>s$, or average with its swap for $r=s$. Its first unordered column still has the indicated valuation and all other columns of the same or smaller degree vanish. Thus the unselected block is triangular and its determinant has valuation $C_p(J)$. Putting the given rows above these fillers gives (4) by the zero block and the full integral determinant.

## 3. Full progression and four-label shifted matrices

For $H=80N,\ J=\{0,80,\ldots,H\}$, there is the explicit estimate
$$
 C_p(J)\le\sum_{k=1}^{\lfloor H/(p-1)\rfloor}
           (1+v_p k)\left(1+\frac{H-k(p-1)}{80}\right)
      \le \frac{pH^2}{160(p-1)^2}+\frac{pH}{(p-1)^2}.                 \tag{5}
$$
Indeed a diagonal resonance would require $p+1\mid r-j$, hence $80\mid r$, already selected. For $r>s$ a resonance requires $r-s=k(p-1)$ and $s\equiv j+k\bmod p+1$, thus $s\equiv k\bmod80$. Sum the resulting costs and use $1+v_p k=\sum_{p^a\mid k}1$. For each $a$, the decreasing linear positive part summed at multiples of $p^a$ is at most its integral divided by $p^a$.

Write $q_e(t)=C_e(40t)/((80t)!)^2$ for $t\ge0$ and zero for negative $t$. For any $N+1$ pairs $(e_i,d_i)$ with $0\le d_i\le N$,
$$
 v_p\det(q_{e_i}(t-d_i))_{\substack{1\le i\le N+1\\0\le t\le N}}
  \ge -C_p(J)-2\sum_i\left\lfloor\frac{H-80d_i}{p^2-1}\right\rfloor. \tag{6}
$$
Apply the proof to $(XY)^{80d_i}F_{e_i}$. After division by $U$ and substitution, each row through the square loses at most its displayed cost by the logarithm slope bound of R434 §3, since a product of $80d_i$ logarithm factors has valuation at least minus the excess degree divided by $p^2-1$ in each slot. Scaling in the truncated quotient suffices. Formula (2) now gives (6).

These matrices admit nonzero instances using arbitrarily many rows of every label. In fact the four series $\sum_t q_e(t)Z^t$ are independent over $\mathbf C(Z)$. In a polynomial dependence take the least shift $d$ with nonzero coefficient vector. After dividing the coefficient equation at $t$ by the common scalar of $L_{e,t-d}$ in $q_e(t-d)$, the larger shifts have a factorial ratio $O(t^{-80})$ or smaller and a bounded exponential ratio for each fixed shift. Their $L$-values are $O(t)$ by R426 §2. The combination at shift $d$ would tend to zero, contradicting the nonzero twisted mean of R433 §1. Hence any fixed number of initial translates of all four rows is independent in some sufficiently long initial truncation. Complete them to a basis using translates of the unit label 1, whose constant is nonzero by R428. This gives the assertion. The necessary truncation length is not bounded by that argument.

The bound retains the given diagonal columns literally. It concerns the indicated shifted matrices, and does not identify them with the Hankel matrix after the one-factorial transform in R432. Neither (4) nor (6) proves extra ordinary divisibility for a translate of an unmatched weight.
