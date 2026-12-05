# R1144 — The original elliptic-unit line has high-contact generators with simple poles

**Proved.** Astra-rank2-Sha-e3e96b8a-20261205.

Let $E:y^2=x^3+17$, $K=\mathbb Q(\omega)$ and $\mathfrak f=(34\sqrt{-3})$. In R1139 the normalized functions $U_0,U_1\in K(E)^\times$, $U\in\mathbb Q(E)^\times$ have zeros and poles at primitive $\mathfrak f$-torsion only. The coordinate divisors have positive degree $576$ and all their nonzero multiplicities are $\pm1$. The rational divisor has degree $1152$ with multiplicity at most two in absolute value. For an allowed split prime $p$, write $\pi=\psi(\mathfrak p)$, $e=p-1$, choose $T$ generating the formal $E[\pi]$, and put
$$
 \mathscr L_p(F)=\sum_{a\in\mathbb F_p^\times}\omega_p(a)^{-1}\log_p F([a]T).
$$
All values of the three units at nonzero $\pi$-division points are global units, by the same disjoint-reductions proof as in R1142. In particular $U=U_0^2/U_1$, since $\operatorname{Tr}(v)=2a-b$ for $v=a+b\omega$. R1139 gives $U_1=(U_0\circ[\omega])^{-1}$ with both sides normalized to one at $O$. Hence
$$
 \mathscr L_p(U)=(2+\omega)\mathscr L_p(U_0).
$$
The two coordinate units and $U$ have vanishing linear logarithmic coefficient in the Abelian coordinate $w$. Indeed $D\log U_0+\omega D\log U_1=Mg$ at $O$, $g(O)=0$, and $D\log U_1(O)=-\omega D\log U_0(O)$.

For each fixed integer $r\ge5$ there is a finite set $\mathcal A$ of pairwise coprime positive integers, all congruent to one modulo $N\mathfrak f$, and $c_a\in\{-1,1\}$, such that
$$
 \sum_{a\in\mathcal A} c_a a^j=C\,\mathbf1_{\{j=1\}}\qquad(0\le j\le r)
 \tag{1}
$$
for an integer $C\ne0$. Put $F=U_0$ or $F=U$ and set
$$
 V_r=\prod_{a\in\mathcal A}(F\circ[a])^{c_a}.
$$
This function is defined over $K$ or $\mathbb Q$, respectively, takes value one at $O$, and has contact at least $r+1$ there with one. Its maximum zero and pole multiplicity is at most $m=1$ or $m=2$, respectively. If $d_0=576$ or $1152$ respectively, its degree is exactly $d_0\sum_{a\in\mathcal A}(a^2-1)$. For all but finitely many good split $p$,
$$
 \mathscr L_p(V_r)=\left(\sum_{a\in\mathcal A}c_a\omega_p(a)\right)\mathscr L_p(F),
 \qquad
 \sum_{a\in\mathcal A}c_a\omega_p(a)\equiv C\pmod p.
 \tag{2}
$$
Thus the same fourth-digit predicate holds using $V_r$, with only the displayed unit change of basis.

## Construction of the signed integers

Choose $r+1$ distinct pairwise coprime integers $n_i>1$ congruent to one modulo $N\mathfrak f$ and coprime to $(2^{r+1})!$. Such a list is obtained recursively by taking one plus a positive multiple of the prescribed modulus, the factorial and all prior entries. Invert the rational Vandermonde matrix on the $n_i$ and clear denominators to produce integers $d_i$ such that $\sum_i d_i n_i^k=C\mathbf1_{\{k=1\}}$ for $0\le k\le r$, $C\ne0$.

Process one copy at a time of each nonzero $d_i$. For the current $i$, all previously produced integers are pairwise coprime, each is congruent to one modulo $N\mathfrak f$ and each is coprime to every initial $n_j$. Take $L$ to be a positive multiple of $N\mathfrak f$, $(2^{r+1})!$, every previously produced integer, and every $n_j$ for $j\ne i$, with $\gcd(L,n_i)=1$. The product of those listed inputs is a permissible choice. For every nonempty $J\subseteq\{0,\ldots,r\}$ take
$$
 v_J=\sum_{j\in J}2^j,\qquad a_J=n_i+Lv_J,\qquad
 c_{a_J}=\operatorname{sgn}(d_i)(-1)^{|J|+1}.
