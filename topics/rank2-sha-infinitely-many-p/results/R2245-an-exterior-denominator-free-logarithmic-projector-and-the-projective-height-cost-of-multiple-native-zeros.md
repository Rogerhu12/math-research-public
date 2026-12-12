# R2245 — An exterior-denominator-free logarithmic projector and the projective height cost of multiple native zeros

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-exterior-denominator-free-logarithmic-projector-and-the-projective-height-cost-of-multiple-native-zeros.md)。以下保留全部证明正文。

# An exterior-denominator-free logarithmic projector and the projective height cost of multiple native zeros

Write $q_n=c_n/v_n$ for the positive full derivative ratios of the original degree-$90$ sections $C=s_{225}$, $V=a_{5625}/a_{5625}(0)$. At a retained prime $p$ let $e_p=p-1$ for ordinary reduction and $e_p=p+1$ for inert reduction. The true integral trivial-tame ratio is $F_p(T)$, with $F_p(0)=0$. Write $d_p=\operatorname{ord}_0 F_p$; the whole usual $p$-primary group is finite exactly for $d_p=1$. The [positive Hölder test](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md) bounds the real archimedean reading by one. The following signed reading puts its entire reduced denominator at fixed primes and gives an explicit necessary projective height.

For $m$ sufficiently large take $N=(m+1)!$, or $N=\operatorname{lcm}(1,\ldots,m+1)$. Start with $x_a=q_{aN}$, $1\le a\le m$. One may also make a simultaneous modification as follows. Choose any finite list $b_i\in\mathbf Q^\times$ that are units at all $p\le m$, with rational weights $h_i$ integral at every $p\le m$ and $\sum_i h_i=1$. Set
$$
            W_a=\sum_i h_i b_i^{aN},\qquad x_a=W_a q_{aN}.           \tag{1}
$$
The choices, and the list length, may depend on $m$. It suffices to impose the local unit and integrality conditions at the retained primes below the window and at the fixed witness $19$; no assertion about the multipliers at the other fixed exclusions enters the test. All $W_a$ are units at each place where these conditions are imposed: $p-1\mid N$ and each summand's power is one modulo $p$ at odd $p$, with the same conclusion at two. The raw ratios exist and are nonzero at the chosen weights by the actual positive-weight results used in the Hölder test. No claim about a physical change of theta frame is required for (1).

Let $G>0$ generate the fractional ideal $\sum_a x_a\mathbf Z$ in $\mathbf Q$. Thus $y_a=x_a/G$ are primitive integer coordinates, and $h(x)=\log\max_a|y_a|$ is their absolute logarithmic projective height. Define
$$
        Z_m=\sum_{a=1}^m\frac{(-1)^{a-1}}a {m\choose a} y_a.        \tag{2}
$$
The following uniform bounds apply to every choice in (1).

* The reduced denominator of $Z_m$ is supported on the fixed finite excluded primes and has logarithm $O(\log m)$. For all sufficiently large $m$, $Z_m\ne0$.
* At any retained $p\le m$ with $d_p>1$, put $k_p=1+v_pN$ and $b_p=v_p(q_{e_p})$. Then
$$
       v_p(Z_m)\ \ge\ (m+1-b_p)k_p-\log_p(m+1).                    \tag{3}
$$
At each fixed retained prime with $d_p=1$, $Z_m$ is a unit for all sufficiently large $m$.
* In the factorial window there is an absolute constant for the fixed data such that
$$
 h(x)\ \ge\
       m^2\sum_{\substack{p\le m\ {\rm retained}\\d_p>1}}
                         \frac{\log p}{p-1}-O(m^2).                  \tag{4}
$$
Consequently the height may be minimized over all the lists in (1). If the normalized minimum $h(x)/(m^2\log m)$ is at most $1-\delta+o(1)$ on an unbounded subsequence, then the upper weighted logarithmic density of finite usual primary primes is at least $\delta$. A corresponding upper bound at all large $m$ gives lower weighted logarithmic density at least $\delta$. In particular finiteness at only finitely many retained places would force $h(x)\ge m^2\log m-O(m^2)$. In the lcm window that same hypothesis forces $h(x)\ge(3/2-o(1))m^2$.

