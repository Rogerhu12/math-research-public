# R2250 — Prime rescaling of the actual windows and a critical height upper bound for mass-one tests

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-prime-rescaling-of-the-actual-windows-and-a-critical-height-upper-bound-for-mass-one-tests.md)。以下保留全部证明正文。

# Prime rescaling of the actual windows and a critical height upper bound for mass-one tests

Use the original $C=s_{225}$, $V=a_{5625}/a_{5625}(0)$ and their full positive derivative ratios $q_n$. Take $\mathcal T_m$ to be all the retained ordinary and inert primes up to $m$ together with the ordinary simple witness $19$. Put $N_0=(m+1)!$ or $N_0=\operatorname{lcm}(1,\ldots,m+1)$. There is an absolute positive proportion of the primes
$$
                       m^{16}<l\le 2m^{16}                           \tag{1}
$$
at which the common scale $N=lN_0$ has the properties below. In particular the change in $\log N$ is only $O(\log m)$, and every local radial valuation $k_p=1+v_pN$ is unchanged in the window.

* After removal of their local common content, the genuine $q_{aN}$, $1\le a\le m$, yield scalar multiplier lattices with the determinant estimate (6) below, uniformly as the window grows and without the valuation of any unknown central derivative in the constants.
* There are $m+1$ rational bases $b_i$ which are units at all $p\in\mathcal T_m$, and rational weights $h_i$ integral there with $\sum_i h_i=1$, for which the positive-weight test coordinates
$$
       x_a=q_{aN}\sum_{i=0}^m h_i b_i^{aN},\qquad 1\le a\le m      \tag{2}
$$
have joint absolute logarithmic projective height at most
$$
       m\sum_{p\in\mathcal T_m} k_p\log p
                          +O\big(m^{3/2}\sqrt{\log(2m)}\big).        \tag{3}
$$
The ratio $q_{aN}$ in (2) is unaltered. The multiplier has mass one and is a unit at each test place. In particular the actual true first derivative still has the [signed integral reading](../notes/2026-12-12-an-exterior-denominator-free-logarithmic-projector-and-the-projective-height-cost-of-multiple-native-zeros.md), nonzero at the witness, with the asserted multiple-zero divisibility at all other places.

For the factorial window (3) gives $h(x)\le m^2\log m+O(m^2)$. If only finitely many usual primary groups are finite, the matching lower estimate from the signed test gives $m^2\log m-O(m^2)$ for **every** admissible mass-one vector, also at each scale (1). Thus the leading constant one is attained in this alternative. For the lcm window (3) is $(2+o(1))m^2$. The corresponding multiple-zero lower bound under the same hypothesis is $(3/2-o(1))m^2$.

## The degree and distance bounds at a moving window

Use the marked trivial-tame analytic ratio $F_p(T)$ and local generator $u_p$ of [the upper bound on the whole initial face](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md). Thus $F_p$ has integral coefficients in the unramified marking and $v_p(\log u_p)=1$. Define $\nu_{p,r}=\min_i(v_p([T^i]F_p)+ri)$ for integers $r\ge1$. Write $b_p=v_p(q_{e_p})$, $e_p=p-\chi_K(p)$. At every $r\ge1$ the indices attaining the minimum are at most $b_p<p-1$ and $b_p\ll p$. This also works for the calculation at $19$ on the present sufficiently deep balls: the genuine linear coefficient at this fixed place is nonzero so that for large $m$ the only minimizing index at $r\ge k_p$ is one. For this place use degree bound $b_{19}=1$ on the balls used below. Consequently
$$
                  0\le\nu_{p,k+j}-\nu_{p,k}\le b_pj
                         \qquad(j\ge0,\ k=k_p).                     \tag{4}
$$

For $j=v_p(a)$ and $c=a/p^j$ use the one-variable function
$$
 H_{p,j}(X)=p^{-\nu_{p,k+j}}
      F_p\big(\exp(p^jN_0\log u_p\;X)-1\big)