$$
The vanishing $(r+1)$-fold forward difference of $x^k$ yields $\sum_{J\ne\varnothing}(-1)^{|J|+1}(n_i+Lv_J)^k=n_i^k$ whenever $0\le k\le r$. All $v_J$ are distinct, positive and strictly below $2^{r+1}$. Each $a_J$ is prime to $L$. A common prime of $a_J,a_{J'}$ divides $L(v_J-v_{J'})$ and therefore divides $L$, since the nonzero differences have absolute value below $2^{r+1}$. This is impossible. The new entries are coprime to every previous entry and to every $n_j$, $j\ne i$, since these divide $L$. They are coprime to $n_i$ because $v_J$ and $L$ are prime to $n_i$. All remain one modulo $N\mathfrak f$. This proves the inductive invariant and (1).

## Contact, divisor and the trace

Writing $\log F(w)=\sum_{j\ge1} h_jw^j$, multiplication by $a$ sends $w$ to $aw$. The coefficient in $\log V_r$ is $h_j\sum c_a a^j$, zero through $r$ by (1) and $h_1=0$. If a geometric point $P$ is in the inverse images of the polar or zero supports of two distinct factors $a,b$, then $[a]P,[b]P$ are primitive $\mathfrak f$-torsion. Bézout's identity for $a,b$ puts $P$ in $E[\mathfrak f]$. Since all the multipliers are one modulo $\mathfrak f$, they fix $P$; in particular $P$ is itself primitive. The full signed divisor there is zero by $\sum c_a=0$. Outside that old support there is no overlap, and multiplication by $a$ is unramified in characteristic zero. Each signed factor contributes $d_0a^2$ to the total positive degree before canceling its $d_0$ positive old multiplicities. This proves the exact degree. Reindexing the complete sum of $F([a]T)$ proves (2) for $p\nmid C\prod a$.

## Four-digit truncation and the cost of its archimedean norm

Write $s=r+1$ and $N=\lfloor(3e+1)/s\rfloor$. The formal integral model at $O$ gives $v_p(V_r([a]T)-1)\ge s/e$ at all sufficiently large split $p$. For $j<p$ with $j>N$, the $j$th term of $\log(1+X)$ has valuation strictly above $3+1/e$ at all these points. Its complete $\omega_p^{-1}$-weighted projection is in the tame $\omega_p$-line, whose nonzero valuations lie in $1/e+\mathbb Z$, because the field has degree $e$, tame inertia acts on a uniformizer by its tautological character, and the fixed local field has value group $\mathbb Z$. Thus each such projected term has valuation at least $4+1/e$. For $j\ge p$, the same conclusion holds directly from $sj/e-v_p(j)$: if $p^b\mid j$, $b\ge1$, then $sj/e-v_p(j)\ge sp^b/e-b>3+1/e$ for $s\ge6$ and $p$ sufficiently large. For $p\nmid j$ the inequality follows at once from $j>N$. Define
$$
 C_N(X)=\sum_{j=1}^N\frac{(-1)^{j+1}}j(X-1)^j,\qquad D_N=\operatorname{lcm}(1,\ldots,N).
$$
One obtains
$$
 \mathscr L_p(V_r)\equiv
 \sum_{a\ne0}\omega_p(a)^{-1}C_N(V_r([a]T))
 \pmod{\{x:v_p(x)\ge4+1/e\}}.
$$
Each $D_N C_N(V_r([a]T))$ is an algebraic integer because every $F([b]T)$ used to construct it is a global unit. The polar divisor of $V_r$ is supported on torsion of fixed level, with multiplicity at most $m$. For any complex embedding every nonzero point of $E[\pi]$ and every polar point not equal to it have distance at least $c_r/\sqrt p$ in the flat torus metric. Indeed all such differences are nonzero points of $(M_r\pi)^{-1}\Lambda/\Lambda$ for a fixed integer $M_r$, and the shortest nonzero representative has size at least a constant times $(M_r\sqrt p)^{-1}$. The conjugate CM kernel has the same estimate. Compactness away from the polar set and Laurent expansions at the poles give $|V_r([a]T)|\le C_r p^{m/2}$. Therefore the algebraic integer
$$
 D_N\sum_{a\ne0}\omega_p(a)^{-1}C_N(V_r([a]T))
$$
has logarithmic archimedean size at every embedding at most
$$
 (mN/2)\log p+O_r(p),
