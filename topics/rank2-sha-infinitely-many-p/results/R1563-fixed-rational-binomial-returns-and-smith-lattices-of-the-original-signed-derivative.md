# R1563 — Fixed rational binomial returns and exact Smith lattices of the original signed derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md)。以下保留全部证明正文。

# A fixed rational matrix of binomial returns to the original signed derivative

Let $E/\mathbf Q$ be $y^2=x^3+225$. There is a single matrix $(H_{k,a})_{k,a\ge1}$ over $\mathbf Q$ whose columns of index $(p+1)b$ converge along the rows to $b$ times the original angular derivative with a common nonzero local normalization. We determine the precision of this return, give a multiplication matrix with exactly $\min(k,\lambda(\mathscr L_{225})/2-1)$ positive or infinite Smith exponents, and exhibit nonzero rational determinants with prescribed row indices and column ratios. The simultaneous prime-divisibility statement below includes the rank-one contribution present for every prime.

## Rational entries from the fixed spherical line

On $E_1:y^2=x^3+1$ with $dz=dx/(2y)$ use $w=x^{-1/2}=z+O(z^7)$ and $L=\sigma(z)/w$. Use exactly the polynomial $P$ in (2) of [the original degree-fourteen spherical section](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). Put
$$
 C(z)=-27P(w^6)L^{90}/64,\qquad B(z)=L^{90}=(x\sigma^2)^{45},
 \qquad R_n=C^{(n)}(0)/B^{(n)}(0).
$$
Set $R_n=0$ at indices where $B^{(n)}(0)=0$. We prove below that every index used for a native column has nonzero denominator. Define for all positive integers $k,a$
$$
 H_{k,a}=\sum_{i=1}^k(-1)^{i-1}\binom{k}{i}\frac{R_{ai}}i.          \tag{1}
$$
All values are in $\mathbf Q$. In fact there is an explicit polynomial differentiation rule for both entries of the ratio. Set $D=d/dz$, $y_1=\sqrt{1+w^6}$, $v=(1+y_1)^{-1}$ and $q=\zeta(z)-1/w$. The integral polynomial vector field and its initial point are
$$
 D(w,y_1,v,q,L)=(y_1,3w^5,-3w^5v^2,w^4v,(q-w^5v)L),
 \qquad (w,y_1,v,q,L)(0)=(0,1,1/2,0,1).
$$
These follow from $Dw=y_1$, $D\zeta=-w^{-2}$ and $D\log\sigma=\zeta$. This gives $h(R_n)=O((n+1)\log(n+2))$ for the logarithmic rational height, with an absolute constant for this fixed pair. Indeed each application of the field raises total degree by a bounded amount and multiplies the coefficient sum in absolute value by at most a fixed constant times the previous degree plus one. Evaluation at the initial point introduces only a power of two of exponent $O(n+1)$, besides the fixed normalization. The estimate applies to both derivatives before taking the quotient.

Fix any sufficiently large good inert $p$, let $r=p+1$, and take the marked generator $g$ of the principal norm-one units. Write $u=r\log_p g$, so $v_p(u)=1$. On the common degree-360 line use $C(2z)$, the physical reference $s_R=a_{5625}(2z)$ with value one at zero, and $B(2z)$ with the same value there. The coherent comparison in [the complete original Rubin ideal](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) includes the prime-to-$p$ dilation, both marked seven tests and the full old $2,3,5$ vectors. If $D_C,D_R,D_B$ are the coordinates in $\mathcal O[[Y]]$ of the *sums* over the $r$ tame units, the constant terms are $0,r,r$, respectively. In particular
$$
 F(Y)=D_C(Y)/D_B(Y),\qquad
 (F)=(Y\Delta),\qquad F'(0)=(D_C/D_R)'(0).
$$
The last equality uses $D_R(0)/D_B(0)=1$. Thus $F'(0)\ne0$ is equivalent to finiteness of the usual primary group of $E/\mathbf Q$. This use of the algebraic reference retains the physical rank-zero row in the comparison. The integral elliptic-unit and old normalization factors between $F'(0)$ and $\Delta(0)$ are units.

By the angular eigenfunctional of [the signed finite-flat spectrum, (1)–(3)](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md), and the equal-degree factorial formula of [the exact Newton weights, (2)–(5)](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md),
$$
 R_{ri}=F(g^{ri}-1)\qquad(i\ge1).                                  \tag{2}
$$
Indeed the order-$ri$ Hermite functional evaluates the action of $g$ by $g^{ri}$ and the tame sum by $r$. The corrected moment of the unit frame is a unit, so the denominator moment, whose series coordinate is a unit, is nonzero. Its scaling, including $(ri)!$, $i!$, the common supersingular period and $2^{ri}$, cancels from the ratio. In particular (2) applies to every positive $i$, including those divisible by arbitrarily large powers of $p$.

## An exact positive Smith count and actual finite returns

Put $G(Y)=F(Y)/Y$ and $\ell=\lambda(\mathscr L_{225})/2-1$. The signed comparison and its integral $\mu=0$ theorem give $\operatorname{ord}_Y(G\bmod p)=\ell<\infty$. Take $x_i=g^{ri}-1$ and the integral algebra
$$
 A_k=\mathcal O[Y]/\prod_{i=1}^k(Y-x_i).
$$
Reduction of a power series at these nodes is integral by monic distinguished division. The matrix for multiplication by $G$ in the monic Newton basis has diagonal entries $R_{ri}/x_i$ and entry $G[x_j,\ldots,x_i]$ in row $i$, column $j$ for $i\ge j$, with entry zero above the diagonal. Indeed, multiplying the $j$-th basis polynomial by the Newton expansion of $G$ on nodes $x_j,\ldots,x_k$ gives the asserted column. Modulo $p$ the algebra is $k_p[Y]/Y^k$, where $k_p$ is the residue field. The kernel of the multiplication has dimension $\min(k,\ell)$. This counts exactly that many positive or infinite Smith exponents. The product of the diagonal entries gives the determinant, including a possible zero. One can take $g=(1+p\sqrt{-3})/(1-p\sqrt{-3})$, for which all finite nodes are algebraic and the principal norm-one generator condition follows by its logarithm.

For the fixed rational matrix (1) write $F(Y)=\sum_{d\ge1}f_dY^d$. Define
$$
 \eta_j=\sum_{d=1}^j d!\left\{{j\atop d}\right\} f_d\in\mathcal O,
 \qquad
 E_p(k,b)=v_p(k!)+
 \min_{j\ge k+1}\big(j(1+v_p b)-v_p(j!)\big),
$$
where the braces are Stirling numbers of the second kind. The fixed column returns satisfy the convergent identity
$$
 H_{k,rb}-bu F'(0)=(-1)^{k-1}k!
  \sum_{j>k}\left\{{j-1\atop k}\right\}\eta_j\,\frac{(bu)^j}{j!}.
                                                                         \tag{3}
$$
To verify it, expand $F(e^Z-1)=\sum_{j\ge1}\eta_j Z^j/j!$ at $Z=bui$ in (2). This converges uniformly over the integer $i$. On the constant power $i^0$ the binomial functional (1), after the explicit division by $i$, gives one. On $i^d$ with $1\le d<k$ its sum is zero, and on $d\ge k$ it gives $(-1)^{k-1}k!\left\{{d\atop k}\right\}$. This proves (3). Its error has valuation at least $E_p(k,b)$, tending to infinity with $k$. For example $E_p(k,1)\ge k+1$ for $k\le p-2$, by Legendre's formula; for $j\ge p$ one uses $j-v_p(j!)\ge p-1$. For all $k$ one has the uniform bound $E_p(k,b)\ge v_p(k!)+(k+1)(1+v_pb-1/(p-1))$.

Consequently, at every retained prime, the usual primary group is finite if and only if some $k\ge1$ satisfies $v_p H_{k,r}<E_p(k,1)$. One may equivalently use any fixed positive $b$, with $r$ replaced by $rb$ and the corresponding threshold from (3). All marked columns divided by $b$ have the same limit. In the infinite-primary case (3) instead gives divisibility by $p^{E_p(k,b)}$ for every row and every marked column simultaneously.

## Prescribed finite row windows give nonzero rational determinants

Fix once and for all a retained auxiliary inert prime $p_*$ and write $r_*=p_*+1$. Use the corresponding nonzero bounded $F_*$ and $u_*=r_*\log g_*$. The restricted series $\phi(X)=F_*(e^{u_*X}-1)$ is nonpolynomial. Otherwise formal inversion gives $F_*(Y)=P(\log(1+Y)/u_*)$ for a polynomial $P$. The Gauss norm of $\log(1+Y)$ tends to infinity on radii tending to one, by its coefficients at indices $p_*^a$. For a nonconstant $P$, multiplicativity of each Gauss norm makes its highest power strictly dominate all the others at sufficiently large radii. This contradicts boundedness of $F_*$. A constant is excluded by $F_*(0)=0$ and nonvanishing of its signed ideal.

Choose *any* distinct positive row indices $k_1<\cdots<k_m$ and distinct positive integers $b_1<\cdots<b_m$. Then
$$
              \det(H_{k_i,r_*A b_j})_{i,j=1}^m\ne0                  \tag{4}
$$
for all but finitely many positive integers $A$, with $m$, these rows and these ratios held fixed. In particular consecutive rows $K,\ldots,K+m-1$ work. To prove this, regard $A$ as a variable of the closed $p_*$-adic unit disk. The matrix entries are restricted by (1), (2). For the coefficient $\phi_n=[X^n]\phi$, the scalar factors in its $n$-th Taylor term as a function of $A$ are the row vector entries
$$
 B_{k,n}=\sum_{i=1}^k(-1)^{i-1}\binom{k}{i}i^{n-1}
$$
and the column entries $b_j^n$. The vectors $(B_{k_i,n})_i$ for the infinitely many positive $n$ with $\phi_n\ne0$ span the entire row space. For a relation would give $\sum_{j=1}^{k_m}c_j j^{n-1}=0$ on this infinite set. Generalized Vandermonde matrices at distinct positive integers with distinct increasing nonnegative powers are nonsingular in characteristic zero: the determinant is the ordinary Vandermonde times a Schur polynomial with nonnegative integer coefficients and positive value there. Then every $c_j=0$, and downward triangular elimination from $j=k_m$ proves that the original relation vanishes.

Choose successive least indices with $\phi_n\ne0$ giving independent row vectors. Among the full independent index sets the resulting one has uniquely smallest total index. Indeed the $j$-th chosen index is no larger than the $j$-th index of any other basis. The Cauchy–Binet expansion of (4) in $A$ thus has a unique lowest nonzero term, as the determinant of $(b_j^n)$ at these indices is again nonzero. The restricted determinant has finitely many zeros by Strassmann's theorem. This proves (4) and permits additional prescribed divisibilities on $A$.

## Prime-by-prime rank-one deduction on the same integer determinant

For arbitrary row and column sets of equal size write $I$ for the row set, $J$ for the positive column indices and $K=\max I$. For each column clear the fixed positive rational denominator
$$
 d_a=\operatorname{lcm}_{1\le i\le K}\operatorname{den}(R_{ai}/i).
$$
This integer satisfies $\log d_a=O(aK^2\log(2+aK))$ by the polynomial vector field above. On a native column $a=rb$ it is a $p$-unit, since (2) and $F(0)=0$ give $v_p(R_{ai})\ge1+v_p(bi)$. The integer matrix with entries $d_a H_{k,a}$ consequently keeps the local precision of each native column. For this paragraph let $J_p=\{a\in J:r\mid a\}$, let $e_a=\min_{k\in I}E_p(k,a/r)$ on $J_p$, and put
$$
 M_p=\sum_{a\in J_p}e_a,\qquad
 L_p=\max\big(\{0\}\cup\{e_a-1-v_p(a/r):a\in J_p\}\big).
$$
The determinant has valuation at least $M_p-L_p$ unconditionally, and at least $M_p$ when the usual primary group is infinite. In fact each native column is the constant vector with entry $d_a(a/r)uF'(0)$ plus a vector divisible by $p^{e_a}$. At most one constant vector can occur in a nonzero multilinear determinant term, and the other columns are integral. If $F'(0)=0$, every constant vector vanishes. These arguments concern guaranteed divisibility; additional cancellations can raise the actual valuation.

