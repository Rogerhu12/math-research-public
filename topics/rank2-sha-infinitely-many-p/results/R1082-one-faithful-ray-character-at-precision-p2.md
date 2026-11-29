# R1082：单个真本原角色的指定首格

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明的是本文完整比较与恒等式，主目标未完成。** 在真正权二物理 lifts 的 p² 精度，完整 P_ζ=pΣ_sζ^sT_s；P_ζ/(pϖ) modϖ 正是原 b_q 读数的固定单位倍。需精确 v_ϖ=p，复非零或更高赋值均不足。

原源及通常 Selmer 条件桥见[R1080 首导数](R1080-first-ring-class-derivative-usual-selmer.md)。

Retain the original $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-43})$, the ordinary search prime $p$, the split order-$p$ ray prime $q$, and $m=(q-1)/p$ from the good-prime Poincaré-divisor formula. Write $\mathcal O$ for the unramified coefficient ring there, $k=\mathcal O/p$, $C=\langle\sigma\rangle$ for the actual ray quotient, $\mathcal O'=\mathcal O[\zeta_p]$ and $\varpi=\zeta_p-1$. Fix a primitive $p$th root $\zeta_p$ in this coefficient ring. The following identity expresses the whole residual signed sum in terms of one specified faithful character of $C$. The intermediate integral computations concern the true weight-two lifts constructed in the two preceding notes.

## Sufficient precision in the residue field

Strengthen the good-prime Chebotarev conditions by requiring complex conjugation on $E[p^2]$ up to the chosen conjugacy class, and $r\equiv1\bmod q$. In particular $r\equiv-1\bmod p^2$. Require the same action as complex conjugation on the finite character quotients determining the maps to $B$, their two ordered $p$-ray fields, and their prime-to-$q$ marked determinant fields. The difference required on $\mu_q$ is compatible. The intersection of the away-from-$q$ extension with $\mathbf Q(\mu_q)$ is trivial since the latter is totally ramified at $q$. After the two ordered $p$-rays have been adjoined, the extra inertia index at $q$ is a $p$-power. The intersection with $\mathbf Q(\mu_q)$ therefore has $p$-power degree, on which $-1\in(\mathbf Z/q)^\times$ acts trivially. The extension-of-automorphisms criterion gives the specified element of the total Galois group. Fixed prime-to-$p$ auxiliary residue degrees, if introduced just to split cusps, are retained in traces. Equivalently one uses the whole marked curve with all components.

Over $k_r=\mathbf F_{r^2}$ the $p^2$-torsion of $E,B$ and $\mu_{p^2}$ are rational. For $B$ this follows from $\Phi_r^2=-r$. More generally arithmetic Frobenius on both full integral weight-two CM packets over $k_r$ is the scalar $-r$, including every ray label. Each invariant first $E[p]$-test consequently lifts to a true $E[p^2]$-test. Choose its arithmetic normalization at the origin, followed by the actual modular map, and a compatible $\mu_{p^2}$ generator. All evaluations in the sequel take values in $\mathcal O/p^2$ or its extension to $\mathcal O'/p^2$.

If the original class $b_q\ne0$, these stronger conditions do not remove every detecting prime. For sufficiently large $p$ the projection of $G_K$ on $E[p^2]$ contains $\mathrm{SL}_2(\mathbf Z/p^2)$, with its full commutator subgroup still present on adjoining fields abelian over $K$. In $L=F K(E[p^2])$, with $F$ the marked and finite character field over $K$ including $\mu_q$, this gives a central element $(-I,1)$ acting as $-1$ on $E[p]$. Sah's lemma and inflation-restriction show that restriction of $b_q^\pm$ to $G_L$ is injective. Using an order-two lift $s$ in $\operatorname{Gal}(L/\mathbf Q)$ of the specified restrictions, the values at the squares of Frobenius lifts $x\widetilde s$, $x\in G_L$, of each restriction vary by $(1\pm s_E)b_q^\pm(x)$. A nonzero restricted class has image spanning an $\mathrm{SL}_2(\mathbf F_p)$-stable nonzero subspace, so the corresponding sign projection is nonzero. The two possible variations are on the distinct eigenspaces of $s_E$. This is the preceding good-prime splitting test with $E[p^2]$ replacing $E[p]$. Apply Chebotarev in the finite extension cut out by both restricted cocycles.

## The faithful pair of true modular maps

Use exactly the fixed-$B$ lifts of the original true single-ray heads and the integral tensors from the good-prime comparison. Denote the two families of maps $X\to B$ by $m_{i,t},n_{j,t}$, $i,j\in\mathbf F_p$. Apply the fixed CM idempotent $\pi_\eta$ on each of the two inputs. The same diamond in the two markings translates both indices by one. For the first label lift below $q$: take the actual weight-two $E$-old quotient on the full $p$-marked curve of tame level $389$ before introducing any $q$-marking. Pull the chosen invariant $E[p^2]$-dual test back via this actual modular map, using its origin normalization; coefficient-linear combinations and the true determinant twist use the identifications above. Now pull this arithmetic class along the map forgetting the generator of the cyclic subgroup $H_q$ followed by the original $\pi_2$ quotient by $H_q$. The common $q$-diamond is the identity after the generator has been forgotten. The chosen integral $p$-tensor acts only on the $p$-frame. This constructs $a_t$ invariant under the $q$-diamond over $\mathcal O/p^2$ itself and with the prescribed reduction, without averaging the $p$-part of the $q$-diamond. The Poincaré bundle $\mathcal P$ on $B^2$ is rigidified on both axes. Pullbacks of its cross class are bilinear in coefficient-valued homomorphisms. Use the origin- and cusp-normalized maps on the complete sum of components, killing any cuspidal translation on the non-Eisenstein part as in the fixed-threefold construction. Equivalently one can use the true precomposition translates of pointed maps and the localized integral correspondence annihilating the relevant finite cuspidal group. The residual normalization agrees with the original tuple of maps and the first label. The localization acts by a unit on the full original CM head and is inverted on that finite head. This allows the complete tuples of translates to be chosen geometrically before reduction modulo $p^2$.