$$
on the closed unit disk. It has integral Tate coefficients, Gauss norm one and reduction of degree at most $b_p$. Indeed the inner coordinate, divided by $u_p^{p^jN_0}-1$, is an integral Tate series reducing to $X$: the higher terms of the exponential divided by its first-degree scale have positive valuation at these odd primes. The reduction is therefore the same nonzero initial polynomial as in the cited calculation. By preparation in the Tate algebra, $H_{p,j}$ is a Gauss-unit factor times a monic polynomial of degree at most $b_p$ whose roots have absolute value at most one. The Gauss-unit factor has valuation zero at every point of the closed disk. For any rational integer $l$ which is a unit at $p$ the valuation of $H_{p,j}(cl)$ is the sum of the distances $v_p(cl-\alpha)$ over these roots, counting multiplicity. The signed and ordinary formulas give
$$
 v_p(q_{a l N_0})=\nu_{p,k+j}+v_p(H_{p,j}(cl)).
$$
The ordinary Euler correction is a unit. All actual sampled ratios here are nonzero on the indicated windows.

For $v$ ranging over $\mathbf Z_p^\times$ and a fixed integral algebraic $\alpha$, the condition $v_p(cv-\alpha)>i-1$ for an integer $i\ge1$ lies in at most one unit class modulo $p^i$: any two solutions differ by an element of integral valuation at least $i$. This formulation allows roots in ramified extensions. It gives Haar mean at most $p/(p-1)^2$ for the nonnegative distance by summing over $i$. We next implement this estimate on the same small primes $l$ for all the places and rows, retaining a second-moment bound across places.

## A positive proportion of prime multipliers

Put $U=m^{16}$, $D=m^4$, $J_p=\lfloor\log_p D\rfloor$, and sample $l$ uniformly among the rational primes in $(U,2U]$. For each of our roots the condition $v_p(cl-\alpha)>J_p$ removes at most one class modulo $p^{J_p+1}>D$, hence at most $O(U/D+1)$ integers in the interval. There are at most $\sum_{p\in\mathcal T_m}m b_p=O(m^3)$ such root tests over all rows and places. The prime number theorem therefore shows that the union of these deep exceptions has relative size $O((\log m)/m)$.