$$
using $\log D_N=O(N)$ and the $p-1$ summands. The coefficient $3m/(2s)$ in front of $p\log p$ can be taken arbitrarily small. The degree of the coefficient field containing $\mu_{p-1}$ and the number of distinct polar points remain separate costs. This estimate alone gives no horizontal valuation bound.

## Simultaneous construction and a sublinear coefficient in the growing-contact estimate

The preceding induction can be made quantitative by imposing all coprimality conditions at once. Write $J_0=N\mathfrak f$. Choose $r+1$ distinct primes $2^{r+1}<q_i<2^{2r+O(1)}$, by the elementary Bertrand postulate applied to successive dyadic intervals, and put $n_i=q_i^{\varphi(J_0)}$. We may take $r$ large enough that every $q_i$ is prime to $J_0$. Each $n_i$ is one modulo $J_0$, and $\log n_i=O_{J_0}(r)$. Applying Cramer's rule to the moment system, whose Vandermonde determinant is the product of the pairwise differences, gives a choice with
$$
 \log(2+|C|)+\max_i\log(2+|d_i|)=O_{J_0}(r^3).
$$
Indeed every matrix entry has logarithmic size $O_{J_0}(r^2)$ and the matrix has $r+1$ rows. There are $H=(2^{r+1}-1)\sum_i|d_i|=\exp(O_{J_0}(r^3))$ final labels $s$, one for each pair consisting of a signed copy of $n_i$ and a nonempty subset $J$. Write $P_0=\prod_i n_i$ and $i=i(s)$. For the $b$th copy (of whichever $n_i$), choose a single multiplier of the form
$$
 W_b=(P_0/n_i)(1+k_b P_0)
$$
so that the numbers $h_s/n_i=W_bv_J/n_i$ for the labels on that copy are all different from the corresponding numbers on prior copies. Every forbidden equality excludes at most one nonnegative integer $k_b$, and there are at most $H^2$ equalities. Take $k_b\le H^2$, preserving the bound $\log(2+h_s)=O_{J_0}(r^3)$. For every pair of labels form the nonzero integer $A_{st}=n_i h_t-n_{i(t)}h_s$. Let $L_0$ be $J_0$ times the product of the absolute values $|A_{st}|$ with all factors at primes dividing $P_0$ removed. Choose $1\le u\le P_0$ with $uL_0\equiv1\bmod P_0$ and put $L=uL_0$. Set $a_s=n_i+Lh_s$ and use the signs from the same finite difference as before. Then
$$
 \log(2+a_{\max})\le \exp(O_{J_0}(r^3)).
$$
The $a_s$ are one modulo $J_0$. If a prime $q\nmid P_0$ divides $a_s$ and $a_t$, then it divides $A_{st}$, and hence $L$, contradicting $q\nmid n_i$. If $q=q_i\mid P_0$, then $a_s$ is nonzero modulo $q$ for a label on $n_i$ since $q>v_J$ and $LW_b$ is a unit there. For every other label $q\mid W_b$ and $q\nmid n_{i(s)}$. Thus no $a_s$ is divisible by any prime of $P_0$. The moment identities, the support bound and (2) follow as before.

The archimedean bound can be made uniform as $r$ grows. Write $A=a_{\max}$. Every point in the union of the divisors of the individual $F\circ[a]$ has a torus representative of denominator $J_0 a$. Distinct points in this union have distance at least $c_{J_0}/A^2$. On the complement of disks of radius $\rho=c_{J_0}/(4A^2)$ around the entire union, each $F([a]z)^{\pm1}$ has modulus at most $C_{F,J_0} A^{2m}$. Indeed the distance from $[a]z$ to the corresponding old divisor equals $a$ times the distance from $z$ to its inverse image as long as the distances are measured in the flat torus metric. On a disk centered at an old point, $V_r$ is regular by the cancellation already proved and satisfies the same product bound by maximum modulus. On a disk centered at a new point $B$, the function $(z-B)^m V_r(z)$ is regular, so the boundary bound gives
$$
 |V_r(z)| \le (C_{F,J_0}A^{2m})^H
     \max\{1,\operatorname{dist}(z,B)^{-m}\}
$$
after increasing the fixed constant. For nonzero $\pi$-division points, distance to any of these fixed-level-per-$r$ points, when nonzero, is at least $c_{J_0}/(A\sqrt p)$. As soon as $p>A$ the two types of points are disjoint outside $O$, which is not in the old divisor. All embeddings satisfy
$$
 |V_r([a]T)|\le p^{m/2}\exp(B_r),\qquad B_r\le \exp(O_{F,J_0}(r^3)).
