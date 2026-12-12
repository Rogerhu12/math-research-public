# R2669 — One original Robert value in the glued reference lattice and the entire ordinary central derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-original-robert-value-in-the-glued-reference-lattice-and-the-entire-ordinary-central-derivative.md)。以下保留全部证明正文。

# One original Robert value in the glued reference lattice and the entire ordinary central derivative

Let $A:y^2=x^3+225$, $A_0:y^2=x^3+5625$, $K=\mathbf Q(\sqrt{-3})$ and $p$ any sufficiently large split ordinary prime. Fix one place above $p$ and compatible rotations $\sigma$ of the anticyclotomic layers $D_n/K$ of degrees $p^n$. Use exactly the two single identity-labeled integral Robert logarithmic derivatives $a_{n,E}=J A_{n+1,0,E}$ of [the trace kernel calculation](../notes/2026-12-12-the-exact-valuation-of-one-native-robert-derivative-increment-and-a-rank-one-integral-generator-for-the-entire-trace-kernel.md), in the native completions $L_n$. Let $e_i$ be the last normalized trace, $y_{i,E}=(1-e_i)a_{i,E}$ and $M_i$ the integral kernel of that trace. Embed all lower levels into the top. Set $T=\sigma-1$, $G_n=\operatorname{Gal}(D_n/K)$. For $u\in\mu_3\subset\mathbf Z_p^\times$ put
$$
 B_n(u)=\sum_{i=1}^n u^{i+1}y_{i,A_0},\qquad
 \mathcal L_n(u)=\mathbf Z_p[G_n] B_n(u).
$$
The exponent $i+1$ is the conductor exponent. Let $U_p$ be the original physical trivial-tame unary series of $A$ in an ordinary angular generator coordinate. All valuations of derivatives below use that coordinate, so a change of generator by a $p$-adic unit has no effect.

**Theorem.** There is exactly one $u=\xi$ among the three choices passing the finite test
$$
 y_{3,A}+y_{4,A}\in
       \mathbf Z_p[G_4]\big(u^4y_{3,A_0}+u^5y_{4,A_0}\big).           \tag{1}
