# R3181 — The exact original central order in the pole and zero distances of a moving multiplier at a fixed point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-original-central-order-in-the-pole-and-zero-distances-of-a-moving-multiplier-at-a-fixed-point.md)。以下保留全部证明正文。

# The exact original central order in the pole and zero distances of a moving multiplier at a fixed point

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $G$ the original marked function, with additive expansion $\sum_{n>0}a_n z^n$ in the invariant differential. Fix a sufficiently large split prime $p$, a connected mark, and $e=p-1$. Put $d=\operatorname{ord}_0 C_p$ for the actual trivial tame series with $[1+p]=1+X$. Thus $d$ is finite and at least two by the [nonzero first derivative theorem](../notes/2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md). The integer
$$
                  b=v_p\big([X^d]C_p\big)
$$
is finite and nonnegative. All valuations have $v(p)=1$.

Fix $1\le h\le4$ and a nontorsion $U$ in the kernel of reduction in $A(\mathbf Q_p)$. Take $w=\log_A U$, $u=v(w)\ge1$. One can take $U=[\#A(\mathbf F_p)]P$ for any fixed nontorsion $P\in A(\mathbf Q)$. Vary the **multiplier** $x$ on the open disk $|x-\epsilon|<1$ of a primitive $e$th root of unity $\epsilon$. Consider the actual inverse evaluated at this point:
$$
                     L_h(x,U)=\sum_{n>0}\frac{a_n w^n}{(x^n-1)^h}.
                                                                    \tag{1}
$$
At integral CM multipliers in this disk not roots of unity this is the zero-constant formal inverse of $(\rho_x-1)^h$ evaluated in its small convergence disk. No integrality on the full formal group is assumed.

For every sufficiently large $r$, put $N_r=e p^r$ and let $\lambda=\epsilon\xi$ for any primitive $p^r$th root $\xi$. Then (1) has a pole of exact order $h$ there. Its leading coefficient in $(x/\lambda-1)^{-h}$ has valuation
$$
             A_r=(eu-1)p^r+(d-h)r+1+d+b.                            \tag{2}
$$
In the disk $v(x/\lambda-1)>1$ there are precisely $h$ zeros; they are all simple and all have the same valuation distance
$$
                         D_r=v(x/\lambda-1)=(A_r-6u)/h.              \tag{3}
$$
In particular both
$$
              A_{r+1}-pA_r,\qquad D_{r+1}-pD_r
$$
tend to $+\infty$ for $d<h$, are eventually constant for $d=h$ and tend to $-\infty$ for $d>h$. This removes the linear scale of the logarithm of the point. For $h=4$ the first alternative at infinitely many distinct split primes would prove finiteness of the whole usual primary at these primes on this one fixed rank-two curve.

The polar assertion (2) holds also for every fixed nontorsion $P\in A(\mathbf Q)$ itself on any fixed nilpotent residue branch of the inverse transport, with $u=v(\log_A P)$. The zeros law (3) on a branch with exactly one primitive old pole at the first step and none at the initial point has $6u$ replaced by $-u$. We give the precise continuation and proof below.

## Meromorphic continuation and the leading term

The additive coefficients satisfy $v(a_n)\ge-v(n!)\ge-n/e$ since the invariant derivation is integral at good primes and $G$ is integral near $O$. Also $a_n=0$ off multiples of six, and $a_6$ is a unit after fixed exclusions by the nonzero first lattice moment. The function $(\log(x/\epsilon))^hL_h(x,U)$ is analytic on the whole disk. Indeed for $e\nmid n$ the denominators are units there. On a closed subdisk $|x/\epsilon-1|\le R<1$ and $e\mid n$, the regular ratio
$$
 \frac{\log(x/\epsilon)}{x^n-1}
       =\frac1n \frac{\log(1+(x^n-1))}{x^n-1}
$$
has norm at most $C_R |1/n|$ by the logarithm series. This proves normal convergence after multiplication, including at the roots of unity. At a primitive $N_r$th root as specified, the top polar coefficient is precisely
$$
                   B_r(w)=\sum_{j\ge1}\frac{a_{jN_r}w^{jN_r}}{(jN_r)^h}. \tag{4}
$$

For a positive multiple $n$ of $e$ the ordinary moment identity gives
$$
                v(n!a_n)=v\big(C_p((1+p)^n-1)\big).
$$
Indeed the differential period is a unit and the unit restriction multiplies the derivative by $1-\pi^{n+1}/p$, also a unit for positive $n$; see the [fixed comparison](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md). For $n=N_r$ and $r$ large the right side is $b+d(1+r)$ by the leading term, and $v(N_r!)=p^r-1$. Thus the first term of (4) has exactly valuation (2). The terms $j\ge2$ have valuation at least
$$
                jN_r(u-1/e)-h(r+v_p j).
$$
Their infimum exceeds $A_r$ by a quantity tending to infinity linearly in $N_r$, since $u-1/e>0$. This proves the pole assertion.

## Zeros on the outer parameter disks

Write $y=x/\lambda-1$ and work on $v(y)>1$. For $n$ not divisible by $N_r$, the denominator $x^n-1$ has constant valuation there, at most $1/e$, since $\lambda^n$ is either nontrivial of $p$-power order or has a nontrivial prime-to-$p$ part. The sum of these terms has constant valuation $6u$; the $n=6$ term has a unit denominator and every term with $n\ge12$ has larger valuation by $n(u-1/e)-h/e>6u$. Its ratio to the constant $a_6 w^6/(\lambda^6-1)^h$ reduces to one on this disk.

For the terms with $N_r\mid n$, multiply by $y^h$. The factors $((1+y)^n-1)/(ny)$ are units reducing to one uniformly, by the binomial or logarithm series. By (4), this block divided by $a_{N_r}w^{N_r}/N_r^h$ also reduces to one. Thus cancellation requires exactly $hv(y)=A_r-6u$. For large $r$ choose a scale $s$ of this valuation divided as $v(s)=(A_r-6u)/h$. On $y=sY$, $|Y|\le1$, the normalized analytic series $y^h L_h$ reduces to a binomial with nonzero constant and degree-$h$ terms only. It has $h$ simple nonzero roots over the residue field since $p>h$. Hensel lifting gives precisely the asserted roots; points off this circle in the stated disk were excluded by the two valuations.

## Transport on a fixed residue branch

For a rational nontorsion $P$ write $P=T+U$ with $T$ its prime-to-$p$ torsion lift of the reduction. This is possible for all sufficiently large split $p$ because the rational three-torsion and Hasse's bound give $p\nmid\#A(\mathbf F_p)$. Namely divisibility by $p$ would force $\#A(\mathbf F_p)=p$. Let $I=\operatorname{Ann}_{\mathcal O_K}(T)$ and fix any $c\bmod I$ with $c^J=0\bmod I$ for some $J\ge1$. The branch consists of the CM multipliers $\alpha\equiv c\bmod I$ with $\alpha$ in the indicated disk, excluding roots of unity. They exist and approximate every $\mathbf Q_p$ parameter in this disk by CRT. Set $T_j=[c^j]T$ and use the exponential on the formal disk for $U_j(x)=\exp_A(x^j w)$, where now $w=\log_A P$. The branch continuation is
$$
 L_h(x,U)+(-1)^h\sum_{j=0}^{J-1}\binom{j+h-1}{h-1}
                  \big(G(T_j+U_j(x))-G(U_j(x))\big).                \tag{5}
$$
Indeed the difference between the two transported orbits vanishes from step $J$ onward, so the inverse on their difference is the finite nilpotent expansion of $(S-1)^{-h}$ with forward shift $S$. Formula (5) agrees with the formal inverse after entering the kernel and pulling back successively. Every correction in (5) is analytic in $x$ on the disk: if $T_j$ coincides with an old pole, $x^j w$ is nonzero of constant absolute value; otherwise the reduction is disjoint from the poles by injectivity on prime-to-$p$ torsion. Hence (2) is unchanged on every such branch.

For the [positive-density two-step input](../notes/2026-12-13-independently-prescribed-two-step-poles-of-the-original-inverses-on-actual-nontorsion-points-at-a-positive-density-of-ordinary-primes.md), when $T_0$ is not a pole, $T_1$ is a pole and $T_2=O$, take $J=2$. Only the first-step correction has negative valuation, exactly $-u$ since the multiplier $h$ and the residue of $G$ are units. On the smaller disk at $\lambda$ its principal term is a nonzero constant times $1/(xw)$. This replaces the regular block of valuation $6u$ by one of valuation $-u$, still constant after normalization and reduction. The same zero count gives $D_r=(A_r+u)/h$. Even though individual branches can differ in size at all admissible integral parameters, the polar slopes agree.

Both the pole law and the distance law here concern variation of the multiplier. They are distinct from a growth test obtained by letting the point itself approach a boundary of the formal group. No reverse estimate for the slope at infinitely many $p$ is supplied.
