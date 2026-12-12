# R2255 — A reciprocal Hankel determinant of the original weights and the exact contribution of a multiple center

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-reciprocal-hankel-determinant-of-the-original-weights-and-the-exact-contribution-of-a-multiple-center.md)。以下保留全部证明正文。

# A reciprocal Hankel determinant of the original weights and the exact contribution of a multiple center

Let $q_n=c_n/v_n$ be the full positive-weight ratios of $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$. At a retained prime $p$ write $F_p(T)$ for the integral trivial-tame ratio, $u_p$ for the marked generator with $v_p(\log u_p)=1$, and $d_p=\operatorname{ord}_0 F_p$. The [ordinary and inert positive-weight test](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md) gives
$$
 e_p=p-\chi_{-3}(p),\qquad 1\le d_p\le b_p=v_p(q_{e_p})\le p/2+O(p/\log p)<p-1.
$$
The whole usual $p$-primary group of $E_{225}$ is finite exactly when $d_p=1$. At $19$ we use the previously verified ordinary simple center. The following construction uses the same $2D-1$ actual ratios for all primes of a window, including the sums of nodes that are divisible by a test prime.

For $D\ge2$, take a positive integer $N$ divisible by $\operatorname{lcm}(1,\ldots,2D)$, and put
$$
 x_h=h^Dq_{N/h}\quad(2\le h\le2D),\qquad
 B_D(N)=(x_{i+j})_{1\le i,j\le D},\qquad
 K_D=\det((i+j)^{D-1})_{1\le i,j\le D}.
 \tag{1}
$$
Choose $N$ so all the displayed indices are positive six-divisible multiples of the relevant $e_p$ and of a fixed ordinary $e_l$ for which the unit reference gives nonzero full moments. Such common scales exist, and all the numerator moments are nonzero by the original positive-weight result. Put $G>0$ for the positive rational generator of $\sum_{h=2}^{2D}x_h\mathbf Z$ and $Y=B_D(N)/G$. This is a primitive integral Hankel matrix. The baseline $K_D$ is the nonzero integer
$$
 K_D=(-1)^{D(D-1)/2}
 \left(\prod_{j=0}^{D-1}{D-1\choose j}\right)
 \left(\prod_{1\le i<j\le D}(j-i)\right)^2 .
 \tag{2}
$$

**A common finite-depth determinant.** For all sufficiently large $m$, put $D=\lfloor 2m/3\rfloor$, and take every retained prime $3m/4\le p\le m$. The same integer $\det Y$ has the following implication at every one of these primes:
$$
                     p\nmid\det Y\quad\Longrightarrow\quad d_p=1.
 \tag{3}
$$
More precisely, the criterion detects whether the linear coefficient is present on the current initial face. At fixed $m$ one may deepen the common scale until the criterion is exact at every prime in the band. No prime-dependent row permutation or separate clearing of the denominators of the different minors enters (3).

**The exact contribution at growing depth.** For a fixed $p$ let
$$
 f(s)=F_p(\exp(s\log u_p)-1)=\sum_{t\ge d} c_t s^t,\qquad d=d_p.
$$
Suppose $D\ge d$ and write $t_*=\min\{t>D:c_t\ne0\}$. This integer exists. Along admissible positive scales with $v_p N\longrightarrow\infty$,
$$
 v_p\left(\frac{\det B_D(N)}{q_N^D}\right)
       =(d-1)(t_*-d)v_pN+O_{p,D}(1).
 \tag{4}
$$
In fact the normalized determinant has a nonzero leading coefficient at exactly that order. The rational number
$$
                         J_D(N)=\frac{\det B_D(N)}{K_Dq_N^D}
 \tag{5}
$$
converges to $1$ if $d=1$ and to $0$ if $2\le d\le D$. For any finite set of retained primes one can take a single $D$ and the same sequence of positive scales for all of them. The integer primitive determinant $\det Y$ also has the slope in (4). Thus each extra order beyond a simple center contributes a factor at least $D+1-d$ to the slope. Formula (4) records the increase when the succeeding Taylor terms have a gap.

