# R1723 — The exterior height and short independent families of the actual ordinary division readings

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exterior-height-and-short-independent-families-of-the-actual-ordinary-division-readings.md)。以下保留全部证明正文。

# The exterior height and short independent families of the actual ordinary division readings

Consider the [complete ordinary tangent](../notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md) of the original degree-ninety section. Write $K=\mathbf Q(\sqrt{-3})$, $E_1:y^2=x^3+1$, $q=\pi a$ for a sufficiently large split prime, and take $0\ne U\in E_1[a]$. The actual arguments of the first logarithm are $\Gamma(U)=-qZ(U)$, where $Z(z)=\zeta(z)-\bar z/A_\Lambda$. The common term $\log q$ is zero in the native normalization. Fix a finite set $S$ containing $2,3,5$. For $L=K(E_1[a])$ let $n_v=[L_v:\mathbf Q_\ell]/[L:\mathbf Q]$ at $v\mid\ell$ and use $v(\ell)=1$. In sums restricted to exterior places, $\ell\notin S\cup\{q\}$.

The total exterior valuation of each true first-level reading satisfies
$$
 \sum_{v\ {\rm exterior}} n_v v(\Gamma(U))\log\ell
                   =\tfrac12\log q+O_S(1).                            \tag{1}
$$
For distinct positive $t_1,\ldots,t_m\le B$ with $2B^2<q-1$, and any integers $b_1,\ldots,b_m$, one has
$$
 \sum_{v\ {\rm exterior}} n_v
   \left|v\left(\prod_{i=1}^m\Gamma(t_iU)^{b_i}\right)\right|\log\ell
 \ \ge\ \left(\tfrac12\log q-O_S(1+m\log(2B))\right)\sum_i |b_i|.     \tag{2}
$$
In particular every initial interval of length $c\log q/\log\log q$ has independent readings modulo roots of unity, for a sufficiently small fixed $c>0$. Their native logarithms are linearly independent over $\mathbf Q$. On the full orbit modulo the six rotations the rank of the logarithms is $\gg\sqrt q$.

## The Archimedean and local contributions

At the place over $a$, the ordinary connected kernel has a parameter of valuation $1/(q-1)$. Indeed the height-one formal endomorphism $[a]$ has linear coefficient of valuation one, first unit coefficient in degree $q$, and all intermediate coefficients divisible by $a$. The field of a nonzero kernel point therefore has ramification degree at least $q-1$. Since the entire CM action is defined over $K$, it has degree at most $q-1$ and its Galois group acts simply transitively on the primitive points. At either complex embedding the orbit is the nonzero part of a hexagonal subgroup of mesh comparable to $q^{-1/2}$ in the fixed elliptic torus.

