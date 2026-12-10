# A quadratic upper bound for the actual Hankel numerator ideals from a cyclotomic pole of the native measure

Let $J_m(L)$ be the [tail numerator ideal of the original Hankel minors](2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) for the physical ratio of $E_{225}$ to $E_{5625}$. Its entries before taking a minor are $R_{L(x+y)}/(x+y)^2$, with $90\mid L$ and $x_i+y_j\ge2m$. Use the same field $F$ and fixed set $S$. Then for every such fixed $L$,
$$
             \log\operatorname{Norm}J_m(L)=O_{F,L}(m^2).              \tag{1}
$$
The proof estimates the valuations of the actual integral determinantal ideal on integer grids. A single true finite-character value supplies the upper bound at each of its finitely many supporting places. This removes the factor $m\log(2Lm)$ in the previous fixed-stride upper bound. We give the constants' dependence on the first available cyclotomic pole; a bound uniform of size $O(\log L)$ for the quadratic coefficient in (1) remains open.

Here is a more precise local statement. At each sufficiently large good prime $p\notin S$ write $r=p-\chi_K(p)$, and at the chosen coefficient place take the native measure ratio $\mathcal F_p$ described below. If the usual primary group is finite then $v_{\mathfrak p}J_m(L)=0$ for every $m$, whether or not $r\mid L$. If the primary group is infinite, choose any $p$-power root of unity $\zeta\ne1$ of order $p^k$ where $\mathcal F_p(\zeta-1)\ne0$. Put $a=\zeta-1$ and $\tau=1+v_pL$. There is a positive integer $D_p\le2p^k$ depending only on this local choice and the fixed physical data such that
$$
        \limsup_{m\longrightarrow\infty}\frac{v_{\mathfrak p}J_m(L)}{m^2}
         \ \le\ D_p^2\left(\tau-v_p(a)+\frac{1}{p-1}\right).          \tag{2}
$$
The dependence on the prime-to-$p$ part of $L$ has disappeared in (2). As in the earlier proofs, the $B=(x\sigma^2)^{45}$ ratio admits the same local conclusion at the inert study primes. Formula (1) uses the physical reference at both reduction types.

## The actual analytic rows available to the ideal

Let $b=r/\gcd(L,r)$, a $p$-unit. Replacing every row and column argument by $b$ times itself changes the stride to $L'=Lb$ and the Hankel entries by the common unit $b^{-2}$. Thus the original ideal can be tested from above on a native subgrid at any specified prime.

For inert $p$ the integral ratio of the true signed graph coordinates, with unit reference constant and numerator corresponding to $U$, gives a bounded series $\mathcal F_p(T)$, nonzero on the open unit disk. The exact physical ratio at weights $L's$ is $\mathcal F_p(\exp(\lambda s)-1)$, where $\lambda$ is the weight scale $L'\log g_p$ in the marked principal generator and $v_p\lambda=\tau$. A convention using weight divided by $r$ only changes this scale by a unit. Both the target and reference include their actual finite projectors and common even dilation.

For split $p$ use the two integral ordinary measures in the Néron height-one coordinate for $U,V$. For each unit $x$ put $d(x)=\log\langle x\rangle/\log(1+p)\in\mathbf Z_p$. Form the quotient of the two bounded Amice transforms $\int_{\mathbf Z_p^\times}(1+T)^{d(x)}d\mu_W(x)$. The physical rank-zero reference with its two primitive ordinary Euler factors gives a unit constant, so this quotient $\mathcal F_p(T)$ is bounded. In that coordinate put $\lambda=L'\log(1+p)$. The exact positive-weight ratio at $L's$ is
$$
            R_{L's}=\mathcal F_p(\exp(\lambda s)-1)+O(p^{L's})
                      \qquad(s\ \text{a positive integer}).          \tag{3}
$$
The ratio is nonzero as an analytic series. Its order at zero is precisely half that of the primitive ordinary Katz series at the target, by evaluation along $(p-1)p^t$ and the Néron moment formula. The unit-reference, order, and error statements are proved in [the two-reduction Hankel comparison, (3)–(6)](2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md). At either type the order of $\mathcal F_p$ is one for finite whole usual primary group and at least two otherwise.