For a nonzero determinant, for instance one of (4), there is thus a simultaneous bound on precisely the same rational number:
$$
 \sum_{p:J_p\ne\varnothing}
  \big(M_p-L_p+\mathbf1_{\{F_p'(0)=0\}}L_p\big)\log p
 \ \le\
 \log|\det(H_{k,a})_{I,J}|+\sum_{a\in J}\log d_a .                 \tag{5}
$$
Here $F_p$ denotes the local $F$ at that prime, and the sum uses the retained inert primes. It is finite since $p+1$ divides at least one prescribed positive column index. The possible new guaranteed cost at a prime is the single $L_p$, even when many columns are native. Formula (5) retains both this rank-one subtraction and the actual global reference denominators. The nonvanishing theorem (4) supplies common matrices on which to apply it. A strict comparison forcing infinitely many nonzero original derivatives would still require stronger arithmetic bounds on these same determinants or their cleared denominators.


## 补证：Simultaneous integer values retaining the original derivative at every native prime

完整补证原稿见 [来源笔记](../notes/2026-12-09-simultaneous-integer-normalizations-of-the-original-angular-values-and-their-binomial-returns.md)。以下保留全部证明正文。

# Simultaneous integer normalizations of the original angular values and their binomial returns

Use the fixed rational numbers $R_n$ from [the binomial returns of the degree-360 spherical line](../notes/2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md). Their numerator comes from the full degree-fourteen polynomial of $E_{225}$. The unit reference $B=(x\sigma^2)^{45}$, after the common dilation by $2$, gives the same derivative at the origin as the true rank-zero row of coefficient $5625$. Two integer sequences constructed below have that exact derivative at every retained inert prime. The first one keeps the entire signed ideal and has an explicitly factored height. The second one has a uniform bound independent of the valuations of the $R_n$.

For each retained $p$, put $r=p+1$, $\delta^2=-3$, and use $g=(1+p\delta)/(1-p\delta)$ as the principal norm-one generator. Write $F_p(Y)$ for the spherical quotient of the cited source in this generator. Thus $F_p(0)=0$, $R_{ri}=F_p(g^{ri}-1)$ for every positive integer $i$, and $F_p'(0)\ne0$ is equivalent to finiteness of the usual $p$-primary group of $E/\mathbf Q$. In comparing with the originally marked generator one can equivalently make the common unit change of coordinate on every local row. All the derivatives compared below are in the same coordinate.

## The rational norm-one parameter

Put
$$
 Z(Y)=\frac{Y}{\delta(2+Y)},\qquad
 z_{p,i}=Z(g^{ri}-1)
       =\frac{(1+p\delta)^{ri}-(1-p\delta)^{ri}}
              {\delta((1+p\delta)^{ri}+(1-p\delta)^{ri})}.
$$
Conjugation fixes $z_{p,i}$, so it is a rational number. The coordinate and its inverse $Y(Z)=2\delta Z/(1-\delta Z)$ are integral at $p$. We have $z_{p,0}=0$ and
$$
 v_p(z_{p,i}-z_{p,j})=1+v_p(i-j) \qquad(i\ne j),
$$
since $Z$ respects distances on the principal disk, and $r$ is a $p$-unit. In particular the successive monic Newton basis polynomials at these nodes tend to zero in the $(p,Z)$-adic topology. A sequence of Newton coefficients integral at $p$ gives a bounded power series in $\mathbf Z_p[[Z]]$. The coefficients can be determined one at a time by division at the next node. All the nodes used for these divisions are rational.

For each positive $n$ take the finite set
$$
 \mathcal P(n)=\{p:\ p\ \text{is a retained inert prime},\ p+1\mid n\}.
$$
At $p\in\mathcal P(n)$ write $i=n/(p+1)$. Moving through the positive $n$ in order visits the nodes for each fixed $p$ in the order $i=1,2,\ldots$. These are the only primes imposing congruences at that step. Restricting throughout to any cofinite set of sufficiently large inert primes gives the corresponding assertions on that set.

## An integral sequence preserving the full Rubin ideal

If $R_n\ne0$, let
$$
 A_n=\prod_{p\in\mathcal P(n)}p^{v_p(R_n)}.
$$
These valuations are nonnegative since $R_n=F_p(g^{ri}-1)$ at each prime in the product. The Newton polynomial $D_{p,<i}(Z)$ at this stage interpolates the already prescribed values at $z_{p,0},\ldots,z_{p,i-1}$; its initial value at $0$ is one. Set
$$
 h_{p,i}=i+v_p(i!).
$$
Select the least positive integer $c_n$ satisfying all the congruences
$$
        c_n A_n/R_n\equiv D_{p,<i}(z_{p,i})\pmod {p^{h_{p,i}}}
             \qquad(p\in\mathcal P(n)),
 \qquad V_n=A_n c_n .                                                \tag{1}
$$
The residue $A_n/R_n$ is a rational $p$-unit. The value on the right is also a unit, as it is one at zero and the other coefficients are integral. Existence and uniqueness in the interval from one to $\prod_{p\in\mathcal P(n)}p^{h_{p,i}}$ follow by the Chinese remainder theorem. An empty product is one. At each indicated prime append the Newton coefficient
$$
 \frac{V_n/R_n-D_{p,<i}(z_{p,i})}
      {\prod_{j=0}^{i-1}(z_{p,i}-z_{p,j})}.
$$
Its denominator has valuation precisely $h_{p,i}$, so it belongs to $\mathbf Q\cap\mathbf Z_p$. If instead $R_n=0$, define $V_n=0$ and append a zero Newton coefficient at each indicated prime. This gives
$$
 V_{ri}=F_p(g^{ri}-1)D_p(z_{p,i}),\qquad
 D_p\in \mathbf Z_p[[Z]]^\times,\quad D_p(0)=1 .                     \tag{2}
$$
Thus the entire original Rubin ideal and the positive Smith count in the preceding source are preserved, and the derivative of $F_p(Y)D_p(Z(Y))$ at zero is exactly $F_p'(0)$. The rational reference denominators disappear from these integer values. Their remaining size is bounded, whenever $V_n\ne0$, by
$$
 \log V_n\le
 \sum_{p\in\mathcal P(n)}\big(v_p(R_n)+i+v_p(i!)\big)\log p .        \tag{3}
$$
The first part of this bound records only the prime parts of the actual angular values at the native primes of that index.

## A positive integral sequence preserving the exact first derivative

There is also an integer normalization without the first term in (3). Allow the addition of a multiple of $Z^2$ to each local series and take Newton nodes starting at $z_{p,1}$. Start the correction with the zero polynomial, and write $L_{p,<i}(Z)$ for the polynomial constructed on the first $i-1$ positive nodes. Define
$$
 e_{p,i}=i+1+2v_p(i)+v_p((i-1)!).
$$
Let $W_n$ be the least positive simultaneous representative of
$$
          W_n\equiv R_n+z_{p,i}^2 L_{p,<i}(z_{p,i})
                   \pmod {p^{e_{p,i}}}
                   \qquad(p\in\mathcal P(n)).                        \tag{4}
$$
Every right hand side is a rational $p$-integer, including at zeros of $R_n$. Append to $L_{p,<i}$ the next Newton term with coefficient
$$
 \frac{(W_n-R_n)/z_{p,i}^2-L_{p,<i}(z_{p,i})}
      {\prod_{j=1}^{i-1}(z_{p,i}-z_{p,j})}.
$$
The $p$-valuation of $z_{p,i}^2$ times the displayed denominator is $e_{p,i}$. Therefore all coefficients are integral at $p$, proving
$$
 W_{ri}=\widetilde F_p(g^{ri}-1),\qquad
 \widetilde F_p(Y)=F_p(Y)+Z(Y)^2 L_p(Z(Y)),\qquad
 L_p\in\mathbf Z_p[[Z]].                                            \tag{5}
$$
In particular $\widetilde F_p(0)=0$, $\widetilde F'_p(0)=F'_p(0)$ and $\widetilde F_p$ is nonconstant since $W_{p+1}>0$. The complete characteristic ideal in (2) depends on using its multiplicative correction.

The construction (4) uses rational inputs, rational arithmetic and finite congruences. It bounds the Archimedean size unconditionally by
$$
             0\le\log W_n\le\sum_{p\in\mathcal P(n)} e_{p,i}\log p,
 \qquad       \sum_{n\le X}\log W_n=O(X^2).                          \tag{6}
$$
Indeed $e_{p,i}\le5i$ and the sum of $i$ up to $\lfloor X/(p+1)\rfloor$ is at most $(X/(p+1))^2$ for $p+1\le X$. Then $\sum_{p}\log(p)/(p+1)^2$ converges. The CRT part of (3) obeys the same mean bound. One can also replace $Z^2$ throughout (4), (5) by any fixed $Z^b$, $b\ge2$, adding $(b-2)(1+v_p(i))$ to $e_{p,i}$. This keeps the first $b-1$ Taylor coefficients at zero and gives the same order of mean height with a $b$-dependent constant.

## Integer returns on the same collection of primes

For either sequence $J=V,W$ set
$$
 H^J_{K,a}=\sum_{i=1}^K(-1)^{i-1}\binom Ki J_{ai}/i .
$$
Its denominator divides $\operatorname{lcm}(1,\ldots,K)$. More precisely, when using several row depths $K_j$ with $K_*=\max K_j$, clear the $a$-th entire column by
$$
       d^J_a=\operatorname{lcm}_{1\le i\le K_*}
                    \operatorname{den}(J_{ai}/i).
$$
For $a=(p+1)b$ we have $v_p(J_{ai})\ge1+v_p(bi)$ by (2) or (5). Consequently $p\nmid d^J_a$ at every native prime of this column. The binomial identity (3) of the preceding source applies to the bounded local series in (2) or (5), with exactly the original limiting derivative. In particular put
$$
 E_p(K,b)=v_p(K!)+\min_{t\ge K+1}
                 \{t(1+v_p b)-v_p(t!)\}.
$$
The usual primary group at $p$ is finite if and only if $v_p H^J_{K,p+1}<E_p(K,1)$ for some $K$. At an infinite primary group every native entry $H^J_{K,(p+1)b}$ has valuation at least $E_p(K,b)$. For these new sequences the proof of the prescribed-row determinant nonvanishing theorem (4) of the preceding source still applies: each local series is bounded, nonconstant and zero at the origin. For $V$, nonconstancy follows by the original signed ideal and (2); for $W$ it also follows directly from positivity and (5).

There is a row marking that separates distinct native columns at the first nonzero order while keeping these same denominators. In rows $j=1,\ldots,m$ and distinct columns $a>0$ use the integer matrix
$$
       M_{j,a}=d^J_a\binom{a-1}{j-1} H^J_{K_j,a}.
$$
At any $p$ each of its native columns is divisible by $p^{\min_j E_p(K_j,a/(p+1))}$ if the usual primary group there is infinite. These exponents add over all native columns in the determinant. To check the unconditional leading matrix, suppose $t\le p$ of the columns $a=(p+1)b$ have distinct residues modulo $p$, each $b$ is a $p$-unit, and $F_p'(0)$ is a unit. Reduction of their first $t$ rows after division by $p$ is the rectangular evaluation restricted to those $t$ rows with entries
$$
 d^J_a\, b\,\frac{(p+1)\log g}{p} F'_p(0)\binom{a-1}{j-1}.
$$
The error in the unscaled binomial return has valuation at least two for $K_j\ge1$. The determinant of the Pascal factor is the Vandermonde in the $a$ divided by $\prod_{j=0}^{t-1}j!$. Hence this leading block has rank $t$. This computation only imposes a unit derivative when claiming the indicated equality of leading ranks. The infinite-primary implication for entire columns has no condition on their residues or on $t$.

With a common $K_j=K$ the marked determinant factors exactly into the Pascal determinant times $\prod_a d^J_a H^J_{K,a}$. For $m$ consecutive columns the Pascal determinant is one. The marking contributes $\log^+\binom{a-1}{j-1}\le a\log 2$ when the binomial coefficient is nonzero. Thus it introduces no powers of theta denominators; in the common-depth case its arithmetic reduces to the actual scalar entries. For example at that depth the precise Archimedean upper available from (6) on each such scalar is
$$
 \log^+ |d^W_a H^W_{K,a}|
 \le \log\operatorname{lcm}(1,\ldots,K)+K\log2+
     \max_{i\le K}\ \sum_{p\in\mathcal P(ai)}e_{p,ai/(p+1)}\log p .
$$
The right side includes the primes that occur first in the higher index $ai$, even when $p+1$ does not divide $a$. Neither this height bound nor positivity of $W_n$ establishes that the original derivatives are nonzero at infinitely many primes.


## 补证：The exact mean interpolation constant and the native-column budget

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-exact-mean-interpolation-budget-and-the-cost-of-an-original-binomial-return.md)。以下保留全部证明正文。

# The exact mean CRT budget and the local cost of an original binomial return

Use the positive integer sequence \(W_n\) and the additive correction preserving the exact original derivative in [the simultaneous integer normalizations](../notes/2026-12-09-simultaneous-integer-normalizations-of-the-original-angular-values-and-their-binomial-returns.md). Let \(\mathcal P\) be its fixed set of retained inert primes. The construction can use any cofinite subset of that set. No new arithmetic values or replacement endpoints occur here.

At \(p\in\mathcal P\), write \(r=p+1\). The modulus used at the positive node \(i\) is exactly
\[
 e_{p,i}=i+1+2v_p(i)+v_p((i-1)!).
\]
At a global index \(n\), it occurs precisely when \(r\mid n\), with \(i=n/r\). Define its full prescribed logarithmic budget by
\[
 B_{\mathcal P}(X)=
 \sum_{n\le X}\ \sum_{\substack{p\in\mathcal P\\p+1\mid n}}
                 e_{p,n/(p+1)}\log p .
\]
This bounds \(\sum_{n\le X}\log W_n\). The budget is defined by the actual interpolation moduli; it need not equal the logarithmic height of the least positive CRT representatives.

## Exact leading constant of the complete budget

One has the unconditional limit
\[
 \boxed{\quad
 \lim_{X\longrightarrow\infty}\frac{B_{\mathcal P}(X)}{X^2}
   =\frac12\sum_{p\in\mathcal P}
          \frac{p\log p}{(p-1)(p+1)^2}.\quad}                       \tag{1}
\]
The series converges. In particular the constant tends to zero if all primes up to a growing bound are removed from \(\mathcal P\). This assertion concerns the complete CRT cost, including the primes that first appear in higher indices of a return.

For a finite exact formula put \(M=\lfloor X/(p+1)\rfloor\). Then the contribution of \(p\), divided by \(\log p\), is
\[
 S_p(M)=\frac{M(M+3)}2+2v_p(M!)
                  +\sum_{k\ge1}\sum_{j=0}^{M-1}
                                  \left\lfloor\frac j{p^k}\right\rfloor .
                                                                    \tag{2}
\]
Each sum over \(k\) is finite. If \(M=q p^k+s\), \(0\le s<p^k\), its inner sum equals
\[
                  p^k q(q-1)/2+qs.
\]
Thus (2) uses only integer valuations and finite floor sums.

To prove these formulas, first sum \(i+1\) and \(2v_p(i)\) for \(1\le i\le M\). Sum Legendre's formula for the remaining factorials. For fixed \(p\),
\[
 v_p(j!)=\frac{j-s_p(j)}{p-1},\qquad
 0\le s_p(j)\le(p-1)(1+\lfloor\log_p(j+1)\rfloor),
\]
where \(s_p\) is the base-\(p\) digit sum. Consequently
\[
 S_p(M)=\frac{p}{2(p-1)}M^2+O_p(M\log(M+2)).
\]
For every retained prime, the elementary bound \(e_{p,i}\le5i\) gives
\[
 0\le S_p(\lfloor X/(p+1)\rfloor)/X^2
                           \le 5/(p+1)^2
\]
when \(M\ge1\), and the expression is zero otherwise. The summable majorant \(5\log p/(p+1)^2\) allows dominated convergence over the primes. This proves (1), including interchange of the limit and the entire prime sum.

## The precise return threshold has a different local slope

The same integer sequence has the original binomial returns
\[
 H^W_{K,rb}=\sum_{i=1}^K(-1)^{i-1}\binom Ki\,\frac{W_{rbi}}i .
\]
For \(t=v_p(b)\), the known error threshold for its convergence to the original derivative is
\[
 E_p(K,b)=v_p(K!)+
       \min_{j\ge K+1}\big((t+1)j-v_p(j!)\big).                     \tag{3}
\]
The minimum exists because its argument tends to infinity. For all \(K\ge1\),
\[
 (t+1)K+t-\lfloor\log_p K\rfloor
       \ \le E_p(K,b)\ \le
                (t+1)(K+1)-v_p(K+1).                              \tag{4}
\]
In particular \(E_p(K,b)=(t+1)K+O_{p,b}(\log(K+2))\).

For the upper bound in (4), choose \(j=K+1\) in (3). For the lower bound, Legendre's formula gives
\[
 \begin{split}
 v_p(K!)+(t+1)j-v_p(j!)
   &=\frac{K-s_p(K)}{p-1}
       +\left(t+\frac{p-2}{p-1}\right)j
       +\frac{s_p(j)}{p-1}\\
   &\ge(t+1)K+t+\frac{p-2-s_p(K)}{p-1}.
 \end{split}
\]
The digit-sum bound and integrality imply the lower inequality in (4).

This also gives a finite interval on which to determine (3) exactly, without a minimum over an unspecified tail. In the case \(b=1\), any minimizing index satisfies
\[
 K+1\le j\le
 K+\left\lfloor\frac{s_p(K)+p-1}{p-2}\right\rfloor .                 \tag{5}
\]
Indeed (4) gives an available value at most \(K+1\), whereas the first line above is at least
\(K+(p-2)(j-K)/(p-1)-s_p(K)/(p-1)\).
Every larger \(j\) is strictly worse. The interval in (5) always contains \(K+1\).

For the column \(a=r\), the interpolation budget at its last sampled index \(n=rK\) is \(e_{p,K}\). Its difference from the return threshold has the exact lower bound
\[
 e_{p,K}-E_p(K,1)\ \ge
       v_p((K-1)!)+2v_p(K)+v_p(K+1).                               \tag{6}
\]
This follows directly from the upper bound in (4). In particular,
\[
 \frac{e_{p,K}}K\longrightarrow\frac p{p-1},
       \qquad \frac{E_p(K,1)}K\longrightarrow1 .
\]
More generally, at the last index of the column \(a=rb\),
\[
 \frac{e_{p,bK}}K\longrightarrow\frac{bp}{p-1},
       \qquad \frac{E_p(K,b)}K\longrightarrow1+v_p(b).              \tag{7}
\]
The first limit is strictly larger than the second. If \(t=0\), use \(b\ge1\). If \(t\ge1\), use \(b\ge p^t\) and \(p^t\ge t+1\), with strictness after multiplication by \(p/(p-1)\).

Equations (6) and (7) compare two proved allowances in precisely the original column. They are not lower bounds for the actual integer \(W_{rbK}\), the actual return, or a determinant. CRT representatives can be much smaller than their modulus; there can also be substantial cancellation in the binomial sum. The conclusion is that the displayed general CRT upper bound, by itself, already pays more at the last native index than the guaranteed bad-primary divisibility of that single return. Counting the latter as a free surplus is therefore unjustified.

## Why the factorial in the interpolation modulus is present

The rational Cayley nodes used in the normalization are
\[
 z_{p,i}=\frac{g^{ri}-1}{\delta(g^{ri}+1)},\qquad
 g=\frac{1+p\delta}{1-p\delta},\quad\delta^2=-3 .
\]
Their exact distances are \(v_p(z_{p,i}-z_{p,j})=1+v_p(i-j)\). The additive correction is \(Z^2L_p(Z)\), and its monic Newton basis starts at \(z_{p,1}\). To extend the interpolation from \(i-1\) nodes to node \(i\), the divisor is
\[
 z_{p,i}^2\prod_{j=1}^{i-1}(z_{p,i}-z_{p,j}).
\]
Its valuation is exactly
\[
 2(1+v_p(i))+(i-1)+v_p((i-1)!)=e_{p,i}.                            \tag{8}
\]
A discrepancy has an integral new Newton coefficient if and only if it is divisible by this divisor in \(\mathbf Q_p\). Thus the factorial term in this ordered monic interpolation is an exact integrality requirement, not an estimate that can be dropped. Other constructions may impose different constraints, but replacing (8) by \(p^{i+1}\) in this construction would leave some coefficients nonintegral.

The original derivative is still present exactly in every return, and the previously proved common rational determinant nonvanishing remains available. A successful comparison can use actual small CRT representatives, cancellation, stronger correlations between different native columns, or a different construction with its own paid costs. Formula (1) supplies a sharp complete mean budget for such a comparison. It does not establish nonvanishing at infinitely many study primes.


## 补证：A uniform anchor at 89 and genuine divided-binomial constraints

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md)。以下保留全部证明正文。

# A uniform nonzero return on every column divisible by ninety and an integer growth bound

Let $H_{K,a}$ be the fixed rational binomial matrix of [the original spherical section](../notes/2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md). The single verified prime $89$ gives an integer $K_0$ such that
$$
                   H_{K,90b}\ne0\qquad(K\ge K_0,\ b\ge1).           \tag{1}
$$
The same $K_0$ works for both [integer normalizations](../notes/2026-12-09-simultaneous-integer-normalizations-of-the-original-angular-values-and-their-binomial-returns.md) and their variant divisible by the index below. For each integer normalization in this assertion the chosen set of primes must include $89$. Its CRT height budget therefore retains the $89$ term even when other small primes are omitted. In particular the same-depth Pascal determinants on any distinct columns divisible by $90$ are nonzero once $K\ge K_0$.

## The characteristic-zero calibration at 89

The actual finite calculation gives $\Sha(E_{225}/\mathbf Q)[89^\infty]=0$; see [the two conductor-90 traces and the original noncentral bound](../notes/2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md). To apply this precise prime, we check the comparisons in characteristic zero.

The signed complex in [the supersingular mixed-regulator proof, (S1)–(S3)](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md) applies to inert $p>5$ with the one-dimensional CM coefficients. The $-3$ twist is rationally 3-isogenous to the curve, so the finite-primary input gives the two-dimensional usual fiber over $K_{89}$. Its strict Mordell–Weil line has perfect cross-height with the complementary quotient, by the local mixed-height theorem there. The first signed Bockstein is nondegenerate. The elementary divisor argument gives $\operatorname{ord}_0\mathscr L_{225}=2$. For the physical rank-zero reference $\mathscr L_{5625}(0)\ne0$ by its nonzero central specialization. Only this characteristic-zero assertion about the latter value is needed.

On $E_1$ take the real degree-360 sections $C(2z),s_R=a_{5625}(2z)$ in the spherical comparison and $B(2z)$ in the fixed rational matrix. The integral coordinates $D_C,D_B$ for the first and third use the common rigidified symmetric line. The formal argument for these coordinates at $89$ uses good reduction, $89\nmid2\cdot360$, and the primitive half-Weil stabilizer on a nonzero point of $E_1[89]$. More explicitly $s=t^{90}$ has valuation $1/88$ at this point and the stabilizer multiplier for a primitive norm-one generator is a primitive $89$th root by the nonzero norm and the polarization degree $360$. Thus the coefficient of $s$ in the multiplier minus one is a unit, and the successive $(T-1)$ powers give the integral cyclic frame exactly as in [the finite-flat spectrum, (1) and (4)](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md). The formal unit frame for $B(2z)$ has center one. In the Taylor comparison the angular Gaussian unit is also nonzero, by $89\nmid360\binom{44}{29}$ and the equal-degree Newton formula. Hence $D_B(0)=90$ is a unit. The physical $s_R$ can be treated over the fraction field of the coefficients. Indeed it is a fixed algebraic section in the same line; after a constant scaling it is integral at the smooth origin, and its original rigidified center is one. Its tame-sum coordinate satisfies $D_R(0)=90$.

The all-character proof of [the original wild toric square, (5)–(9)](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md) now gives, after clearing the two reference factors,
$$
           \mathscr L_{225}\,D_R^2
                = c\,U(Y)\,\mathscr L_{5625}\,D_C^2,                 \tag{2}
$$
up to the same Artin inversion. Here $c$ is a fixed nonzero scalar and $U\in\mathcal O[[Y]]^\times$. To see why the finite exclusions for a *unit* period comparison introduce no further exclusion in (2), the support at $2,3,5$ and its old vectors are unchanged at $89$, the primitive Euler factor at the ramified character of conductor $89^{2m}$ is one, and the local sextic identification uses a cube root of $5$ in $\mathbf Q_{89}$ since $(3,88)=1$. Thus the signed local generators and their Coates–Wiles evaluations agree under transport up to a single Iwasawa unit. The fixed old Gram factors and relative Betti scales occur in $c$ with their actual nonzero values. The rank-one functional on the selected norm orbit contributes the *same* nonzero multiplier in the two theta sections. It cancels after cross multiplication. Character evaluations where the reference vanishes can be omitted: a nonzero bounded-fraction series has only finitely many such zeros. The bounded-fraction identity follows from the other infinitely many primitive evaluations by Weierstrass preparation after clearing a fixed scalar. The fixed split-seven cutoff used in returning to the original line has nonzero augmentation $1-\beta_7$ since $|\beta_7|_\infty=7^{-1/2}$. This verifies the use of the actual spherical return even if one keeps nonunit scalar normalizations at this prime.

It follows from (2) that $D_C$ has characteristic-zero order one. The actual rational quotient $F_{89}=D_C/D_B$ has
$$
                       c_{89}=v_{89}F'_{89}(0)<\infty .
$$
It is integral, but the argument does not set $c_{89}=0$.

For $b>0$ write $t=v_{89}(b)$. The main term in the binomial return has valuation $1+t+c_{89}$, and the error has valuation at least $E_{89}(K,b)$. Legendre's digit-sum formula with $v_p(j!)\le(j-1)/(p-1)$ for $j\ge1$ gives
$$
 E_p(K,b)\ge (K+1)(1+t)-s_p(K)/(p-1)
             \ge K(1+t)+t-\lfloor\log_p K\rfloor .
$$
Here $s_p(K)$ is the base-$p$ digit sum and the second inequality uses at most $1+\lfloor\log_p K\rfloor$ digits. Choose $K_0$ so $K-\lfloor\log_{89} K\rfloor>1+c_{89}$ for all $K\ge K_0$. This works for every $b$ simultaneously, and yields the sharper equality $v_{89}H_{K,90b}=1+t+c_{89}$. The two integral corrections have the same first derivative, so their returns obey exactly the same equality.

## Removing the remaining integer-index denominators

The least-representative constructions of the integer-normalization proof can be made divisible by the index globally. For its additive correction replace $W_n$ by $nT_n$, where $T_n$ is a positive integer. For $p+1\mid n$ put $i=n/(p+1)$. Its congruence (4) for $T_n$ has modulus $p^{e_{p,i}-v_p(i)}$: the whole right side before division by $n$ has valuation at least $v_p(i)$ since $R_n=F_p(g^{ri}-1)$ and $v_p(z_i)=1+v_p(i)$. The new Newton coefficient is integral by the same calculation after multiplying back by $n$. Thus $W_n=nT_n$ retains the exact derivative at every indicated prime and increases the earlier upper bound for $\log W_n$ by at most $\log n$. For its multiplicative version take
$$
 A'_n=\prod_{p\in\mathcal P(n)}p^{v_p(R_n)-v_p(n)}
$$
at nonzero $R_n$, and put $V_n=n A'_n c_n$. In its congruence (1) replace $A_n/R_n$ by $nA'_n/R_n$, a unit at each indicated prime. Zeros are treated by the original zero rule. The new $V_n$ keeps the complete local ideal and exact derivative, and $V_n/n$ is an integer as well.

Write $J_n=nT_n$ for either of these versions. Define the actual integer
$$
 B_{K,a}=\frac{H^J_{K,a}}a=
          \sum_{i=1}^K (-1)^{i-1}\binom Ki T_{ai}.
$$
Let $a$ be any positive multiple of $90$ and let $\mathcal Q$ be any set of retained inert primes $p$ such that $p+1\mid a$ and $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is infinite. Then
$$
     \limsup_{i\to\infty}|T_{ai}|^{1/i}
              \ \ge\ \prod_{p\in\mathcal Q}p^{1+v_p(a/(p+1))}-1 .    \tag{3}
$$
Indeed $B_{K,a}$ is nonzero for all $K\ge K_0$ by (1). At each $p\in\mathcal Q$ its valuation is bounded below by $E_p(K,a/(p+1))-v_p(a)$. The quotient of this last bound by $K$ has limit $1+v_p(a/(p+1))$, by the defining minimum and Legendre's formula, using $j=K+1$ for the upper estimate. Consequently $\liminf_K |B_{K,a}|^{1/K}$ is at least the product in (3). If $\rho$ is the limsup on the left of (3) and is finite, then for any positive $q>\rho$ one has $|T_{ai}|\le C_q q^i$. The binomial theorem bounds $\limsup_K |B_{K,a}|^{1/K}$ by $1+q$. Letting $q$ decrease to $\rho$ gives the result. There is a stronger unconditional lower bound for the same limsup. Put $W_i^*=J_{ai}$ for $i\ge0$ with $W_0^*=0$. For every native prime $p$ the binomial forward difference at zero satisfies
$
 \Delta^K W_0^*=\sum_{i=0}^K(-1)^{K-i}\binom Ki W_i^*
       \in p^{K(1+v_p(a/(p+1)))}\mathbf Z_p .
$
Indeed expand the bounded coordinate of $J$ in powers of $Y$. Each individual monomial evaluated at $Y=g^{ai}-1$ is a finite integer linear combination of $g^{aij}$ for $j\ge0$. Its $K$-th difference has factors $(g^{aj}-1)^K$, giving the asserted bound. Truncation in $Y$ converges at every one of the finitely many sample points. The differences are nonzero at arbitrarily large orders. Otherwise binomial inversion makes $W_i^*$ a polynomial in $i$. In the weight coordinate this would make the nonconstant bounded Iwasawa series a polynomial in $\log(1+Y)$, contradicting the Gauss-norm argument in the fixed-matrix source. Applying the same Archimedean binomial bound on this infinite subsequence and noting $W_i^*=aiT_{ai}$ proves
$
 \limsup_i |T_{ai}|^{1/i}\ge
       \prod_{\substack{p\ \mathrm{retained\ inert}\\p+1\mid a}}
                             p^{1+v_p(a/(p+1))}-1.                    \tag{4}
$
The unweighted differences in (4) give the growth obstruction already without any assumption on the usual primary group. The arithmetic that distinguishes the original derivative is the valuation of the *divided*, signed binomial sums $B_{K,a}$ themselves for all sufficiently large $K$. The Archimedean growth rate by itself does not make that distinction.


## 补证：Infinite support and infinite Hankel rank for the original rational ratios

完整补证原稿见 [来源笔记](../notes/2026-12-10-infinite-hankel-rank-on-every-native-column-of-the-original-rational-theta-ratios.md)。以下保留全部证明正文。

# Infinite Hankel rank on every native column of the original rational theta ratios

Use the fixed functions on $E_1:y^2=x^3+1$ from [the original matrix of binomial returns](../notes/2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md). Write $\Lambda=\Omega\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$, $V=\operatorname{area}(\mathbf C/\Lambda)$, and use the additive uniformization $dx/(2y)=dz$. For $w=x^{-1/2}=z+O(z^7)$ and $L=\sigma(z)/w$, these functions are
$$
 C(z)=-27P(w^6)L^{90}/64,\qquad B(z)=L^{90}=(x\sigma^2)^{45}.
$$
Here $P$ is the fixed polynomial of the marked $225$ section in the linked calculation. Both functions are holomorphic sections of the same symmetric line of degree $d=90$ with its fixed sigma trivialization. Both are invariant under $\mu_6$. We use $B(0)=1$, $C(0)=0$, and the nonzero degree-six coefficient of $C$. Put $R_0=0$, $R_n=C^{(n)}(0)/B^{(n)}(0)$ whenever the denominator is nonzero.

Fix a native inert prime $p$ for which the full comparison holds, and a positive $a$ divisible by $p+1$. The true normalized integral graph coordinate $F_p=D_C/D_B\in\mathcal O_{K,p}[[Y]]$ has $F_p(0)=0$ and
$$
                     R_{ai}=F_p(g^{ai}-1)\qquad(i\ge0).                 \tag{1}
$$
The denominators on this progression are all nonzero. Here $g=(1+p\sqrt{-3})/(1-p\sqrt{-3})$, and $D_C,D_B$ are actual sums over the tame units. The link above proves (1) with the original $2,3,5,7$ data. In particular the assertion applies for every multiple of $90$ by [the separate comparison at $89$](../notes/2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md).

We prove that the ordinary generating function $\sum_{i\ge0}R_{ai}X^i$ is **nonrational** over $\mathbf C$. Its Hankel matrix has infinite rank over $\mathbf Q$, even after deleting any finite initial interval. The measure of the original normalized graph coordinate has infinite support. We also give a finite-layer support bound using minors of this same rational Hankel matrix.

## A rational recurrence would be a finite exponential measure

Let $\mu$ be the bounded $\mathcal O_{K,p}$-valued measure on $\mathbf Z_p$ whose Amice transform is $F_p$, and let $y(x)=g^{ax}$. Then $R_{ai}=\int y(x)^i\,d\mu(x)$. A rational generating function would give a nonzero polynomial $P_0\in\mathbf Q[T]$ with
$$
          \int P_0(y)y^i\,d\mu=0\qquad(i\ge i_0)
$$
for some $i_0$. Indeed finite rank over $\mathbf C$ and over $\mathbf Q$ agree on a rational matrix, and a recurrence valid on a tail suffices.

Polynomials in $y$ over $K_p$ are uniformly dense in the $K_p$-valued continuous functions on $\mathbf Z_p$. The function $x=\log y/(a\log g)$ is a uniform limit of such polynomials since $|y-1|_p\le|g^a-1|_p<1$. Approximate the Mahler polynomials in $x$ by these polynomials and then use Mahler approximation. Hence $P_0(y)y^{i_0}\mu=0$. The map $y$ is injective and takes values in units. On a compact open set disjoint from the zero locus of $P_0(y)$ we can divide a continuous function by $P_0(y)y^{i_0}$. Thus $\mu$ is supported on finitely many points. In fact it is a sum of point masses: a continuous function vanishing at each of the finitely many points is uniformly arbitrarily small on sufficiently small neighborhoods there.

Consequently $R_{ai}=\sum_j c_j\lambda_j^i$ for all $i\ge0$, with distinct nonzero algebraic numbers $\lambda_j$ since $P_0(\lambda_j)=0$. The coefficients $c_j$ are algebraic by the square Vandermonde system on the first moments. Embed the resulting number field in $\mathbf C$ and choose $\beta_j$ with $\beta_j^a=\lambda_j$. Termwise Taylor comparison gives an identity of entire functions
$$
 \sum_{\zeta^a=1} C(\zeta z)
       =\sum_j c_j\sum_{\zeta^a=1}B(\zeta\beta_j z).                  \tag{2}
$$
The term of degree zero agrees by (1). This identity keeps the entire sections and all their rotated arguments.

## Separating the scales and the commensurability classes

For either of the two sections $S$, and for $\Gamma=\beta^{-1}\Lambda$, the function
$$
              e^{-\pi d|\beta|^2|z|^2/(2V)}S(\beta z)
$$
is bounded and its absolute value is $\Gamma$-periodic. The zero weight-two correction on the hexagonal lattice gives the quasi-period $\pi\bar\lambda/V$ for $\lambda\in\Lambda$. The sign multiplier of sigma disappears in its ninetieth power. The normalized function is therefore fixed under magnetic translations $T_h$ for $h\in\Gamma$ at curvature $d|\beta|^2/V$. Explicitly, at fixed $s=|\beta|$ one can take
$$
 (T_h f)(z)=\exp\{-i\pi d s^2\operatorname{Im}(\bar h z)/V\}f(z+h).
$$
The alternating commutator is the exponential of $2\pi i d s^2\operatorname{Im}(\bar h k)/V$ up to inversion. Only its kernel will matter.

Use a common translation-invariant positive mean on these bounded functions, for example an ultralimit of the disc averages. Its mean-square seminorm makes the magnetic translations unitary after quotient and completion. If $\Gamma'$ is another lattice of the same covolume, incommensurate with $\Gamma$, its elements $h$ induce infinitely many distinct commutator characters on $\Gamma$. Otherwise a finite-index subgroup of $\Gamma'$ lies in the symplectic dual of $\Gamma$, which is $(1/d)\Gamma$ at this curvature. If $v$ is fixed by $\Gamma$, then $T_hv$ for representatives of those characters belong to mutually orthogonal eigenspaces. If $w$ is fixed by $\Gamma'$, all $|\langle T_hv,w\rangle|$ are equal. Bessel's inequality gives $\langle v,w\rangle=0$.

Multiply (2), after moving both sides to the left, by the Gaussian at its largest scale. All smaller-scale terms tend to zero at infinity. Thus the mean-square sum of all largest-scale terms is zero. The preceding orthogonality separates their commensurability classes. Within a class take a common finite-index sublattice. The absolute value squared of its sum is periodic there, so its mean equals the normalized integral over a period parallelogram. Zero norm forces its entire sum to vanish identically. Discard these identically vanishing terms and repeat for each scale. At scale one use the class of $\Lambda$. A complex scalar $\alpha$ satisfies $\alpha^{-1}\Lambda\sim\Lambda$ (commensurability) precisely when $\alpha\in K^\times$. The $a$-th roots of unity in $K$ are exactly $\mu_6$, since $6\mid p+1\mid a$. The left side in this class is $6C(z)$. We have obtained an identity
$$
             6 C(z)=\sum_{\alpha} b_\alpha B(\alpha z),
                  \qquad \alpha\in K^\times,\quad N\alpha=1.          \tag{3}
$$
Combine the terms in each $\mu_6$-orbit. The remaining set of arguments is finite.

## The split-prime translation lines for an actual norm-one rotation

Only split rational primes can occur in the divisor of $(\alpha)$ for $N\alpha=1$. Each such prime $\ell$ is prime to $90$. Choose $N$ supported on these primes so that $N\Lambda$ lies in every lattice $\alpha^{-1}\Lambda$ and in $\Lambda$. View all the terms of (3) on the common curve with lattice $N\Lambda$, in the degree-$dN^2$ theta line. Their Gaussian curvature is the same, and all use the trivial lattice semicharacter. The finite translations act on its sections via the theta group. We describe explicitly the portion at each $\ell\mid N$.

Write $\ell=\mathfrak l\bar{\mathfrak l}$ and $m=v_\ell N$. At this prime, the translation module of the common theta line is the symplectic group of coordinates
$$
        (\ell^{-m}\Lambda_\ell)/(\ell^m\Lambda_\ell)
                  \simeq(\mathbf Z/\ell^{2m})^2,
$$
with the two axes from the split decomposition $\Lambda_\ell\simeq\mathbf Z_\ell^2$. The symplectic pairing between the axes has a unit coefficient in these integral coordinates. Put $k=v_{\mathfrak l}\alpha$, so $v_{\bar{\mathfrak l}}\alpha=-k$ and $|k|\le m$. The image of $\alpha^{-1}\Lambda_\ell$ has coordinate subgroups $\ell^{m-k}\mathbf Z/\ell^{2m}$ and $\ell^{m+k}\mathbf Z/\ell^{2m}$. This is an isotropic subgroup of order $\ell^{2m}$.

The translation lifts on this subgroup are the symmetric lifts. Indeed on the actual lattice $\alpha^{-1}\Lambda$ the section $B(\alpha z)$ is fixed by the magnetic translations above. Their product has no sign there since the degree is even; lifts from $N\Lambda$ act trivially, so this gives a splitting of the subgroup in the common theta group. The involution $z\mapsto-z$ takes $T_h$ to $T_{-h}$ and preserves this splitting. Two symmetric splittings of an odd-order isotropic subgroup coincide: their quotient character has equal values at $h,-h$, and hence has order dividing two. This identifies the lifts on the $\ell$-primary subgroup with the usual symmetric Weyl lifts in the common finite translation representation. The same argument applies to $C$ with $\alpha=1$.

For completeness, in the representation with the given faithful central character one coordinate translates functions on $\mathbf Z/\ell^{2m}$ and the other multiplies by its additive characters. This model with an arbitrary multiplicity space follows by diagonalizing the modulation subgroup: all its character spaces are translates of the zero character space by the translation subgroup, simply and transitively. The two isotropic subgroups just displayed force support in $\ell^{m-k}\mathbf Z/\ell^{2m}$ and invariance under all translations within it. Hence the local line of invariants is generated, in this common frame, by
$$
                      {\bf1}_{\ell^{m-k}\mathbf Z/\ell^{2m}}.         \tag{4}
$$
The indicators for different $k$ are linearly independent by evaluating on successive valuation shells. Distinct primary translation groups commute, so their tensor products for different tuples of $k$ are also linearly independent, with arbitrary vectors in the multiplicity space at the remaining primes. The section $C$ belongs to the tuple $k=0$ at every $\ell\mid N$. Projecting (3) onto that summand leaves only rotations with divisor zero on $K$. Such a rotation is a global unit, hence belongs to $\mu_6$ and gives back $B$ itself. If $N=1$, this conclusion holds directly. Thus (3) would make $C$ a scalar multiple of $B$, contradicting their known values and the nonvanishing of $C$.

This excludes the initial rational recurrence. It also excludes a finite support for $\mu$, since finite support would give finite Hankel rank over $K_p$, and the matrix has rational entries.

## A bound for the number of nonzero masses at a finite level

For a given $m\ge1$ choose any nonzero rational $(m+1)$-rowed minor $D$ of the matrix $(R_{a(i+j)})_{i,j\ge0}$. Such a minor always exists by the proof. All its entries are $p$-integral by (1). Write $v_p(p)=1$. At level $p^t$ take the actual masses $\mu(c+p^t\mathbf Z_p)$ of the normalized graph coordinate and the least nonnegative representatives $c$. For every $n\ge0$,
$$
 R_{an}\equiv\sum_{c\bmod p^t}\mu(c+p^t\mathbf Z_p)\,g^{acn}
                      \pmod {p^{\,t+1+v_p(a)}}.
$$
Indeed $v_p(g^{an(x-c)}-1)\ge t+1+v_p(a)$ on each class, and $\mu$ is bounded integrally. If $t+1+v_p(a)>v_p(D)$, the approximating minor is nonzero modulo $p^{v_p(D)+1}$. Its full matrix is a sum of rank-one matrices with exactly the displayed masses as their weights. Thus more than $m$ distinct classes have mass nonzero modulo $p^{v_p(D)+1}$. This is a lower bound on support at each sufficiently deep level of this particular coordinate. The order of its derivative at the trivial character requires information on the signed first moment of these classes, in addition to their number.

## 补证：Consecutive nonzero original minors with polynomial weights

完整补证原稿见 [来源笔记](../notes/2026-12-10-consecutive-nonzero-minors-and-polynomially-weighted-shifts-of-the-original-cm-ratios.md)。以下保留全部证明正文。

# Consecutive nonzero minors and polynomially weighted shifts of the original CM ratios

Use the functions $C,B$ on $E_1$, the rational numbers $R_n=C^{(n)}(0)/B^{(n)}(0)$, and the complete integral angular coordinate $F_p=D_C/D_B$ of [the infinite-rank theorem for the original rational ratios](../notes/2026-12-10-infinite-hankel-rank-on-every-native-column-of-the-original-rational-theta-ratios.md). Fix an admitted inert $p$ and a positive multiple $a$ of $p+1$. Thus $R_{an}=F_p(g^{an}-1)$ for every $n\ge0$, including $R_0=0$. Every multiple of $90$ qualifies using $p=89$.

Fix a positive stride $h$, a positive size $m$, and pairwise distinct pairs $(s_j,k_j)$ of nonnegative integers for $1\le j\le m$. For all sufficiently large integers $n$,
$$
 \det\left((n+ih)^{k_j}R_{a(n+ih+s_j)}\right)_{
               0\le i<m,\ 1\le j\le m}\ne0.                           \tag{1}
$$
Use $x^0=1$ also when $x=0$. In particular with $h=1$, $s_j=j-1$ and $k_j=0$, every sufficiently far translate of the consecutive size-$m$ Hankel minor is nonzero. The same $n$ can serve any prescribed finite collection of shapes. We also prove that the ordinary generating function of the $R_{an}$ satisfies no nonzero linear differential equation with polynomial coefficients over $\mathbf C$.

## A compact measure tested by a polynomial differential operator

Let $L=K_p$ and let $\nu$ be the pushforward under $x\mapsto y=g^{ax}$ of the bounded measure of $F_p$ on $\mathbf Z_p$. Its moments are $R_{an}=\int y^n\,d\nu$. Its compact support, contained in $Y=g^{a\mathbf Z_p}\subset L^\times$, is infinite by the linked theorem. We show that there are no $P_j\in L[T]$, not all zero, and no $N$ such that
$$
               \sum_{j=0}^s P_j(n) R_{a(n+j)}=0\qquad(n\ge N).         \tag{2}
$$
Put $\theta=y\,d/dy$, $\nu_1=y^N\nu$, and
$$
                    \mathcal D=\sum_{j=0}^s y^j P_j(N+\theta).
$$
Equation (2) says $\int\mathcal D f\,d\nu_1=0$ for every polynomial $f(y)$. If $e=\max\deg P_j$, the coefficient of $(d/dy)^e$ in $\mathcal D$ is $y^e\sum_j [T^e]P_j(T)y^j$, a nonzero polynomial.

At each point $y_0$ where this coefficient is nonzero, there is an analytic solution of $\mathcal D f=1$ on some open disc about $y_0$. Divide by the leading coefficient and include a constant coordinate to obtain $u'=A(y)u$ with analytic matrix near $y_0$. After shrinking and rescaling the disc the coefficients of $A$ are integral. For the formal solution the coefficients multiplied by $n!$ are integral for integral initial data: in the recursion for the coefficient in degree $n+1$ each multiplier $n!/j!$ is integral. The resulting Taylor series has positive convergence radius. For order zero simply invert the nonzero coefficient locally.

Polynomials in $y$ are uniformly dense on $Y$. Indeed the inverse coordinate $x=\log y/(a\log g)$ is a uniform limit of polynomials there, and the Mahler polynomials in $x$ approximate all continuous functions. For a compact open ball $D\subset Y$ (the intersection with a sufficiently small closed ambient disc), choose a polynomial $b$ uniformly within $|p|$ of its indicator. Then $b^{p^t}$ tends uniformly to $\mathbf1_D$. All its positive derivatives through order $e$ tend uniformly to zero on $Y$: every term contains a factor $(p^t)_u$ for $1\le u\le e$, times $b^{p^t-u}$ and products of the bounded derivatives of $b$. Here $(p^t)_u$ is the falling factorial and $\|b\|_Y\le1$.

Take $D$ inside the convergence disc of the analytic solution, shrinking so its Taylor truncations and their derivatives through order $e$ converge uniformly on $D$. For each fixed truncation $f_M$, taking $t$ sufficiently large approximates $\mathbf1_D f_M$ with all these derivatives by $b^{p^t} f_M$. Outside $D$ all targeted jets are zero. Boundedness of the measure and of the operator coefficients therefore gives
$$
                    0=\int_D\mathcal D f\,d\nu_1=\nu_1(D).
$$
This works for every sufficiently small ball at every regular point, and on its subballs. Additivity makes the measure zero off the finite zero set of the leading coefficient. Since $y^N$ is invertible on $Y$, that would force $\nu$ to have finite support. This contradiction proves the assertion over $L$.

It also excludes (2) with complex coefficients. For fixed degree and order, the equations for their unknown coefficients form a matrix with rational entries and finitely many columns. Its rank over any characteristic-zero extension of $\mathbf Q$ is its rational rank, even with infinitely many rows. A polynomial differential equation for $\sum_{n\ge0}R_{an}X^n$ would give such a recurrence by coefficient comparison, with nonzero recurrence polynomials: monomials $X^i(d/dX)^j$ give falling-factorial polynomials of distinct degrees for any fixed index shift. This proves non-D-finiteness and in particular transcendence of the ordinary generating function over $\mathbf C(X)$.

## The consecutive rows

Set $f_s(x)=F_p(\exp(a\log(g)(x+s))-1)$. These functions belong to the Tate algebra $L\langle x\rangle$ on the closed unit disc: the argument of $F_p$ has norm at most $|p|$ and the exponential converges on a strictly larger disc. The functions $x^{k_j}f_{s_j}(x)$ are linearly independent over $L$ by (2).

Let $\tau u(x)=u(x+h)$ on the field of fractions of the Tate algebra. Its fixed field is $L$. Indeed near an ordinary point $x_0\in\mathbf Z_p$ the values of a fixed meromorphic function at $x_0+p^j h$ equal its value at $x_0$, and these points converge to $x_0$. Analytic uniqueness applied to the numerator after subtracting the value makes the function constant.

For functions $v_1,\ldots,v_m$ in a difference field with automorphism $\tau$, the determinant $(\tau^i v_j)_{0\le i<m}$ is nonzero if the $v_j$ are independent over the fixed field. Divide the functions by $v_1$ and take row differences from the bottom up. After removal of the constant first column, the smaller determinant has columns formed by successive shifts of $\tau(v_j/v_1)-v_j/v_1$ for $j>1$. A constant-field dependence there would yield a fixed combination of the $v_j/v_1$ and hence a dependence among the original functions. This proves the claim by induction.

The determinant in (1), as a function of $n=x$, is consequently a nonzero element of $L\langle x\rangle$. It has only finitely many zeros on $\mathbf Z_p$, and the result follows. No bound uniform in the shape or in $a$ is used. The unmodified rational ratios give the same minors at each completion in which they are used. These results do not yet estimate the first angular moment at the trivial character.

## 补证：An effective linear window and exact 89 Smith exponents for the original ratios

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md)。以下保留全部证明正文。

