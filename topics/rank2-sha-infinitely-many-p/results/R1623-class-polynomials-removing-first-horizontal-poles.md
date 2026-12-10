# R1623 — Class polynomials removing first horizontal poles

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-class-polynomials-removing-the-first-horizontal-poles-and-their-transfer-at-a-different-study-prime.md)。以下保留全部证明正文。

# Class polynomials removing the first horizontal poles and their transfer at a different study prime

Put $K=\mathbf Q(\sqrt{-3})$. Use the coordinate $t$ on the fixed cubic cover of the genus-zero Shimura curve of discriminant ten. The marked maximal-order point is $t=0$, and another maximal-order point lies over $t=\infty$. We start with the fixed old markings, including the differential for $C:y^2=x^3+225$. All number fields needed for this coordinate and these initial choices are fixed. Use $G,W,Y_0,y=Y_1/t$ and the three series
$$
 f_+=GW/(yY_0),\qquad f_-=GWY_0/y^3,\qquad f_0=GWy/Y_0^3
$$
of the [horizontal denominator calculation](../notes/2026-12-10-the-exact-half-factorial-cost-of-the-opposite-horizontal-denominators-at-the-original-cm-point.md). Their common denominators through degree $N$ have logarithms $N\log N+O(N)$ for $f_+$ and $\tfrac12N\log N+O(N)$ for $f_-,f_0$. The original split coefficient is $[t^p]f_+$ and the inert one is $[t^{p+2}]f_-$, in the previously fixed residual normalization.

There is a single polynomial $M_N(t)$ for each window, with
$$
 M_N(0)=1,\qquad \deg M_N=O(N/\log N),\qquad h(M_N)=O(N).
                                                               \tag{1}
$$
It simultaneously satisfies
$$
 \begin{aligned}
 \log D_{M_N f_+}(N)&\le \tfrac12N\log N+O(N),\\
 \log D_{M_N f_-}(N),\ \log D_{M_N f_0}(N)&\le \tfrac14N\log N+O(N).
 \end{aligned}                                                  \tag{2}
$$
Here $D_v(N)$ clears the entire coefficient window by one positive rational integer at all finite places. The absolute values at every archimedean embedding throughout each new window are $\le\exp(O(N))$. The constants are independent of $N$. At each sufficiently large research prime in $N/2\le p\le N-2$ there is a lossless recovery of the original residue from that same window in (7) below.

## The global polynomial of one conductor

At a sufficiently large prime $q$ take the downward cyclic $q$-neighbors of all four maximal-order discriminant $-3$ points on the coarse curve $X^{10}(1)$. Keep their full inverse image on the fixed $t$-line. Equivalently one can include every Galois conjugate over the fixed field of definition of the marked line. Take distinct geometric points in this finite set. In a $q$-split fiber discard the horizontal isogenies, since their targets have maximal order. The distinction is intrinsic: in the local two-dimensional $q$-lattice a line fixed by $\mathcal O_K$ preserves the order; every other line has multiplier ring $\mathbf Z_q+q\mathcal O_{K,q}$. At every prime different from $q$ the order is unchanged. All retained targets therefore have CM by the order of conductor exactly $q$. Neither endpoint $0,\infty$ belongs to the set. Define
$$
 C_q(t)=\prod_y(1-t/t(y)).
                                                               \tag{3}
$$
This polynomial over the fixed base field has degree $O(q)$. The cover takes all three lifts even when a starting coarse point has stabilizer. Near the starting point it supplies the uniformizing parameter on the order-three stack chart. In particular for every conjugate marking the entire first local pole orbit is represented in (3). Indeed the global first orbit of the [exact pole theorem](R1615-exact-pole-lattices-for-signed-cm-traces-at-every-depth.md) uses the Frobenius-translated source mark to reach the specified target disk. Forget the old mark: the source is one of the maximal-order points in our list. Restore the local branch at the target by taking all $t$-lifts. The distinct local roots are simple. This argument requires a global set of targets, even though the pole cancellation takes place in one disk.

