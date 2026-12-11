# R2008 — The exact Frobenius unit of the full angular trace and the elimination of the varying reference

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-frobenius-unit-of-the-full-angular-trace-and-the-elimination-of-the-varying-reference.md)。以下保留全部证明正文。

# The exact Frobenius unit of the full angular trace and the elimination of the varying reference

**已证明的中间结论。主问题尚未完成。**

Use [R1993](../notes/2026-12-11-the-entire-original-angular-class-on-the-affine-curve-of-coefficient-144-and-the-sharp-elliptic-denominator.md), with $p$ sufficiently large and inert. The target is still the curve with coefficient $225$. Our calculation is on
$$
      E:y^2=x^3+144,\qquad \omega=dx/(2y),\qquad
      \pi^*\omega=10c_0 f^0\,dq/q,\quad c_\pi=\deg(\pi)/(10c_0),
      \quad \Pi=[p+1]\pi .
$$
Write $\mathcal W=\Pi_*(V f^0\,dq/q)$, $\mathcal Y=\Pi_*Y$ for the full original input of R1993 (2), and $\mathcal B$ for its rational functional (6). Thus $\mathcal Y=d\mathcal Z-\beta_*\mathcal W$ on the affine tube. The following removes all the coefficients of the varying second column, even at arbitrarily high precision.

Set
$$
        b_j=(-36)^j\binom{2j}j,\qquad
        A_h=(p^{2h}-1)/6,\quad B_h=(p^{2h+1}+1)/6,\quad h\ge0.
$$
There is an explicit $p$-adic unit $\kappa_p\in\mathbf Z_p^\times$, given to successively increasing precision by
$$
 \begin{split}
    \kappa_p &\equiv b_{A_h}/b_{B_h}\pmod {p^{2h+1}},\\
    \mathcal W&=(p+1)c_\pi\kappa_p\, x\omega+dG,\\
    \boxed{\displaystyle\beta_*=
       -\frac{\mathcal B(\mathcal Y)}{(p+1)c_\pi\kappa_p}.}           \tag{1}
 \end{split}
$$
Here $G$ is overconvergent on the affine tube of $E-\{O\}$. In particular there is no additional $\omega$ component in the second formula. The ratios in the first formula can be formed solely from products of $p$-units.

## An explicit lift on a smaller affine

First delete the three points $y=0$ as well as $O$. On the tube of this good affine take
$$
    \phi^*x=x^p,\qquad
    \phi^*y=y^p(1+J/y^{2p})^{1/2},\qquad
    J=(y^2-144)^p+144-y^{2p}.
$$
The coefficients of $J$ are divisible by $p$. The indicated square root reduces to one. We prove
$$
                     \phi^*\omega/p=\kappa_p x\omega+dH .          \tag{2}
$$
For this calculation the coefficient $\kappa_p$ is initially unknown. The expansion on the left is
$$
    x^{p-1} y^{1-p}\sum_{n\ge0}
                    \binom{-1/2}n J^n y^{-2pn}\omega.
$$
Since $p-1\equiv1\bmod3$, the factor $x^{p-1}$ is $x(y^2-144)^{(p-2)/3}$. The $n$-th term is therefore a linear combination of $\xi_j=x y^{2j}\omega$, $j\in\mathbf Z$, with coefficients in $p^n\mathbf Z_p$ and $|j|\le 3p(n+1)$. For every integer $j$,
$$
         d(x^2 y^{2j+1})=(6j+7)\xi_{j+1}-432(2j+1)\xi_j .          \tag{3}
$$
Reduce toward $j=0$ in either direction. The products of successive ratios in this reduction have valuation bounded below by $-O(1+\log_p(2+|j|))$ for initial index $j$. Indeed in each interval of consecutive steps the two arithmetic progressions have counts of multiples of $p^b$ differing by at most one, since their steps are units, and no factor is zero. The extra single denominator for a primitive in (3) has the same bound. Hence both the scalar series and the primitive series converge, the latter with linear growth of valuations in the Laurent degree for fixed $p$. This proves (2) with $H$ overconvergent. In particular no lift of Frobenius on the whole proper curve is assumed.

## Extracting the scalar at the deleted origin

Use the parameter $t$ near $O$ with $x=t^{-2}$ and $y=-t^{-3}(1+144t^6)^{1/2}$. Thus
$$
              \omega=\sum_{j\ge0} b_j t^{6j}dt .
