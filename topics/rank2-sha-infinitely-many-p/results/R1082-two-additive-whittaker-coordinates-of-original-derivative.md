# R1082：原完整首导的两个非平凡加性坐标

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**本条结论已核清，主目标未完成。** 真q-complement torsor的e_n只除q单位；完整p轨给K0=H0=0，原augmentation给K1+K−1=0，故全部log-Gauss carry真消。Uq(1)〈a,bq(Frr²)〉=(H1+H−1)/2，保两θ槽、两389箭头与原有限平面；两加性局部系统的存在不证明该全域和非零。

Take the two symplectic-frame correspondences above at $q\equiv3\bmod4$. Use the same oriented $q$-rays, fixed symplectic determinant, two genuine CM heads, balanced determinant tensor, actual two $389$ maps and first old test. Let $\nu$ be a primitive $q$th root in a finite extension of the coefficient field $k$ of characteristic $p$. This coefficient root is independent of the chosen Weil value in the residue field. On $Y^1$ put
$$
 N_z(P,Q)=(P,Q+zP),\qquad
 e_n=q^{-1}\sum_{z\in\mathbf F_q}\nu^{-nz}N_z^*
 \quad (n\in\mathbf F_q).
$$
These are genuine orthogonal idempotents since $q$ is a unit in $k$. Each map $N_z$ preserves the symplectic component over the chosen residue field. Take $a^Q$ on the first leg via the isogeny with kernel $\langle Q\rangle$, $B_i=\theta_P^*b_i$ and $C_j=\theta_Q^*c_j$. These are the arithmetic compactly supported pullbacks, with the determinant section understood as in the preceding two-frame formula. Set
$$
 J_{ij}(n)=\operatorname{tr}_{Y^1/k_r}
    \langle{\rm Det},(e_n a^Q)\smile B_i\smile(e_{-n}C_j)\rangle,\qquad
 K_n=\sum_{i,j}J_{ij}(n),\qquad H_n=\sum_{i,j}(i-j)J_{ij}(n).
$$
Then with the original normalization one has
$$
 U_q(1)\langle a,b_q(\operatorname{Fr}_{r^2})\rangle=
          \tfrac12(H_1+H_{-1}).
 \tag{1}
$$
Although the summands can require the coefficient extension containing $\nu$, the complete right side is the indicated original $k$-valued contraction. For the original $-43$ common $\psi$, the two unramified theta roots in the primitive ratio have product exactly one: the ray labels of the unramified inducing roots are $\rho(\bar{\mathfrak q})$ and $\rho^{-c}(\mathfrak q)=\rho(\bar{\mathfrak q})^{-1}$, and $\psi(\bar{\mathfrak q})\psi(\mathfrak q)=q^j$ before the two factors $q^{-j/2}$. The first central character is trivial. Thus in this original setting the full primitive factor is $q+1-q^{-h}a_q(f_{p+1})=\det(1-\operatorname{Fr}_q\mid T_0)$, with $T_0=T(f_{p+1})(-h)$. Formula (1) is a unit test at the indicated regular starters. The Frobenius determinant here is that of $T_0$; the corrected ring-class norm of the original active twist retains its own $\eta_1$ and normalizations.

Indeed $N_z^*$ fixes $B_i$. For $d=\pm1$ the first map for the direction $\langle P+dQ\rangle$ is the $N_{1/d}$ translate of the map with kernel $\langle Q\rangle$. Simultaneous translation in the trace of a triple of classes fixes its value. Terms whose three additive characters fail to multiply to one therefore vanish, giving the full expansion
$$
 I_{ij}(d)=\sum_n\nu^{n/d}J_{ij}(n).
$$
For $S_u:(P,Q)\mapsto(uP,u^{-1}Q)$ the covariance is
$$
 S_u^*N_z^*=N_{u^2z}^*S_u^*,\qquad
 J_{ij}(n)=J_{i+\delta(u),j-\delta(u)}(n/u^2).
$$
In the second formula $a^Q$ is fixed by $S_u$, and $B_i,C_j$ acquire their original labels of opposite displacement. For $n=0$ the full orbit of each $(i,j)$ as $(i+h,j-h)$ has $p$ elements, with constant value of $J$. Its unweighted sum and its sum weighted by $i-j+2h$ are both zero in characteristic $p$, so
$$
 K_0=H_0=0.
$$
For $n\ne0$ write $n=e u^2$ with $e=\pm1$. Since $q\equiv3\bmod4$ these are the two square-class representatives and $\delta(-1)=0$. The equation above gives
$$
 K_n=K_e,\qquad H_n=H_e-\delta(n)K_e .
$$

Apply the unweighted version of the fibre-square and component calculation in the preceding proof. It reads the augmentation of the actual tripod class, hence is zero: the entire faithful comparison differs from $U_q$ times the original class only by a norm-ideal image, whose augmentation is zero modulo $p$, and the original augmentation vanishes by its norm and residual bottom. Explicitly this means
$$
 0=\tfrac12 \sum_{d=\pm1}\sum_{i,j} I_{ij}(d)
   =K_0-\tfrac12(K_1+K_{-1}).
$$
The last equality uses the fact that for either square class $\mathcal C$ of $\mathbf F_q^\times$,
$\sum_{n\in\mathcal C}(\nu^n+\nu^{-n})=-1$, since negation interchanges the two classes. Similarly, for both square classes the weighted sum equals a *single* scalar,
$$
 \sum_{n\in\mathcal C}(\nu^n+\nu^{-n})\delta(n)
       =\sum_{x\in\mathbf F_q^\times}\nu^x\delta(x),
$$
because $\delta(-n)=\delta(n)$. Substitution in the signed two-frame formula first gives
$$
 -H_0+\tfrac12(H_1+H_{-1})
 +\tfrac12(K_1+K_{-1})\sum_{x\ne0}\nu^x\delta(x).
$$
The two established zero identities yield (1). No vanishing of either $K_1$ or $K_{-1}$ on its own is required.

There is an equivalent curve with one point marked. The cover forgetting $Q$ from $Y^1$ to the corresponding curve with marked $P$ is the torsor of symplectic complements under the additive group $\mathbf F_q$. After extension to $k(\nu)$ the $n$ and $-n$ idempotents give opposite rank-one local systems from this actual finite étale covering. The middle $B_i$ descends and their tensor product is trivial. With the standard invariant pullback convention, the arithmetic trace upstairs is $q$ times the corresponding trace downstairs. This description retains the full first derivative on both theta heads. Neither the existence of a nonzero local generic vector nor the nonzero finite Gauss constants assert the global nonvanishing of $H_1+H_{-1}$.


## Sources and prior proved inputs

This is a direct calculation on the actual finite étale cover from [the two-frame proof](R1082-two-symplectic-frame-good-prime-first-derivative.md). The multiplier is the integral one in [the tripod proof](R1082-projective-split-ray-tripod-and-primitive-euler-factor.md), and the good-prime pairing is the original one in [R1082](R1082-good-prime-detection-and-relative-density.md).
