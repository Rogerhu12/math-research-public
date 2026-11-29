# R1080：原−43正则split二阶奇部与严格测试

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**只登记本条已核清结论；主目标未完成。** 固定负扭usual Sel外有限p为0使strict负H²维≤1，秩≥3时保留真R₂严格测试；原p²逐坐标FS及X²规范给b_{q,2}−cb_{q,2}≠0⇒通常全Sha[p∞]=0。只有同一全域二阶奇部可用，raw toric二阶不替代。

[正则split首导数](R1080-regular-split-first-ring-class-derivative.md)、[原首导数](R1080-first-ring-class-derivative-usual-selmer.md)、[固定Kohnen归一及原典种子](../notes/2026-11-29-frobenius-five-simultaneous-twist-units.md)。

Use the fixed Marannino system and all hypotheses of R1080 for $E=389{\rm a}1$, $K=\mathbf Q(\sqrt{-43})$, $T$ and $V=T/p=E[p]\otimes k$, where $k$ is the unramified residue coefficient field. Exclude also finitely many primes specified below. The regular starter $q$ is split in $K$, $q=1\bmod p$, $q\nmid 43\cdot389p$, and $F_q-1$ is invertible on $V$. Use the actual order-$p$ quotient $C_q/K$ of the ring class group and its generator $\sigma$. Set $R=k[C_q]=k[X]/X^p$, $X=\sigma-1$. For $d=2,3$, $R_d=R/(X^d)$ with the regular local-system action of $G_K$ through $C_q$. Write $\iota$ for the involution $\sigma\mapsto\sigma^{-1}$. All unipotent testing primes below have the original order-$p^2$ ring class layer and determinant valuation one, and split mutually with $q$ and any other stated layers.

If the true first derivative $b_q$ is zero, the second coefficient $b_{q,2}\in H^1(K,V)$ is defined by
$$
 [Z_q\bmod X^3]=X^2 b_{q,2}\quad\text{in }H^1(K,V\otimes R_3).
$$
Here $X^2:R_3/(X)\to R_3$ is the socle inclusion. If $b_{q,2}-cb_{q,2}\ne0$, then $\Sha(E/\mathbf Q)[p^\infty]=0$. The criterion alone does not assert nonvanishing of this coefficient.

**The old negative twist and strict tests.** The *integral* theta coefficient for $E=389{\rm a}1$ in Mao–Rodríguez Villegas–Tornaría, Table 4, is $c_5(43)=-3$. Their $c_5(3)=1$. Both odd fundamental discriminants $-43,-3$ have symbol $-1$ at $389$. The Kohnen line and normalization comparison of the fixed Frobenius-five note, together with nonvanishing of the seed $L(E^{-3},1)$, therefore give $L(E^{-43},1)\ne0$. The classical analytic-rank-zero finiteness theorem gives both rank zero and finite *usual* $\Sha(E^{-43}/\mathbf Q)$. Excluding its finitely many primary primes and the rational torsion primes leaves $\mathrm{Sel}_p(E^{-43}/\mathbf Q)=0$. This uses no decimal central value. Since $[K:\mathbf Q]=2$ is prime to $p$, restriction and the quadratic character decomposition identify it with the negative part of the usual residual Selmer group of $E/K$; local Kummer conditions commute with this degree-two decomposition.

Let $\mathcal F$ impose zero at the unique $p$-adic place of $K$ and the usual unramified conditions elsewhere. At $389$ the residual local $H^1$ over $K$ is zero under the hypotheses of R1080. At other primes different from $p$ where the curve has good reduction the usual finite local condition is unramified. All archimedean corrections vanish for our odd $p$. At $q$ the entire local $H^1(K_w,V)$ is zero, as is $H^0(K_w,V)$ and $H^2(K_w,V)$: Frobenius has no eigenvalue $1$, the cyclotomic character is $1$ mod $p$ there, and $V^*(1)=V$. The same statements follow on the short unipotent coefficient modules by dévissage. Thus we may use the full local complex at $q$, an acyclic complex both before and after thickening.