The reduced zeta function on this torus has three zeros at the nonzero points of order two and two at the nonzero points fixed by the order-three rotation. These five follow by symmetry. They exhaust the zeros by the bound of five for critical points of the Green function and its gradient formula. [Lin and Wang, Theorem 1.3, Lemma 2.3 and Example 2.6](https://arxiv.org/abs/math/0608358)

There is one simple pole at the origin. In fixed small disks of the isolated zeros, real analyticity and the local Łojasiewicz inequality bound $-\log|Z|$ above by a constant times $1+|\log {\rm dist}|$. The same bound holds for $\log^+|Z|$ near its pole. Since these six centers are killed by the fixed integer six, each nonzero primitive point is at distance $\gg q^{-1/2}$ from all of them: a nonzero difference belongs to the mesh $(6a)^{-1}\Lambda/\Lambda$. Every disk of radius $r$ contains $O(qr^2+1)$ grid points. Summing in dyadic annuli yields
$$
  (q-1)^{-1}\sum_{U\ne0}|\log |Z(U)||=O(1).
$$
Thus the normalized Archimedean average of $\log|\Gamma(U)|$ is $\log q+O(1)$. This estimate holds also after $U$ is replaced by any nonzero multiple.

At the native place $\Gamma(U)$ is a unit by the faithful additive coordinate on the reduced étale kernel. At the opposite place its valuation is $1-1/(q-1)$ by the first pole of the ordinary sigma logarithmic derivative at the formal parameter. These two local calculations are given for the same marking in the [integral expansions](../notes/2026-12-10-algebraic-integer-expansions-of-the-complete-ordinary-tangent-with-its-original-first-level-marks.md). All exterior valuations are nonnegative by the good, étale division-jet formula. At a fixed place in $S$, make a fixed extension with good reduction and with all CM endomorphisms defined. The lower bound for $v(\Gamma(U))$ is uniform there by the same formula in the good frame.

Here is an upper bound at each of these fixed places. The Frobenius of the residue field, after this fixed extension, is induced by a CM endomorphism $\beta\in\mathcal O_K$: it commutes with the CM action on the reduced elliptic curve, whose endomorphism algebra has centralizer $K$ for that action. It is integral, of norm greater than one. Reduction identifies the action of a Frobenius lift on all prime-to-$\ell$ torsion with multiplication by $\beta$. Thus $v(Z(\beta U))=v(Z(U))$. For the fixed nonconstant function $J_\beta=D\log\psi_\beta$, its torsion identity gives
$$
                  J_\beta(U)/\beta=Z(\beta U)-\bar\beta Z(U).
$$
In particular $v(Z(U))\le v(J_\beta(U)/\beta)$. Divide this fixed function by a constant in the potential-good field to make its generic special-fiber value nonzero. The reduced rational function has finitely many zeros and poles, and the horizontal zero and pole divisors have finite sets of reductions. Outside these sets evaluation is a unit in this normalization. Every primitive reduction has exact order $q$, so for all sufficiently large $q$ it avoids the fixed sets. This bounds $v(Z(U))$ uniformly, including at the potentially bad primes. The product formula, with each of the two places of $K$ at $q$ having weight one half, proves (1).

## Simultaneous valuations of different readings

For distinct positive integers $i,j\le B$ define the fixed rational expression
$$
       F_{ij}=i^2J_j-j^2J_i,\qquad J_t=D\log\psi_t .
$$
At the actual primitive point,
$$
 F_{ij}(U)=ij\{i Z(jU)-j Z(iU)\}
          =-ij\{i\Gamma(jU)-j\Gamma(iU)\}/q .                         \tag{3}
$$
The function is nonzero: for $j>i$ a point of exact order $j$ supplies a simple pole of $J_j$ not shared by $J_i$. Its pole divisor has degree at most $i^2+j^2$. If $F_{ij}(U)=0$, Galois transitivity gives at least $q-1$ zeros, contrary to the size hypothesis. At the exterior places (3) yields
$$
               \min(v\Gamma(iU),v\Gamma(jU))\le v(F_{ij}(U)).
$$
The sum of the positive valuations on the right, with weights $n_v\log\ell$, is $O_S(\log(2B))$. To check all the denominators, on each good model away from $q$ normalize $\psi_t$ by its vertical factor. Its logarithmic derivative has integral values in the invariant frame outside the reductions of $E[t]$ and the origin. The reduction of $U$ has exact order $q>B$ and avoids these points even when $\ell\mid t$. The change to the good differential at each potentially bad prime has bounded cost independent of $t$. At the native place the same disjointness holds in the étale kernel. At the opposite place $q\nmid t$, and $J_t$ has at worst a simple pole at the origin with integral remaining Laurent coefficients: the leading term of $\psi_t$ in an integral formal parameter has unit coefficient up to its vertical normalization, since $t$ is a local unit and the other kernel points have nonzero reduction. Consequently $v_a(F_{ij}(U))\ge-1/(q-1)$. Taken together these negative finite contributions have bounded normalized mass. At infinity (3) bounds $\log^+|F_{ij}(U)|$ by $O(\log(2B))+\log^+|Z(jU)|+\log^+|Z(iU)|$. Its average has the same bound by the grid estimate. The product formula gives the stated bound for positive valuations.

For each $t_i$ take the set $A_i$ of exterior places where its valuation is strictly larger than those of all other selected readings. These disjoint sets give
$$
 \sum_{v\notin A_i,\ {\rm exterior}} n_v v(\Gamma(t_iU))\log\ell
 \ \le\ \sum_{j\ne i}\sum_{v\ {\rm exterior}}n_v
                 \min(v\Gamma(t_iU),v\Gamma(t_jU))\log\ell
 \ \ll_S\ m\log(2B).
$$
For $m=1$ one directly uses (1). On $A_i$ the off-diagonal value $v\Gamma(t_jU)$ equals the pairwise minimum. Applying the triangle inequality there and summing over $i$ proves (2). Every reading is a native unit, and a unit with zero logarithm in the corresponding finite local field is a root of unity. This proves the asserted linear independence.

Finally choose one exterior place of positive valuation, which exists by (1), and view its vector of valuations on $\mathbf F_q^\times/\mu_6$. Rotation changes $\Gamma$ only by a sixth root of unity. By the [Sidon inequality](../notes/2026-12-10-a-sidon-bound-and-one-exterior-zero-divisor-for-the-original-first-level-division-readings.md), the vector has $O(\sqrt q)$ nonzero entries. Its translates are genuine rows of the global valuation matrix. A basis of its translation span must have supports whose union is the whole group, so its rank is $\gg\sqrt q$. This is a lower bound for the rank of the actual logarithms. The full tangent also contains the convergent higher-derivative terms and the marked coefficients on this orbit; its nonvanishing requires control of their sum.
