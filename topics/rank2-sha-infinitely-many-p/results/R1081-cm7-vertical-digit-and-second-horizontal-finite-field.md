# R1081：真垂直一位与第二首导数的有限域读数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本文只登记已核清的构造、恒等式与条件结论；主目标未完成。**

实际一轴源给唯一垂直t=Y0/p，π²层整关系支付其读值；第二首导数在指定ν满足 j_v(Frν)=(v_p t_p²)^R。坏s≥4迫真v成为p²次幂；仍须独立违反这个全标号条件。

沿用[实际有限射线源U](R1081-cm7-finite-ray-determinant-and-two-first-derivatives.md)及[固定第一槽V](R1081-cm7-fixed-weight-two-coefficient-and-first-slot-nonzero.md)的全部曲线、标号与单位。

Use (U1)–(U3) for $B=X_0(49)^{(5)}$ and $E=B^{(2)}$ over $K=\mathbf Q(\sqrt{-7})$, in the stated ordinary ray. Write $A\in B[\pi]$, $A_2\in B[\pi^2]$ with $\pi A_2=A$, and $\gamma=1+p$ in $\mathcal O_{K,\pi}^\times/(1+p^2)$. In this normalization $[p]A_2=[\beta]A$. All Teichmüller scalars acting on $A_2$ mean their actual reduction modulo $\pi^2$. Keep all normalized functions and frozen Tate frames of (U1). In particular the entire function $U$ carries the physical finite character $\vartheta$. Write multiplicative tensors additively until the finite-field formula. The first frame field $M$ has degree prime to $p$ and contains the original tame, $\pi$ and $\beta$ first labels. Put $M_2=M(B[\pi^2])$.

## The ordinary bottom digit with no root selection

Let $Y_0=\sum_{a\ne0}\omega(a)^{-1}U(\beta[a]A)$ as an actual $\mathbf Z_p$-unit tensor over $M$. It belongs to the finite multiplication character $\omega(d_B)\vartheta$. Multiplication by $p$ is injective on this eigenspace: the only possible kernel is made of $p$-power roots of unity, and the prime-to-$p$ character on their $p$-torsion is $d_B e_B$, different from $d_B\vartheta$ on the $\beta$-inertia. The integral coefficient $\omega(d_B)\vartheta$ here is the finite lift of the residual frame, and is distinguished from the full $\pi$-adic CM character on the research tower.

Use the single $\pi$-axis version of the determinant in (U1) at the base auxiliary conductor, without $\lambda$. At the *actual* central Tate specialization it is zero integrally. To see this, take a two-term free presentation on this character block, with the split infinite-place term treated in the determinant map as in R1078 §24. The augmented matrix over $\mathbf Z_p$ has rational cokernel of dimension at least $s-1$. Smith transformations over $\mathbf Z_p$ give at least $s-1$ exactly zero rows in the augmented matrix, keeping every torsion pivot. Thus every determinant cochain coordinate is in $(T^{s-1})$ before specialization, where $T$ is centered on the physical Tate character. For $s\ge2$, this gives zero in $H^1$ with integral central coefficients. In this one-variable ring, the coefficient exact sequence for multiplication by $T^{s-1}$ also gives an actual division of the class in global $H^1$ before specializing to another integral character. All these classes are defined on the same $G_{K,\Sigma}$, as in R1078 §§20 and 24. Restricting, twisting, or multiplying by the fixed invertible smoothing and Euler operators commutes with the coefficient maps.

The finite Teichmüller specialization used for $Y_0$ differs from the exact central one on $1+p\mathbf Z_p$. Its value of $T$ is $\gamma^{\pm1}-1$, which generates $p\mathbf Z_p$. At the finite first frame the Euler factors, smoothing and label scalars are the units of (U1). It follows that $Y_0\in p^{s-1}(M^\times\otimes\mathbf Z_p)$ in its own finite block. Put $t=Y_0/p$ there. This is a unique tensor. The valuations of $Y_0$ outside the fixed good-integer set vanish, so the same is true for $t$. In particular $t\in p^2(M^\times\otimes\mathbf Z_p)$ under $s\ge4$. Only this principal one-variable assertion is being used here.

To compute the first digit of $t$ directly, restrict the exact central class modulo $p^2$ to $M_2$. The $\pi^2$ Tate frame then trivializes the coefficient into the actual Kummer module. Use the full original Robert unit and (U1) at this finite level: the smoothed source is a group-ring unit times the following primitive weighted sum. Its vanishing therefore gives
$$
 0=\sum_{i=0}^{p-1}\ \sum_{a\ne0}\omega(a)^{-1}(1+p)^{-i}
 U\!\left(\beta[\omega(a)(1+p)^i]A_2\right)
 \quad\bmod p^2.                                                        \tag{W1}
$$
A different primitive generator at $\pi^2$ changes the same physical labels on both sides; (W1) uses the fixed choices above. The inverse Tate exponent in (W1) is the full one. For fixed $a$, the $i$-sum without $(1+p)^{-i}$ runs through the complete $\pi$-fiber above $\beta[a]A$. Its norm returns $U(\beta[a]A)$, because $\pi$ is one on the tame marks. A normalization constant drops in the zero-mass $a$-sum. Expanding $(1+p)^{-i}=1-pi\bmod p^2$ and using the injectivity of multiplication by $p$ on the required prime-to-$p$ eigenspace gives
$$
 \operatorname{res}_{M_2/M}t=
 \sum_{i=0}^{p-1}\ \sum_{a\ne0} i\,\omega(a)^{-1}
 U\!\left(\beta[\omega(a)(1+p)^i]A_2\right)
 \quad\bmod p .                                                         \tag{W2}
