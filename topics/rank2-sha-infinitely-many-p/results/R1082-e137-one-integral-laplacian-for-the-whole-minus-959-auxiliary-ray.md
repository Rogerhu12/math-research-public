# One integral second difference on the original conductor-q ray for the congruent-number curve of 137

**已证明。** 若固定秩至少二的 $E_{137}$ 只有有限多个素数有有限通常主部，则在已给整条辅助素数射线上，选定同一批完整属标父提升后，$Y_q$ 满足二阶整方程。令 $m=(q+1)/4$，$D_C=\sum_{i=0}^{q} i\sigma^i$。同一个实际点 $D_C^2 Y_q$ 可在原环类域中整除 $m^2$。用其唯一商定义 $T_q=\sigma D_C^2Y_q/m^2$，则 $NT_q=0$，$cT_q=-T_q$，$(\sigma+\sigma^{-1}-2)T_q=16Y_q$。此处所有父点的提升同时适用于每个 $p\mid m$。二阶读取使用这些提升。一般只指定一阶属类的代表仍有取向误差。

## The one packet before choosing a study prime

Use $D=\mathbb Q(\sqrt{-959})$, its Hilbert class field $H$, $X=X_0(32)$ pointed at infinity, the genus character $\gamma=\chi_{137}|_{G_D}$, and the fixed split $32$-orientation of [the integral order criterion](R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md). Take the finite exclusion set $S$ and the progression of [the integral exponent criterion](R1082-partial-integral-order-bounds-the-usual-sha-exponent.md). Thus $q$ is inert in both $D$ and the Gaussian field, $q+1=4m$, and $(m,\prod_{p\in S}p)=1$. The set $S$ contains the prime divisors of $h_D$, of the torsion exceptions and of $6$, and all study primes with finite usual primary group under the hypothesis. Let $A_q=\operatorname{Pic}(\mathbb Z+q\mathcal O_D)$ and $C=\ker(A_q\to\operatorname{Pic}\mathcal O_D)=\langle\sigma\rangle$. For each parent class $a$ choose a lift $b_a$ in the subgroup of $A_q$ supported on primes in $S$. This subgroup maps onto the entire parent group by primary decomposition. Take $x_q$ from the standard order lattice with the fixed flag and set
$$
Y_q=2(1-c)\sum_a\gamma(a)b_a(x_q-\infty).
$$
These are actual children of the original parents. Write $M=X(H_q)$, $K=\ker(N_C:M\to M)$, $X_C=\sigma-1$, $W_1=D_CY_q$, $W_2=D_C^2Y_q$. Each individual child has $C$-norm zero by the full $q$-neighbor identity $a_q(X)=0$. The $b_a$ are now fixed for every prime dividing $m$. Two such choices differ in a subgroup of order dividing $4$. Their differences have zero projection to the invariants of the prime-to-$p$ part of $C$ for each $p\mid m$. This qualification matters if one replaces $b_a$ by arbitrary individual $q$-child shifts.

## Fixed length, two tests and a second integral division