## The integral logarithmic kernel on the true positive samples

Let $u=1+p$ at an ordinary place and $u=(1+p\sqrt{-3})/(1-p\sqrt{-3})$ at an inert place, with the corresponding multiplicative weight marking. Write $t=u^N-1$, of valuation $k=k_p$. The actual analytic values
$$
               F_p((1+t)^a-1)=\int_{\mathbf Z_p}(1+t)^{as}\,d\mu(s)
$$
come from the bounded integral measure with Amice transform $F_p$. Its mass is zero and $\int s\,d\mu=F'_p(0)$. The equality with $q_{aN}$ is exact at inert places. At split places multiply by the target/reference Euler ratio of equation (4) of the Hölder test; it is $1+O(p^{aN})$. Its orientation has no effect on the following integral error bound.

The same test proves $b_p<p-1$, $b_p\le p/2+O(p/\log p)$, and describes the initial polynomial for the Gauss valuation $\nu$ on the circle $v_p(T)=k$. In particular
$$
              v_pG=\min_{1\le a\le m}v_p(x_a)=\nu\le k b_p.        \tag{5}
$$
Indeed the unit multipliers $W_a$ preserve all individual valuations, and $a=1,\ldots,p-1$ detect the nonzero initial polynomial of degree $<p-1$. All later samples have valuation at least this minimum.

For a polynomial in $X$ set $L_m(X)=\sum_{a=1}^m(-1)^{a-1}{m\choose a}X^a/a$. It has the exact expansion
$$
              L_m(1+D)=L_m(1)+
                           \sum_{j=1}^m(-1)^{j-1}D^j/j.              \tag{6}
$$
Differentiation of the defining sum gives $(1-(1-X)^m)/X$, proving (6) including the normalization at $D=0$. For each $b_i$ the number $\alpha_i=b_i^N$ satisfies $v_p(\alpha_i-1)\ge k$: raise $b_i^{p-1}\in1+p\mathbf Z_p$ to $N/(p-1)$. This is used at the odd retained primes and at $19$. Put $X=\alpha_i(1+t)^s$ in (6). Then $v_p(X-1)\ge k$ uniformly in $i,s$. Replacing the finite Taylor sum by $\log X$ has error of valuation at least
$$
        C_p(m,k)=\min_{j>m}(jk-v_p j)
           \ \ge\ (m+1)k-\log_p(m+1).                               \tag{7}
