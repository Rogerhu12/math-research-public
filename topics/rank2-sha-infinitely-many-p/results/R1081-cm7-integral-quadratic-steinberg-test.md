# R1081：真实二次辅助系数的完整整 Steinberg 测试

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明的是实际整 Steinberg 恒等式 (T1)–(T3)。** 固定曲线与完整原标签见[CM−7 输入](../notes/2026-11-29-cm7-real-characters-and-old-cohomology-line.md)。新测试包括全部 helper 核、两槽相关及 Picard 部分；本文不以单个旧投影非零代替整式非零。

Use $K=\mathbf Q(\sqrt{-7})$, $B=X_0(49)^{(5)}$, $E=B^{(2)}$, and the physical $U,V,F$ and labels from the CM-$-7$ source. The research prime splits as $p=\pi\beta$, with both generators $1$ on the prime-to-$p$ marks. Let $A,B_p$ generate the two respective kernels. Write $a^{-1}$ for the residual inverse weight on $a\ne0$, always using zero-total integral lifts before reduction. The split auxiliary prime $\lambda$ has rational norm $q$, $v_p(q-1)=1$, $G=\operatorname{Gal}(M(C)/M)=\mathbf F_q^\times$ on a primitive $\lambda$-point $C$ over the original prime-to-$p$ frame field $M$. The physical $\alpha=-\psi_B(\lambda)$ fixes $8p$, acts as minus one on the odd finite conductor, and satisfies $\alpha C=0$. Fix $\ell:G\to\mathbf F_p$ nonzero, $H'=\ker\ell$ and $m=(q-1)/p$.

### A pair of independently selectable local cyclotomic coordinates

Fix $\zeta_p$ and the prime above $q$ in $\mathbf Q(\mu_p)$ compatibly with the marked auxiliary discrete logarithm. Its reduction is a primitive $p$th root in $\mathbf F_q^\times$. Work over $F=\mathbf Q(\mu_p)$, using its complex conjugation. Write
$$
 l_k=\ell(1-\overline{\zeta_p}^{\,k}) \quad(k\in\mathbf F_p^\times).
$$
A bar in this expression denotes reduction at the chosen prime. The identity $(1-\zeta_p^k)/(1-\zeta_p^{-k})=-\zeta_p^k$ gives $l_k-l_{-k}=k\ell(\overline{\zeta_p})$. For the even component use the circular $p$-units $u_k=(1-\zeta_p^k)(1-\zeta_p^{-k})$. The character-$\omega^2$ component of their span in $F^\times/F^{\times p}$ is nonzero. Indeed put $t=\zeta_p-1$ at $p$ and take integer exponents congruent to $k^{-2}$ mod $p$ of zero total mass. In $(1-(1+t)^k)/(-kt)$ the first two terms of the logarithm after normalization are $(k-1)t/2+(k-1)(k-5)t^2/24$. Their coefficients are $p$-integral for $p>3$; equivalently work using the truncated logarithm in $1+(t)$ modulo $t^3$. The first coefficient vanishes in the weighted sum and the second is $-1/24\bmod p$ for $p>5$. The factor contributed by the integers $k$ is a rational $p$-adic unit whose principal part is $1$ modulo $t^{p-1}$. A $p$th power of a local unit has no principal part in grade two. The real product has twice the same nonzero component because the weights are even and the root-of-unity components sum to zero. This proves the claimed global non-power, including after any prime-to-$p$ extension of $F$.

Let $\chi=d_Be_B$ denote the residual cyclotomic character over $K$. Over the common prime-to-$p$ frame the dual Kummer character for this circular component is $\chi^{-1}$. It is distinct on the two independent split inertia factors from $d_B/e_B$ times either fixed tame twist, from $e_B$ and $e_B\vartheta$, and from the Kummer characters of the numbers in $K$ (namely $\chi$). It is also distinct from the trivial coordinate controlling $\mu_{p^2}/\mu_p$. The commutator coordinate in the separated $x,P$ Heisenberg extension is a genuine commutator and has trivial image in any abelian Kummer quotient over this frame. Thus the linear choices on the circular-unit span can be imposed simultaneously with the previously used independent old linear coordinates and with the chosen nonzero central variation. More explicitly the span of the $u_k$ is a quotient of the regular representation of $\mathbf F_p^\times/\{\pm1\}$, so every character has multiplicity at most one; the idempotents are integral. Set the Kummer value on every even component other than $\omega^2$ equal to zero. Choose its value on the nonzero $\omega^2$ component. Set the linear coordinate for $p$ equal to zero and the coordinate of $\zeta_p$ nonzero. The $p$ coordinate is compatible with the trivial isotypic part of the $u_k$ because their full product is $p^2$. The $\zeta_p$ condition is exactly $q\equiv1\bmod p$, $q\not\equiv1\bmod p^2$. After selecting the original prime-to-$p$ Frobenius, which fixes $\mu_p$, Chebotarev realizes these finite compatible choices; passage to its prime-to-$p$ residue degree only multiplies the specified linear values by a unit. Kummer reciprocity at $q$ evaluates a $p$-unit by its power-residue symbol, which equals its discrete logarithm up to the same nonzero common scalar. Consequently one can enforce
$$
 l_k=k\ell(\overline{\zeta_p})/2+B_2 k^2,\qquad B_2\in\mathbf F_p^\times,\qquad \ell(p)=0.
 \tag{T1}
