# R57.390. Both toric quotients on the full dyadic disk, including the actual donor at 3

Write $L_d(j)=L_K(\psi_d^{8j+1},4j+1)$ and use precisely the primitive marks of R389, including the additional odd mark $d=3$. Use the positive real periods $\Omega_d=\Omega/\sqrt d$. Put
$$
 B_d(J)=4\sqrt d\, F_d(J),\qquad
 B_d(j)=\frac{4\sqrt d\,\pi^{4j}L_d(j)}{\Omega^{8j+1}c_j}
 \quad(j=0,1,\ldots).
$$
Here the subscript on $F$ labels the individual primitive twist, not an entire projector. We prove:

* $B_1$ and $B_3/4$ are units on the **whole closed disk** with their respective constant terms 1 and 1. Neither donor has a zero even on extension of coefficients. In particular $v_2(\pi^{4j}L_3(j)/\Omega^{8j+1})=-2j+s_2(j)$ for every $j$.
* For $(d,b)=(137,1),(219,3)$, the quotients $Z_d=B_d/B_b$ belong to $\mathbf Q_2\langle J\rangle$, are not identically zero, and are squares as analytic germs at **each** point of $\mathbf Z_2$. Every zero there has positive even order. This asserts neither a global analytic choice of square root over the algebraic closure nor a choice of signs for the actual toric periods.
* In R389 (7) we have $m_{137}/2=e_{137}+e_{219}\ge2$, where $2e_d=\operatorname{ord}_0 Z_d$. Thus the two separate positive even orders contribute, independently of the study primes.

## 1. A uniform integral estimate independent of the size of the odd mark

Take any of the odd squarefree twists considered in R389, or $3$, with $d>1$. Write $D_d(y)=G_d/G_1$ in the torsion normalization of R389 §§4–6, without changing to twist periods. Thus the constant $\lambda_h$ in R389 §7 is $1/4$ for **all** these marks: the characteristic-zero lattice sums are normalized by the same count of four associates, and all evaluations are in the same differential. We show coefficientwise
$$
                   v_2(D_d)\ge1/4,\qquad v_2(D_3)\ge5/4.                  \tag{1}
$$
Work first at the discrete valuation at the vertical prime of $R=\mathcal O_L[[y]]$, extended to the full torsion field, with $v(2)=1$. Since R389 §6 gives $2^C D_d\in R$ (the same proof includes 3), such an estimate at this one prime implies the coefficientwise assertion. The vertical valuation is the infimum of coefficient valuations for a bounded series.

Write $e_j=1$ or $-1$, $e_l=-e_j$, $e_k=2x$, where $x=y/(1+y^2)$. A primitive quarter point above $e_j$ has abscissa $X=e_j+ab$, ordinate $Y=-ab(a+b)$, with $a^2=e_j-e_k,\ b^2=e_j-e_l$. Thus $v(a)=0,\ v(b)=1/2,\ v(Y)=1/2$. For **any** nonzero odd torsion abscissa $r$,
$$
                           v(X-r)=7/8 .                                  \tag{2}
$$
Indeed R389 gives a good twist after extension; after passing to the isomorphism field the change from the good model to our model multiplies differences of abscissas by an element of valuation 1, since $v(\Delta)=6$. Nonzero odd torsion sections specialize away from the origin on the good curve. All differences of their abscissas in our coordinates therefore have valuation at least 1. At the four 3-division abscissas $r_i$ the product satisfies
$$
 3\prod_i(X-r_i)=P_x(X)=4Y^2(X-e_j)
$$
by the doubling formula. Its valuation is $7/2$, strictly less than 4. Hence one distance has valuation below 1 and they must all have that same valuation, giving (2) also for all the other odd torsion points. In particular $r$ is a unit.

In CRT coordinates write a marked point as $P+T$, with $P$ a primitive Gaussian quarter point and $T$ a unit label modulo $d$. The weighting is $\bar\epsilon(P)\chi(T)$ up to a fixed unit from the CRT scalars, where $\chi$ is the quadratic norm character. The lattice scaling contributes $1/(4d)$. This odd character has sum zero over all its labels: the local norms onto the respective residue fields are surjective and the local characters nontrivial. Also $\chi(-T)=\chi(T)$. In our common differential the zeta addition formula gives
$$
 e(P+T)+e(P-T)=2e(P)+2Y/(X-r).
$$
Pair $T,-T$ and $P,-P$, so both factors of 2 cancel the 4 in the lattice scaling. The $e(P)$ terms vanish on summing in $T$. The four surviving quarter labels group into two pairs $P,P'=P+(e_l,0)$ with opposite weights (R389 §5). Up to unit multipliers each remaining term is
$$
 \frac{Y}{X-r}-\frac{Y'}{X'-r}
 =\frac{2ab^2(r-e_k)}{(r-e_j)^2-a^2b^2},\qquad
 X'=e_j-ab,\quad Y'=ab(b-a).
$$
By (2) the denominator has valuation $7/4$, the numerator valuation 2. Division by $G_1=1/\sqrt{1+y^2}$ costs nothing at the vertical prime. This proves the first inequality of (1).

