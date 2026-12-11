# R1848 — One integral quaternary shell at p times q squared and the exact number at every direction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md)。以下保留全部证明正文。

# One integral quaternary shell at p times q squared and the exact number at every direction

Keep $N,D,a,p,q,L,M_*,b$ of [the single receiving vector](../notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md), in particular $D=4N$, $a=7D$. Consider the single positive integral representation problem
$$
       a n^2+7x^2+7y^2+c^2=pq^2,\qquad
                      y\equiv c\bmod2,\qquad q\nmid n .             \tag{1}
$$
All variables are ordinary integers, with signs retained. This shell parametrizes exactly the pairs of an affine direction $P_v$ and a prime vector $e$ on its neighbor $M_v$ satisfying the nonzero-root support condition in formula (2) of that calculation. In particular there is no class-number factor, no primitive condition away from $q$, and no other lattice to enumerate for this parametrization.

More precisely set
$$
             h=(a n,7x,7y-c,2c)\in M_*,\qquad
             P_v=[h\bmod q],\qquad e=h/q.                          \tag{2}
$$
The old integer used in the line logarithm at the argument $qb$ of the neighbor is exactly $n$. For $q>(2p)^3$ every affine direction has
$$
             \#\{(n,x,y,c)\text{ in (1) with given }P_v\}
                            = C_{\mathcal G}(p-1)+O_{\mathcal G}(\sqrt p),
                                                                          \tag{3}
$$
uniformly in $q,v$, where $C_{\mathcal G}>0$ is explicit below. Thus all directions occur at all sufficiently large study primes.

## The bijection

If $e$ is a prime vector on $M_v$, its logarithm at $P_v^*$ is supported precisely when $e$ is not perpendicular to $P_v^*$ modulo $q$ on $M_v$. By the reverse neighbor construction this says exactly $e\notin M_*$. In that case $h=qe\in M_*$ has nonzero reduction spanning $P_v$, and conversely every such $h$ of norm $apq^2$ gives a vector $e$ of norm $ap$ on the neighbor by using $h$ itself as the local lift. At the old primes the full condition on $h$ is $B(h,M_*)\subset2a\mathbf Z$ since $q$ is a unit there. At $q$ this condition imposes nothing.

Write $h=(t,X,Y,Z)$ in the model of $M_*$. The divisibility is
$$
      a\mid t,\quad 7\mid X,\quad
                      14\mid2Y+Z,\quad14\mid Y+4Z.
$$
The last two conditions give exactly $Z=2c$, $Y=7y-c$ with $y\equiv c\bmod2$. Moreover
$$
            L(7x,7y-c,2c)=49x^2+49y^2+7c^2 .
$$
Thus the norm condition divided by $a$ gives (1), and being in the affine part says $q\nmid t$, equivalently $q\nmid n$. Formula (2) follows, with the original old integer $B(e,qb)/(2a)=n$. In particular the old ternary norm is $pq^2-a n^2$ at the integral input $qb$.

To specify the full weighting, for the representative of $\{\pm e\}$ on $M_v$ let
$$
         K_e(P_v^*;b)=\sum_{U\in C_e} W_e(P_v^*,U)
                        (J_{e,U}-J_{e,U}^{(p)})(b)
$$
using the normalized endpoints of [the complete transfer](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md). Assign the same value to both signs, as proved there. The factor $16$ in the row and the $1/8$ in the single-vector formula then give
$$
                G_q=q\eta(q)\sum_{(1)}K_{h/q}([P_v^*];b).           \tag{4}
$$
Here $[P_v^*]$ denotes the reverse projective direction itself. The sum is over all signed tuples of (1). There is no multiplicity left outside (4) except the displayed scalar.

## Uniform main term on every individual direction

For any $M$ of the fixed genus write $M'=\{z:B(z,M)\subset2a\mathbf Z\}$ with form $Q_M/a$. The normalized lattices are integral and are locally isometric to each other since the operation is intrinsic. Their theta differences are weight-two cusp forms at a fixed level. Indeed the constant terms at all cusps agree by the identical local finite discriminant modules, as in Section 3 of [the circle calculation](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md). The Ramanujan bound gives $O_{\mathcal G}(\sqrt p)$ differences of the prime coefficients. By the prime shell mass identity,
$$
          \# R_M(p)= C_{\mathcal G}(p-1)+O_{\mathcal G}(\sqrt p),
       \quad C_{\mathcal G}=
           \frac{N\prod_{t\mid N}(1+1/t)}
                {192\sum_{[M]\in\mathcal G/{\cong}}|\mathrm O(M)|^{-1}} .
$$
There are only finitely many classes for the error estimate.

For $M_v$ the omissions made by (1) are exactly the prime vectors also belonging to $M_*$. They are in $R_{M_*}(p)$, and perpendicular to $P_v\bmod q$ on $M_*$. There cannot be three rationally independent such vectors when $q>(2p)^3$. Indeed in the normalized lattice $M_*'$ their Gram determinant would be a positive integer at most $(2p)^3$ by Hadamard, hence nonzero modulo $q$. Their perpendicular in four dimensions would be a nonsingular line and could not contain $P_v$. Thus the discarded vectors lie in a rational subspace of dimension at most two.

In fact at most twelve signed vectors are discarded. Enlarge the subspace to a rational plane if needed and intersect with $M_*'$. Its positive integral binary form has at most twelve representations of the odd prime $p$. Every such vector is primitive and can be the first vector of an oriented integral basis. In that basis the form has coefficients $(p,B,C)$, with $B$ determined up to $2p$ by shearing the second basis vector. The equation $B^2\equiv\Delta\bmod4p$ for the fixed discriminant $\Delta$ permits at most two classes of $B\bmod2p$, by its parity and its two possible roots modulo $p$. Within a class the bases after shearing have identical forms, so the first vectors lie in a single orbit of the proper binary isometry group. Such a group has order at most six, by the rational integral trace of its rotations. This proves the bound and (3).

Thus the individual directions have an asymptotically common number of actual terms even after removing their zero-root exclusions. The weighted sum in (4) can still exhibit cancellation both within and between these directions.
