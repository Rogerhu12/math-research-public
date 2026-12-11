# R1942 — A power saving for complete small subgroup traces and large minors after the primary projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-power-saving-for-complete-small-subgroup-traces-and-large-minors-after-the-primary-projection.md)。以下保留全部证明正文。

# A power saving for complete small subgroup traces and large minors after the primary projection

Keep the coefficient-$225$ curve, the complete old function $G$, and the nonzero cusp period of [the fixed Bianchi correlation](../notes/2026-12-11-a-nonzero-boundary-period-and-explicit-gcd-minors-of-the-entire-original-marked-column.md). For an oriented split prime $(\pi)$ of rational norm $\ell$ put $H_\pi=(\mathcal O_K/\pi)^\times/\mu_6$. We estimate the coefficients after actual summation over an entire subgroup $W\subset H_\pi$. The estimate is simultaneous for every $|W|\le X^{1/3-\epsilon}$ outside a power-saving exceptional set of split primes in $[X,2X]$. In particular, when $q>X^{2/3+\epsilon}$ is a prime divisor of $\ell-1$, it applies to the full kernel of $H_\pi\to (H_\pi)_q$, including all its nonidentity elements.

## A fixed field of coefficients and growing indices

In the preceding construction let $B$ have $B(O)=1$ and nonzero period $L_*$. All its coefficients and $L_*$ belong to a fixed finite Galois extension $F/K$. Choose $e\in F$ such that $\operatorname{Tr}_{F/K}e\ne0$ and $\operatorname{Tr}_{F/K}(eL_*)\ne0$. Such elements exist because the trace pairing is perfect and the union of two proper linear subspaces cannot exhaust $F$. Use the fixed reference $V=\operatorname{Tr}_{F/K}(eB)/\operatorname{Tr}_{F/K}e$ and denote the new nonzero period by $L$. This operation preserves the original $G$, gives $V(O)=1$, and gives $K$-valued primitive correlations
$$
 C_\pi(a)=\frac16\sum_{P\in E[\pi]} V(P)G([a]P).
$$
For rational integer multipliers $s,t\equiv1\bmod990$ all conjugate coefficient characters at these multipliers are $1$. Thus the gcd kernel of the preceding construction is unchanged apart from its single scalar $L$. The complete translated cocycle still has fixed finite coefficients, so there exists one positive integer $D_0$ such that $6D_0 C_\pi(a)/\pi$ belongs to $\mathcal O_K$ for every $\pi,a$. No auxiliary index occurs in this denominator. The cocycle formula and its denominator proof only need that $\pi$ is prime to $990$: at any initial state the two one-variable corrections die separately under the two zero masses, whether or not $\pi$ fixes the individual marks.

Fix $0<\epsilon<1/3$ and put $\kappa=\epsilon/30$, $Z=X^\kappa$, $D=X^{1/3-\epsilon}$. For indices use the distinct rational primes $s_1,\ldots,s_k\in[Z,2Z]$ congruent to $1\bmod990$. The prime number theorem in this fixed progression gives $k\asymp Z/\log X$. For any subgroup $W\subset H_\pi$ write
$$
       C_\pi^W(a)=\sum_{h\in W} C_\pi(ha).
$$
This sum is an entry on the actual quotient. Put $M_{ii}=1$ and $M_{ij}=1/(s_is_j)$ for $i\ne j$. The full fixed-mark calculation at the single multiplier $v=s_i/s_j$ is
$$
      6C_\pi(v)/\ell=-L M_{ij}+O(Z^5/\sqrt X).                      \tag{1}
$$
For an explicit uniform error, apply the stated formula (3) of the preceding construction after canceling the common factor of $s_i,s_j$. There are $O(s_i^2s_j^2)$ weighted pairs of inverse-image marks, with weights $O(1/(s_is_j))$, for distinct indices. The reduced zeta value at their difference is $O(s_i s_j)$ and the two remaining zeta values are $O(\max(s_i,s_j))$. Indeed an exact $m$-division point different from $O$ has distance $\gg1/m$ from $\Lambda$ and $Z$ has a simple pole there and is bounded away from it. The point orders are divisors of fixed multiples of the indicated integers; applying $\pi$ preserves nonzero points of these orders. This gives $O(Z^5)$ for the finite ray coefficient multiplying $\pi$. For equal indices the fixed diagonal formula suffices.

## Removing every other member of the subgroup

For each $h\ne1$ in $W$ use any representative $a$ modulo $\pi$ of the class $hv$. Perform the nearest Eisenstein integer algorithm on $(\pi,a)$. Each Euclidean step, with nonzero remainder $r$ and coefficient $u$ such that $r\equiv ua\bmod\pi$, contributes at most
$$
             O\left(\frac1{\sqrt X}+\frac1{|ur|}\right)
$$
to the bound on $|C_\pi(hv)|/\ell$. In fact the cocycle word costs $O(1+|k_j|)$ before multiplication by $|\pi|/\ell$, and the determinant identity and geometric remainder decay give $|k_j|\ll1+|\pi|/|ur|$, as in [the complete marked cocycle](../notes/2026-12-11-an-integral-convolution-unit-and-the-translated-bianchi-cocycle-for-the-entire-marked-central-column.md). There are $O(\log X)$ steps per $a$. The pair $(u,r)$ determines $a\bmod\pi$ and the step since the remainder norms strictly decrease. The two entries of this pair are nonzero.

Put $Y=DX^{4\kappa}$. For each individual subgroup and each $v$, the total of the $1/\sqrt X$ costs and of the terms $1/|ur|$ with $|ur|>Y$ is
$$
            O(D\log X/\sqrt X+D\log X/Y)=o(X^{-2\kappa}).