In the finite case the pole in $s$ in the analytic entry $\mathcal F_p(\exp(\lambda s)-1)/s^2$ gives a unit numerator of a true minor on the native subgrid by the anti-diagonal argument. The split error is handled by (3). We henceforth assume the infinite case. The analytic kernel
$$
           f(s)=\mathcal F_p(\exp(\lambda s)-1)/s^2
$$
then extends integrally over $\mathbf Z_p$. Indeed bounded coefficients and the double zero give an analytic multiple of $(\exp(\lambda s)-1)^2/s^2$. Every order-$m$ minor of $f(x_i+y_j)$ for integer $x_i,y_j\ge0$ has valuation at least $e_m=v_{\mathfrak p}J_m(L)$ **when $e_m>0$**. To see this even when a sum is zero or below $2m$, add a positive integer multiple of $p^t$ tending to infinity in the ordinary integers to both lists before the multiplication by $b$. All arguments then lie in the prescribed tail. The analytic entries converge to the desired ones; (3) after division by the squared argument has error tending to zero, since $v_p(s)\le s/p$. Inert evaluation is exact. Nonzero limiting minors are attained in valuation eventually, and a zero limit satisfies the inequality. Integrality of $f$ and Laplace expansion give the same lower bound $e_m$ on **every** such minor of size at least $m$. The case $e_m=0$ already satisfies the desired upper bound.

## A single pole produces a Cauchy kernel

Work over the complete coefficient discrete valuation field, allowing the completed unramified field of the Igusa coordinate and a finite cyclotomic extension. The bounded nonzero series $\mathcal F_p(T)$ has only finitely many zeros in the open disk. Indeed divide by its minimal coefficient valuation and apply Weierstrass preparation at the first unit coefficient. Since there are infinitely many nontrivial $p$-power roots, the specified choice of $\zeta$ exists. Define
$$
                 \Psi(T)=\mathcal F_p(T)/\log(1+T)^2 .
$$
At zero it is regular. At $a=\zeta-1$ it has a double pole. On the closed disk of radius $|a|$ all possible other poles occur at $p$-power roots of unity minus one, of order dividing $p^k$. This uses the kernel of the $p$-adic logarithm on principal units; each of its zeros is simple. Choose a polynomial $P(T)$ which kills every other pole on this disk and leaves a simple pole at $a$. For example take the product of $(T-(\xi-1))^2$ for $1\ne\xi\ne\zeta$ with $\xi^{p^k}=1$, and one factor $T-a$. Let $D_p=\deg P+1\le2p^k$.

In the coordinate $W=T/a$, the function $P(aW)\Psi(aW)$ has a unique pole on $|W|\le1$, simple at $W=1$. It is meromorphic on a slightly larger disk with the same property, by discreteness of the next cyclotomic radius and bounded analyticity of the numerator. Subtract its principal part $c/(1-W)$ with $c\ne0$. The remainder extends analytically to the larger disk, so its coefficients in $W$ tend to zero. With $\varpi$ a uniformizer, truncate this remainder after dividing by $c$ to a fixed polynomial $H(W)$, sufficiently far that
$$
       c^{-1}P(aW)\Psi(aW)-H(W)
                  =\frac1{1-W}+\varpi B(W),\qquad B\in\mathcal O\langle W\rangle .
                                                                        \tag{4}
$$
The degrees, coefficients and ramified scale in this operation are allowed to depend on $p$ and the physical ratio. They are independent of $L'$ and $m$.

For nonnegative integers $x,y$ set $X=(\exp(\lambda x)-1)/a$ and $Y=(\exp(\lambda y)-1)/a$. They lie in the maximal ideal because $\tau>v_p(a)$. At $s=x+y$ the variable $W$ in (4) is exactly $X+Y+aXY$. Write $U'=X/(1-X)$, $V'=Y/(1-Y)$. Multiply the left and right sides of (4) by the units $(1-X)(1-Y)$. The resulting bivariate kernel $K(U',V')$ has integral power series and satisfies
$$
           K(U',V')=\frac1{1-(1+a)U'V'}+
                            \varpi B_1(U',V'),\qquad
                            B_1\in\mathcal O[[U',V']] .               \tag{5}