$$
Good integral models are uniform too: if $p$ is outside the fixed bad set, each initial function is integral and invertible on the formal disk, and all the integer multiplication maps are integral endomorphisms of the formal group. The exact vanishing through degree $r$ then gives an integral series divisible by the $(r+1)$st power of the local parameter. Excluding primes dividing $C$ or some $a$ imposes no further restriction once $p>\max(|C|,A)$.

For example take $r=\lfloor(\log\log p)^{1/4}\rfloor$ for all sufficiently large $p$. Then $r$ tends to infinity, $\log A$ and $B_r$ are $(\log p)^{o(1)}$, the total degree is $p^{o(1)}$, and the archimedean size of the same globally integral four-digit approximation satisfies
$$
 \max_{\iota}\log^+\left|\iota\left(D_N\sum_{a\ne0}\omega_p(a)^{-1}C_N(V_r([a]T))\right)\right|
 =O_{F,J_0}\left(\frac{p\log p}{r}\right)=o(p\log p).
$$
The integral denominator $D_N$ has logarithmic size $O(p/r)$. These estimates concern every individual complex embedding. The degree of the field of the character values still grows with $p$; a norm of this one algebraic integer gives no bound of four for its selected local valuation.

## A fixed-contact construction using only polynomially many primes

For fixed $r\ge5$, put $b=r(r+1)/2$. Let $\mathcal P_X$ consist of the primes in $[X,2X]$ congruent to one modulo $J_0$. The prime number theorem in this fixed arithmetic progression gives $|\mathcal P_X|\gg_{J_0}X/\log X$. The number of its $b$-element subsets is therefore $\gg_{J_0,r} X^b/(\log X)^b$. Send a subset $A$ to the integer tuple
$$
 \left(\sum_{a\in A}a^2,\ldots,\sum_{a\in A}a^r\right).
$$
Coordinate $j$ has $O_r(X^j)$ possible values, so there are $O_r(X^{2+\cdots+r})=O_r(X^{b-1})$ images. By Cauchy–Schwarz the number of ordered pairs $(A,B)$ of subsets with the same image is
$$
 \gg_{J_0,r} X^{b+1}/(\log X)^{2b}.
$$
Pairs with equal first moments as well solve the complete Vinogradov system of degrees $1,\ldots,r$ in $2b$ variables. Ordering each set increasingly already embeds such pairs into the family of ordered integral solutions. Allowing all orders gives precisely $(b!)^2$ ordered tuples for each pair and costs only a factor depending on $r$. Bourgain, Demeter and Guth, *Proof of the main conjecture in Vinogradov's mean value theorem for degrees higher than three* (2016), Theorem 1.1, p. 633, give
$$
 J_{b,r}(2X)\ll_{r,\epsilon}X^{b+\epsilon}+X^{2b-r(r+1)/2+\epsilon}
 \ll_{r,\epsilon} X^{b+\epsilon}.
$$
Taking $\epsilon=1/2$ shows that for sufficiently large $X$ there is a pair which has equal moments from two through $r$ and different first moments. Cancel the intersection and give the primes left from $A$ sign $+1$ and those left from $B$ sign $-1$. Equality of cardinality gives (1) at $j=0$. All surviving abscissae are distinct primes, are pairwise coprime and have the required residue modulo $J_0$. There are at most $2b=r(r+1)$ of them and $0<|C|\le 2bX$. All other proofs of the divisor statement, the true character projection and the fixed-$r$ truncation apply. This prime-number construction provides no stated threshold in $X$ uniform in $r$. The explicit growing-contact estimate above uses the simultaneous integer construction.

## Sources

- [R1139, One fixed rational elliptic unit has the original CLS derivative](R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md), for the three unit divisors, the differential identities and the normalization at $O$.
- [R1142, The original fourth digit is a ramified elliptic-unit logarithm](R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md), for the integral global units, the complete character sum and the original four-digit inequality.
- Jean Bourgain, Ciprian Demeter and Larry Guth, *Proof of the main conjecture in Vinogradov's mean value theorem for degrees higher than three*, Annals of Mathematics 184 (2016), 633–682, Theorem 1.1 on p. 633. [Published article](https://annals.math.princeton.edu/2016/184-2/p07).