Uniformly for these targets $h(t(y))=O(1+\log q)$. To see this, lift to a fixed level carrying the polarized quaternionic surface. Each target surface is isogenous to a member of a fixed finite set by an isogeny of degree $q^2$ (the local Morita multiplicity is two). Its stable Faltings height is at most the initial one plus $\tfrac12\log(q^2)$ by the isogeny inequality. One may pass to a fixed polarization level, and to a principal quotient of bounded degree if the chosen polarization type is not principal. The theta-height comparison then bounds the height in a fixed projective moduli embedding by $O(1+\log q)$. In the comparison involving an archimedean period determinant, the image of the compact Shimura curve stays in a compact subset of the Siegel moduli space. Equivalently one can use the version with logarithmic height error. The pulled-back polarization line is ample on the curve because the moduli map is nonconstant. The height of the fixed rational parameter on a finite cover has the same upper bound, by height comparison for ample divisors on a projective curve. See [Pazuki, Theorem 1.1](https://www.numdam.org/articles/10.24033/bsmf.2623/) and [Raynaud on heights and isogenies](https://www.numdam.org/item/AST_1985__127__199_0/).

Taking the height of the product in (3) gives $h(C_q)=O(q\log q)$. For instance at an archimedean place the sum of absolute coefficient values is at most $\prod_y(1+|t(y)|^{-1})$, and the ultrametric Gauss bound has no factor 2. The constant term one makes this a bound on the height of the whole coefficient vector including its affine normalization. In a fixed field it bounds the logarithm of a common rational clearing denominator as well as the logarithms of the positive coefficient maxima at the archimedean places, up to a fixed field-degree factor.

For a small positive constant $c$ to be specified put $Q=c\sqrt N$, and take
$$
                    M_N=\prod_{q\le Q} C_q^3                     \tag{4}
$$
over the good primes, omitting only a fixed exceptional set. The prime estimates $\sum_{q\le Q}q\ll Q^2/\log Q$ and $\sum_{q\le Q}q\log q\ll Q^2$ prove (1). They also give an integer $b_N$ with $\log b_N=O(N)$ such that $b_N M_N$ has integral coefficients everywhere. The archimedean assertion after (2) follows from (1) and the fixed positive analytic radius of each original series.

## Removing the complete first disk orbit

At a good $q\le Q$, work over the completed unramified integers and the integral deformation parameter $u$ at a chosen marking. Let $\Delta_q(u)$ be the monic distinguished polynomial of the first orbit. Its constant coefficient has valuation one: the orbit has size $e_1=q-\chi_K(q)$ and its parameters have valuation $1/e_1$. By (3) the integral germ $b_NM_N(t(u))$ is divisible by $\Delta_q^3$ in the integral power series ring, using Weierstrass division three times and the multiplicities of its zeros. Integral changes of parameter with unit linear coefficient preserve all coefficient estimates with a nonnegative linear loss $n/e$.

At a split $q$ let $L(u)=\log(1+u)/u$. Then $\Delta_q=((1+u)^q-1)/u$ and
$$
                L(u)=(\Delta_q(u)/q)L((1+u)^q-1).
$$
After removing the first factor the nearest zero of the remaining normalized series is the second orbit, of valuation $1/(q(q-1))$. More generally, an analytic series on the open disk with unit constant term and no zero at $v(u)>1/e$ has reciprocal coefficients of valuation $\ge-n/e$. Indeed on each strictly smaller closed disk its Newton polygon has dominant constant term, and one can let the radius increase to the threshold. The same holds for any fixed positive inverse power. Since $Y_0$ is an integral unit and $y$ is an integral unit times $L$, multiplying by $b_N M_N$ thus leaves at worst the inverse slope $1/(q(q-1))$ in any of the three rows.

At an inert $q$, write the unit-normalized horizontal factors as $\Phi_0,\Phi_1/u$, up to integral units. Divide $\Phi_0$ by $\Delta_q/\Delta_q(0)$. It extends analytically over the open disk, has unit constant and has its next zeros at valuation $1/(q^2(q+1))$ by the odd layers of the exact pole theorem. The even factor $\Phi_1/u$ has its first zeros at $1/(q(q+1))$. The integral quotient of $b_NM_N$ by $\Delta_q^3$ and the factors of $\Delta_q(0)$ incurred by normalization do not enlarge the loss. When the denominator requires only one copy or none, the remaining copies of the integral distinguished polynomial are simply retained in the numerator. The reciprocal slope bound for all three rows at this prime is at most $1/(q(q+1))$.

For the remaining numerator $GW$, $GWY_0$ or $GWy$, use its common clearing denominator of logarithm $O(N)$ from the original geometric period estimate. This separates the possible numerator loss from the improved inverse bounds. The small primes just treated cost at most $N\sum_q\log(q)/(q(q-1))=O(N)$ altogether. For $q>Q$ use the original estimates, since $b_NM_N$ is integral. Both splitting types contribute to the leading cost for $f_+$, only split primes for $f_-$, and only inert primes for $f_0$. In either single class,
$$
 \sum_{Q<q\le N+1}\frac{\log q}{q-\chi_K(q)}
            =\tfrac12\log(N/Q)+O(1)=\tfrac14\log N+O(1).
                                                               \tag{5}
$$
The fixed exceptional places cost $O(N)$ by their positive local analytic radii. Adding the cost of $b_N$ proves (2).

## Recovering the unchanged study coefficient

There is a constant $C$ of the fixed curve such that a conductor-$q$ point in (3) cannot meet either of our maximal-order endpoints in reduction at a good $p\ne q$ unless $p\le Cq^2$. To verify this take geometric special fibers, with the quaternion action identified at a purported intersection. The CM field for each lift embeds into the endomorphism algebra commuting with the quaternion action. Its order at $q$ remains optimal after reduction at $p$. Indeed an endomorphism of the form $\beta/q^j$ from that field is integral at $q$ precisely when the integral representative $\beta$ kills $q^j$-torsion, after multiplying by a unit of $\mathbf Z_q$ or clearing denominators prime to $q$ as necessary. The entire $q$-power Tate lattice with its endomorphism action is unchanged by good reduction at $p$. Hence the two CM subfields in the special-fiber centralizer are distinct: otherwise the intersection of the same integral order at $q$ with that field would be at once maximal and of conductor $q$. The same argument applies with any coarse automorphism identifying the two fibers.

In the ordinary quaternionic special fiber the centralizer is commutative of dimension two, so it cannot contain these two fields. Indeed the geometric ordinary surface with quaternionic multiplication is isogenous to the square of an ordinary elliptic curve, by the endomorphism classification (a simple ordinary surface over a finite field cannot contain the indefinite quaternion algebra). The centralizer there is its imaginary quadratic center. In the supersingular special fiber $\operatorname{End}^0$ is $M_2(B_{p,\infty})$. The quaternion centralizer of the discriminant-ten action has local invariant $1/2$ at $p$ by the double centralizer identity, and is definite. In its integral order take $a$ the image of $\omega=(-1+\sqrt{-3})/2$ from the maximal lift, and $\beta$ the image of $q\omega$ from the other. The four elements
$$
                       1,\ a,\ \beta,\ a\beta                    \tag{6}
$$
are linearly independent: a dependence over the first quadratic field would put $\beta$ in it. The reduced discriminant of their lattice is divisible by $p$, since it is the index in a maximal order times the reduced discriminant of that order. Its absolute value is at most $Cq^2$: take the Euclidean norm given by the reduced norm in the definite quaternion algebra; the basis lengths are $1,1,q,q$, and Hadamard bounds the volume. The absolute determinant of the reduced trace pairing is a fixed normalization times the square of this volume, including for a lattice that is not closed under multiplication. This proves the asserted collision bound.

Fix $c$ in (4) sufficiently small that $Cc^2<1/2$. At every place above $N/2\le p\le N-2$ all the selected $t(y)$ are integral units, since the reductions $0$ and $\infty$ are excluded. Thus $M_N$ and its formal inverse are integral at $p$. For $(f,k)=(f_+,p)$ at a split prime and $(f,k)=(f_-,p+2)$ at an inert prime we have, with the prescribed old marking,
$$
 [t^k]f\equiv
       [t^k]\big((M_N f)(t)\,M_N(t)^{p-1}\big)\pmod p.            \tag{7}
$$
All coefficients of the two original germs needed here are $p$-integral through $k$: the marked Abel factor has order seven, its only possible integral-of-differential denominator $p$ first appears after substitution in degree at least $7p$; the inverse horizontal factor can first cost one digit in degrees $p-1$ or $p+1$, beyond the needed inverse window $k-7$. In characteristic $p$ the constant-one polynomial $M_N^p$ is $1+O(t^p)$. Since $f$ starts in degree seven it does not change $[t^k]f$. This proves (7).

Equivalently invert the lower triangular convolution matrix of $M_N$ over the local integers; it has unit diagonal. For a fixed polynomial $\sum_{i=0}^d m_i t^i$ so obtained, the recovery weights $r_j=[t^j]M_N^{-1}$ satisfy $r_0=1$ and $r_j=-\sum_{i=1}^{\min(d,j)}m_i r_{j-i}$. This records all lower coefficient terms in (7). Estimate (2) applies to the cleared window. It supplies no archimedean bound of the same size for these inverse weights, and does not yet prove nonvanishing of the original study coefficient for infinitely many primes.


## 补证：Integral correction over an entire study window

完整补证原稿见 [来源笔记](../notes/2026-12-10-one-integral-correction-restoring-the-original-study-window-at-every-marked-prime-in-an-interval.md)。以下保留全部证明正文。

# One integral correction restoring the original study window at every marked prime in an interval

Keep the fixed coefficient field $F$ and the [class-polynomial multiplier](../notes/2026-12-10-class-polynomials-removing-the-first-horizontal-poles-and-their-transfer-at-a-different-study-prime.md) $M_N$. It has degree $d=O(N/\log N)$, logarithmic height $O(N)$ and constant term one. There is a polynomial $B_N\in\mathcal O_F[t]$, depending only on $M_N$ and $N$, with
$$
 B_N(0)=1,\qquad \deg B_N\le N,\qquad
      \max_{\sigma,i}\log^+|\sigma([t^i]B_N)|=O_F(N),              \tag{1}
$$
such that the three series $v_N=B_N M_N f$, for $f=f_+,f_-,f_0$, retain the common denominator and archimedean bounds of the class-polynomial theorem. The unchanged marked coefficient itself satisfies
$$
 \begin{aligned}
 [t^p]v_N&\equiv [t^p]f_+ \pmod p && (f=f_+,\ p\text{ split}),\\
 [t^{p+2}]v_N&\equiv [t^{p+2}]f_- \pmod p && (f=f_-,\ p\text{ inert})
 \end{aligned}                                                     \tag{2}
$$
for every sufficiently large study prime $N/2\le p\le N-2$, simultaneously at all places of $F$ above $p$. The construction uses no coefficient of the Heegner differential.

Indeed let $P_N$ be the product of the rational primes in the interval, excluding the fixed bad set. By the discriminant separation in the class-polynomial theorem, all reciprocal orbit coordinates appearing in $M_N$ are units at every place over these primes. The polynomial is integral there with unit leading coefficient and constant one. Its image in $(\mathcal O_F/P_N)[t]/(t^{N+1})$ has a unique inverse. Lift that inverse coefficientwise to $\mathcal O_F[t]$, with constant exactly one. To bound the lifts, use a fixed integral basis of $\mathcal O_F$ over $\mathbf Z$ and choose every basis coordinate in $[0,P_N-1]$. A single bound on each coefficient works at every archimedean embedding by the triangle inequality in this basis. Since $\log P_N\le O(N)$, this proves (1), independently of the degree of $M_N$ and the heights of its characteristic-zero inverse coefficients.

For each $p\mid P_N$ the nonconstant coefficients of $B_NM_N$ through degree $N$ are zero modulo $p$. Multiplication consequently preserves the truncation of any $p$-integral series to any integral window through degree $N$. Apply this through degree $p$ or $p+2$, where the marked original series is integral by its seventh-order zero and the horizontal estimates. This proves (2). At all finite places multiplication by $B_N$ never enlarges the common clearing denominator. At every archimedean place the possible increase in the logarithm of a coefficient maximum is at most $O_F(N)+\log(N+1)$ by convolution. Thus the inverse in (2) costs $O(N)$ in archimedean logarithmic size; it adds nothing to the fractional-factorial denominator estimate.

There is a degree cost to preserving a whole window independently of its input. At any one of these primes for which $d>0$, the leading coefficient of $M_N$ is a unit. If $B(0)=1$ and $M_N B\equiv1\bmod (p,t^{N+1})$ with $\deg B\le N-d$, then their reductions have product exactly one in the polynomial ring over each residue field above $p$. This is incompatible with the positive degree of the reduction of $M_N$. In particular the correction for the whole window has degree at least $N-d+1$. The smaller-degree transport in formula (7) of the class-polynomial theorem instead uses one specified coefficient functional.

The new series depend on the window. The congruences apply to all study primes in that window, retaining their individual ordinary or inert marked readouts. A lower estimate for these residues, or an upper bound on their simultaneous divisibility sharp enough for the original Sha problem, is still needed.


## 补证：Exponential windows preserving the actual horizontal residues

完整补证原稿见 [来源笔记](../notes/2026-12-10-exponential-coefficient-windows-with-the-original-horizontal-study-residues.md)。以下保留全部证明正文。

# Exponential coefficient windows with the original horizontal study residues

Fix the marked geometric period series $Y_0,y=Y_1/t$ and the Abel integral $G$ of the coefficient-$225$ elliptic map. In the integral marked frame $Y_0(0)=y(0)=1$ (fixed algebraic unit rescalings can be absorbed). For every $N$ there is a polynomial $T_N(t)$ over the fixed coefficient field $F$, of degree at most $N$, such that all coefficients through degree $N$ of
$$
 T_N,\qquad T_N f_+,\qquad T_N f_-,\qquad T_N f_0
                                                               \tag{1}
$$
have one common integral denominator $\le\exp(CN)$ and absolute values at every archimedean place $\le\exp(CN)$. The three series $f$ here are the [original horizontal quotients](../notes/2026-12-10-the-exact-half-factorial-cost-of-the-opposite-horizontal-denominators-at-the-original-cm-point.md). At **every** sufficiently large rational prime $N/2\le p\le N-2$, $T_N$ is integral and congruent to $1$ through that very window, at every place of $F$ above $p$. In particular the original split and inert residual tests are the individual coefficients at $p$ and $p+2$ of the corresponding rows in (1). A polynomial with algebraic integer coefficients gives the same assertions if one requires its constant to be congruent to one at the indicated primes instead of being exactly one in $F$.

Put
$$
                     P=y^3Y_0^3,\qquad P(0)=1.                   \tag{2}
$$
The choice of exponents is uniform across the three rows. The products are $P f_+=GW y^2Y_0^2$, $P f_-=GWY_0^4$, and $P f_0=GWy^4$. All four series $P,P f_+,P f_-,P f_0$ are finite products of the linear geometric periods, the one marked Abel integral and a fixed rational Wronskian. Their Taylor coefficients through $N$ have common denominator and archimedean bounds $\exp(O(N))$ by [the joint period comparison](../notes/2026-12-10-the-two-horizontal-cartier-tests-as-independent-quotients-of-geometric-periods-and-their-common-minor-denominators.md). Crucially this assertion makes no use of reciprocals of the horizontal Hodge periods.

At a good prime $p$ the earlier local period polygons bound each coefficient of $P$ and $P^{-1}$ in degree $n$ below in valuation by $-n/(p-1)$, at every marking over $p$. Indeed both $Y_0^{\pm1}$ and $y^{\pm1}$ have this common upper loss, as do their fixed powers and products by the ultrametric inequality. For $N/2\le p\le N$, $p>5$, the lower bound is better than $-3$ for $n\le N$. Allow a uniform loss of three digits.

Write $I_N$ for the good primes in the indicated interval, $D=\prod_{p\in I_N}p^3$ and $J=\prod_{p\in I_N}p^7$. In each position $n\le N$ and for each $p\in I_N$, the local number $D[t^n]P^{-1}$ is integral at every place over $p$. Pick an algebraic integer $b_n$ lifting all its residues modulo $p^7$ at once (over the full rational-prime ideal). In a fixed integral basis it is enough to choose coordinates between $0$ and $J-1$. Take $b_0=D$. Both $\log D$ and $\log J$ are $O(N)$ by Chebyshev's bound. It follows that
$$
 B_N(t)=\sum_{n=0}^N (b_n/D)t^n,\qquad
                  T_N=[P B_N]_{\le N},\qquad T_N(0)=1           \tag{3}
$$
have coefficient height and common denominator bounded as in (1). Here the brackets denote Taylor truncation. To check the study normalization, $B_N-P^{-1}$ has valuation $\ge4$ coefficientwise through $N$ at each $p\in I_N$. The coefficients of $P$ have valuation $\ge-3$ on this window. Therefore
$$
                       T_N\equiv1\bmod(p,t^{N+1})               \tag{4}
$$
in the ordinary integral truncated polynomial ring, even when $P$ itself has a denominator at the study prime. The accuracy in (3) includes this loss.

Finally $(T_N f)_{\le N}=(B_N(P f))_{\le N}$ in characteristic zero for every indicated $f$. The denominator $D$ and the coefficient bound of the single polynomial $B_N$, together with the geometric estimate after (2), prove the simultaneous exponential bound. To read an original coefficient modulo $p$, only integrality of the original series up to that coefficient is needed. The marked order seven of $G$ and the period polygon give it through $p$ for $f_+$ and through $p+2$ for $f_-$, as in [the transfer for the CM class polynomials](../notes/2026-12-10-class-polynomials-removing-the-first-horizontal-poles-and-their-transfer-at-a-different-study-prime.md). Thus (4) identifies the residual coefficients themselves.

For the integral version, take the minimal rational clearing integer $b$ for $T_N$. By (4) it is prime to every $p\in I_N$ and $\log b=O(N)$. Choose a positive integer $c\le\prod_{p\in I_N}p$ with $cb\equiv1$ modulo that product (with the evident convention for the empty product). Then $cb T_N$ is integral, preserves (4), and retains all bounds in (1).

Both $T_N$ and the common denominator used in (1) may depend on $N$. In particular a clearing denominator for all of (1) can have a factor $p$ from degrees strictly above that prime's marked readout; the marked coefficient itself is $p$-integral. The construction depends only on the true Hodge periods, not on the Abel integral or on the values of the study tests. It removes their factorial-size horizontal denominator from a common arithmetic window of length $N$. Divisibility of different individual coordinates by different primes still requires an independent argument to give infinitely many nonzero marked residues.


## 补证：Sharp cost of the degree of a common horizontal multiplier

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-sharp-degree-cost-for-reducing-the-common-denominator-of-the-marked-horizontal-window.md)。以下保留全部证明正文。