$$
The lift just chosen sends $t$ to $t^p$ on the outer annulus. Indeed this has the required $x$ coordinate, and the quotient of the resulting $y$ coordinate by $y^p$ is the square root congruent to one. Equivalently compare (2) directly in the $p$-adically completed Laurent ring. The coefficients of $H$ there have a common valuation lower bound by the proof of (3), since the expansions of the individual monomials have integral coefficients. In degree $t^{p^{2h+1}-1}dt$ we obtain
$$
                 b_{A_h}-\kappa_p b_{B_h}
                      =p^{2h+1}[t^{p^{2h+1}}]H.                  \tag{4}
$$

Let $d=(p+1)/6$. The base-$p$ digits of $A_h$ consist of $h$ repeated pairs $(d-1,p-d)$ from the high end, and $B_h=p A_h+d$. In doubling either integer there are exactly $h$ carries, so both binomial valuations are $h$ by the factorial valuation formula. Thus (4) already proves convergence of the unit ratios to $\kappa_p$. To obtain the claimed precision define $U(s)=\prod_{1\le i\le s,\ p\nmid i}i$. As $2d<p$, removing the multiples of $p$ gives exactly
$$
       b_{A_h}/b_{B_h}
               =(-36)^{A_h-B_h}\frac{U(B_h)^2}{U(2B_h)}.          \tag{5}
$$
Put $P=p^{2h+1}$. The difference $B_{h+1}-B_h$ is a multiple of $P$, so the additional complete blocks in the numerator and denominator have identical products modulo $P$. The exponent change on $-36$ is a multiple of $\varphi(P)$, since $A_{h+1}-A_h=p^{2h}(p^2-1)/6$ and $6\mid p+1$. Consecutive quotients thus agree modulo $P$, proving the precision in (1) for the limit. For example at $h=0$ the reciprocal of the first digit of $\kappa_p$ is $b_d$, as required by the Cartier calculation.

## The actual modular trace

On the preimage under $\Pi$ of the affine tube the elliptic curve in the modular problem is ordinary away from cusps by R1993. Moreover $\pi$ avoids the residue disks of all of $E[p+1]$, hence in particular $O$ and the three points where $y=0$. Let $F_X$ be the canonical quotient on the ordinary modular curve at level $\Gamma_0(N)$, composed with the forgetful map from the fine curve. Use the $\Gamma_0(N)$ version of $\pi$ after this quotient. The map $F_X$ lifts Frobenius on the special fiber, and at the width-one cusp it replaces $q$ by $q^p$. Consequently
$$
     W=Vf^0\,dq/q=\frac{1}{10c_0 p}(\pi\circ F_X)^*\omega .
$$
Here the formula follows by the canonical pullback convention for weight two, or at the cusp using R1993 (3). Since $\pi$ is rational, the two maps $\pi\circ F_X$ and $\phi\circ\pi$ have the same reduction, including the transported cyclic subgroup. Their difference in the group law of $E$ lands in the formal neighborhood of $O$. The formal logarithm for $\omega$ of that difference is an analytic primitive of
$$
               (\pi\circ F_X)^*\omega-\pi^*\phi^*\omega .
$$
Indeed the difference has parameter divisible by $p$ on the indicated integral tube and the invariant differential is additive under the group law. The argument also works at the cusps, using the canonical Tate quotient.

Trace this equality and (2) under $\Pi$. Traces of functions and differentials commute with differentiation as in R1993, and $\pi_*\pi^*$ multiplies by $\deg\pi$ on the indicated domain. For a positive integer $a$ one has $[a]_*(x\omega)=a x\omega$. In fact the only possible pole is a double pole at $O$ with leading coefficient $a$ in logarithm coordinate, since only the inverse branch through $O$ has a pole. The difference is holomorphic and is zero by the distinct eigencharacters of $x\omega$ and $\omega$ under a primitive cube root of unity. This proves the middle identity of (1) with an analytic primitive on the closed affine tube.

The primitive is overconvergent as well. For instance in the puncture parameter its negative coefficients are obtained from the overconvergent differential by division by the nonzero indices, with only logarithmic loss. The ordinary primitive extension argument at the end of [R1984](../notes/2026-12-11-the-full-angular-primitive-from-the-three-exact-backtracking-multiplicities-at-every-inert-prime.md) applies directly with this one removed disk. Equivalently subtract the convergent polar tail by functions with only that pole and bounded remaining pole order, then extend the bounded part on the proper curve as there. Now apply $\mathcal B$, which kills such exact forms by R1993, to finish (1).

Thus the numerator for the original angular class may be used at all precisions with a known, nonzero, explicitly lifted normalization. This evaluates its reference factor alone. Nonvanishing of the numerator at infinitely many primes is still required.