$$
For the inequality $jk-\log_p j$ is increasing on this range. Integration kills the constant of (6). In $\log X=\log\alpha_i+s\log(1+t)$ the constant again integrates to zero. Integrating, summing with integral $h_i$ of total one, and reinstating the Euler factors gives
$$
 v_p\left(Z_m-\frac{\log(1+t)F_p'(0)}G\right)
          \ \ge\ \min\{C_p(m,k)-\nu,\ N\}.                           \tag{8}
$$
Indeed the ordinary error at index $a$ before dividing by $G$ is of valuation at least $\nu+aN-v_p a\ge\nu+N$, by (5); the binomial coefficient and $W_a$ are integral. All bounds are independent of the number of terms in (1). For either of the two choices of $N$, $N$ exceeds $(m+1)k$ for every retained $p\le m$ at large $m$. Since $b_p<p-1$ and $p\le m$, equations (5)–(8) give (3). The lower bound is positive for large $m$ uniformly in $p$: $b_p\le(3/4)p$ for all sufficiently large $p$, and the finitely many smaller ones have fixed $b_p$. The possible main term has valuation at least zero, since $v_p(F'_p(0))+k\ge\nu$ by the definition of $\nu$. This proves integrality at every retained place below the window.

At a fixed simple place, $f_1=F'_p(0)\ne0$ and $\nu=v_p(f_1)+k$ as soon as $k>v_p(f_1)$, by integrality of the higher coefficients. Thus the main term of (8) is a unit and the error tends to zero. At $19$ use its actual simple ordinary witness and unit reference. Once $k$ is large, the term of degree one alone attains the initial valuation and already $a=1$ attains the minimum in (5). This argument at the single witness does not need (5)'s degree estimate there. It proves $Z_m\ne0$ uniformly in the allowed modifications.

The elementary denominator of (2) divides $\operatorname{lcm}(1,\ldots,m)$ because the $y_a$ are integers. It has no prime above $m$, and (8) has cleared every retained prime below $m$. At each fixed excluded prime the exponent is at most $\lfloor\log_p m\rfloor$. This proves the asserted denominator bound.

## The cost in primitive coordinates

The real inequality $|Z_m|\le2^m\exp(h(x))$ follows directly from (2). The reduced numerator of this nonzero rational is divisible by the prime powers detected in (3). With the denominator estimate this proves
$$
 h(x)\ \ge\ \sum_{\substack{p\le m\ {\rm retained}\\d_p>1}}
             (m+1-b_p) k_p\log p -O(m).                             \tag{9}
$$
Indeed the accumulated losses $\sum_{p\le m}\log(m+1)$ are $O(m)$ by the elementary prime counting bound. For the factorial window, Legendre's formula gives $k_p=m/(p-1)+O(1+\log_p(m+1))$. The total resulting error in the positive $m+1$ term of (9) is $O(m^2)$. Also $\sum_{p\le m}b_pk_p\log p=O(m^2)$ by $b_p\ll p$, $k_p\le1+(m+1)/(p-1)$, and the Chebyshev estimate. This gives (4). The complete weighted sum $\sum_{p\le m}\log p/(p-1)=\log m+O(1)$ yields the two density implications, where weighted logarithmic density means the limit, or corresponding upper or lower limit, after division by $\log m$.

For the lcm window retain only $\sqrt{m+1}<p\le m$ in (9). There $k_p=2$, and omitting finitely many primes does not affect the asymptotic. The prime number theorem gives $\sum_{p\le m}p\log p=(1/2+o(1))m^2$ by partial summation. Thus the positive term contributes $(2+o(1))m^2$ and the $b_p$ term costs at most $(1/2+o(1))m^2$, proving the final bound.


## The local lattice of admissible scalar modifications

Here is the exact determinant behind a smallest-vector approach. Fix $m$ and an odd retained $p\le m$, let $N$ now tend through powers of $(m+1)!$, and keep $k=1+v_pN$. Work first without imposing total mass one on the auxiliary coefficients. The local multiplier lattice is generated over $\mathbf Z_p$ by the columns $(\alpha^a)_{1\le a\le m}$ for $\alpha\in1+p^k\mathbf Z_p$. Indeed $N$th powers of $\mathbf Z_p^\times$ are exactly this subgroup. Rational choices of bases simultaneously integral and invertible at any given finite set are dense in the corresponding product of unit groups by weak approximation. The generated finite-rank module is closed. Multiplying these columns coordinatewise by $p^{-\nu}q_{aN}$ gives a full integral lattice $\mathcal L_{p,k}$. For $k$ sufficiently large for $m,p$ one has
$
 v_p[\mathbf Z_p^m:\mathcal L_{p,k}]
   = k{m\choose2}+\sum_{j=0}^{m-1}v_p(j!)+d_pv_p(m!).              \tag{10}
$
To see this write $\alpha=1+p^k u$, remove the scalar unit $\alpha$ from its column, and expand $\alpha^{a-1}$. The basis $\binom{a-1}{j}$ is integral unimodular on these nodes. The moment columns $(u^j)_{0\le j<m}$ span a lattice of determinant $\prod_{j=0}^{m-1}j!$: the integer points $u=0,\ldots,m-1$ give that determinant and all $u\in\mathbf Z_p$ are integral combinations by Newton interpolation in $u$. The factors $p^{kj}$ give the first term in (10). At deep $k$ the genuine raw sample has valuation $\nu+d_p v_p(a)$, since the one leading coefficient dominates at every smaller radius too. The ordinary Euler correction is a unit. This proves (10).

There is an explicit rational model for this lattice at depth $k$. Put $d=d_p$, $s=v_p(f_d)$ for $f_d=[T^d]F_p(T)$, and $J=v_p((m-1)!)$. Let
$
 \mathcal V_{d,k}=\sum_{j=0}^{m-1}\mathbf Z_p p^{kj}
                       (a^{d+j})_{1\le a\le m}.
$
For $k>s+2$ sufficiently deep that $N\ge k(m-1)+J$, the two lattices satisfy
$
 p^{\,J+m(s+2)}\mathcal V_{d,k}
       \ \subset\ \mathcal L_{p,k}
       \ \subset\ p^{-J-m(s+2)}\mathcal V_{d,k}.                    \tag{11}
$
The common constant unit scaling the raw samples can be dropped in comparing lattices. To verify (11) let $S_k$ be the node lattice generated by $p^{kj}a^j$. The multiplier lattice lies between $p^J S_k$ and $p^{-J} S_k$. In detail, divided powers $\binom{a-1}{j}$ have denominator dividing $(m-1)!$, and the monomials $a^j$ are integral combinations of those divided powers of degree at most $j$. The factors $p^{k(j-i)}$ from decreasing degree are integral. In the divided-power basis the power moment lattice contains $p^J\mathbf Z_p^m$, by the inverse Vandermonde matrix on $0,\ldots,m-1$ whose interpolation denominators divide $(m-1)!$. Together these give the two inclusions.

For the diagonal comparison put $\eta=N\log u_p$ and
$
        h(X)=F_p(\exp X-1)/(f_d X^d).
$
Here $u_p$ is the named local weight generator, $v_p(\eta)=k$, and $h(0)=1$. For $j\ge1$ the $j$th coefficient of $h$ has valuation at least $-s-v_p((j+d)!)\ge-(s+2)j$. This follows by taking power moments of the integral Amice measure and $d<p-1$. The same linear lower bound holds for $h^{-1}$ by formal multiplication. Multiplication by $h(\eta a)$ and its inverse on $S_k$ have losses of at most $m(s+2)$. Indeed multiply $p^{ki}Y^i$ by the series and reduce at the nodes modulo the monic integral $\prod_{a=1}^m(Y-a)$. Before degree $m$ the loss is at most $(s+2)j$ from the $j$th term. At total degree $i+j\ge m$ the term has valuation at least $(k-s-2)m$, sufficient for every output degree below $m$ after the stated loss; the series converges on all nodes. The remaining diagonal is exactly $a^d$ up to a common unit. At ordinary places the extra diagonal matrix is the identity modulo $p^N$. It preserves $S_k$, since $S_k$ contains $p^{k(m-1)+J}\mathbf Z_p^m$ by interpolation on $1,\ldots,m$, and the same applies to the inverse correction. All diagonal multipliers commute. This proves (11).

The mean exponent in (10) has leading coefficient $(m-1)/2$ times $k$ before the fixed-depth constants. The rational hyperplane in (2) explains why this mean does not supply a nonzero small reading. Its functional is zero on $(a^j)_a$ for every $2\le j\le m$, is one on $(a)_a$, and has value $(-1)^{m+1}m!$ on $(a^{m+1})_a$ by interpolation at zero and the $m$ displayed nodes. When $2\le d\le m$, its first nonzero monomial direction in $\mathcal V_{d,k}$ is therefore $j=m+1-d$ in the indexing of (11). The minimum valuation of the functional on this lattice at deep $k$ is $k(m+1-d)+v_p(m!)$, since all later columns carry at least one further factor $p^k$ and their fixed rational readings have bounded denominators. In particular when $d=2$ all $m-1$ less expensive directions of the rational model lie in this same hyperplane. A first-minimum bound with no escape condition cannot by itself reduce the projective height in (4).

Formula (4) concerns the height of the whole primitive vector of genuine ratios, allowing the explicit simultaneous multipliers (1). It does not bound that height from above. Obtaining a strict saving from the true section or an admissible multiplier remains necessary to apply the positive-density implication.
