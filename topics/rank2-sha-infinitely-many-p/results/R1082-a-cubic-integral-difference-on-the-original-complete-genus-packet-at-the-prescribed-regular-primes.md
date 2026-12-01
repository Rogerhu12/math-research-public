# A cubic integral difference on the original complete genus packet at the prescribed regular primes

**已证明。** 在[保持研究素数 Frobenius 的一阶通常 Selmer 提升处方](R1082-a-regular-ring-prime-with-the-full-first-order-usual-selmer-lifting-property.md)所得的辅助素数上，如果原 $E_{137}$ 的通常 $p$ 主部无限，则原整轨道的三次二项矩也可被 $p^a$ 整除。在原域的范数零点格内，原导子 $\ell$ 的完整属点有三次差分原像。对每个充分大的既定研究 $p$ 及每个预定深度 $a$，这种 $\ell$ 有无穷多个。

Use $d=p^a$, $O=\mathbb Z/d$, $R=O[C_d]$, $X=\sigma-1$, $J=XR$ and $V=E[d]$ as in [the all-prime second moment](R1082-the-complete-second-binomial-moment-on-the-regular-inert-ring-class-ray.md). The original coefficient classes $A_\varnothing,A_t$ are the full labelled parent and its genuine child at one ordinary inert Kolyvagin mark $t$. Under the bad hypothesis, the second moment theorem gives
$$
 A_\varnothing^{[3]}\in H^1(K,V\otimes J^3),
 \qquad A_t^{[2]}\in H^1(K,V\otimes J^2)
$$
as their unique preimages for **every** admissible $t$. Write $h=e_3 A_\varnothing^{[3]}$, $z_t=e_2 A_t^{[2]}$. Here $e_i$ extracts the leading coefficient, as a map $J^i/J^{i+1}\simeq O$. All quotients required here are free over $O$ on their displayed monomials: through degree three the coefficients of $(1+X)^d-1$ vanish in $O$ for $p>3$. The study-prime finite flat reflection, the other ordinary local conditions and the singular comparison at $t$ therefore apply precisely as in the second moment theorem. The class $h$ is positive and usual. Each $z_t$ is positive and usual, since its only possible singular value is the finite--singular image of the **zero** second parent $e_2 A_\varnothing^{[2]}$. This reasoning does not require $z_t=0$.

Multiplication by $X^2$ identifies $R/J^2$ with $J^2/J^4$, sending its basis to $X^2,X^3$. This is an actual Galois-module isomorphism over $K$, since the Artin action is by multiplication. Use the prescribed first-order usual lifting property to choose a usual lift of $z_t$ to $V\otimes R/J^2$. Transport it to $V\otimes J^2/J^4$, and subtract it from the reduction of the **original** $A_t^{[2]}$. The difference has zero $X^2$ coefficient in global cohomology and therefore comes from a unique class $h_t\in H^1(K,V)$ on the $X^3$ coefficient, since $H^0(K,V)=0$. At the new ordinary mark $t$ the coefficient sequence is Galois-split, so the subtraction changes no singular coordinate. The full original comparison gives
$$
 \partial_t h_t=\operatorname{FS}_t(\operatorname{loc}_t h).
$$
At $p$ the transported lift is still finite flat. The unique generic class on the top sublabel is thus finite by the injectivity of finite flat torsors into their generic fibers, as in the preceding theorem. At $\ell$ the final local group is zero, and at every remaining place away from $t$ the conditions remain usual. The isomorphism $X^2$ need not be literally compatible with conjugation on its last coefficient in an uncentered label. One may take the negative projection of $h_t$ to perform the following pairing: its singular vector is already of the required negative cohomological sign, by the original finite--singular comparison on a positive parent. Alternatively use both signs of $h_t$ without projecting.

If $h$ has order $p^b>1$, jointly detect $h$ at order $p^b$ and the primitive usual negative tester $Z$ at full order $d$ at one fresh ordinary $t$. This is exactly the signed unequal-order evaluation lemma of the original integral-order theorem. The local pairing of $h_t$ with $Z$ at $t$ then has order $p^b$, and every other local invariant vanishes. Reciprocity gives $h=0$. Hence the genuine regular parent $A_\varnothing$ belongs to the image of $H^1(K,V\otimes J^4)$.

Over the original cyclic field $L$ its full Kummer array modulo $J^4$ records its ordinary binomial moments. Thus $\sum_{j=0}^{d-1}\binom j3 Y_{\sigma^j,\gamma}\in d E(L)$ in addition to the first three relations. For completeness, let $D_i=\sum_j\binom ji \sigma^j$. Their exact integral identities are
$$
 X D_i=\binom di-\sigma D_{i-1}\quad(i\ge1),\qquad D_0=N.
$$
For $i=1$ this agrees with $XD_1=d-N$. Denote the original norm-zero child by $P$. Let $Q,B$ be the already obtained norm-zero points with $XQ=P$, $XB=Q$. Since $d\mid\binom di$ for $i=2,3$, one has
$$
 D_3P=\binom d3 Q-\sigma D_2Q,\qquad
 D_2Q=\binom d2 B-\sigma D_1B .
$$
The third-moment divisibility therefore implies $D_1B\in dE(L)$, and $C=D_1B/d$ satisfies $NC=0$ and $X^3 C=P$. The fixed torsion clearing and uniqueness of the $p$-primary divisions are the same as for the second moment. This is a statement at each prescribed finite depth on its own actual ring field. The argument uses one global first-order usual lift of a finite class; a higher successive subtraction would require controlling further lifts of its choices.