Write
$$
 T_{i,j}=\sum_{t,\mathrm{components}}
 \operatorname{tr}_{X/k_r}\!\left(a_t\smile
 c_1\left((\pi_\eta m_{i,t},\,\Phi_r\pi_\eta n_{j,t})^*
 \mathcal P\right)\right)\in\mathcal O/p^2,\qquad
 T_s=T_{s,0}.
$$
The Galois normalization, all actual $389$-maps, all coefficient tensors and any auxiliary tame residue degrees remain in this definition. By the actual common diamond, change of variables on $X$ gives $T_{i,j}=T_{i-j,0}$ over $\mathcal O/p^2$. The original residual formula and the zero residual base class give
$$
 \sum_s T_s=0\bmod p,\qquad
 \langle b_q(\mathrm{Fr}_{r^2}),a\rangle
   =-\frac{1}{m u_r}\sum_s s T_s\bmod p .                 \tag{1}
$$
Here $u_r\in k^\times$ is the single scalar of the signed fixed Poincaré cross-divisor in the fixed-$B$ note. The normalizations in (1) are at precision $p$, the same precision at which the weight-two comparison with the original source was proved.

For each $t$ define the genuine faithful eigenvectors
$$
 U_t=\sum_i\zeta_p^{\,i}\pi_\eta m_{i,t},\qquad
 V_t=\sum_j\zeta_p^{-j}\pi_\eta n_{j,t}.
$$
The choice of plus in the first exponent fixes the sign of $\varpi$. These are coefficient-linear combinations of true weight-two maps. On a simultaneous diamond they transform by reciprocal characters. They belong in characteristic zero to the specified one-dimensional ray eigenslots in the two physical packets, which are generated by $\theta_{\xi_-\rho}$ and $\theta_{\xi_+\rho^{-1}}$ upon conjugating the original third induction. They keep the two ordered embeddings specified before taking this Fourier pair. These sums have integral coefficients, with no idempotent factor $1/p$.

Use the genuine finite-field Frobenius on the second $B$ factor and set
$$
 {\mathscr P}_{q,r}(\zeta_p)=
 \sum_{t,\mathrm{components}}\operatorname{tr}_{X/k_r}
   \left(a_t\smile c_1((U_t,\Phi_r V_t)^*\mathcal P)\right)
       \in\mathcal O'/p^2 .
$$
Exact diamond reindexing and integral bilinearity give
$$
 {\mathscr P}_{q,r}(\zeta_p)
     =\sum_{i,j}\zeta_p^{\,i-j}T_{i,j}
     =p\sum_{s=0}^{p-1}\zeta_p^s T_s.                    \tag{2}
$$
All $p$ inverse pairs over each difference $s$ have been included. In the ring $\mathcal O'$, $p$ is a unit times $\varpi^{p-1}$. Thus (1), (2), and $\zeta_p^s\equiv1+s\varpi\bmod\varpi^2$ give the exact first coefficient
$$
 {\mathscr P}_{q,r}(\zeta_p)\in p\varpi\,\mathcal O'/p^2,\qquad
 \boxed{\displaystyle
 \langle b_q(\mathrm{Fr}_{r^2}),a\rangle
 =-\frac{1}{m u_r}\left(
   \frac{{\mathscr P}_{q,r}(\zeta_p)}{p\varpi}\bmod\varpi
 \right).}                                                \tag{3}
$$
The quotient modulo $\varpi$ is well-defined since $p^2\subset p\varpi^2\mathcal O'$. Replacing any true lifts by compatible ones with the same residual ray data changes the right side only through the already fixed residual signed sum in (1). A primitive test with (3) nonzero is equivalent to valuation exactly $p$ in the $\varpi$ normalization. Complex nonvanishing or a higher unspecified valuation at this character would leave that condition open. The proof uses no comparison of the original high-weight Euler source modulo $p^2$.

The corresponding integral circulant without $\zeta_p$ has entries $[i-j]_p$ given by the representatives $0,\ldots,p-1$. Its functional on the complete two-ray tuple is $p\sum_s s T_s$ over $\mathcal O/p^2$. This is also a valid way of paying one factor $p$. Replacing $[i-j]_p$ by the difference of chosen integral representatives can change the result by terms divisible by $p$, which still contribute after division.

Primary sources for the two true ray heads and the normalized integral coefficient maps are those in the preceding [good-prime comparison](R1082-good-prime-full-ray-heads-and-poincare-divisor.md) and [fixed-$B$ graph proof](R1082-fixed-cm-elliptic-curve-and-frobenius-graph.md). The required prime-to-$p$ Hecke conventions and the integral ray quotient are those of [Marannino, Proposition 3.3, Theorem 3.5 and Corollary 3.16](https://link.springer.com/article/10.1007/s40687-026-00651-w).