The dual condition $\mathcal F^*$ on $V^*(1)=V$ is full at $p$ and usual elsewhere. The negative part of its global Selmer group embeds, by localization, into
$$
 \bigl(H^1(K_p,V)/H^1_f(K_p,V)\bigr)^- .
$$
Indeed the kernel is the usual negative Selmer group proved zero above. The target has $k$-dimension one. By local restriction and quadratic twisting this is the rational local quotient for $E^{-43}$ at $p$. Its $p$-primary residual invariants are zero from the nonanomalous hypotheses $a_p(E)\ne\pm1\bmod p$, while the finite Kummer line has dimension one and local Tate duality makes it its own annihilator. The same argument works via the unramified quadratic twist at $p$. Consequently
$$
 \dim_k H^2_{\mathcal F}(K,V)^-\le1.
 \tag{1}
$$
Here use the Selmer complex with local unramified complexes at the primes of good reduction away from $p,q$, zero complex at $p$, and the just described acyclic choice at $q$. Poitou–Tate duality identifies its $H^2$ with the dual $H^1$ for the orthogonal complexes. If using strict zero rather than a truncated local complex at $p$, the usual extended-Selmer correction is $H^0(K_p,V)$, which is zero. The unramified local complexes have the full invariants in degree zero; at $q,389$ there are no residual invariants requiring a correction. Thus (1) bounds the obstruction group itself.

On $V\otimes R_2$, let complex conjugation transport the ring by $\iota$ and transport $V$ by $c_E\otimes1$. The subquotients in the exact sequence
$$
 0\longrightarrow XV\longrightarrow V\otimes R_2
       \longrightarrow V\longrightarrow0
$$
both identify with $V$ over $G_K$, while the action on $XV$ has the additional sign $-1$ under $c$ because $\iota X=-X\bmod X^2$. At $p$ the ring class extension is split: the prime $(p)$ is principal with rational generator, and is unramified in $C_q$. In any case the strict local complex there is zero. At every unramified local condition the standard two-term Frobenius complex of the unramified module respects the coefficient exact sequence. At $q$ use the acyclic full local complex. These give an exact triangle for the strict complexes. Its connecting map on the rational strict subspace
$$
 \mathrm{Sel}_0(E[p]/\mathbf Q)\otimes k
 \longrightarrow H^2_{\mathcal F}(K,V)^-
$$
therefore has rank at most one. Its kernel consists of tests with an actual lift in $H^1_{\mathcal F}(K,V\otimes R_2)$, strict at $p$. One may instead give the lifted test the inverse regular action by applying $\iota$, which reduces to the identity on its original value. Averaging the lift with its $c$-transport is allowed since $2$ is a unit. In particular, if the rational strict dimension is at least three, at least two dimensions of strict tests have such lifts.

**Second coefficient and the real testing-prime array.** Every $V\otimes R_d$ has a filtration with graded pieces $V$. Since $H^0(K,V)=0$, we have $H^0(K,V\otimes R_d)=0$ for each $d$. The exact sequences with kernels $X^{d-1}V$ imply injectivity of the socle inclusion on $H^1$. For $d=2$, the zero augmentation of $[Z_q]$ allows a representative in $X(V\otimes R)$ after subtracting the coboundary of an augmentation lift of a zero-cochain. Its $X$-coefficient equals $-b_q$. If $b_q=0$, lift a zero-cochain for this coefficient and subtract its coboundary multiplied by $X$. The resulting representative takes values in $X^2(V\otimes R)$, giving the stated $b_{q,2}$. The socle injection for $d=3$ guarantees independence of both adjustments. A change of generator multiplies this second coefficient by a nonzero square when the previous two vanish.

Suppose now that the rational strict dimension is at least three. The original first-derivative criterion and its regular-starter extension give $b_q=0$ and $b_t=0$ for every admissible tester $t$ as above. Write original compatible arrays at precision $p^2$ and then reduce them as in R1080 §3. The exact $t$ face in the $qt$ layer is a multiple of $L_t=0\bmod p$, so taking only the $t$ derivative gives a genuine residual cocycle
$$
 D_t Z_{qt}=N_t A,\qquad
 A\in Z^1(K,V\otimes R),\qquad \operatorname{aug}_q A=L_q b_t .