$$
In particular this keeps the physical first-order root-of-unity coordinate and genuinely turns on a free second coordinate. The symbol $B_2$ here denotes a selected field scalar, not a Bernoulli number.

### A fixed-curve identity on the marked auxiliary fiber, without a level denominator

Choose $N=8\,N\mathfrak f_B$. For each $h\in H'$ select a nonzero integral CM lift $k_h\equiv h\bmod\lambda$ prime to all fixed conductors. If integral excision is necessary, take generators of degree-one helper primes congruent to $1\bmod 8\mathfrak f_B$ with both research-axis residues different from $1$; the old $d(-1)$ has no local invariants at either prime over each helper norm. Let $\widetilde h_\beta$ be the even rational function of divisor $\sum_{d\ne0}m_d[dB_p]$, with $m_d\equiv d^{-2}\bmod p$, $m_{-d}=m_d$ and $\sum_{d/\pm}m_d=0$ integrally. Set
$$
 H(P)=\sum_{h\in H'}\widetilde h_\beta([k_h Np]P).
$$
This is a new tester, distinct from the function in (R). Its coefficients carry the $\beta$ weight two. At $C$ its value is genuinely in $L'=M(C)^{H'}$, and $H(vC)$ depends only on $vH'$. It is invariant under translation of its input by the marked tame group and all of $B[p]$.

For any $D$ write $h_D(P)=x(P)-x(D)$. Write the complete divisor of $H$ as $\sum_{D/\pm}c_D([D]+[-D])$, including all preimages $[k_h Np]^{-1}(dB_p)$ with their original weights and true multiplicity. It has degree zero and none of these points is $O$ or of order two. Thus $\sum c_D h_D(P)=H(P)+c$ in additive notation, with a single constant. In a cup over the base take the actual corestrictions from the residue fields of the unordered pairs $\{\pm D\}$; $x(D)$ is defined over these fields. This convention is equivalently a full geometric sum with the correct transfers, not restriction followed by division by the degree. The $\lambda$-ray extension is disjoint from the helper and research division extensions over $M$, by total ramification at $\lambda$ and unramifiedness there on the latter side.

For all odd $S$ at order eight and odd conductor marks $T$, put $P=S+bB_p+vC$, $Q=T+aA+C$. Here $a\ne0$, **all** $b\in\mathbf F_p$ have weight one, and $v\ne0$ has weight $\ell(v)$. Sum with the true factors $\theta(S)\epsilon(T)a^{-1}$ and all indicated transfers. Apply the integral Steinberg relation
$$
 \{h_D(P),h_D(Q)\}=\{h_D(P),x(Q)-x(P)\}+\{x(Q)-x(P),h_D(Q)\}.
$$
It is $\{h_D(P)/h_D(Q),1-h_D(P)/h_D(Q)\}=0$ with the ordered cups expanded; the harmless sign disappears at odd $p$. The finite supports are disjoint after the divisors of all used levels are inverted: $P$ and $Q$ have distinct primitive tame components, and applying $[k_hNp]$ sends a $D$ to a nonzero $\beta$ point whereas $P,Q$ have only the $\lambda$ component left. Thus the identity is integral on the good $S$-rings by the same localization/Steinberg formalism, before any fraction-field restriction. Denote its weighted left side by $\mathcal T_\lambda$.

Since $x(Q)-x(P)$ is independent of $D$, summing the right hand side over the complete divisor gives $\{H(vC)-H(C),x(Q)-x(P)\}$. Its constant cancels exactly. For $R=aA+C$, $W=bB_p+vC$, summing the actual divisors on the elliptic curve gives
$$
 \sum_{S,T}\theta(S)\epsilon(T)\log(x(T+R)-x(S+W))
   =-U(R+W)-U(R-W)+\mathrm{const}(W).