Fix $p^j\parallel m$ and set $d=p^j$. Write $E=X^{137}$, identified at all these primes with the original congruent-number curve by the fixed isogeny. Use the fields $D[S']$ and points $P_{S'}$ of [the original finite--singular comparison](R1082-fixed-elliptic-quotient-angular-derivative-and-usual-selmer-bound.md). An index $S'$ here denotes a squarefree product of auxiliary primes, distinct from the exceptional set $S$. The point $P_{S'}$ uses $2(1-c)$ times the whole prime-to-$p$ Hall sum with its genus character, viewed in the twist over the $p$-primary ring field. Write $D_v=\sum_{i<m_v} i\sigma_v^i$, $X_v=\sigma_v-1$ and $N_v=\sum_i\sigma_v^i$, where $m_v=p^{v_p(v+1)}$. The exact identities are $N_vP_{S'}=0$ and $X_vD_v=m_v-N_v$. All these Mordell--Weil groups have no $p$-torsion. We work in their $p$-adic completions until returning to $M$.

For every auxiliary $t$ inert in both fields with $d\mid m_t$, the original $c_{qt,j}$ is zero under the bad hypothesis. In fact the positive rational usual Selmer group at length $j$ contains a free rank-three summand or submodule. The two rational points give two lengths $j$, and an arbitrarily long usual Sha element gives a third by the finite Kummer sequence and freeness of its cyclic preimage quotient. Infinitude of the primary group gives unbounded exponent since each finite level is finite. Take an order-$d$ positive tester zero at both $q,t$. Each rational finite local condition there has rank one. Smith reduction provides the tester. If $c_{qt,j}^-$ has order $p^e>1$, use the actual joint evaluation lemma of the integral exponent criterion to select a fresh $u$ whose two finite evaluations have orders $d,p^e$. At $u$ the true $c_{qtu,j}$ has singular value equal to Frobenius times the latter evaluation. The Weil cup has order $p^e$, the tester is zero at $q,t$, and the remaining places have self-dual usual conditions. Reciprocity excludes this. The same published exponent criterion gives $c_{q,j}=0$. Restriction to each respective full $p$-field is injective and equals the Kummer of the corresponding physical derivative, so
$$
 M_0=D_q P_q/d,\qquad M_t=D_qD_tP_{qt}/d
$$
are genuine integral point-lattice elements. Both have $N_q$-norm zero; $N_t M_t=0$ as well. In particular $X_qM_0=P_q$, $X_q M_t=D_t P_{qt}$, and
$$
 X_t M_t=(m_t/d)D_q P_{qt}.
$$

Let $J_q=D_q^2/d$. This belongs to $\mathbb Z_p[C_d]$: the coefficient at $\sigma^k$ in $D_q^2$ reduces mod $d$ to $k\sum i-\sum i^2=0$, since $p\ge5$. The parent $J_qP_q=D_qM_0$ is invariant mod $d$ under the $q$-group, since $X_qD_qM_0=dM_0$. Its unique Kummer descent $z$ over $D$ has negative sign. Indeed on the norm-zero lattice $cD_qc^{-1}=-d-D_q$ and $cP_q=-P_q$, so $cJ_qP_q+J_qP_q=-2D_qP_q-dP_q\equiv0\pmod d$.

At level $qt$ put $S_t=D_q M_t$. Its two actual coboundary corrections satisfy
$$
 X_q S_t=dM_t,\qquad X_t S_t=m_t J_q P_{qt}.
$$
The norm-zero identities verify the cyclic relations of the corrections $M_t,(m_t/d)J_qP_{qt}$. Their cross-differences agree because $X_q J_qP_{qt}=D_qP_{qt}$ and $X_tM_t=(m_t/d)D_qP_{qt}$. Thus for a $d$-division $R$ of $S_t$ the singular cocycle at $t$ has the value of $\tau_tR-R-(m_t/d)J_qP_{qt}$. All equations may equivalently be made on points integral at $p$ or at sufficiently high finite precision, since $M_0,M_t$ were obtained by dividing actual points by the integer $d$ in groups without $p$-torsion. At the tame place the first two terms have equal reduction. For the compatible standard CM lattices, each conductor-$qt$ child reduces to $\Phi_t$ of its conductor-$q$ parent, with its whole transported $32$-flag. The old $q$-group projects isomorphically to the $q$-group below. This identity holds on every translated child: it follows by forgetting the $t$-isogeny on that translated marked curve, then taking the unique $t$-subgroup of the supersingular special fiber. The Hall fiber multiplies by $(t+1)/m_t$, including both conjugate markings. Consequently reduction of the displayed correction yields
$$
 \partial_t(S_t)=-\frac{t+1}{d}\,\Phi_t\,\overline{J_qP_q}
                 =\Phi_t\, z(\operatorname{Fr}_{t^2}).
$$
The last equality evaluates the parent Kummer on a $d$-division using $\operatorname{Fr}_{t^2}=[-t]$. The $q$ ring field is split at the principal inert prime $(t)$. The fixed twist gives the same harmless unit sign as in the original comparison. In particular the factor $m_t/d$ was retained even if $v_p(t+1)>j$.

If $z$ had positive order $p^e$, select an order-$d$ positive usual Selmer tester zero at $q$. Jointly choose $t$ detecting that tester primitively and $z$ at order $p^e$. The new descended $S_t$ therefore gives a nonzero order-$p^e$ cup at $t$. At $q$ the tester is zero. Away from $q,t$ the new class has the usual condition by unramified descent of the upper point Kummer. This uses good reduction and local unramified norm surjectivity at places above $p$ as in the integral exponent criterion. At $2$ the full local cohomology is zero and $137$ is good after the genus trivialization over $D$. Global reciprocity gives $z=0$. Its upper point is $J_qP_q=D_q^2P_q/d$, hence $D_q^2P_q\in d^2 E(D[q])^\wedge_p$.

## Returning without dividing a residual projector

Let $e'$ be the average over $C_{p'}\subset C$ in $\mathbb Z_p[C]$ and let $h=|C_{p'}|=(q+1)/d$. With the chosen $b_a$, $h e'Y_q$ is exactly the full Hall genus point $P_q$ in its twist trivialization. Indeed the disjoint sets $C_{p'} b_a$ exhaust $A_{q,p'}$ and the genus character is constant on each of them. Choose the $p$-generator equal to the projection of $\sigma$. On $e'K$ the grouping $i\bmod d$ gives $D_C=h D_q$, since its other term is a multiple of $N_q$ and $N_qe'K=0$. Thus $D_C^2 e'Y_q$ is divisible by $d^2$. On $(1-e')M^\wedge_p$, $X_C$ is an automorphism. Modulo $p$, its $p$-part is unipotent and its prime-to-$p$ component has no eigenvalue $1$; Nakayama gives the integral assertion. There $D_C^2Y_q=(q+1)^2 X_C^{-2}Y_q$ because the norm is zero. This proves $W_2\in d^2M^\wedge_p$ on both components.

Apply this at every $p\mid m$. Finite generation and coprimality yield $W_2=m^2 U_q$ in the original $M$, with $U_q$ unique since $M[m]=0$. Acting by $N_C$, $X_C^2$, and by $c$ gives, respectively,
$$
 N_CU_q=0,\qquad X_C^2U_q=16Y_q,\qquad cU_q=-\sigma^2 U_q .
$$
For the last equality use $(D_C+q+1)Y_q=\sigma D_CY_q$ on the norm-zero lattice, twice. With $T_q=\sigma U_q$ we get $cT_q=-T_q$ and the integral centered equation
$$
 (\sigma+\sigma^{-1}-2)T_q=16Y_q .
$$
In particular the unique first witness $Z_q=D_CY_q/m$ satisfies $X_CU_q=4Z_q$. At any place above $q$ all of $C$ acts trivially on the residue field, and hence $4\overline{Z_q}=0$ there. The argument provides a further local restriction on a specified global division and does not prove its violation at infinitely many primes.