$$
For the complementary small pairs we count prime divisors in the original Eisenstein lattice. If $m=|W|$ and $v=s_i/s_j$, then
$$
                  \pi\ \mid\ (r s_j)^{6m}-(u s_i)^{6m}.             \tag{2}
$$
The integer on the right in $\mathcal O_K$ is nonzero: if the two powers are equal, the quotient $(rs_j)/(us_i)$ is a root of unity in $K$, so that $h=1$ in $H_\pi$, the term already retained in (1). Its absolute norm has logarithm $O(m\log X)$ since $|u|,|r|\le Y$ and $s_i,s_j\le2Z$. Thus at most $O(m\log X)$ prime ideals of norm $\asymp X$ can occur; this intentionally coarse estimate suffices. For each such prime the selected ordered pair occurs at most once for the given $i,j,m$, by the Euclidean uniqueness above and uniqueness of the subgroup of order $m$ in a cyclic group.

Summing with the actual step cost is essential here. The Eisenstein disk count gives
$$
    \sum_{0<|ur|\le Y}\frac1{|ur|}\ \ll\ Y\log(2Y),
$$
by first summing $1/|r|$ in the disk of radius $Y/|u|$ and then summing $1/|u|^2$. The aggregate small-pair cost, summed over all prime ideals, all $m\le D$ and all $k^2$ index pairs, is therefore $O(k^2D^2Y\log^2 X)$. Deleting the primes at which that cost exceeds $X^{-2\kappa}$ costs at most
$$
        O(X^{2\kappa} k^2 D^2Y\log^2 X)
                \ \ll_\epsilon\ X^{1-3\epsilon+9\kappa}.           \tag{3}
$$
A rational prime is discarded if either orientation was deleted. In particular the bound is $O_\epsilon(X^{1-2\epsilon})$. This estimate counts a union over *all* the allowed subgroups; no distribution assumption on the large prime factors of $\ell-1$ has entered it.

For every surviving split prime and all the indicated $W$ we now have
$$
       6 C_\pi^W(s_i/s_j)/\ell
             =-L M_{ij}+O_\epsilon(X^{-2\kappa}+Z^5/\sqrt X) .     \tag{4}
$$
The single nonzero term with $h=1$ from (1) supplies the main term. Because $k$ times the entrywise error tends to zero and every off-diagonal row sum of $M$ is at most $k/Z^2$, all singular values of the normalized matrix in (4) tend uniformly to $|L|$. This proves full complex rank for the complete quotient matrix with dimension comparable to $X^\kappa/\log X$. It also forces the indicated quotient indices to be distinct on the retained primes.

## Reduction of the actual primary quotient

Suppose additionally that a prime $q\mid\ell-1$ satisfies $q>X^{2/3+\epsilon}$ and that $q>5$. Then the $q$-part of $H_\pi$ has exact order $q$, and its complementary subgroup has size $(\ell-1)/(6q)\le D$ for large $X$. Use this subgroup in (4) and let
$$
              A_{ij}=6D_0 C_\pi^W(s_i/s_j)/\pi .
$$
These are algebraic integers of the *fixed imaginary quadratic field* $K$. By (4) the determinant is nonzero and satisfies $|\det A|\le (C\sqrt X)^k$ with fixed $C$. For split $q$, let $r$ be the greater of the two residue ranks of $A$ at the places above $q$. At both places the determinant is divisible to order at least $k-r$, by integral row and column reduction. Thus $\det A\in q^{k-r}\mathcal O_K$ and its complex absolute value is at least $q^{k-r}$, since every nonzero Eisenstein integer has absolute value at least one. For inert $q$ the same argument uses the single residue rank. Consequently
$$
         r\ \ge\ k\left(1-\frac{\log(C\sqrt X)}{\log q}\right)
           \ \ge\ k\left(1-\frac{1}{2(2/3+\epsilon)}-o(1)\right).
                                                                    \tag{5}
$$
In the split case this is a statement at at least one of the two study places. It does not replace divisibility at one of these places by rational divisibility.

On that residue field the matrix is a submatrix of multiplication by the actual projected group element on the cyclic group $H_\pi/W$. By the exact convolution identity, its rank is bounded above by the rank for the projected original $G$; this implication needs no unit assumption on the reference. Since the group has order $q$, its algebra in characteristic $q$ is $k_0[T]/(T^q)$ with $T=[g]-1$. The rank for $G$ is $q-\lambda$, where $\lambda$ is its first nonzero degree in this algebra. Hence the original projected coefficient vector has $\lambda\le q-r$. Once $r\ge2$, for every nontrivial auxiliary character of order $q$ the $\zeta_q-1$ valuation of the actual unweighted $G$ Fourier value is exactly $\lambda$. Indeed the coefficients lie in an unramified extension at $q$, the lower coefficients divisible by $q$ have valuation at least $q-1$, and the unique term of order $\lambda<q-1$ survives evaluation at $\zeta_q-1$. For an ordinary study prime the same augmentation-Euler unit as in the integral convolution calculation links this bound to its opposite study-centre value; a Weierstrass scalar content, if present, can only reduce the valuation when one passes from the series to its distinguished constant.

Equations (3)–(5) are unconditional estimates on the specified pairs. They give a power-size deficit from the maximum possible valuation on this genuine primary quotient. They do not imply that its first three augmentation coefficients include a unit. Nor do we infer from an unrestricted large-prime-factor theorem a lower count with both the auxiliary and the study prime in prescribed split classes.