# A linear window and an exact anti-diagonal valuation for the original divided angular moments

Let $R_d=C^{(d)}(0)/B^{(d)}(0)$ be the [fixed rational theta ratios](../notes/2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md) for the curve with coefficient $225$. At $p_*=89$ let $F=D_C/D_B$ be the integral graph coordinate, $u=\log_{89}g$ for the marked generator, and $c=v_{89}(F'(0))$. The [comparison at 89](../notes/2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md) with the certified usual Tate–Shafarevich group at this prime gives $c<\infty$, and $v_{89}(u)=1$. We do not require $c=0$.

For every $m\ge1$ choose any positive integers $a_0,\ldots,a_{m-1}$ divisible by $90$, including repeated values. Write $t_j=1+v_{89}(a_j)$ and choose an integer $\ell\ge1$ such that
$$
 89^\ell\ge m,\qquad \ell>c-\min_j t_j .
$$
Put $n=89^\ell-m+1$, and form the single rational matrix
$$
                 V_{ij}=\frac{R_{a_j(n+i+j)}}{(n+i+j)^2},
                   \qquad 0\le i,j<m.                                \tag{1}
$$
The columns have the following simultaneous lattice statement:
$$
          V\,\operatorname{diag}_j(89^{\,\ell-t_j-c})
                             \in\mathrm{GL}_m(\mathbf Z_{89}),\qquad
          v_{89}(\det V)=\sum_j(t_j+c-\ell).                         \tag{2}
$$
Indeed the normalized matrix reduces to an invertible anti-diagonal. Thus its Smith exponents, allowing negative exponents, are the integers $t_j+c-\ell$ in increasing order. One can take $\ell=\max(1,c,\lceil\log_{89}m\rceil)$ independent of the columns. With this choice the entries use $1\le n+i+j\le \max(89^{\max(1,c)},89m)+m$. Along $m=89^\ell$ beyond the fixed threshold, $n=1$ at every size.

For the proof expand $F(e^X-1)=\sum_{d\ge1}\eta_d X^d/d!$. Integrality of $F$ and the Stirling expansion give $\eta_d\in\mathcal O_{K,89}$, with $\eta_1=F'(0)$. For $s\in\mathbf Z_{89}$ the terms with $d\ge2$ in $F(e^{a_jus}-1)/s^2$ define an analytic function $H_j(s)$ of valuation at least $2t_j$. This uses $(d-2)t_j\ge v_{89}(d!)$ and convergence. Consequently, at positive integers $s$ the fixed ratio satisfies
$$
                   R_{a_js}/s^2=\frac{a_ju F'(0)}s+H_j(s).           \tag{3}
$$
When $i+j=m-1$ we have $s=89^\ell$, and the first term has valuation $t_j+c-\ell<2t_j$. Every other $s$ differs from $89^\ell$ by a nonzero integer of absolute value at most $m-1<89^\ell$. Its $89$-valuation is less than $\ell$. This proves (2). For a fixed effective way to determine $c$, inspect the actual rational ratios $R_{90\cdot89^d}$ until $v_{89}(R_{90\cdot89^d})<2(1+d)$. Equation (3) and $c<\infty$ guarantee termination, and then $c=v_{89}(R_{90\cdot89^d})-1-d$. The linear window itself needs no new numerical claim about this constant.

## The necessary precision at the known prime

The same result applies to the two integer sequences preserving $F'(0)$ at $89$ in [the simultaneous integer normalizations](../notes/2026-12-09-simultaneous-integer-normalizations-of-the-original-angular-values-and-their-binomial-returns.md). For (2) one can impose a weaker condition on any new integer sequence $J_n$:
$$
      J_n\equiv R_n\pmod{89^{\,2(1+v_{89}n)}}\qquad(90\mid n).       \tag{4}
$$
Indeed the change in (3) after division by $s^2$ has valuation at least $2t_j$. Thus the normalized reduction and all the Smith exponents in (2) are unchanged. This retains the actual pole coefficient at the specified precision without requiring compatible interpolation of every Taylor coefficient at $89$.

In a Chinese-remainder construction using other native primes, impose (4) directly at each $n$. This replaces the full $89$-adic interpolation congruence at that index. Its contribution to the logarithm of the common modulus, summed over $1\le n\le X$, is
$$
  2\log(89)\left(\left\lfloor X/90\right\rfloor+
                  v_{89}(\lfloor X/90\rfloor!)\right)=O(X).
$$
In particular there is no quadratic term at $89$ for this modified construction. The older sequences that maintain the whole $89$-adic interpolation still have the full modulus stated in their own construction.

## The corresponding local integrality at a study prime

If $p$ is another admitted inert prime, $p+1\mid a_j$, and the usual primary group at $p$ is infinite, the same graph coordinate there has $F_p(0)=F'_p(0)=0$. The tail argument for (3) gives
$$
                   R_{a_js}/(a_js)^2\in p^2\mathbf Z_p
                             \quad(s\ge1).                           \tag{5}
$$
More precisely this column is the restriction in $s$ of a convergent power series. With $u_p=\log g_p$, the coefficient of $s^d$ is $\eta_{d+2}u_p^{d+2}a_j^d/(d+2)!$. This formula keeps every Taylor term of the unmodified rational ratios at that prime. For $k<p-2$ and $p>3$, the $k$-th forward difference in $s$ at any integer belongs to $p^{k+2}\mathbf Z_p$. Terms of polynomial degree less than $k$ are killed. For all remaining degrees the lower bound $\min_{d\ge k}(d+2-v_p((d+2)!))\ge k+2$ follows from $k+2\le p-1$; for $d+2\ge p$ one has $d+2-v_p((d+2)!)\ge p-1$. Rationality gives the assertion in $\mathbf Z_p$.

For instance take every $a_j=a$, $p+1\mid a$, and $p>2m$. After removing the fixed factors $a^2$ from the matrix (1), take ordinary forward differences in both sets of consecutive indices. These are integral triangular changes of determinant one. The $(i,j)$ entry in the changed matrix has valuation at least $i+j+2$ by (5) and its difference bound. Hence
$$
                   v_p\big(\det(a^{-2}V)\big)\ge m(m+1)              \tag{6}
$$
at each such prime with infinite primary group. Equations (2) and (6) apply to the same nonzero rational determinant whenever $90\mid a$. In (6) the integer $a$ denotes the common column multiplier and $a^{-2}V$ divides every entry by $a^2$. The proof of (6) uses common column spacing; (2) itself permits unrelated spacings. Neither the linear size window nor the pole at $89$ bounds the contribution of the denominators of the unmodified ratios at primes outside the native columns.


## 补证：Finite-difference carries preserve the original derivative and isolate its denominator primes

完整补证原稿见 [来源笔记](../notes/2026-12-10-integerizing-the-first-angular-derivative-by-finite-differences-and-isolating-its-exact-denominator-primes.md)。以下保留全部证明正文。

# Integerizing the first angular derivative by finite differences and isolating its exact denominator primes

Let $R_n$ be the original fixed rational ratios of [the degree-ninety theta sections](../notes/2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md), with $R_0=0$. Fix any set $\mathcal P$ of admitted inert primes other than $89$. At each $p\in\mathcal P$ put $r=p+1$ and use the true integral coordinate $F_p(Y)$ and generator $g_p$ of that comparison, so $R_{ri}=F_p(g_p^{ri}-1)$. Retain $89$ separately with [the first-derivative congruence that fixes its linear window](../notes/2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md). All primes here are greater than three. Define
$$
   \mathcal A(n)=\{p\in\mathcal P\cup\{89\}:p+1\mid n\},\qquad
   M(n)=\prod_{p\in\mathcal A(n)}p .
$$
We construct one sequence of positive integers $J_n$, starting with $J_0=0$, from finitely many original ratios at each step. It has three properties.

1. For every $p\in\mathcal P$ the numbers $J_{ri}$ interpolate an analytic function of $i\in\mathbf Z_p$ whose derivative at zero is exactly $r\log_p(g_p)F_p'(0)$. Its forward difference of order $k$ at zero is divisible by $p^k$.
2. Its logarithmic height satisfies
$$
  \sum_{n\le X}\log J_n\ \le\
     \frac{X^2}{2}\sum_{p\in\mathcal P}
                      \frac{\log p}{(p+1)^2}
                     +O(X\log^2(2X)).                                  \tag{1}
$$
The quadratic term omits $89$. The extra $p$-adic precision beyond $i$ at step $n=ri$, summed over $i\le I$, is at most $I$ for each $p$. This removes the linear-in-$i$ factorial cost of requiring interpolation as a bounded power series in the multiplicative angular coordinate.
3. There is an **exact ordinary rational denominator**
$$
 \operatorname{den}\left(\frac{J_n}{(n M(n))^2}\right)
   =\prod_{p\in\mathcal A(n)}
       p^{\max\{0,\,2(1+v_p n)-v_p(R_n)\}}.                            \tag{2}
$$
If $R_n=0$ at an index with $\mathcal A(n)\ne\varnothing$, use valuation $+\infty$. The union of the prime divisors in (2), over all $n$, equals the set of retained primes $p$ at which $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite. Every such $p$ occurs with unbounded exponent. The construction uses the actual ratios on the right side of (2); it does not need to know in advance which primes have finite primary group.

## Choosing the finite differences with their exact derivative

For a sequence $a(i)$ let $\Delta a(i)=a(i+1)-a(i)$. At a fixed $p\in\mathcal P$ denote the original $k$-th difference by $d^R_k=\Delta^k(R_{r\cdot})(0)$. Then $d^R_k\in p^k\mathbf Z_p$. Indeed $F_p$ is the transform of an integral measure on $\mathbf Z_p$, and the difference evaluates to the integral of $(g_p^{rx}-1)^k$. The rational values give the asserted base field. The Newton interpolation
$$
                 \sum_{k\ge1}d^R_k\binom{x}{k}
$$
is analytic on the closed $p$-adic unit disc. The norm of its $k$-th term is at most $p^{-k+v_p(k!)}$, which decays exponentially. Its values at the nonnegative integers agree with $F_p(g_p^{rx}-1)$, so equality holds throughout the disc. As $[x]\binom{x}{k}=(-1)^{k-1}/k$, its derivative at zero is $\sum_{k\ge1}(-1)^{k-1}d_k^R/k$.

Define for each such $p$
$$
                    w_i=i-v_p(i),\qquad s_i=\min_{k>i} w_k
                    \quad (i\ge0),\qquad e_i=s_i-s_{i-1}\quad(i\ge1).
$$
Here $s_0=1$, $s_i$ is nondecreasing and tends to infinity, and $s_i\le i+1$. Thus $\sum_{i\le I}e_i=s_I-1\le I$. Every minimum can be found by a finite search since $k-\log_p k$ increases eventually and tends to infinity. The identity $s_{i-1}=\min(w_i,s_i)$ shows that $e_i>0$ implies $w_i=s_{i-1}$.

Process $n=1,2,\ldots$ in order. For $p\in\mathcal A(n)\setminus\{89\}$ write $n=ri$. The value $d_i=\Delta^i(J_{r\cdot})(0)$ has coefficient one on the current $J_n$; all the other terms are already fixed. First impose $p^i\mid d_i$. If $e_i>0$, impose precisely $e_i$ additional digits on $d_i/p^i$ so that
$$
          \sum_{k=1}^i(-1)^{k-1}(d_k-d_k^R)/k
                                 \ \in p^{s_i}\mathbf Z_p .            \tag{3}
$$
In fact the previous sum is in $p^{s_{i-1}}\mathbf Z_p$, including the empty sum, and the coefficient on $d_i/p^i$ now has valuation $w_i=s_{i-1}$. Its unit part is invertible. When $e_i=0$, both the previous sum and the newly added term already lie in $p^{s_i}\mathbf Z_p$. This proves inductively that the local prescription is one residue class modulo $p^{i+e_i}$.

If $89\in\mathcal A(n)$ impose $J_n=R_n\bmod 89^{2(1+v_{89}n)}$. For **each** other prime $\ell\mid n$ outside $\mathcal A(n)$ impose $\ell^{2v_\ell n}\mid J_n$ (including $\ell=89$ when $90\nmid n$). These moduli and all the preceding prime-power prescriptions are pairwise coprime. Take the least positive solution. This gives a definite construction using rational numbers at finite indices, including when the least nonnegative solution is zero.

Let $J^{[p]}(x)=\sum_{i\ge1} d_i\binom{x}{i}$. It converges on the closed unit disc, interpolates $J_{ri}$, and (3) gives the exact equality
$$
                 (J^{[p]})'(0)=r\log_p(g_p) F'_p(0).                 \tag{4}
$$
All coefficients of degree at least two in $J^{[p]}$ belong to $p^2\mathbf Z_p$: for $i\ge2$ we have $i-v_p(i!)\ge2$. The same assertion holds for the original interpolation, since its differences satisfy the same divisibility. Their constant terms both vanish. Thus at $n=ri$,
$$
                    J_n-R_n\in p^{2(1+v_p n)}\mathbf Z_p .             \tag{5}
$$
The congruence is imposed directly at $89$. At the other primes, (4) refers to an analytic function in $x$; no equality of higher angular ideals is used.

## The height and the denominator

The logarithm of the modulus from the nonnative primes dividing $n$ is at most $2\log n$. The total logarithm at $89$ from the native indices is $O(X)$ by the linked calculation. The extra exponents $e_i$ contribute at most $\sum_{p\le X}\log(p)\lfloor X/(p+1)\rfloor=O(X\log^2(2X))$ using the sum over all integers as an upper bound. For each $p\in\mathcal P$ the main modulus has total exponent $I(I+1)/2$ with $I=\lfloor X/(p+1)\rfloor$. Replacing this by $X^2/(2(p+1)^2)$ costs $O(X\log^2(2X))$ after summation, including the convergent tail beyond $X$. This proves (1).

At the primes outside $\mathcal A(n)$ the chosen squares exhaust the denominator in (2). At each native prime the denominator exponent depends only on the residue modulo $p^{2(1+v_p n)}$, which is exactly (5). If $F'_p(0)=0$, the analytic expansion of $F_p(g_p^{ri}-1)$ starts in degree at least two and has all those coefficients divisible by $p^2$. Thus this prime never appears in (2). If $F'_p(0)\ne0$, put $c_p=v_p(F'_p(0))$. At $n=(p+1)p^k$ with $1+k>c_p$, the linear term has valuation $1+k+c_p<2(1+k)$, so (2) gives the exact exponent $1+k-c_p$. This argument uses the original interpolation also for $89$. The signed comparison identifies $F_p'(0)\ne0$ with finiteness of the whole usual primary group, proving the claimed equality of sets.

For comparison with a finite determinant, fix $a=p+1$ divisible by $90$ and let $p>2m$. On the bad-primary hypothesis $F'_p(0)=0$, the divided function $J^{[p]}(x)/x^2$ has all forward differences of order $k\le2m-2$ divisible by $p^{k+2}$. Indeed the coefficient of $x^d$ in that function is divisible by $p^{\min_{i\ge d+2}(i-v_p(i!))}$, at least $p^{k+2}$ for $d\ge k$ in this range. Differencing kills the terms of smaller degree. The standard row and column differences therefore give the lower bound $m(m+1)$ at $p$ for the valuation of the nonzero determinant with entries $J_{a(n+i+j)}/(n+i+j)^2$ in the linked linear window. If $m=89^\ell$ and $n=1$, the sum of the main and extra local CRT exponents over any permutation of its entries is precisely $m(m+1)$ when $p>2m+1$: for $s\le2m-1$ one has $e_s=1$, and $\sum_i(s_i'+1)=m(m+1)$ for $s_i'=1+i+\pi(i)$. This equality accounts for the entire leading contribution of that prime in this particular comparison. An excess from the actual values or a further determinant estimate is needed to prove that the denominator in (2) has infinitely many prime factors.


## 补证：Arbitrary derivative patterns satisfy the reconstructed height and determinant bounds

完整补证原稿见 [来源笔记](../notes/2026-12-10-prescribed-derivative-patterns-in-the-finite-difference-reconstruction.md)。以下保留全部证明正文。

# Prescribed derivative patterns in the finite-difference reconstruction

**Proved.** The improved reconstruction in [the finite-difference construction](../notes/2026-12-10-integerizing-the-first-angular-derivative-by-finite-differences-and-isolating-its-exact-denominator-primes.md) has an exact freedom which matters for its use on the original curve. Its height estimate, known-prime nonzero determinants and divided local integrality do not by themselves constrain which other first derivatives vanish. This is a statement about reconstructed sequences, not about derivative patterns that occur for elliptic curves.

Let $\mathcal P$ be any set of primes greater than three, excluding $89$, and choose any subset $\mathcal G\subseteq\mathcal P$. Retain the original rational ratios $R_n$ only at the known prime $89$, on the indices $90\mid n$. Put
$$
 \mathcal A(n)=\{p\in\mathcal P\cup\{89\}:p+1\mid n\},
 \qquad M(n)=\prod_{p\in\mathcal A(n)}p .
$$
There exists one sequence of positive integers $J_n$, $n\ge1$, with $J_0=0$, having the following properties.

1. At each $p\in\mathcal P$, the values $J_{(p+1)i}$ interpolate an analytic function $J^{[p]}(x)$ on $\mathbf Z_p$ with zero constant term, forward differences $\Delta^kJ^{[p]}(0)\in p^k\mathbf Z_p$, and
$$
 (J^{[p]})'(0)=
 \begin{cases}p,&p\in\mathcal G,\\0,&p\notin\mathcal G.\end{cases}       \tag{1}
$$
2. The original shallow congruence at $89$ holds:
$$
 J_n\equiv R_n\pmod{89^{2(1+v_{89}n)}}\qquad(90\mid n).                \tag{2}
$$
All the nonzero anti-diagonal determinants and exact $89$-Smith exponents in [the linear-window theorem](../notes/2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md) therefore hold for this sequence, with the original fixed constant $c$.
3. The same height estimate holds:
$$
 \sum_{n\le X}\log J_n\le
 \frac{X^2}{2}\sum_{p\in\mathcal P}\frac{\log p}{(p+1)^2}
     +O\bigl(X\log^2(2X)\bigr).                                    \tag{3}
$$
4. The union of the prime divisors of the ordinary rational denominators of
$$
                         \frac{J_n}{(nM(n))^2},\qquad n\ge1,          \tag{4}
$$
is exactly $\mathcal G\cup\{89\}$. Each such prime occurs with unbounded exponent. At every $p\in\mathcal P\setminus\mathcal G$, the function $J^{[p]}(x)/x^2$ is analytic with all its coefficients in $p^2\mathbf Z_p$ and satisfies the short forward-difference bounds used in the cited bad-primary determinant estimate.

## Proof

For $p\in\mathcal P$ let $\beta_p$ be the right side of (1). Use the target sequence $a_p(i)=\beta_p i$. Its first difference is $\beta_p\in p\mathbf Z_p$; every higher difference is zero. These are exactly the difference divisibilities required by the reconstruction, and its derivative is $\beta_p$.

For completeness, write $w_i=i-v_p(i)$, $s_i=\min_{k>i}w_k$ and $e_i=s_i-s_{i-1}$. Then $s_0=1$, $s_i\to\infty$, and $e_i>0$ implies $w_i=s_{i-1}$. At the step $n=(p+1)i$, all earlier values in this progression are already fixed. Impose $p^i\mid d_i$, where $d_i=\Delta^i(J_{(p+1)\cdot})(0)$ has coefficient one on the new integer $J_n$. If $e_i>0$, impose exactly $e_i$ further digits on $d_i/p^i$ so that
$$
 \sum_{k=1}^{i}(-1)^{k-1}d_k/k-\beta_p\in p^{s_i}\mathbf Z_p.         \tag{5}
$$
The induction starts because $\beta_p\in p\mathbf Z_p$. At a step with $e_i>0$ the coefficient of the new quotient has valuation $w_i=s_{i-1}$ and invertible unit part, so there is one residue class modulo $p^{e_i}$. If $e_i=0$, the already achieved precision suffices. Thus the local condition is one residue class for $J_n$ modulo $p^{i+e_i}$.

At $89$ impose (2) when $90\mid n$. At every prime $\ell\mid n$ outside $\mathcal A(n)$ impose $\ell^{2v_\ell n}\mid J_n$. There are finitely many pairwise coprime prime-power moduli at each index. Their least positive simultaneous solution defines $J_n$.

The Newton series $J^{[p]}(x)=\sum_{k\ge1}d_k\binom{x}{k}$ converges analytically on the closed unit disc, since $v_p(d_k)\ge k$. Its derivative is the convergent sum in (5), hence equals $\beta_p$. All its coefficients of degree at least two are in $p^2\mathbf Z_p$: the contribution from index $k\ge2$ has valuation at least $k-v_p(k!)\ge2$. This proves the divided integrality if $\beta_p=0$. If $p\in\mathcal G$, at $i=p^h$ the linear term has valuation $1+h$ and every other term has valuation at least $2+2h$. Therefore
$$
                     v_p(J_{(p+1)p^h})=1+h .
$$
Its exponent in the denominator (4) is exactly $1+h$. At a prime in $\mathcal P\setminus\mathcal G$, native denominators are cancelled by the proved integrality; nonnative denominators were cancelled explicitly. At $89$, the genuine original simple derivative and (2) give exponent $1+h-c$ at $n=90\cdot89^h$ once $1+h>c$. This proves the exact prime-support assertion.

The moduli are the same as in the cited reconstruction. The main exponent at $n=(p+1)i$ is $i$. Extra exponents telescope to $s_I-1\le I$ on a prefix. The shallow congruences at $89$ cost $O(X)$ in total, and the nonnative squares cost at most $2\log n$ at index $n$. Summing proves (3). Condition (2) proves every assertion about the $89$ determinants. The short difference bounds use only Newton divisibility and the zero first derivative, so they apply unchanged. This completes the proof.

## Consequence for the original problem

Take $\mathcal G=\varnothing$ and let $\mathcal P$ consist of every sufficiently large admitted inert prime. The sequence has the full improved height estimate, the genuine $89$ anti-diagonal nonzero certificates and every reconstructed bad-primary local bound, but the denominators (4) have only the prime $89$. Raising the lower cutoff of $\mathcal P$ makes the quadratic coefficient in (3) arbitrarily small without changing this conclusion.

A proof of infinitely many good primes must therefore retain further properties of the **original** ratios or measures. A true finite-level angular mass vector, for example, keeps information that the freely prescribed derivatives above discard. The reconstruction remains an exact method for isolating the original first derivatives; the present theorem identifies why a product-formula argument must also use additional original data.


## 补证：The first positive Smith layer of the actual degree-ninety theta ratio

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-first-positive-smith-layer-as-a-finite-weil-trace-of-the-original-degree-ninety-sections.md)。以下保留全部证明正文。

# The first positive Smith layer as a finite Weil trace of the original degree-ninety sections

Let $C=-27P(w^6)(\sigma/w)^{90}/64$ and $B=(\sigma/w)^{90}$ on $E_1:y^2=x^3+1$, with $dz=dx/(2y)$ and $w=x^{-1/2}$. Keep the [degree-fourteen polynomial with its original local tests](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). For an admitted inert prime $p$ put $r=p+1$, $q=p^2$, $g=(1+p\delta)/(1-p\delta)$, $\delta^2=-3$, and $u=a\log g$ for a positive multiple $a$ of $r$. Use the unramified coefficient ring $\mathcal O$ and residue field $k$. Put $Y=\gamma-1$ for the marked norm-one generator $g$. The bounded coordinate $F=D_C/D_B\in\mathcal O[[Y]]$ gives $F(g^{as}-1)=R_{as}=C^{(as)}(0)/B^{(as)}(0)$. Its constant term is zero. The hypothesis that the usual primary group for $E_{225}/\mathbf Q$ is infinite gives $F'(0)=0$ by the [signed comparison](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md).

We give two exact descriptions of the entire first residual matrix in [the linear-window determinant](../notes/2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md). One uses the finite angular masses. The other computes the same entries directly from a stride-$r$ quotient of the **two specified rational Taylor series**. In the range of the result it needs terms of the original curves only through degree $2mr$.

## The residual determinant

Let $p>2m+1$. Put $\phi(s)=F(e^{us}-1)$ and $K(s)=\phi(s)/s^2$, analytic at zero under the hypothesis above. Its integral Taylor numerators are
$$
 F(e^X-1)=\sum_{d\ge0}\eta_d X^d/d!,\qquad
 \eta_d=\int_{\mathbf Z_p}x^d\,d\mu(x),
$$
with $\mu$ the integral measure of $F$. In particular $\eta_0=\eta_1=0$. For all integral $n$ and $0\le i,j<m$ define
$$
             S_{ij}=u^{-i-j-2}\Delta^{i+j}K(n),
                  \qquad \Delta K(s)=K(s+1)-K(s).                    \tag{1}
$$
These entries are integral, with
$$
       \overline S_{ij}=
       \frac{\bar\eta_{i+j+2}}{(i+j+1)(i+j+2)}.                       \tag{2}
$$
Indeed $\Delta^e$ kills degrees below $e$ and sends $s^e$ to $e!$. With $e=i+j$, a term of higher degree $d$ after scaling by $u^{-e-2}$ has valuation at least $(d-e)v_p(u)-v_p((d+2)!)$. This is positive for $e<d$ and $e+2\le2m\le p-2$: below $p$ there is no factorial denominator, and for $d+2\ge p$ one has $d+2-v_p((d+2)!)\ge p-1$. This proves (2). The determinant valuation of the original matrix $(K(n+i+j))$ is $m(m+1)v_p(u)+v_p(\det S)$ because both forward-difference changes have determinant one. The number of positive or infinite Smith exponents of $S$ is precisely $m-\operatorname{rank}_k\bar S$. For $90\mid a$ one can choose the same linear window giving nonzero rational determinant at the anchored prime $89$.

Write $m_x\in k$ for the reductions of $\mu(x+p\mathbf Z_p)$, for $x\in\mathbf F_p$. Let $M(X)\in k[X]$, $\deg M<p$, interpolate $m_x$. The two zero moments imply $\deg M\le p-3$, by summing powers over the whole $\mathbf F_p$. Define $Q(X)$ by integrating $M$ twice with zero constants. Its degree is at most $p-1$, so all the denominators in these two integrations are units. For $0\le e\le2m-2$, the sum $\sum_x Q(x)x^e$ equals $-[X^{p-1-e}]Q$. The relevant coefficient in $Q$ is $[X^{p-3-e}]M/((p-2-e)(p-1-e))$. Therefore
$$
                      \overline S_{ij}=\sum_{x\in\mathbf F_p}
                                      Q(x)x^{i+j}.                    \tag{3}
$$
The masses here are those of the entire ratio $F$. For example they may be obtained by the finite Fourier transform $p^{-1}\sum_{j=0}^{p-1}\zeta^{-jx}F(\zeta^j-1)$ before reduction. In the primitive terms the ratio at level one is evaluation of the two tame section sums at the same norm orbit, with the half-Weil phase as in [the complete finite-flat spectrum, (4)–(5)](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md).

## The group coordinate on the first connected torsion scheme

Work on the special fiber $E_1[p]$, of coordinate ring $k[t]/t^q$ for any Néron parameter $t$ at the origin. The series $z=\log_{E_1}(t)$ and its inverse are integral through degrees strictly below $q$. For the inverse this follows from the height-two estimate $v_p([z^j]t(z))\ge -(j-1)/(q-1)$ over the unramified coefficient ring; inversion of a series with unit linear term then gives the assertion for $z(t)$. Thus $z$ is a legitimate **truncated** coordinate in this ring. For a Teichmüller unit $\zeta\in\mu_{q-1}$ the action is $[\zeta]^*z=\bar\zeta z$ there, by the formal logarithm identity in characteristic zero.

On the full finite flat group $E_1[p]$ the endomorphism $[g]$ is the identity. The rigidified norm-one action $\rho(g)$ therefore multiplies the restricted theta line by a regular unit $K_g$, independent of its trivialization. It satisfies $K_g^p=1$ and $K_g(0)=1$. The first-level phase calculation in the linked finite-flat spectrum gives
$$
                 K_g([\zeta]P)=K_g(P)^{N(\bar\zeta)} .
$$
Indeed over the generic fiber the phase of a nonzero point is a fixed primitive $p$-th root to a fixed unit times the norm of its CM Tate coordinate modulo $p$. Both sides equal one at the origin. Equality on that generic fiber gives equality in the finite flat algebra, then in its reduction. The exponent on a $p$-th root is read modulo $p$.

Put $Z=\log_{<p}K_g=\sum_{i=1}^{p-1}(-1)^{i-1}(K_g-1)^i/i$ in the special fiber. The one-variable truncated logarithm commutes with raising $K_g$ to an integer power, as $(K_g-1)^p=0$. Thus $Z$ transforms by $\bar\zeta^{p+1}$ under all $\mu_{q-1}$. Among $0\le j<q$ there is just one degree with this character. Consequently
$$
                     Z=c z^r,\qquad
      c=\overline{\left(\frac{r\log g}{p}\right)
                       \left(p[z^r]\log B(z)\right)}\in k^\times .   \tag{4}
$$
To check the scale, for $\alpha=1+p\delta$, $\bar\alpha=1-p\delta$ the value of $K_g$ at $[\bar\alpha]P$ is the restriction of the function $B(\alpha z)/B(\bar\alpha z)$ on $E_1$. The two pullbacks have equal degree and the same flat multiplier, and $B(0)=1$. In the resulting coordinate at $P$ the Lie-variable ratio is $B(gz)/B(z)$. Up to degree $r$ the logarithm of this ratio and its truncation at power $p-1$ coincide, since its positive terms start in degree at least six. Its degree-$r$ coefficient is $(g^r-1)[z^r]\log B$. The quotient $(g^r-1)/p$ reduces to $r\log(g)/p$. Finally $p[z^r]\log B$ has the unit residue of the degree-$90$ curvature: $B=(\sigma/z)^{90}(xz^2)^{45}$, and $\log(xz^2)$ is integral in degree $r$ by the inverse-coordinate estimate and the start in degree six. The curvature and its nonzero supersingular Cartier residue are computed in [the exact Newton weights](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md). This gives (4) with the action $\rho(g)$ evaluating additive pullback by $g$.

## Reading the same matrix from two fixed Taylor series

Write $C_{\mathscr T}=\sum_{\epsilon\in\mu_r}\rho(\epsilon)C$ and $B_{\mathscr T}=\sum_{\epsilon\in\mu_r}\rho(\epsilon)B$. Their quotient is regular at zero, with denominator a unit in a rigidified algebraic frame. In the characteristic-zero Gaussian trivialization a norm-one ratio acts on the additive parameter by its scalar with the rigidification at zero preserved. For a global ratio $\alpha/\bar\alpha$ this follows by pulling back the common equal-degree sections by $\alpha,\bar\alpha$; the equal Hermitian forms and even degree give identical multipliers. For the tame $\epsilon$ the same Taylor identity follows by approximating with such CM ratios in $\mathcal O_{K,p}^{\times}$, using the integral formal action. Equivalently it is the angular average in [the exact Newton weights, (1)–(4)](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md). Thus set
$$
 H_p(V)=\frac{\displaystyle\sum_{j\ge0}[z^{rj}]C(z)\,V^j}
              {\displaystyle\sum_{j\ge0}[z^{rj}]B(z)\,V^j}
                  \quad\text{over }\mathbf Q .
$$
One has $(C_{\mathscr T}/B_{\mathscr T})(z)=H_p(z^r)$. Both tame sums are integral in the common formal algebraic frame, and $B_{\mathscr T}(0)=r$ is a unit. The coordinate change to $z$ is integral through $q-1$, so the coefficients of the **quotient** $H_p$ through degree $p-1$ are $p$-integral. Its two input series are divided in characteristic zero before reducing.

On the first torsion scheme the series operator $F(\rho(g)-1)$ multiplying $B_{\mathscr T}$ to give $C_{\mathscr T}$ is just multiplication by $F(K_g-1)$. Using (4) and the truncated exponential therefore gives
$$
            \bar\eta_j=j!\,c^{-j}\overline{[V^j]H_p(V)}
                  \qquad(0\le j<p),\qquad
 \overline S_{ij}=(i+j)!\,c^{-i-j-2}
                         \overline{[V^{i+j+2}]H_p(V)} .               \tag{5}
$$
In particular the scale $c$ separates into row and column units, and can be omitted when computing rank.

There is also a purely algebraic description of each summand on this finite scheme. Given $\epsilon$, choose a global norm-one ratio $u_0=\alpha/\bar\alpha$ prime to $p$ with $u_0\equiv\epsilon\bmod p$. Such a ratio exists by the residue norm sequence for $\mathbf F_{p^2}/\mathbf F_p$. Let $j_\epsilon=\log(u_0^r)/(r\log g)\bmod p$. The action of a principal unit equal to $g^{j_\epsilon}$ modulo its $p$-th powers on this level is multiplication by $K_g^{j_\epsilon}$. Hence the contribution of $\epsilon$ is obtained from $\rho(u_0)$ by multiplying by $\exp_{<p}(-j_\epsilon Z)$. In the $B$-frame the ratio $(\rho(u_0)C)/B$ restricted to $E_1[p]$ is obtained from $C(\alpha z)/B(\bar\alpha z)$ by pullback under $[\bar\alpha]^{-1}$ on the finite group; for the denominator use $B$ in both slots. These globally defined rational functions have regular values near the origin since the reference has value one. In the sigma formula their common multipliers cancel. This construction keeps the residual principal-unit phase for a lift specified only modulo $p$.

Finally let $\lambda=\operatorname{ord}_Y(\bar F)$. When $\lambda<p$, the first nonzero $\bar\eta_j$ is at $j=\lambda$. If $m\le\lambda-1$, (2) has zero entries for $i+j<\lambda-2$ and unit entries on that anti-diagonal whenever it meets the square. Its rank is exactly $\max(0,2m+1-\lambda)$: discard the forced zero rows and columns, then use the first nonzero anti-diagonal on the remaining square. If $\lambda\ge p$, all entries in (2) vanish in the stated range. For smaller $\lambda$ relative to $m$, (3) or (5) retains the actual higher coefficients. This is where the original marked data affect the excess over the determinant valuation $m(m+1)v_p(u)$. A support bound by a Jacobi node count or nonvanishing at infinitely many primes does not follow from the general rank formula.