# The sharp degree cost for reducing the common denominator of the marked horizontal window

Let $f_+,f_-,f_0$ be the three actual marked horizontal quotients of the [coefficient-$225$ calculation](../notes/2026-12-10-the-exact-half-factorial-cost-of-the-opposite-horizontal-denominators-at-the-original-cm-point.md). Put $c_+=1$ and $c_-=c_0=1/2$. Write $D_v(N)$ for the least positive rational integer making all Taylor coefficients of $v$ through $N$ integral. For $1\le d\le N/10$ there exists one nonzero polynomial $Q\in\mathbf Z[t]$ with $\deg Q\le d$ and $\log\max|Q_i|\ll N$ such that, simultaneously for the three rows,
$$
                  \log D_{Q f_i}(N)
                    =c_i N\log(N/d)+O(N).                         \tag{1}
$$
The lower inequality holds for **every** nonzero integer polynomial of degree at most $d$ with $\log\max |Q_i|\le C N$, with error $O_C(N)$. The upper polynomial is primitive at every study prime $N/2\le p\le N-2$. At such primes its coefficients need not have unit constant term. Nevertheless one recovers the actual marked coefficient at $p$ or $p+2$ using the upper polynomial and its product through at most $N+4d$, for which the same upper bound holds. All implicit constants are independent of $d,N$.