$$
If necessary first project the relation to that finite tame eigenspace; the right side is already there, because the Teichmüller lifts of the multiplicative $a$ labels only permute them. No division of a Kummer class after restriction to a $p$-degree field is used to infer its descent. The tensor $t$ was intrinsically defined over $M$, and (W2) computes its restriction. In particular a later finite-field evaluation of (W2) must take place in the same residue field as $t$ when a $p$-primary residue of $t$ is required.

## The horizontal degree-$p$ norm-one identity in one finite residue field

Let $L=M(C)$ and $L'=L^{H'}$ as in (T3), and use the fixed $\sigma$ on $L'/M$. For the physical $v=N_{L/L'}y(C)$ its norm is $-2Y_0=-2pt$, with the sign and factor from $\epsilon_E(\alpha)=-1$. Thus $v^\circ=v+2\,\operatorname{res}t$ has norm zero integrally. In the field tensor write $v^\circ=(\sigma-1)z$. In the orientation of (V6), $j_v=\operatorname{Kum}(N_{L'/M}z)$ after the physical projection. Indeed the added base term under Shapiro has coefficient $1+\cdots+\sigma^{p-1}=(\sigma-1)^{p-1}$ modulo $p$ and has zero first coefficient. Nontriviality of $r_2=e_B\vartheta$ removes the global connecting ambiguity in $H^0$. The construction of $j_v$ over the ring of $\Sigma$-integers is (U3); field Hilbert 90 is used solely for this degree-one specialization.

Select a degree-one good test prime $\nu$ of $K$, distinct from the auxiliary and fixed primes, splitting completely in $M_2$ and with Frobenius $\sigma$ in $L'/M$ and $p\parallel Q-1$ for $Q=N\nu$. One may require that its Frobenius in $L/M$ have trivial prime-to-$p$ component. These conditions are compatible: the $\lambda$-ray is totally ramified at $\lambda$, $M_2/M$ is the first principal $\pi$-line, and the extra cyclotomic $p^2$ character can be prescribed independently using the $\beta$-line (it is ramified at $\beta$, where the $\pi$-extension is unramified). Equivalently impose the two research principal coordinates by CM ray CRT. All tame frame and adjunctions are taken first. If $j_v\ne0$, one may additionally make its evaluation at $\nu$ nonzero by Chebotarev. Over $M$ its Kummer extension has nontrivial conjugation character $e_B\vartheta$, while the specified principal axes, the auxiliary extension and the cyclotomic $p^2$ step are abelian over $K$ and hence have trivial conjugation on their elementary $p$-parts. This last implication supplies detection of a nonzero $j_v$; it is not an independent nonvanishing theorem for $j_v$.

At the chosen prime the actual residue fields in $L'/M$ are $k'=\mathbf F_{Q^p}$ and $k=\mathbf F_Q$, with $\sigma$ acting by the $Q$-power automorphism. Put $n_Q=1+Q+\cdots+Q^{p-1}$ and $R=n_Q/p$. Here $R$ is an integer with $R\equiv1\bmod p$ for $p$ odd. For $x$ in either finite field write $x_{(p)}$ for its canonical $p$-primary projection. The $p$-primary orders are $p^2$ in $k'$ and $p$ in $k$. In evaluating $t_{(p)}$ from (W2), every point of $B[\pi^2]$ actually lies in $k$. Thus the right side of (W2), interpreted multiplicatively and projected to $k^\times_{(p)}$, computes $\bar t_{(p)}$ with no selected $p$th root. At $C$ the true $H'$ norm is retained in $\bar v$; under the extra prime-to-$p$ Frobenius condition all its factors lie in $k'$.

A representative of the local $z$ may be made a unit, since the extension is unramified and a base uniformizer only changes its norm by a $p$th power. From $\bar z^{Q-1}=\overline{v^\circ}$ on finite multiplicative tensors, the Kummer evaluation of $j_v$ at this Frobenius, in the chosen frame, is
$$
 (\overline{N z})^{(Q-1)/p}
   =\bar z^{(Q^p-1)/p}
   =\big(\bar v_{(p)}\,\bar t_{(p)}^2\big)^R\in\mu_p(k).                \tag{W3}
$$
The first two expressions may equivalently be formed on $p$-primary projections, as their prime-to-$p$ factors are killed by these exponents. The last expression uses the exact norm-one relation, so its base has order at most $p$ on the $p$-part. The full $\pi^2$ first digit in (W2) and the horizontal auxiliary norm are separate factors of this same field identity. If the usual $\Sha[p^\infty]$ is infinite, then $s\ge4$ in the original comparison: $t_{(p)}=1$ at every such $\nu$, and $j_v=0$ by (U3). Therefore (W3) implies
$$\bar v\ \in (k'^\times)^{p^2}.                                      \tag{W4}$$
Here and in (W4) the products of units are read with their true $\mathbf Z_p$ exponents, equivalently modulo $p^2$ on $k'^\times_{(p)}$. A proof that a genuinely occurring pair $(\lambda,\nu)$ violates (W4) infinitely often in $p$, or otherwise produces a nonzero value in (W3), is still missing.
