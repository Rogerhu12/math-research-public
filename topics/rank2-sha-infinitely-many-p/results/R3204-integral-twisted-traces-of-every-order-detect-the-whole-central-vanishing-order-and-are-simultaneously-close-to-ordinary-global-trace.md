# R3204 — Integral twisted traces of every order detect the whole central vanishing order and are simultaneously close to ordinary global trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-integral-twisted-traces-of-every-order-detect-the-whole-central-vanishing-order-and-are-simultaneously-close-to-ordinary-global-trace.md)。以下保留全部证明正文。

# Integral twisted traces of every order detect the whole central vanishing order and are simultaneously close to ordinary global trace

Use the actual top Heegner point tensors, the common rank-one reference lattice $\mathcal M_b=O[s]L_{C,b}$ and $V=U_A/U_C$ of the [integral global comparison](../notes/2026-12-13-no-global-denominators-for-the-normalized-heegner-tensors-and-an-integral-trace-compatible-pair-over-the-original-coefficient-integers.md). Fix the large ordinary prime $p$, set $\gamma=1+p$, $m=p^{b-1}$, $d=\gamma^m-1$, $R_b=\mathbf Z_p[s]/(s^m-1)$ and $T=s/\gamma-1$. Up to a constant unit, $L_{B,b}=V(T)L_{C,b}$. Write $r=\operatorname{ord}_0 V<\infty$ and $a_r=[T^r]V$. For each integer $k\ge1$ form the **ordinary integral group-ring element**
$$
   D=\sum_{i=0}^{m-1}\gamma^{m-1-i}s^i,\qquad
   K_{b,k}=\frac{D^k}{m^{k-1}}\in\mathbf Z[s]/(s^m-1).                 \tag{1}
$$
This is an operator on actual global points, with no remaining division by $m$. Its coefficients have the simultaneous congruence
$$
 K_{b,k}\equiv
   \left(\frac{d}{mp}\right)^k (1+s+\cdots+s^{m-1})
          \pmod {p^{q_k}},\qquad
 q_k=\left\lceil k\left(1-\frac1{p-1}\right)\right\rceil .             \tag{2}
$$
The scalar is an integer prime to $p$. In particular the $k=2$ normalized test agrees with a unit times the actual ordinary trace through **two** digits for $p>3$. Higher fixed orders approximate ordinary trace to arbitrarily prescribed fixed precision independently of $b$.

Write $c_b(k)$ for the $p$-content of $K_{b,k}L_{B,b}$ in $\mathcal M_b$. Then
$$
 \begin{array}{ll}
 k\le r: & c_b(k)\ge b+k-1\quad\text{for every }b,\\
 k=r+1:  & c_b(k)=r+v_p(a_r)\quad\text{for all sufficiently large }b,\\
 k>r+1:  & c_b(k)\le k-1+v_p(a_r)\quad\text{for all sufficiently large }b.
 \end{array}                                                            \tag{3}
$$
Thus the last order with linearly growing content is exactly $r$, and the first failing order gives the valuation of the first nonzero central coefficient. For the original first derivative the exact capped content at $k=2$ is $1+\min(b,t_p)$, where $t_p=v_p(V'(0))$. The [earlier short global point test](../notes/2026-12-13-short-global-diamond-lifts-realize-the-exact-ordinary-primary-index-as-the-content-of-one-point-logarithm-in-the-undifferenced-reference-lattice.md) used the unnormalized square. Here the near-trace congruence is in the true global endomorphism lattice and the tests cover the entire central order.

## Integrality of the normalized convolution

Diagonalize the cyclic group over a field containing $\mu_m$. On the character $s\mapsto\zeta$, the eigenvalue of $D/m$ is $h_\zeta=d/(m(\gamma-\zeta))$. At the trivial character $h_1=d/(mp)$ has valuation zero. If $\zeta$ has exact order $p^j>1$, then $v_p(\gamma-\zeta)=1/\varphi(p^j)$, hence
$$
                      v_p(h_\zeta)=1-\frac1{\varphi(p^j)}.
$$
The coefficient at $s^i$ in $m(D/m)^k$ is $\sum_{\zeta^m=1}h_\zeta^k\zeta^{-i}$. Its difference from $h_1^k$ has valuation at least $k(1-1/(p-1))$. This difference is rational, so its valuation is an integer. The coefficients had no possible exterior denominator prime since $m$ is a $p$-power. This proves (1) and (2), including $b=1$.

The algebraic identity $DT=-d/\gamma$ gives, when $k\le r$,
$$
          K_{b,k} V(T)=(-d/\gamma)^k m^{1-k}\,(V(T)/T^k).
$$
The scalar has valuation $b+k-1$. When $k=r+1$, expand $V=a_rT^r+T^{r+1}V_1$. The first summand after the operation is $a_r(-d/(m\gamma))^rD$, of exact content $r+v_p(a_r)$ since $D$ has a unit coefficient. The second has content at least $b+r$. This proves the equality once $b>v_p(a_r)$. For larger $k$, applying the integral operator $T^{k-r-1}$ gives $(-d/(m\gamma))^{k-r-1}K_{b,r+1}V(T)$. Its content bounds from above the starting content, proving the last part of (3). The stated exact capped square follows by the same expansion with the linear coefficient.

## A short globally near-trace realization

Let $\lambda$ be the marked place of $\mathbf Q(\mu_{p-1})$ and $g=\varphi(p-1)$. Replace every coefficient in (1) by a genuine diamond integer congruent to it modulo $\lambda^{b+k-1}$. This replacement preserves the content capped at $b+k-1$ and the global congruence (2), since $q_k\le b+k-1$ and both congruences are now understood at $\lambda$. The independent zero-mean ideal-lattice rounding of the short global point test gives a nontorsion tuple in the exact marked ring class field with product height
$$
            O_p\left((1+b\log p)p^{b-1+2(b+k-1)/g}\right).
$$
As there, one may add a single short element of $\lambda^{b+k-1}$ to the constant coefficient to retain a faithful primitive component. For each fixed $k$, the main exponent of growth in $b$ is $1+2/g$, independent of $k$.

There is also an exact global consequence at the marked completed coefficient lattice. Let $u_p$ be the ordinary $p$-content of the nonzero tame original tensor in the full global marked lattice $M_{B,1}$ after adjoining its fixed coefficient integers; if ramified, measure content by $v_p(p)=1$. This is finite. At depth $b$ the ordinary trace of the true top tensor is $\alpha^{b-1}$ times that tame tensor, with the unit $\alpha=\bar\pi/\omega(\bar\pi)$, by the integral global comparison. Restriction of the tame lattice into $M_{B,b}$ is $p$-saturated: on the selected component there is no $p$-power torsion in the tower, and reduction of Kummer classes injects under restriction since the residual invariants vanish. Equivalently the invariants of the completed point lattice are the lower lattice, and invariants in a torsion-free module are saturated. These assertions persist under the fixed finite flat coefficient extension. Consequently whenever $q_k>u_p$, the exact global marked content of the short tensor is $u_p$ at **every** depth, by (2). This uses the old global trace and primitivity results without requiring that the undeformed tame tensor be a unit. For $k\le r$ its localization has the different linearly growing content in (3). The ordinary trace comparison is a global statement; (3) measures the selected local logarithm.