$$
Indeed $1-X-Y-aXY=(1-X)(1-Y)-(1+a)XY$. The substitution uses only rational formal power series with integral coefficients and unit denominators in this neighborhood.

Take $n$ consecutive integer nodes on each side, for example $x=0,\ldots,n-1$ and $y=1,\ldots,n$. The determinant of (5) is its two Vandermondes times a unit. To verify the unit, expand by Cauchy–Binet in both monomial bases after dividing by the two Vandermondes. The quotient of each alternating monomial determinant by its Vandermonde is an integral homogeneous symmetric polynomial. Noninitial exponent sets have positive excess degree and their quotients reduce to zero at these nodes in the maximal ideal. The remaining coefficient determinant from exponents $0,\ldots,n-1$ on both sides reduces by (5) to $\prod_{j=0}^{n-1}(1+a)^j$, a unit. Taking polynomial truncations gives the same identity in the limit; the excess degrees tend to infinity. Finally
$$
 v_p(U'(x)-U'(x'))=\tau-v_p(a)+v_p(x-x')
$$
by the ordinary exponential isometry, with the same identity for $V'$. Row and column multiplication by $(1-X),(1-Y)$ preserves the determinant valuation. The exact valuation for the matrix on the left of (4) at these $n$-node sums is therefore
$$
                 (\tau-v_p(a))n(n-1)+2\sum_{j=0}^{n-1}v_p(j!).       \tag{6}
$$

## Bounding the original minors by the transformed one

In (4), at $W=(\exp(\lambda(x+y))-1)/a$, one has $\Psi(aW)=f(x+y)/\lambda^2$. The polynomial $P(\exp(\lambda(x+y))-1)$ is a sum of at most $D_p$ monomials in $\exp(\lambda(x+y))$. Each acts on the original matrix $(f(x+y))$ by multiplication by $\exp(h\lambda x)$ on rows and $\exp(h\lambda y)$ on columns, both units. The polynomial $H(W)$ separately gives a matrix of rank at most $b_p=\deg H+1$, taking zero if $H=0$. Its entries have uniformly bounded denominators at all the selected $x,y$. The constant scalar $c^{-1}\lambda^{-2}$ in the first term and the polynomial coefficients cost at most $C_p+2\tau$ in negative valuation per selected entry after increasing a fixed $C_p$. Thus the left matrix in (4) is a sum of at most $D_p$ diagonally scaled copies of the true analytic matrix and a fixed-rank matrix. This step retains the actual original ratio; (4) alone would only evaluate a different kernel.

Take $n=D_p(m-1)+b_p+1$. Expand the determinant of the sum by column multilinearity and then by row subsets. A term has zero determinant if it uses more than $b_p$ columns from the polynomial matrix in its corresponding minor. In every other nonzero term at least one of the $D_p$ remaining minors has size at least $m$. Its valuation before the fixed scalar per column is at least $e_m$ by the true native-subgrid comparison. Every smaller minor of an unscaled analytic matrix is integral; all scalars and the polynomial matrix lose at most $n(C_p+2\tau)$ in total. Consequently (6) bounds
$$
          e_m\ \le\ (\tau-v_p(a))n(n-1)
                    +2\sum_{j=0}^{n-1}v_p(j!)
                    +n(C_p+2\tau).
$$
Division by $m^2$ gives (2).

For fixed $L$, the [one-angle support proof](2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) leaves only the single finite set $\mathcal P(L)$ from its actual Hermite seeds, independent of $m$. Apply the local upper bound just proved at each of these primes and coefficient places, including any $p\mid L$ that remains outside $S$. Summing with residue degrees proves (1). More explicitly the limsup of the field-normalized quadratic coefficient is at most the sum, over those places, of (2) times $\log p$ and the normalized residue degree, with zero contribution whenever the whole usual primary group is finite. This derives the quadratic estimate from a genuine full minor on each supporting local grid. The finite support without that construction provides no bound on the multiplicities.

There is presently no uniform estimate sufficient to bound this sum by $O(\log L)$, or to show that its value conflicts with the lower contributions of the native primes as $L$ varies. In particular a nonzero finite-character theta value, which enters here through the pole of a logarithmic quotient, has not been identified with the first derivative at the trivial character.