For example $d=\lfloor N/\log N\rfloor$ gives $c_iN\log\log N+O(N)$ in all three cases. An exponential bound for the full common denominator with a multiplier of exponential coefficient size requires degree bounded below by a positive multiple of $N$. At proportional degree the [geometric period multiplier](../notes/2026-12-10-exponential-coefficient-windows-with-the-original-horizontal-study-residues.md) can moreover preserve the three marked readouts directly.

## A polynomial subject to all small-prime orbit conditions

Set $L=N+4d$. Work over the fixed number field $F$ of the marked periods. Remove its ramified primes and the fixed bad primes of the integral charts. For each good $q\le d$ and each place $v\mid q$, let $\Delta_{q,v}$ be the monic distinguished polynomial in the integral marked parameter $t$ for the whole first local CM orbit. It has degree $e=q-\chi_K(q)$, distinct roots of valuation $1/e$, and integral coefficients in $F_v$. Indeed the marked periods are defined over $F_v$, with their true first factor $y$ at a split prime and $Y_0$ at an inert prime. The set of all roots at this first radius is stable over $F_v$. Equivalently take the complete subset of roots of the global first-orbit class polynomial at that radius belonging to the period denominator. The roots in the integral deformation charts and their identification with the marked CM points were proved in the [exact pole theorem](R1615-exact-pole-lattices-for-signed-cm-traces-at-every-depth.md). Integral invertible parameter changes preserve these assertions.