## The reciprocal initial face, including the missing residue

For $k=1+v_pN$, write $\nu_k=\min_i(v_p([T^i]F_p)+ki)$ and let $P_{p,N}$ be the nonzero initial polynomial in the residue field, using $u_p^N-1$ as leading scale. Its degrees are between $d_p$ and $b_p$. For all integers $k\ge k'\ge1$ we have
$$
                       \nu_k-\nu_{k'}\le b_p(k-k').
 \tag{6}
$$
Indeed any index attaining the minimum at $k'$ is at most $b_p$. This holds also at $k'=1$ by evaluation at $e_p$ and integrality of $F_p$. The ordinary Euler correction is a unit equal to $1$ modulo $p^n$ at a positive index $n$ divisible by $e_p$. At an inert prime the interpolation of $q_n$ is exact.

At $p\nmid h$ one has $(u_p^{N/h}-1)/(u_p^N-1)\equiv h^{-1}\bmod p$. At $p\mid h$ put $j=v_p h$. Since $h\mid N$, the new radius has index $k-j\ge1$. Hence
$$
 v_p(x_h)\ge Dj+\nu_{k-j}\ge\nu_k+(D-b_p)j.
 \tag{7}
$$
Whenever $b_p<D<p-1$, the polynomial $Q(X)=X^DP_{p,N}(1/X)$ has zero constant term. Formula (7) supplies exactly its value at the zero residue. Thus for every displayed $h$,
$$
                         p^{-\nu_k}x_h\equiv Q(\bar h)\pmod p .
 \tag{8}
$$
For the stated band, $b_p<D<p-1$ and $2D-1\ge p$ at all sufficiently large $m$. The consecutive sums $2,\ldots,2D$ cover the residue field. As $Q$ is nonzero of degree less than $p$, they attain a nonzero value. In particular $v_pG=\nu_k$. The reduction of $Y$ is a nonzero scalar times $(Q(i+j))$.

Let $s$ be the least degree present in $P_{p,N}$, so $e=\deg Q=D-s\le D-1$. For a degree-$e$ polynomial with leading coefficient $a$ over a field of characteristic greater than $D$, the matrix of its sums at $D$ distinct row and column nodes has rank $e+1$. Factor it through the two Vandermonde matrices of powers $0,\ldots,e$. The middle coefficient matrix has zero entries beyond its antidiagonal and antidiagonal entries $a{e\choose j}$, all nonzero. This proves the rank formula including when some individual sums are zero. In particular
$$
                   \operatorname{rank}_{\mathbf F_p}Y=D+1-s,
 \tag{9}
$$
also after any extension of residue scalars used by the marking. At $s=1$ the determinant of (8) is $K_D([X]P_{p,N})^D$ before the common unit rescaling. At $s\ge2$ it vanishes. The rank formula also gives $v_p(\det Y)\ge s-1$ whenever the integer determinant is nonzero. For each fixed prime on sufficiently deep circles the unique minimizing index is $d_p$, proving both directions at large common depth. In particular $D$ may be taken fixed during this deepening.

## The first term outside the polynomial subspace

The series $f$ has order $d$ because the inner coordinate has a nonzero linear term. It has infinitely many nonzero coefficients. Otherwise, reverting the coordinate gives an identity of formal series $F_p(T)=P(\log(1+T)/\log u_p)$ with a nonconstant polynomial $P$. On closed disks of radii $\rho<1$ with $\rho$ increasing to one, the Gauss norms of $\log(1+T)$ tend to infinity. For instance its coefficients at $p^j$ have absolute value $p^j$. For sufficiently large norms the top term of the polynomial is strictly dominant, by multiplicativity of the Gauss norm. This contradicts boundedness of the integral series $F_p$. This reasoning is valid in the finite local coefficient field of the marking.

