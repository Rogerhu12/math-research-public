# R57.409. Few pairs of simultaneous small rational samples, and large reduced numerators on every progression

Use one of the two rational roots $R=R_d$ of R392 and the usual multiplicative height $H(A/B)=\max(|A|,B)$ in lowest terms, $B>0$. For every fixed positive shift $l$, every $\varepsilon>0$ and $D_1,D_2\ge2$ we have
$$
 \#\{j\ge0: H(R(j))\le D_1,\ H(R(j+l))\le D_2\}
                       \ll_{l,\varepsilon}(D_1D_2)^\varepsilon .        \tag{1}
$$
There is **no bound on the indices** in (1). Also
$$
 \#\{0\le j\le X:H(R(j))\le D\}
                       \ll_\varepsilon (X D)^\varepsilon              \tag{2}
$$
for $X,D\ge2$. Both bounds apply to either global sign convention of R401, since heights ignore signs.

For fixed $L\ge1,t\ge0$ write $R(j)=A(j)/B(j)$, and let $\mathcal I=\{Ln+t:J\le n<2J\}$. For every $C>0$,
$$
 \begin{split}
 \#\{j\in\mathcal I:B(j)>J^C\}&\gg_{L,t,C} J/\log^5(2J),\\
 \#\{j\in\mathcal I:|A(j)|>J^C\}&\gg_{L,t,C} J/\log^5(2J).             \tag{3}
 \end{split}
$$
The two subsets need not coincide. We also give a version on the growing thin progressions of R395. All of these estimates are for reduced integers, not their common factorial lifts.

## 1. Two analytic graphs

The entire functions used on the closed 2-adic disk are the restricted series $(R(x),R(x+l))$ and $(x,R(x))$, with the particular coherent signs of R392. Neither pair satisfies a nonzero polynomial relation over $\mathbf Q_2$. For the first, a relation on the disk gives a relation on rational samples and hence over $\mathbf Q$ by finite-dimensional linear algebra, contrary to R408. For the second, algebraicity on the disk would give by the same argument a rational relation $P(j,R(j))=0$. Clearing coefficients and using the rational root theorem bounds both numerator and denominator polynomially in $j$ outside a finite set: remove any factor of the second variable first, and exclude the zeros of the first and last nonzero coefficient polynomials. This contradicts R395 (4).


Here is a direct determinant argument. For either pair $(f,g)$, take the $M=(k+1)^2$ functions $f^i g^j$ with $0\le i,j\le k$. They are linearly independent over $\mathbf Q_2$ and have integral restricted coefficients. Every nonzero linear combination has at most $N_k$ zeros on $\mathbf Z_2$, for one finite $N_k$ independent of the coefficients. Indeed some finite initial coefficient matrix has full column rank; normalizing the vector of multipliers to maximum norm one, a fixed inverse minor gives a positive lower bound on the maximum of those initial coefficients. The higher coefficients tend to zero uniformly in this vector. Strassmann's theorem gives the assertion with a single index.

In one residue class modulo $2^a$ take $M$ distinct integer arguments with component heights $\le D_1,D_2$. Form the determinant of their evaluation rows. Its valuation is at least $a\binom M2$ by the Vandermonde factor of the alternant, using polynomial truncation and continuity. Clear each row by the product of its two denominators each to power $k$. This preserves the lower bound and gives an integer determinant of absolute size at most $M!(D_1D_2)^{kM}$. Choose $a$ to be the smallest nonnegative integer such that
$$
                 2^{a\binom M2}>M!(D_1D_2)^{kM}.
$$
All such minors are zero. Thus within this class all evaluation rows lie in a single proper subspace (including when there are fewer than $M$ rows), and their count is at most $N_k$ by the uniform zero bound. The total is
$$
                 O_k\big((D_1D_2)^{2k/(M-1)}\big).
$$
Choosing fixed $k$ large in terms of $\varepsilon$ proves (1), (2).


## 2. Which of the two reduced integers is large?

More precisely on the whole interval $1\le j\le X$, for each fixed $C>0$ and $\varepsilon>0$,
$$
 \sum_{B(j)\le X^C}L_b(j) + \sum_{|A(j)|\le X^C}L_d(j)
                                  \ll_{C,\varepsilon} X^{1/2+\varepsilon}. \tag{4}
$$
The summation restrictions also include $1\le j\le X$. Indeed the four true values are positive by R391, R392 and R399 and are $O(\sqrt X)$ by R395. The entries with height at most $X^{C+1}$ therefore have the stated total bound by (2) with exponent $\varepsilon/(C+2)$. On the others, $B(j)\le X^C$ implies $|R(j)|>X$ so
$L_b(j)\ll X^{-2}L_d(j)$; similarly $|A(j)|\le X^C$ implies $|R(j)|<1/X$, so $L_d(j)\ll X^{-2}L_b(j)$. This proves (4).

By R408 (2) both respective sums without restrictions on $\mathcal I$ have positive main terms of order $J$. Thus the complements in (4) carry all but $o(J)$ of their respective masses. Apply Cauchy–Schwarz with the full $O_{L,t}(J\log^5(2J))$ second moments of R377 (5) (for $b=3$ as in R395), giving (3).


The same proof applies at $j=tn/4$, $M\le n<2M$, $4\mid t$, $M=\lceil\exp(C_0\log^2 t)\rceil$ as in R395. Its angular first-moment proof applies unchanged to the two target marks: the fixed conductor and the constants in the cutoff change, the weight is still bounded with the same deleted rational-axis character, and the sign is still positive. Enlarge the fixed $C_0$ if needed. Taking $X=tM$ in (4) gives $o(M)$ since $t=M^{o(1)}$. Hence for either of the reduced integer conditions $B(j)>(tM)^C$ or $|A(j)|>(tM)^C$, the count is $\gg_C M/(t\log^5(2tM))$.

Thus a uniform polynomial bound for either side of either true quotient cannot be the missing upper bound in the matched-prime tests. These estimates do not separate the forced divisor of R398 from all the other factors of the numerator.