Inside $\mathbf Z[t]_{\le d}$ impose the additive local condition
$$
             Q\bmod\Delta_{q,v}^3\equiv 0\pmod {q^{h_q}},
              \qquad h_q=\lceil L/e\rceil+1 .                     \tag{2}
$$
The left side is the polynomial remainder. Because the divisor is monic and integral, it gives a homomorphism into the module of $3e$ coordinates over $\mathcal O_v/q^{h_q}$. No surjectivity or rationality of its individual geometric roots is required. The simultaneous lattice of (2) therefore has index of logarithm at most
$$
 3[F:\mathbf Q]\sum_{q\le d} e h_q\log q \ \ll\ (L+d)d.
$$
Here we used $\sum_{q\le d}\log q\ll d$. Taking integer coefficient vectors in a box of side exceeding the index to the power $1/(d+1)$, two have the same image. Subtract to obtain a nonzero $Q$ of the stated degree and logarithmic coefficient bound $O(N)$. Divide out the entire part of its ordinary integer content supported outside the small primes in (2). This does not change any imposed condition, and ensures that $Q$ is primitive at every larger prime.

At a small prime write, by monic division, $Q=\Delta^3 V+q^{h_q}R$ with $V,R$ integral. Use the original inverse horizontal bounds $\lfloor n/e\rfloor$ in degree $n$ for the inverse factors of each $f_i$. Thus the second summand pays no inverse loss through $L$. For the first summand divide the denominator factor by $\Delta/\Delta(0)$. Its next zero has valuation at most $1/(q(q-1))$, as do the first zeros of any other denominator remaining in the row. This follows from the Serre–Tate logarithm at a split prime and the even and odd Gross–Hopkins polygons at an inert prime. The normalized analytic quotient has unit constant. Its inverse of any fixed power has coefficient loss at most $\lfloor n/(q(q-1))\rfloor$, by the Newton polygon or the closed-disk Gauss norm before the next zero. Extra powers of the integral polynomial are harmless. The cost of the remaining numerators $GW,GWY_0,GWy$ for the entire window, summed over all primes, is $O(L)$ by the geometric period estimate. Thus the small-prime inverse cost is $O(L)$ since $\sum_q\log q/(q(q-1))$ converges. The finitely many excluded places also cost $O(L)$.