For $t\ge d$ set $M_t=((i+j)^{D-t})_{1\le i,j\le D}$. For the analytic sum matrix $A(N)=\sum_{t\ge d}c_tN^t M_t$, set $e=D-d$ and use the rational subspace
$$
              U=\operatorname{span}_{\mathbf Q}\{(i^j)_{i=1}^D:0\le j\le e\}.
$$
Its dimension is $r=e+1$. With respect to the ordinary rational dot product we have $\mathbf Q^D=U\oplus U^\perp$. For $d\le t\le D$ the matrix $M_t$ has image in $U$ and kills $U^\perp$. The matrix $M_d$ has image exactly $U$, by the same Vandermonde factorization over $\mathbf Q$. Its restriction as a form on $U$ is nondegenerate. This last assertion uses that the standard dot product on the rational $U$ is nondegenerate, or equivalently that $\ker M_d=U^\perp$.

Take any rational bases of these two spaces and perform the corresponding simultaneous row and column change. The upper left block has leading term $c_d N^d M_d|_U$, nonsingular at that order. The mixed blocks have orders at least $t_*$. The lower right block has leading term
$$
                          c_{t_*}N^{t_*} M_{t_*}|_{U^\perp}.
$$
It is nonsingular there. In fact, writing $a=t_*-D>0$, the real matrix $M_{t_*}$ is positive definite by
$$
 \sum_{\ell,j}z_\ell z_j(\ell+j)^{-a}
   =\frac1{\Gamma(a)}\int_0^\infty x^{a-1}
                  \left(\sum_{\ell=1}^D z_\ell \exp(-\ell x)\right)^2\,dx>0
 \tag{10}
$$
for nonzero real $(z_i)$. Independence of the exponentials follows by substituting $w=e^{-x}$ into their polynomial. In particular the restricted determinant in the rational basis is a nonzero rational number, and remains nonzero over the local coefficient field. The correction to the lower block in its Schur complement has order at least $2t_*-d>t_*$. Thus the exact determinant order of $A(N)$ is $dr+(D-r)t_*$. The empty complementary block at $d=1$ gives the same conclusion directly. Subtracting $Dd$ gives (4). At $d=1$, entrywise division by $f(N)$ gives the limiting matrix $M_1$, proving the unit limit (5) with the baseline (2).

At an ordinary prime the relative error at a sampled entry is $O(p^{N/h})$, and at $q_N$ it is $O(p^N)$. For fixed $D$ these errors vanish to arbitrarily high order in the parameter along $v_pN\to\infty$, since $N/(2D)$ divided by $v_pN$ tends to infinity. Taking determinants preserves the finite leading terms just computed. Also $x_h/q_N\to h^{D-d}$ for every displayed $h$. These limiting values are integers with gcd one because consecutive nodes include $2,3$. Their minimum $p$-valuation is zero. Consequently $v_p G=v_p(q_N)$ eventually at each fixed $p$, proving the slope assertion for $\det Y$. At the simple witness $19$, (5) proves eventual nonvanishing of the rational determinant for each fixed $D$.

For example, fix a finite set $S$ of retained primes of multiplicity between $2$ and $D$ and deepen the same scales at $S$ and $19$. Write $h_{\rm rec}=\log\max_{2\le h\le2D}|x_h/G|$. Hadamard's inequality on the primitive matrix gives the common-divisor estimate
$$
 D h_{\rm rec}\ \ge\
 \sum_{p\in S}(d_p-1)(t_{*,p}-d_p)v_pN\log p-O_{D,S}(1).
 \tag{11}
$$
The proof uses nonvanishing at $19$ and the integrality of the one determinant. This calculation gives an exact gain from the common denominators at fixed $D,S$. The constant in (11) depends on the succeeding coefficients of the original local transforms. A uniform strict improvement in the factorial-window height bound of the [signed logarithmic projector](../notes/2026-12-12-an-exterior-denominator-free-logarithmic-projector-and-the-projective-height-cost-of-multiple-native-zeros.md) would require additional control as the window grows. No infinitude of usual primary finiteness follows from (11) alone.
