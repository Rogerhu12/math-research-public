# R2234 — The sharp factorial scale of a full Amice set by the addition kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-sharp-factorial-scale-of-a-full-amice-set-by-the-addition-kernel.md)。以下保留全部证明正文。

# The sharp factorial scale of a full Amice set by the addition kernel

In the setting of [the four-jet bound](../notes/2026-12-12-two-restricted-powers-force-four-independent-jets-and-a-density-bound-for-complete-ordinary-measures.md) the optimal order threshold for a complete ordinary set of absolute prime density $\Delta$ is
$$
                         \rho\ \ge\ \frac1{1-\Delta}.                \tag{1}
$$
For the lower bound **only the inert restricted power** is required in addition to the specified complete measures and elementary integrality. There is also a factorial statement for arbitrary sets without any density. In particular an ordinary set missing primes of relative density zero has a further dichotomy at order two, depending on a weighted sum over the missing primes.

## A scale without a density assumption

Suppose $D(z)=\sum_{n\ge0}d_n z^n/n!$ is nonzero with rational coefficients, $|d_n|_q\le1$ outside a fixed finite set $S$, and $|d_n|_q\le A_q^{n+1}$ at $q\in S$, with fixed $A_q\ge1$. Put $A=\prod_{q\in S} A_q$. Assume that for arbitrarily large primes $p$ there are $\gamma_p\ne0\bmod p$ such that
$$
                  d_{p+n}\equiv\gamma_p n d_{n-1}\pmod p,\qquad n\ge0,    \tag{2}
$$
with the right side zero at $n=0$. It suffices that each initial range be available at arbitrarily large primes. For a set $\mathcal P$ outside $S$, assume at each $p\in\mathcal P$ that
$$
               D(\Omega_p\log(1+X))\in\mathcal O_{\mathbf C_p}[[X]]
                          \qquad(|\Omega_p|_p=1).                    \tag{3}
$$
Define the part of the ordinary factorial supported on $\mathcal P$ by
$$
                 W(n)=\prod_{p\in\mathcal P}p^{v_p(n!)} .
$$
Then
$$
             \boxed{\displaystyle
               \limsup_{n\to\infty}
                    \left(\frac{|d_n|}{W(n)}\right)^{1/n}
                                  \ \ge\ \frac1{2A}.}                \tag{4}
$$
Here $|\cdot|$ is the real absolute value. In particular (4) applies directly to differences between the physical theta sequence and any proposed replacements with the same restricted power and full integral ordinary measures.

First the formal functions $D,D',D'',\ldots$ are linearly independent over constants. Otherwise there would be a least-degree nonzero $P\in\mathbf Q[X]$ annihilating $D$ under $\partial=d/dz$, since finite linear dependence of rational series descends to the rationals. Its degree must be positive. Equation (2) says that $\partial^pD$ reduces to $\gamma_p zD$ in the Hurwitz ring. Applying $P(\partial)$, dividing by $\gamma_p$ and lifting each fixed coefficient from arbitrarily large primes gives $P(\partial)(zD)=0$. Subtraction of $zP(\partial)D$ gives $P'(\partial)D=0$, a contradiction.

Consider the matrix of the two-variable kernel
$$
               D(z+w)=\sum_{i,j\ge0} H_{ij}z^i w^j,\qquad
                   H_{ij}=\frac{d_{i+j}}{i!j!}.
$$
For each $m$ take rows $I=\{0,\ldots,m-1\}$ and the first $m$ column indices $J$ which increase the column rank on these rows. These exist by the independence just proved. Let $\Lambda_m=\det(d_{i+j})_{i\in I,j\in J}$, and put $a=\sum_{i\in I}i+\sum_{j\in J}j\ge m(m-1)$.

At a prime of (3) substitute $z=\Omega_p\log(1+X)$ and $w=\Omega_p\log(1+Y)$. The whole new kernel is integral, since it is the series of (3) evaluated at $X+Y+XY$. The row change on $I$ is lower triangular invertible over $\mathbf C_p$ with diagonal $\Omega_p^i$. The column change adds earlier columns, acting on the selected columns modulo earlier selected ones by $\Omega_p^j$. This follows from the rank choice on $I$, preserved under the invertible row change. The two triangular matrices need not be integral, but their determinant factors are units. Hence the minor of $H$ on $I,J$ is integral. In raw derivatives this is
$$
   v_p(\Lambda_m)\ge\sum_{i\in I}v_p(i!)+\sum_{j\in J}v_p(j!)
                                      \quad(p\in\mathcal P).
$$
At all other primes outside $S$ the raw determinant is integral. At $q\in S$ its absolute value is bounded by $A_q^{a+m}$. The product formula now gives
$$
      |\Lambda_m|\ \ge\ A^{-a-m}\prod_{i\in I}W(i)\prod_{j\in J}W(j).    \tag{5}
$$

If (4) failed, take $b<1/(2A)$ and $C_0>0$ such that $|d_n|\le C_0 b^n W(n)$ for every $n$. The quotient $W(i+j)/(W(i)W(j))$ is a positive divisor of $\binom{i+j}i$, hence at most $2^{i+j}$. The expansion of the same determinant would give
$$
            |\Lambda_m|\le m! C_0^m(2b)^a
                            \prod_{i\in I}W(i)\prod_{j\in J}W(j).