At $q>d$ the multiplier is integral and we use the original bounds. The single-type sums over $d<q\le L+1$ of $\log q/(q-\chi_K(q))$ are $\tfrac12\log(L/d)+O(1)$ with a uniform constant, by the prime number theorem in the two fixed classes modulo three and partial summation. For $f_+$ both types occur. For $f_-$ only the split type contributes a leading sum; for $f_0$ only the inert type does. Consequently the upper bound through $L$ is $c_iL\log(L/d)+O(L)=c_iN\log(N/d)+O(N)$, since $d\log(N/d)=O(N)$. The archimedean size of every transformed coefficient through $L$ is at most exponential in $N$ by the same bound on $Q$ and the fixed complex analytic radii.

## The lower bound from the marked boundary

Let now $Q$ be arbitrary as in the lower assertion. Write $Q=bQ_0$ with $b>0$ its content and $Q_0$ primitive. The sum of $v_q(b)\log q$ is $\log b=O_C(N)$. At a good $q>d+2$ let $s\le d$ be the least index with $[t^s]Q_0$ a $q$-unit. Set $\varpi^e=q$. Since $\deg Q_0<e$, the reduction of $\varpi^{-s}Q_0(\varpi z)$ consists of the single nonzero monomial $c z^s$. Terms of lower degree have an extra $q$ and all higher terms have strictly greater Gauss valuation.

At each active splitting type the boundary reductions of $\varpi^{-7}f_i(\varpi z)$ are, up to nonzero constants,
$$
                      z^7/(1+\gamma z^e)^r,\qquad \gamma\ne0,
$$
with $r=1$ for $f_+$ and $r=3$ for the active type of $f_-$ or $f_0$. This is where the actual ramified map and its unit initial coefficient enter. Therefore for indices $n=s+7+je$ in the window we have $v_q([t^n]Q_0 f_i)=-j$ whenever $r=1$ or $\binom{j+2}{2}$ is nonzero modulo $q$. At a good $q>3$ the latter condition excludes two successive residue classes at most. Taking a largest admissible $j$ therefore contributes at least $(N-d-7)/e-O(1)$ to the denominator exponent (a negative right side requires no contribution). Summing over active primes $d+2<q\le N+1$ costs $O(N)$ for all the bounded roundings. The loss from replacing $N-d-7$ by $N$ is $O(N)$ uniformly. Subtracting the one cost $\log b$ gives the lower assertion of (1).

## Reading the study coefficient with a nonconstant local pivot