$$
Here $\log$ only indicates the multiplicative tensor, not a $p$-adic logarithm. Indeed summing first over $T$ gives $2V(R)-V(R+S+W)-V(R-S-W)+c(S+W)$ by divisors and odd $\epsilon$. The $2V(R)$ term drops by $\sum_S\theta(S)=0$ and $\sum_a a^{-1}$ kills the remaining constant in the full formula. Both signs give equal whole contributions by $b\mapsto-b,\ v\mapsto-v$ since $H$ is even and $\ell(-1)=0$. The full $b$ sum gives $[\beta]_*U=U$ up to a constant killed by the $a$-weights. Define in the actual $\lambda$ field
$$
 y(Z)=\sum_{a\ne0}a^{-1}U(\beta(aA+Z)),\qquad
 P(s)=\operatorname{Cor}_{M(C)/M}\{H(C),y(sC)\}.
$$
Consequently
$$
 \mathcal T_\lambda=4\sum_{s\ne0,1}\ell(s-1)P(s). \tag{T2}
$$
Indeed the two terms before taking the difference are $-2\sum_{v\ne0}\ell(v)P(1+v^{-1})$ and $+2\sum_{v\ne0}\ell(v)P(1+v)$; $v=-1$ has weight zero. The equality $P(sh)=P(s)$ follows from the actual invariance of $H(C)$ and transfer, including all of $H'$.

Take $g\in G$ with $g^m=\overline{\zeta_p}$; then $\ell(g)\ne0$ and $\ell(\overline{\zeta_p})=m\ell(g)$ in the actual orientation. For $s\in g^kH'$, the full product of $1-s$ is $1-\overline{\zeta_p}^k$ when $k\ne0$. At $k=0$ omit $s=1$; the product is $m$ by differentiating $X^m-1$ at one. Thus its logarithm is $\ell(m)=-\ell(p)=0$ because $mp=q-1=-1$ in $\mathbf F_q$ and $\ell(-1)=0$. Combining (T1),(T2) gives the exact integral mod-$p$ test
$$
 \mathcal T_\lambda =
 4\,\operatorname{Cor}_{L'/M}
 \left\{H(C),\sum_{k=0}^{p-1}
     (k\,\ell(\overline{\zeta_p})/2+B_2k^2)\,
     N_{M(C)/L'}y(g^k C)\right\}.
 \tag{T3}
$$
The $H'$-norm in the second slot is a genuine norm, with no division by $p$. Formula (T3) explicitly contains the quadratic auxiliary coefficient of the unshifted original rank-two source, with a prescribed nonzero coefficient, as well as the original linear coefficient.

### The separate determinant comparison

The identities (T1)–(T3) hold before any Selmer-corank hypothesis. The comparison of this exact physical ray unit with a determinant basis must use the equivariant one-research-axis theorem including the finite cyclic auxiliary group. The local acyclicity at the auxiliary prime by itself does not identify the global source. That integral source comparison and the resulting bad-Sha implication are proved separately in the continuation, retaining the actual smoothing and all finite-ray norms.

### What remains on the left side

The $\beta$ part of the added kernels can be removed without any $p$-degree cancellation. In a term with both $D$ arguments present, first shift $D$ by a multiple of $bB_p$ through an entire kernel. The full unweighted $b$ sum in the $V$ slot gives $[\beta]_*V=V$ with that slot now depending only on $D'=\beta D$. Transfer along the genuine $\beta$-fiber in the $F$ slot then gives $[\beta]_*F=F$. This uses the projection formula on full closed orbits; the constants in these two norms are harmless (for $V$ by oddness, and for $F$ the transferred $a$ total fixes or eliminates a global constant). Terms with one $D$-free slot can instead be normed in that slot's counterpart directly. The remaining $\pi$ fibers are shared by both functions. If their common first-level label is $u$ and the shifted other label is $w$, the nonzero inverse weight is $(w-u)^{p-2}$ up to the explicit invertible scalar and the sign of the chosen $D$ orientation, with zero on the diagonal. Its expansion in characteristic $p$ is $\sum_{i=0}^{p-2}(i+1)u^i w^{p-2-i}$. The term $i=0$ has one complete $\pi$ norm and the desired inverse-one label in the other slot. All $i\ge1$, the remaining tame translations, and the preimages for each $k_h$ still belong to the physical left side. An argument proving nonvanishing for just its old projected component does not prove nonvanishing of $\mathcal T_\lambda$.