For $d=3$ the odd labels comprise all eight nonzero points. Replace their character temporarily by 1. Distribution gives $\sum_{T\ne0}e(P+T)=3e(3P)-e(P)=-4e(P)$: the identity including $T=0$ follows by comparing the poles and antiholomorphic derivatives of the two sides as functions of $P$, with the constant zero by oddness. The resulting ratio is a unit times $4/3$. The difference from the true sum has an extra factor 2 on the negative odd labels. For each pair $T,-T$ the slope contribution before that extra 2 has valuation at least $1/4$ as just proved. The remaining $e(P)$ contribution after summing over the four representatives of $P$ up to sign is $2G_1$ times a unit, by the very definition of the denominator. Thus the difference has valuation at least $5/4$, proving (1).

## 2. Units and the two squares

For clarity, denote by $v_{\rm G}$ the infimum valuation on coefficients in the closed-disk variable $J$. By R389 §7 the $a=0$ summand for $B_d$ is $B_d(0)$. For $a\ge1$ the $a$-th summand has
$$
 v_{\rm G}\ \ge\ v_2(D_d)+a-\lfloor a/4\rfloor .                         \tag{3}
$$
Indeed the binomial polynomial $\binom{4J}{k}$ has Gauss valuation at least $-\sum_{j\ge3}\lfloor k/2^j\rfloor\ge-\lfloor k/4\rfloor$: its numerator has at least the contributions from multiples of 2 and of 4 among $0,\ldots,k-1$. The remaining assertions follow from $v_{\rm G}(T_a)\ge a$ and integrality of $K,Q$ there. For $D_1=1$ the bound also holds. Since R199 gives $B_1(0)=1,\ B_3(0)=4$, (1) and (3) prove the unit statements, including strict improvement over the constant term for every positive $a$. This deals with a possible donor pole away from zero.

The central argument in R289 (4) is $u=4j+1$; these weights give precisely $\psi_d^{2u-1}$ on the marked branch, with no omitted odd Euler factor. Both references required in that identity are now nonzero at every such integer by the unit statements. Consequently
$$
 Z_d(j)=\sqrt{d/b}\, L_d(j)/L_b(j)\ \in\ \mathbf Q^{\times2}\cup\{0\}
 \qquad (j\ge0).                                                        \tag{4}
$$
Although R289 ultimately studied an inert specialization, its proof of (4) there applies on this full classical ray. The closed-disk quotients have coefficients in $\mathbf Q_2$: in a finite Galois coefficient extension subtract each conjugate series, use (4) on the infinite set of integers and the identity theorem. They are not zero series, by R378 and R389 (4). The set $\mathbf Q_2^{\times2}\cup\{0\}$ is closed, so the quotients take square values throughout $\mathbf Z_2$.

At any $z\in\mathbf Z_2$ write $Z_d(z+t)=t^m H(t)$, $H(0)\ne0$. Evaluate at $t=2^n$ for all sufficiently large consecutive $n$: $nm+v_2 H(0)$ is even, hence $m$ is even. Dividing out $t^m$ and taking the limit shows $H(0)$ is a nonzero square. On a sufficiently small disk $v_{\rm G}(H/H(0)-1)>2$ in the rescaled variable, so the binomial series for the square root converges there. This proves the germ assertion. At zero both original central values vanish by R199; all other factors in the target have nonzero ground values by R372. The donor units thus give exactly the order assertion for R389 (7).

In particular (3) permits finite computations to test for order two: for any positive integer $N$, the series $B_d$ for $d=137,219$ is determined modulo $2^N$ in Gauss norm by its first $A+1$ classical values, with $A=\lceil4N/3\rceil$, taken **exactly**. One may recover the coefficients of $D_d^{[0]}$ through degree $A$ successively by the triangular formula R389 (6); the coefficient on its $j$-th diagonal is $\sqrt d\,T_j(j)=\sqrt d/c_j\ne0$. All subsequent summands vanish to the specified precision by (3). This is an exact recovery instruction, not a claim that low precision errors in arbitrary input samples are preserved. The remaining study-prime problem is a nonvanishing problem at unboundedly many other primes, not the dyadic parity assertion.

## 3. A one-weight test for exact order

In fact, for each original $d$,
$$
 v_2([J^n]B_d)\ \ge\ 1/4+3n/5 .                                         \tag{5}
$$
Use a Gauss valuation with $v(J)=-\delta,\ 0<\delta<3/5$. Each factor of $T_a$ has valuation $1-\delta$; the three expressions with odd constant terms remain units. In the numerator of $\binom{4J}{k}$, counting the multiples of two and four in $0,\ldots,k-1$, one gets at least $k/2+(1-\delta)k/4$. After the factorial cost the bound is $-(1+\delta)k/4$. Thus the $a$-th summand has valuation at least
$1/4+(3-5\delta)a/4$ in this norm. It converges and we may let $\delta$ increase to $3/5$ for each coefficient, proving (5).

For $t\ge0$ integral this proves
$$
 v_2(B_d(2^t))<4t+3 \quad\Longrightarrow\quad e_d=1.                      \tag{6}
$$
Indeed otherwise the first possible degree is at least four, so the valuation is at least $4t+1/4+12/5$. It is an integer if finite by the donor valuations and (4). Unlike a test based on numerical vanishing of a derivative, (6) only requires an upper bound on the valuation of a single nonzero classical value. It is not claimed here that (6) has already been met.
