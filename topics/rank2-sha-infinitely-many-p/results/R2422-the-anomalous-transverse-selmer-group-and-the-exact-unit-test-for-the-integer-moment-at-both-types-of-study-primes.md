# R2422 — The anomalous transverse Selmer group and the exact unit test for the integer moment at both types of study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-anomalous-transverse-selmer-group-and-the-exact-unit-test-for-the-integer-moment-at-both-types-of-study-primes.md)。以下保留全部证明正文。

# The anomalous transverse Selmer group and the exact unit test for the integer moment at both types of study primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $r$ any sufficiently large study prime, including inert $r$. Let $q$ be good split with $r\mid q-1$ and $r\mid\#E(\mathbf F_q)$. Fix independent rational points $P,Q$ of index prime to $r$ in the free group. Put $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$ and write $d$ for the rank of localization of this space at $q$. Here the target $E(\mathbf F_q)/r$ has dimension two. Indeed the CM Cartan is semisimple on $E[r]$ and both Frobenius eigenvalues are one by the two congruences.

For any primitive angular character of conductor $q$ and order $r^m$ take the [unaveraged period](../notes/2026-12-12-one-rational-integer-moment-at-a-split-prime-for-the-entire-usual-primary-at-arbitrary-depth.md) $\Theta$ and put $w=v_{\zeta_{r^m}-1}\Theta$, infinite at zero.

**Theorem.** One has
$$
                 w\ge s+2-d,\qquad
                 w=2\ \Longleftrightarrow\ s=d=2.                \tag{1}
$$
In terms of the full integer moment the equivalence is
$$
 r\nmid B_2(q)
   \quad\Longleftrightarrow\quad
   \Sha(E/\mathbf Q)[r^\infty]=0
     \quad\text{and}\quad \langle P,Q\rangle\bmod r=E(\mathbf F_q)/r .
                                                                    \tag{2}
$$
This uses the rank-zero CM theorems. There is no input on two-variable $\mu$ at inert primes and no equivariant main conjecture at an anomalous conductor.

## The local condition of the actual top kernel

Let $F/K$ be the cyclic extension of this character and $F'/K$ its subfield of degree $r^{m-1}$. Put
$$
          A=\ker(\operatorname{Res}_{F/K}E\to
                                 \operatorname{Res}_{F'/K}E),\qquad
          \pi=\sigma-1
$$
for a cyclic generator $\sigma$. The cyclic lattice is $\mathcal O=\mathbf Z[\zeta_{r^m}]$ with $\sigma$ acting by $\zeta_{r^m}$, by multiplication of the permutation lattice by $\sigma^{r^{m-1}}-1$. In particular $A[\pi]\simeq E[r]$, the last line of the residual cyclic lattice tensored with $E[r]$. There is no global $r$-torsion on $A$ or its dual, by the disjoint prime-to-$r$ division action and the filtration by copies of $E[r]$.

Away from $q$ the local condition on $E[r]$ induced by $\pi$ is the usual one. At good primes away from $r$ both are unramified by good reduction. At the study places the splitting is unramified, the $\pi$-isogeny on the good abelian schemes has kernel $E[r]$ as finite flat group, and the local condition is the flat one. For the kernel assertion, over the unramified splitting ring the lattice map has Smith factors all one except one $r$. Descent on the kernel is the original action since $\sigma$ acts trivially on its kernel line. The flat condition follows by vanishing of the torsor group of a good abelian scheme over the local integers by Lang and smooth lifting. At the fixed bad places the residual local cohomology vanishes for large $r$, and the archimedean places contribute nothing.

At each $v\mid q$ inertia surjects on the cyclic group and acts trivially on $E[r^\infty]$. Thus
$$
                    A(K_v)[r^\infty]=A[\pi]=E[r].
$$
Indeed inertia invariants are the kernel of $\sigma-1$, and Frobenius fixes this whole kernel. The $\pi$-quotient of local points is represented by these torsion points, since on the prime-to-$r$ part $\pi$ is invertible by the cyclotomic identity $r=\text{unit}\cdot\pi^{\varphi(r^m)}$. In $A[r]$ take the penultimate cyclic line to lift a kernel vector through $\pi$. Its coboundary is $u_v$ times that vector, where $u_v$ is the local cyclic exponent modulo $r$; this follows from $(1+\pi)^j=1+j\pi$ on the last two lines. Hence the local $\pi$-condition is
$$
                 u_v\otimes E[r]\ \subset H^1(K_v,E[r]).
$$
Its intersection with the usual unramified space is zero since $u_v$ is onto on inertia. This computation keeps the Frobenius component of the transverse character.

## The two Tamagawa factors and the exact kernel test

Put $S'=\operatorname{Sel}_\pi(A/K)$ under the above identification. The original usual residual Selmer group over $K$ has dimension $2s$ and localization rank $2d$ at the two places together. Indeed its two copies come from the rational space and its image under $J=[\sqrt{-3}]$. After transporting the second place by conjugation the localization pair is $(x+Jy,x-Jy)$ on the two localized inputs. This change is invertible. Therefore
$$
            \dim S'\ge 2s-2d,\qquad S'=0\ \Longleftrightarrow\ s=d=2.
$$
For the reverse implication when $s=d=2$, the original localization is onto the whole pair of unramified spaces. Any globally relaxed class at the two places has zero singular projection by reciprocity against these original classes and the perfect finite/singular pairing. Thus relaxation adds no class, and the transverse conditions leave just the strict kernel, which is zero.

If $w$ is finite, apply the rank-zero CM formula of [Burungale–Flach](https://arxiv.org/pdf/2206.09874) to $A/K$ as in [the prime-power calculation](../notes/2026-12-12-uniform-primitive-nonvanishing-above-arbitrary-regular-tame-layers-and-their-exact-primary-orders.md). The character product, Néron volume at $r$, fixed bad factors and torsion terms are unchanged. At $v\mid q$ the geometric $r$-primary component group is the torsion in $H^1(I_v,T_r A)$. As in [the cyclotomic norm calculation](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md) this is $E[r]$: the inertia quotient is cyclic, the lattice has zero norm and its coinvariants have order $r$, while first cohomology of the inertia kernel with trivial lattice is torsion free. Frobenius acts trivially on the cyclic quotient and on $E[r]$. Hence each of the two local Tamagawa numbers contributes length two. We get
$$
               2w=4+\log_r|\Sha(A/K)[r^\infty]|.                 \tag{3}
$$
The $\pi$-kernel in this group is $S'$ since $A(K)$ is finite of order prime to $r$. This proves the inequality and necessity in (1).

Conversely $S'=0$ implies vanishing of the entire discrete $r$-primary Selmer group of $A/K$: any nonzero element in this torsion group would give nonzero $\pi$-torsion, which is supplied by $\pi$-Selmer by the isogeny Kummer sequence and global torsion vanishing. Thus every primitive rational Bloch–Kato factor vanishes. The [rank-zero converse](../notes/2026-12-12-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md), using [Burungale–Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465v2#page=5), gives nonvanishing of every associated CM central value and hence of the period. Its application uses only the rational decomposition of the primitive norm factor; no condition at $q$ on the residual Selmer lattice enters this implication. Now (3) gives $w=2$.

Finally the constant moment is zero and the first is zero modulo $r$ by the normalizer symmetry, which is independent of the local point count. Since $\varphi(r^m)>2$, the valuation of the period is exactly two if and only if $B_2(q)$ is a unit. The Kummer sequence over $\mathbf Q$ and rank two identify $s=d=2$ with the right side of (2).