$$
Use this same $\xi$ at every level, including the bottom ones, and abbreviate $\mathcal L_n=\mathcal L_n(\xi)$. Then
$$
 \begin{gathered}
        a_{n,A}\in T^2\mathcal L_n,\qquad
        T^2\mathcal L_n/T^3\mathcal L_n\simeq\mathbf Z/p^n,\\
        \boxed{\quad
        \operatorname{ord}\big(a_{n,A}\bmod T^3\mathcal L_n\big)
                 =p^{(n-2v_p(U'_p(0)))_+}.\quad}                    \tag{2}
 \end{gathered}
$$
Use order one when the derivative is zero. In particular the entire usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite if and only if at some $n$ this **single value** is outside $T^3\mathcal L_n$. The test does not require first wild nonvanishing. Equivalently for $n\ge4$ one can use only the two top values and their normalized traces down the tower. The use of the orbit lattice is essential here. One has
$$
       \log_p[\bigoplus_{i=1}^n M_i:\mathcal L_n]
                         =\sum_{r=1}^{n-1}(p^r-1).                 \tag{3}
$$

## Common angular interpolation with a fixed third root

Let $N_i(T)=\Phi_{p^i}(1+T)$ and $R_i=\mathbf Z_p[T]/N_i$. The reference generates $M_i$ freely over $R_i$ by the trace kernel calculation. Consequently there is a unique $b_i\in R_i$ such that $y_{i,A}=b_i(T)y_{i,A_0}$, including $b_i=0$ in case of a vanished first orbit. We first show that there are a common $\xi\in\mu_3$ and a bounded integral series $F$ over the completed unramified integers such that
$$
             b_i=\xi^{i+1}F\bmod N_i\qquad(i\ge1),                 \tag{4}
$$
and $F$ is the original unary square times a unit, up to an invertible angular change of generator.

In fact evaluating $b_i$ at a primitive character gives the ratio of the two Robert resolvents $c_{\eta,A}/c_{\eta,A_0}$, with the character inverted if the resolvent is formed with positive powers of its values. This follows by applying the resolvent to $b_i(T)y_{i,A_0}$. Use uniform old marks and the same reciprocity convention for both curves. By the [exterior-independent Eisenstein calculation](../notes/2026-12-12-an-exterior-independent-robert-derivative-and-a-polynomial-threshold-for-deciding-the-original-first-wild-orbit.md) the ratio is the corresponding ratio of the primitive central values times the fixed period constant. Compare with the primitive Katz branches as in [the native central norm](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md), now retaining the unramified twist factor.

More explicitly the twist from $A_0$ to $A$ is cubic, since $225/5625=(1/5)^2$. The two local characters at the chosen study place differ by an unramified character of order dividing three. Use the same additive character and uniformizer in [Burungale–Disegni, §2.4.3, (2.9)](https://www.numdam.org/item/10.5802/aif.3381.pdf), as in [the ordinary derivative comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md). All the terms in the primitive local epsilon integral are on the valuation shell of exponent $\pm(i+1)$ plus a fixed additive-character shift. The unramified quotient at a uniformizer to the corresponding signed power thus contributes $\xi^{i+1}$ times a fixed constant, allowing the inverse depending on convention. Both primitive Euler factors are absent. At $2,3,5$ the odd-order angular character is trivial on the old Frobenii. The other constants are independent of $i,\eta$ and units for sufficiently large $p$, by the fixed period ratios and common smoothing. Fixed angular translations, if used, are group-like units. Thus the remaining series is the quotient of the two Katz measures times a fixed unit, with a common choice of angular argument. The [ordinary convolution formula](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) gives the claimed form of $F$ since the reference is a unit. This proves (4) including when a numerator vanishes. In particular
$$
               F(0)=F'(0)=0,\qquad
         v_p([T^2]F)=2v_p(U'_p(0)).                                \tag{5}
$$

## Integral gluing and the unique calibration

For any subset $I$ of $\{1,\ldots,n\}$, simultaneous evaluation embeds the finite free order $\mathbf Z_p[T]/\prod_{i\in I}N_i$ in $\prod_{i\in I}R_i$. Its cokernel is finite, and membership of a rational integral tuple in its image can be tested after unramified extension by faithful flatness. Thus (4) gives membership of the tuple $(\xi^{-(i+1)}b_i)_{i\in I}$ by monic Weierstrass division of $F$. For $I=\{3,4\}$ this proves (1).

For an additional $u$ passing (1), the two reductions of the corresponding pair must agree modulo $(N_3,N_4)$, which on $R_3$ is just modulo $p$ because $N_4=p\bmod N_3$. Relative to the true tuple the two entries have been multiplied by $(\xi/u)^4$ and $(\xi/u)^5$. The true third entry is nonzero modulo $p$ since its uniformizer order is $2\lambda_p<\varphi(p^3)$ by the trace kernel calculation and [the conductor-cubed estimate](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md). Distinct third roots differ by a unit. This forces $u=\xi$.

Take all indices. The sum of the target increments is the single $a_{n,A}$ since its level-zero mass is zero. The reference summands generate their individual $M_i$ and have disjoint rational character supports. Hence the map
$$
       \mathbf Z_p[T]/\mathcal N_n\ \xrightarrow{\ \sim\ }\ \mathcal L_n,
       \quad f\longmapsto f(T) B_n(\xi),\qquad
       \mathcal N_n=\prod_{i=1}^n N_i=\frac{(1+T)^{p^n}-1}{T}
$$
is an isomorphism. The preimage of $a_{n,A}$ extends to exactly $F\bmod\mathcal N_n$. In adjoining component $j$ the index length of the order increases by $p^{j-1}-1$, since $N_j=p$ on the entire preceding order by the identity $(1+T)^{p^{j-1}}=1$ there. Indeed the cokernel of reduction to the preceding order and the new factor is the simultaneous quotient by the two monic relations. This proves (3).

Finally $T$ is regular on the order, with quotient by $T$ equal to $\mathbf Z/p^n$ since $\mathcal N_n(0)=p^n$. Under division by $T^2$ followed by augmentation, (5) therefore proves (2), descending membership and additive order from the unramified extension. The ordinary derivative comparison proves the claimed equivalence with usual finiteness. Controlling the third difference on this actual lattice for infinitely many distinct $p$ remains open.