$$
The last face is a coboundary. Subtract the coboundary of $h\otimes1$ for any $h$ lifting a primitive of this face. The result has coefficients in $X R$, which is canonically $R/(X^{p-1})$ by multiplication by $X$. Divide there and map to $R_2$, obtaining a global class $W_t\in H^1(K,V\otimes R_2)$. Equivalently this uses the canonical injection from the augmentation ideal on $H^1$, since $H^0(K,V)=0$. At $t$ the $q$-layer is split and $V$ is unramified. Therefore the correcting coboundary has zero inertia value there.

Use each $q$-coordinate of the *actual* integral upper array for R1080 §4 at $w\mid t$. Before division the residual inertia value in $R$ is
$$
 A(\tau_w)=-\varepsilon_w u_w\,\operatorname{adj}(F_w-1)
                     Z_q(\mathrm {Fr}_w),
 \qquad u_w=\overline{L_t/\det(F_w-1)} .
$$
The displayed adjugate is the residual operator. On this decomposition group a change of lower representative adds a vector in $(F_w-1)(V\otimes R)$ on Frobenius, because the $q$-action is trivial there, and the adjugate kills the change. Thus use the representative of $Z_q$ which starts with $X^2b_{q,2}$. Division of the full $R$-identity by $X$ and reduction to $R_2$ give
$$
 W_t(\tau_w)=-\varepsilon_w u_w X\,\operatorname{adj}(F_w-1)
                               b_{q,2}(\mathrm {Fr}_w).
 \tag{2}
$$
This does not infer a $p^2$ identity from the residual cochain adjustment; the original $p^2$ calculation is done before applying the residual identity and the adjugate.

Choose a nonzero liftable strict rational test $y$; apply the original joint Chebotarev statement to $b_{q,2}-c b_{q,2}$ and $y$ if the first is nonzero. It gives an admissible $t$ where both have nonzero finite evaluations and where the $q,t$ layers split in both directions. Let $\widetilde y$ be a strict $R_2$-lift with the inverse regular action. The Weil pairing on $V$, ring multiplication on the two coefficient factors, and extraction of the coefficient of $X$ give a $G_K$-equivariant pairing with $\mu_p\otimes k$: the direct and inverse regular actions cancel. Equivalently keep regular coordinates in both slots and apply $\iota$ to the second before multiplying. At $p$ the full lift has zero class. At $q$ the local cohomology vanishes by dévissage, and at $389$ it vanishes also (the ring class extension is split there, since $(389)$ is a rational principal ideal). Everywhere else except $t,\bar t$ the classes are unramified. At each of these last two places (2) is already a multiple of $X$, so the terms of positive degree in the lifted test contribute zero. The two local pairings sum to the ordinary one-dimensional pairing between $y$ and $b_{q,2}-cb_{q,2}$, up to the same nonzero scalar as R1080 §4: $u_w$ agree, $\varepsilon_{\bar w}=-\varepsilon_w$, and transport under $c$ preserves the Brauer invariant with the Weil and tame-root orientations transported together. The coefficients are taken in the same global ring coordinate at both places. The sum is nonzero, contradicting global reciprocity.

This proves the criterion by the same parity and Cassels argument as the first-derivative theorem. The odd projection, the actual global second coefficient, and the strict lift at $p$ are essential to this argument. The definite toric quadratic moment of a different field or the second coefficient of the modular-form side of a rational logarithm does not supply its hypothesis without an integral comparison.

[Mao–Rodríguez Villegas–Tornaría, §4.3, Table 4, $d=43$](https://frvillegas.github.io/pdf/frv-comp-central-values-1.pdf). [Nekovář, Selmer complexes, §5.4 for global duality](https://www.numdam.org/item/AST_2006__310__R1_0/). The original split-prime choices, local finite–singular formulas and the usual parity argument are those of R1080.