At each study prime in the specified range the polynomial constructed by (2) is primitive. Let $j\le d$ be the least index where it is a unit modulo $p$, and write over $\mathbf Z_p$
$$
                        Q=t^j U+pV,\qquad U(0)\in\mathbf Z_p^\times,
                            \quad\deg V<j .
$$
Take $V=0$ if $j=0$. Over the Laurent series ring modulo $p^4$, its inverse is
$$
                 \sum_{\nu=0}^3(-p)^\nu t^{-(\nu+1)j}
                         V^\nu U^{-\nu-1}.                         \tag{3}
$$
The smallest exponent needed is at least $-4j$. Both types of marked periods and their fixed products or inverses lose at most $n/(p-1)$ in degree $n$. The Abel integral $G$ is integral through $L<7p$: its integral formal argument has order seven, and integration of the elliptic invariant differential can first require a $p$ denominator in degree $p$ of that argument. The Wronskian is an integral unit. Since $L\le1.4N$ and $N\le2p$, the coefficients of $A=p^3f_i$ are integral through $L$ at sufficiently large $p$.

Apply (3) to the polynomial truncation $A_{\le L}$. For a marked $k=p$ or $k=p+2$ through $N$, the coefficient $[t^k]A\bmod p^4$ depends only on $(Q A)_{\le k+4j}\bmod p^4$. These are coefficients of the transformed row $p^3 Q f_i$ in the available window. The original marked coefficient is integral through $k$ by the seventh-order vanishing and the first horizontal pole bounds. Hence division of the recovered coefficient by $p^3$ reads it modulo $p$. There is no assumption of a unit constant term for $Q$ and no unrecorded division by a nonunit.

The optimality in (1) is a height and degree statement about the entire marked Taylor window. The specific residue governing the usual Selmer group remains an individual linear functional on the transformed coefficients.


## 补证：Sharp boundary costs for the actual foreign class polynomials

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-boundary-effect-of-every-foreign-first-orbit-class-polynomial.md)。以下保留全部证明正文。

# The boundary effect of every foreign first-orbit class polynomial

In the [class-polynomial construction](../notes/2026-12-10-class-polynomials-removing-the-first-horizontal-poles-and-their-transfer-at-a-different-study-prime.md), take a product $M=\prod_{q\in S_1} C_q^{b_q}$ with $b_q$ nonnegative integers and the same normalization $M(0)=1$. A good prime $p\notin S_1$ outside the fixed old exceptions has a particularly simple boundary action. This holds even when a $q$-neighbor specializes to one of the marked endpoints at $p$.

Indeed all the maximal-order source surfaces with their polarizations and old structure are fixed, and have good reduction outside a fixed set. For $p\ne q$ their whole $q$-torsion is unramified at $p$ over the old field, by finite étaleness. Every cyclic quaternionic $q$-neighbor, its quotient and its coarse moduli point are therefore defined over an unramified extension. The height-independent consequence for every geometric root of the multiplier is
$$
                           v_p(t(y))\in\tfrac13\mathbf Z .        \tag{1}
$$
Here $t^3$ is the coarse parameter, and the fixed coefficient field is itself unramified at $p$. Fixed level structures or the choice of a polarization can be dealt with before forgetting the mark, over the same unramified torsion field. No assertion of unramifiedness of the cubic coordinate $t$ itself is needed.

Set $e=p-\chi_K(p)>3$, $\varpi^e=p$. Count with multiplicities the roots of $M$ with positive valuation, let $s$ be their number, and put $a=\prod_{v_p(t(y))>0}(-1/t(y))$, again with multiplicity. This subset is stable over the marked local base, so its product lies in that base. Equation (1) gives the exact coefficientwise reduction
$$
          (a\varpi^s)^{-1} M(\varpi z)\equiv z^s,\qquad
          -v_p(a)=\sum_{v_p(t(y))>0}v_p(t(y))\ \ge\ s/3.        \tag{2}
$$
In fact each positive valuation is strictly greater than $1/e$, and its factor, after dividing by $-\varpi/t(y)$, reduces to $z$. For every remaining factor the unit constant alone survives. This computes the Gauss coefficient and its sign with the original constant-one polynomial.

For an active reduction type and one of the actual rows, the original normalized boundary is $c z^7/(1+\gamma z^e)^r$, $c\gamma\ne0$, with $r=1$ or $3$ as in [the marked boundary computation](../notes/2026-12-10-the-exact-half-factorial-cost-of-the-opposite-horizontal-denominators-at-the-original-cm-point.md). Thus, whenever $n=s+7+je$ is in the window and the binomial $\binom{j+r-1}{r-1}$ is a unit,
$$
                    v_p([t^n]M f)=v_p(a)-j .                    \tag{3}
$$
If $\deg M\le N-7$, a largest admissible $j$ loses at most two from $\lfloor(N-s-7)/e\rfloor$, except when this floor is zero or one, in which case $j=0$ is always available. By (2), the common denominator exponent at every such foreign prime is at least
$$
                         (N-7)/e-O(1).                           \tag{4}
$$
The offset from moving the index by $s$ is already paid by $-v_p(a)\ge s/e$. This bound is uniform in the entire multiset of foreign CM packets.