$$
This contradicts (5), as $\log(m!)=o(a)$. In particular the argument is insensitive to arbitrarily long gaps between successive independent columns.

## Consequences at and below the full split set

For any set $\mathcal P$,
$$
       \log W(n)=n\sum_{p\le n,\ p\in\mathcal P}\frac{\log p}{p-1}
                                   +O(n).                            \tag{6}
$$
Indeed Legendre's formula bounds $v_p(n!)$ between $n/p-1$ and $n/(p-1)$. Sum using the Chebyshev bound and $\sum_p\log p/(p(p-1))<\infty$. Thus (4) proves (1) for an entire $D$, even with $\Delta$ replaced by the lower limit of the sum in (6) divided by $\log n$. To see this directly, if $\rho$ were smaller choose $\rho<\lambda<1/(1-\Delta)$. Cauchy's inequality at radius $n^{1/\lambda}$ gives $\log|d_n|\le(1-1/\lambda)n\log n+O(n)$, contradicting (4). The convention for $\Delta=1$ is that no finite order is possible.

For a subset of split primes put
$$
       L(x)=\sum_{\substack{p\le x,\ p\ {\rm split}\\p\notin\mathcal P}}
                                               \frac{\log p}{p-1}.
$$
By the fixed-progression Mertens estimate,
$$
       \log W(n)=\tfrac12\log(n!)-nL(n)+O(n).                        \tag{7}
$$
Consequently if $L(\infty)<\infty$, a nonzero $D$ as above cannot have $\log^+M_D(R)=o(R^2)$. In fact the latter condition and Cauchy's estimate with $R=t\sqrt n$ for arbitrarily large fixed $t$ imply $(|d_n|/\sqrt{n!})^{1/n}\to0$. Thus a replacement of minimal quadratic error preserving both restricted powers and complete ordinary integrality except at an infinite set of split primes with convergent $L(\infty)$ still has to equal the target. No trace eigenrelation is needed for this rigidity. On the other hand the [critical construction](../notes/2026-12-12-full-ordinary-measures-with-the-original-euler-trace-at-the-critical-split-density.md) attains minimal type with full traces on a relative-density-one subset with divergent $L(x)$, including exact trivial-branch double zeros on that subset. Relative density alone cannot replace the summability hypothesis for this assertion.

## Attaining the factorial scale to within an exponential

Here one can require the complete Euler trace and double zeros on **every** member of any prescribed set $\mathcal P$ of sufficiently large good split primes. Keep the original unit-ball witness at $19$ separately. At the inert places in this last construction we require (2), with the original scalar, and make no additional requirement of full inert interpolation. With these hypotheses there is an integer Hurwitz sequence $\widetilde c_n$ different from the actual $c_n=C^{(n)}(0)$ such that
$$
                  |\widetilde c_n-c_n|\le B^{n+1}W(n)
                             \quad\text{for all }n                  \tag{8}
$$
for a constant $B$ independent of $n$ and the set. The difference $D$ satisfies (2) and (3) and the fixed-place bounds. The actual and artificial sequences have zero constant and support in multiples of six.

For precision, use the positive-class Newton induction (3), trivial-class induction (4), shell reconstruction (5) and the $19$-adic interpolation (6) of the critical construction. At ordinary places outside $\mathcal P$ other than $19$, impose just the physical one-digit identity $d_{n+p}=a_p d_{n+1}$ modulo $p$ on the constructed sequence, when its preceding term exists. At the inert primes impose just the corresponding one digit (2). Here $d$ in these recurrence instructions denotes the new raw sequence. The congruences are compatible with the sixfold support. The value at index $p$ is zero in the inert case, as required. For an individual positive six-divisible index $n$, the logarithm of the product of moduli at these one-digit places is $O(n)$, since only primes through $n+1$ occur. The witness costs $O(n)$ as well. At the places of $\mathcal P$ the new residue costs at most
$$
         k+v_p(k!)+O(1+v_p n),\qquad k=\left\lfloor\frac n{p-1}\right\rfloor
$$
digits for $p\le n+1$ and none for larger primes. The extra first divided-difference digit enforcing unit content is included. The factorial excess above $k$, summed with logarithmic weights, is $O(n)$ by summability of $\log p/(p-1)^2$. The constant and $v_p n$ terms contribute $O(n)$ in total, so (6) gives a combined modulus at most $W(n)\exp(O(n))$. At each step choose a representative within three times that modulus of the physical value, avoiding zero and the physical value. The exact integral measures and their connected trace follow from the same local Newton series and shell reconstruction, which only use the nodes at that prime. This proves (8). The bounds at excluded primes follow from integrality of the new derivatives and the positive local radii of the true series.

In this class of replacements (4) and (8) give the same scale up to fixed exponential factors. In particular for absolute density $\Delta$ the order is exactly $1/(1-\Delta)$, and for the full split set it is two with positive finite type. For this construction minimal quadratic type holds precisely when $L(x)\to\infty$, by (7) and (8) in one direction and by the kernel determinant in the other. The stronger requirement of the original trivial-tame interpolations also at the omitted and inert places has the upper bound of the critical construction, and is not used in (8).

These lower bounds use no assumptions about central nonvanishing. The original positive-degree theta function itself lies at order two of positive type. For that fixed function the argument has yet to separate a simple central zero from a double one at infinitely many primes.