For the remaining distances majorize each one by the sum of its first $J_p$ congruence indicators in the preceding paragraph. Let $X_{p,a}$ be the sum of all these truncated indicators for the roots in row $a$ at $p$ (defined on the full sample space). For a reduced residue modulo $d\le D^2=\sqrt U$, the Brun–Titchmarsh inequality and the prime number theorem give probability $O(1/\varphi(d))$. We use the classical bound for an interval of length $U$ from [H. L. Montgomery and R. C. Vaughan, *The large sieve*, 1973](https://doi.org/10.1112/S0025579300004708). Thus
$$
 \mathbf E X_{p,a}\ll b_p/p,\qquad
 \mathbf E X_{p,a}^2\ll b_p^2/p,\qquad
 \mathbf E(X_{p,a}X_{r,a})\ll b_pb_r/(pr)\quad (p\ne r).
$$
For the second estimate the intersection of two classes at the same prime is empty or one class at the larger of their depths, and $\sum_{i,j\ge1}1/\varphi(p^{\max(i,j)})\ll1/p$. At two distinct primes CRT gives the product modulus, which stays at most $D^2$. No independence of the sampled primes is assumed.

Let $S_a=\sum_p X_{p,a}\log p$. The estimates $b_p\ll p$ and $\sum_{p\le m}\log p=O(m)$ give
$$
        \mathbf E\sum_{a\le m} S_a\ll m^2,\qquad
        \mathbf E\sum_{a\le m} S_a^2\ll m^3\log(2m).
$$
Indeed the diagonal terms in the square for one row cost $\ll\sum_{p\le m}p(\log p)^2\ll m^2\log(2m)$; the off-diagonal terms cost $O(m^2)$. Markov's inequality with a sufficiently large absolute constant and removal of the deep exceptions give a positive proportion of $l$ satisfying both bounds without expectations and detecting every distance by its truncated indicators.

For these $l$ put $\Delta_{p,a}=v_p(q_{aN})-\nu_{p,k_p}$. Every $\Delta_{p,a}$ is nonnegative. By (4) and the root bounds just proved,
$$
       \sum_{p,a}\Delta_{p,a}\log p\ll m^2,\qquad
       \max_{a\le m}\sum_p\Delta_{p,a}\log p
                        \ll m^{3/2}\sqrt{\log(2m)}.                 \tag{5}
$$
In the first bound the radial contribution is $\sum_p b_p v_p(m!)\log p\ll m^2$. For one row it is at most $(\max_{p\le m} b_p)\log a=O(m\log(2m))$. The maximum remaining row contribution is bounded by $(\sum S_a^2)^{1/2}$. Finally the minimum of the actual $v_p(q_{aN})$ over the $m$ rows is exactly $\nu_{p,k_p}$: the first $p-1$ rows detect a nonzero polynomial of degree $<p-1$, also after the unit rescaling by $l$.

For the homogeneous local lattice $\mathcal L_p$ of arbitrary integral multiplier columns before imposing their mass, take the raw coordinates $p^{-\nu_{p,k_p}}q_{aN}$. Its determinant satisfies the uniform formula
$$
 \sum_{p\in\mathcal T_m}\log[\mathbf Z_p^m:\mathcal L_p]
     ={m\choose2}\sum_{p\in\mathcal T_m} k_p\log p
       +\sum_{p\in\mathcal T_m}\sum_{j=0}^{m-1}v_p(j!)\log p
       +O(m^2).                                                     \tag{6}
$$
Indeed the first two terms are the exact local multiplier determinants, by the binomial basis on the nodes $1,\ldots,m$ as in the signed projector. The error is precisely the nonnegative total of $\Delta_{p,a}\log p$ in (5). This argument needs neither uniform leading-coefficient valuations nor prior entry into the final Newton face at the varying places.

## Realization of small primitive coordinates with mass one

Set $G_0=\prod_{p\in\mathcal T_m}p^{\nu_{p,k_p}}$ and $z_a=q_{aN}/G_0$. Then $v_p(z_a)=\Delta_{p,a}$. For each row choose a positive integer $y_a$ in the simultaneous classes
$$
             y_a\equiv z_a\pmod {p^{\,km+v_p(m!)+\Delta_{p,a}}}
                   \qquad(p\in\mathcal T_m,\ k=k_p)
$$
and no larger than the product of the moduli. The ratios $w_a=y_a/z_a$ are units, and $w_a-1$ belongs to $p^{km+v_p(m!)}\mathbf Z_p$ at every selected prime. Set $w_0=1$. We show that all these rational values are exactly one permitted multiplier with total mass one.

At a fixed $p$, use the $(m+1)$ test units $\alpha_j=1+p^k j$, $0\le j\le m$. The square matrix $(\alpha_j^a)_{0\le a,j\le m}$ has integral column lattice containing $p^{km+v_p(m!)}\mathbf Z_p^{m+1}$. Indeed expansion in $\binom a i$ is an integral unimodular change of rows. It leaves a diagonal of $p^{ki}$ times the power moment matrix $(j^i)$. The latter contains $p^{v_p(m!)}\mathbf Z_p^{m+1}$ by interpolation on $0,\ldots,m$. The column for $j=0$ is the vector of ones. It follows that the extended vector $(w_0,\ldots,w_m)$ lies in this lattice.

Since $N$th powers of local units fill $1+p^k\mathbf Z_p$, choose for each column local unit roots of the $\alpha_j$ at all the places. Choose one tuple of rational bases $b_j$ by simultaneous weak approximation to these roots, taking $b_0=1$. Approximate sufficiently closely that each new local matrix $((b_j^N)^a)$ has exactly the old column lattice: the product by the inverse old matrix is then the identity modulo $p$ in the column change of basis. The common matrix is nonsingular. Solving it over $\mathbf Q$ for the extended rational vector gives rational $h_j$ integral at every selected place, and the row $a=0$ gives $\sum h_j=1$. Thus (2) equals $G_0 y_a$ exactly in all rows.

The primitive projective height is at most $\log\max_a y_a$. Taking logs of the rowwise products of moduli and using (5) proves (3), since $\sum_p v_p(m!)\log p\le\log(m!)$. In the factorial window $\sum_p k_p\log p\le\log((m+1)!)+\sum_{p\le m}\log p=m\log m+O(m)$. In the lcm window use $\log\operatorname{lcm}(1,\ldots,m+1)=(1+o(1))m$ and the prime number theorem. For both choices the lower proof using the signed projector is unchanged at $lN_0$: every $k_p$ and tame divisibility remains the same and the split Euler errors only improve.

The upper bound uses actual positive-weight samples, retains the unit normalization and belongs to the class for which the signed reading is nonzero at $19$. Its leading constant in the factorial window is one. A proportional saving in that constant would force positive upper weighted logarithmic density of finite whole primary groups; the construction above does not furnish such a saving.