In particular let $Q=c\sqrt N$ and $M=M_N$ be the original explicit product with exponent three. It has degree $o(N)$. Sum (4) over active primes $Q<p\le N+1$. The bounded roundings cost $O(N)$. Combining with the proven upper bounds yields the exact costs
$$
 \log D_{M_N f_+}(N)=\tfrac12 N\log N+O(N),\qquad
 \log D_{M_N f_-}(N)=\log D_{M_N f_0}(N)+O(N)
                    =\tfrac14 N\log N+O(N).                       \tag{5}
$$
Thus true down-isogeny packets remove their own first poles, while at every foreign prime their normalized boundary factor is precisely the single monomial in (2). The [small-degree lattice construction](../notes/2026-12-10-the-sharp-degree-cost-for-reducing-the-common-denominator-of-the-marked-horizontal-window.md) improves on (5) by using simultaneous local congruences for coefficients of a polynomial. Equation (3) measures genuine window denominators, at shifted indices depending on $p$. The separate study-coefficient transport is still required at the designated original index.

## Sharp height cost of the complete geometric packets

There are positive constants $c_1,c_2$ such that for all sufficiently large $q$,
$$
            c_1q\log q\ \le\ h(C_q)\ \le\ c_2q\log q .            \tag{6}
$$
In fact each target has height comparable to $\log q$. Here are the local differentials in the lower estimate. For a maximal-order CM source $A$ and a downward quaternionic isogeny $\phi:A\to A'$, the stable Faltings isogeny formula gives
$$
 h_F(A')-h_F(A)=
 \begin{cases}
       \log q,&q\ {\rm split},\\
       (1-2/(q+1))\log q,&q\ {\rm inert}.
 \end{cases}                                                     \tag{7}
$$
Use stable good reduction after finite extension. In the formula the archimedean term is $\tfrac12\log\deg\phi=\log q$. The finite conormal correction is supported above $q$. The full action at $q$ is $M_2(\mathbf Z_q)$, so Morita equivalence gives two copies of the conormal length of an order-$q$ line in the one-dimensional height-two factor. In the split case the two idempotents of the maximal CM order split the two height-one factors into the connected and étale lines. A downward line projects nontrivially to both generic factors, and maps isomorphically to the étale special component: all its geometric points have distinct reductions there. Its conormal length is zero, also after conjugation interchanges the two CM labels. In the inert case the factor is the height-one formal module over the unramified quadratic integers. Its nonzero $q$-torsion coordinates have valuation $1/(q^2-1)$ in any integral parameter. This also follows by the Newton polygon of its Lubin–Tate $[q]$-series. The monic Weierstrass equation of the kernel line has derivative at zero equal up to a unit to the product of its $q-1$ nonzero torsion coordinates. Its normalized conormal length is $1/(q+1)$ at every place over $q$. Doubling gives the correction in (7), using $v_q(q)=1$. For the isogeny formula see [Faltings, Lemma 5](https://doi.org/10.1007/BF01388432) and [Raynaud](https://www.numdam.org/item/AST_1985__127__199_0/).

On a fixed finite polarized cover the theta height and Faltings height are comparable up to fixed multiplicative and additive constants, by the same height comparison on the compact Shimura image used for the upper bound. Any bounded-degree adjustment of polarization changes $h_F$ by $O(1)$. Since both the $t$-height and the pulled-back ample modular height are heights of ample bundles on this fixed curve, they bound each other linearly up to constants. Consequently (7) gives $h(t(y))\gg\log q$ uniformly. There are $\gg q$ distinct roots in (3) of the class-polynomial construction: already the $e=q-\chi_K(q)$ distinct local first-orbit parameters on the uniformizing $t$-chart occur there. The upper cardinality is $O(q)$.

For a normalized polynomial with roots $\alpha_i$, the logarithmic height of the full coefficient vector differs from $\sum_i h(\alpha_i)$ by $O(\deg M)$. At finite places this is Gauss multiplicativity. At an archimedean place compare the coefficient maximum with the Mahler measure, using the elementary symmetric-function upper bound and Jensen's formula together with the circle $L^2$ bound in the other direction. This proves (6). It also proves for arbitrary products of the selected packets, after omitting a fixed initial set of primes,
$$
                    h(M)\asymp\sum_{q\in S_1} b_q q\log q .      \tag{8}
$$
In particular a height budget $h(M)\ll N$ implies $\sum_{q\in S_1}\log q/q$ from $q>\sqrt N$ is only $O(1)$, since $1/q<q/N$ there. Among the smaller primes, the sum is at most $\tfrac12\log N+O(1)$ for both splitting types combined and $\tfrac14\log N+O(1)$ for a single type. For $\deg M\le N-7$, summing (4) over all unselected active primes yields the lower bounds in (5) for **every** such choice of complete CM packets, even if the choice depends on the splitting type and $N$. Taking all packets up to $c\sqrt N$ attains the leading constants. This optimization concerns genuine global zero divisors. The polynomial satisfying local congruences and the geometric-period Taylor multiplier in the companion estimates have different zero divisors.
