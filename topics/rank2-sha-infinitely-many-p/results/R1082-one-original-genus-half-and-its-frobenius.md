# One genus half of the original discriminant and its Frobenius in the proper Jacobian

**已证明。** 在原 $p$ 射线上，判别式 $-959$ 的无权完整 Heegner 点已经给出所需的本原检验分量。配合原属权点，$H'(0)$ 可以只用同一个最大阶判别式、同一半数理想类的点和它的算术 Frobenius 计算。另可选 $q$ 使这整个判别式的所有水平标逐个约化到同一有限域的超奇异集合。在该集合上，$3$ 的两个水平邻点给出相反半属的两份，两个下行邻点给出导子 $3$ 的真实补项。下面的精确对数等式保留这两份下行项。尚未证明指定分子的无限素数非零。

Retain $N=N_0$, $S$, $e$, $e_+$, $d_+$, $J$, $K=\mathbf Q(\sqrt{-7})$, $D=\mathbf Q(\sqrt{-959})$, $\eta=\chi_{-7}$, $\gamma=\chi_{137}\circ N$, and the physical $p$-ray of [the integral winding ratio](R1082-an-integral-heegner-square-root-of-the-three-edge-winding-ratio.md). Thus the exact original root satisfies $t_p/p=-2(m_D/m_7)H'(0)\bmod p$. This result requires no extra congruence at $11$. Use as Tate convention $[U,C]_k=e_p^J(U,\kappa_p(C)(F^2))$ for $k=\mathbf F_{q^2}$, $F=\mathrm{Fr}_q$, and $U\in e e_+J[p]$ fixed by $F^2$. All Kummer values in this proof are projected to $e e_+$ before treating them as actual torsion vectors. The equality with the finite Miller evaluation on the original modular curve follows, with its explicit divisor norm and sign, as in [the two fixed horizontal CM packets](R1082-two-fixed-horizontal-cm-packets-detect-the-original-first-coefficient.md).

### Two signs on the same horizontal path

Write $y_a$ for the original $32p^3$ horizontal CM path attached to the ideal class $a$ of $\mathcal O_D$ and its specified $32$- and $p$-orientation. Define the following actual degree-zero signed divisors:
$$
 A=(1-c)\sum_{\gamma(a)=+1} y_a,\qquad
 B=(1-c)\sum_{\gamma(a)=-1} y_a .
$$
Complex conjugation $c$ acts also on the orientation. The individual half sums descend to the biquadratic genus field $G=\mathbf Q(\sqrt{-7},\sqrt{137})$, being invariant under the subgroup $\ker\gamma$ of the class group. The expressions above have degree zero even though the unsigned half sums have positive degree. Each nontrivial genus weight occurs once with its actual orbit length. Put $D_0=A+B$. This is the untwisted full trace followed by $1-c$, hence gives a $D$-rational point with character $\chi_D$. On actual integral divisors put $C_\gamma=\sum_a\gamma(a)y_a$. Then $A-B=(1-c)C_\gamma$. On the Jacobian the original $Y_D^\eta$ is the normalized projector $e_\eta[C_\gamma]$, as specified in the divided-graph result. On the $\gamma$-isotypic part the two possible extensions are $\chi_{137}$ and $\eta$, taking opposite values on $c$ with $\eta(c)=-1$. Consequently $[A-B]=2Y_D^\eta$ in $J(G)\otimes\mathbf Z_p$. The explicit integral degree-zero divisor $2(A-B)$ therefore represents $4Y_D^\eta$ for the subsequent Kummer and Miller readings.

Let $P_D^0$ be the level-$32$ untwisted full $D$-trace followed by $1-c$ on $X=X_0(32)$. It is fixed independently of $p$. The two middle images of $D_0$ are both $P_D^0$: the two middle vertices are related by a horizontal ideal permutation of the complete orbit. On the $\gamma$-sum this permutation has sign $+1$ because $\chi_{137}(p)=1$. The old point $P_D^0$ is nontorsion. The isogeny class $X$ is that of $E_1:y^2=x^3-x$, with $L(E_1,1)\ne0$ (Tunnell's Theorem 3 at $n=1$). Its negative twist by the fundamental discriminant $-959$ is isogenous to $E_{959}$. The fixed $L'(E_{959},1)\ne0$ is the [registered negative-twist Heegner input](R1082-integral-negative-heegner-line.md), not a numerical inference from the sign. Thus $L'(X/D,1)\ne0$. The prime $2$ splits in $D$, and the $32$-flag is a fifth power of one of its two primes. Gross–Zagier I (6.3) applied to the full class-number trace gives a nontorsion point. Its positive projection is torsion since $X(\mathbf Q)$ has rank zero. Applying $1-c$ retains nontorsion. The same level-$32$ statement at $K$ is the previously fixed $P_-=x-\bar x$. Both reductions modulo the rational point Kummer lattices are primitive for all sufficiently large $p$.

Fix any sufficiently large original study prime. In the same $\tau=0$ ray as the [Miller auxiliary-prime construction](R1082-weight-four-two-sign-order-and-the-auxiliary-miller-ray.md), take $F^2=1$ on $eJ[p]$ and on $\mu_p$, and take simultaneously
$$
    u=\kappa_p(P_D^0)(F^2)\ne0,\qquad
    v=\kappa_p(P_-)(F^2)\ne0.
$$
Here $\chi_{137}(q)=\eta(q)=-1$, so $\chi_D(q)=+1$ and $F u=u,\ Fv=-v$. The needed extra division fields have translation modules $V\chi_D$ and $V\eta$, with $V=X[p]$. They are inequivalent to one another and to the original $V\chi_{137}$: the pairwise quotients are distinguished by inertia at $7$ or $137$, where $X$ has good reduction. All are irreducible and their direct sum is the actual translation group over the joint prime-to-$p$ base, by injective restriction and independence of the irreducible factors. The group supplied by $eJ[p]$ over that base is a $p$-group; every one of its composition factors on torsion is $V$. The same prime-to-$p$ lift as before gives $F^2=1$ there. A prime-to-$p$ lift of Gaussian scalar inertia $-1$ acts as the scalar $-1$ on this full localized representation and trivially on its matrix kernels; hence it separates those kernels from the three affine translation modules. After the finite base with the three twist signs the points on $X$ acquire no extra $p$-inertia at $7$, since their $p$-division on the good model there is étale. The old independent Miller nonpower conditions, when using this old ray, can all still be imposed. Thus this is a genuine simultaneous Chebotarev construction.

Write $a_0=\kappa_p(e e_+A)(F^2)$ and $b_0=\kappa_p(e e_+B)(F^2)$, and set $T=a_0+b_0$, $U=ST$. The character decomposition just proved gives
$$
 F(a_0+b_0)=\chi_D(q)(a_0+b_0),\qquad
 F(a_0-b_0)=\eta(q)(a_0-b_0).
$$
In particular $Fa_0=\chi_D(q)b_0$ on either of the rays considered here. The middle trace is $d_+^\vee T=2u$. The full middle Gram and $NS=-\Pi^*\Pi_*$ imply
$$
 NU=-d_+u/(p+1),\qquad
 \Lambda_0=[NU,(1-c)Y_7]_k=e_p^X(u,v)^{-2/(p+1)} .
$$
By the two opposite rational Frobenius eigenlines $\Lambda_0$ has order $p$. The original numerator $[U,2(A-B)]_k$ equals $\Lambda_0^{4H'(0)}$ by the proven three-edge correspondence relation. Since $S$ is self-adjoint, $e_p^J(Sa_0,a_0)=e_p^J(Sb_0,b_0)=1$ for odd $p$, and $e_p^J(Sb_0,a_0)=e_p^J(Sa_0,b_0)^{-1}$. Thus the full numerator is $e_p^J(Sa_0,b_0)^{-4}$. Cancellation of the exponent four is legitimate in $\mu_p$ and gives the precise single-half identity
$$
   e_p^J(Sa_0,Fa_0)=\Lambda_0^{-\chi_D(q)H'(0)} .       \tag{1}
$$
So far each half is needed only as a complete divisor over $k$. Individual CM points may have larger residue fields on the original ray, and a Miller evaluation there includes the corresponding norms.

### A supersingular realization and the two actual vertical neighbors at three

For this geometric realization alone choose a different auxiliary $q$. Require
$$
   q\equiv-1\bmod 32p^j,\quad j\ge3,\qquad
   \eta(q)=+1,\quad\chi_{137}(q)=-1.
$$
These prescribe independent quadratic signs at $7,137$ and the specified cyclotomic action. At $2$ this Frobenius is that of complex conjugation. As before the Gaussian $V$-action has trace zero and determinant $-1$; agreement on any abelian intersection is sufficient and the residual matrix need not be specified in advance. The same prime-to-$p$ lift, scalar-inertia separation and two affine Kummer translations give $F^2=1$ on $eJ[p]$ and both $u,v\ne0$. Here $\chi_D(q)=-1$ so $F u=-u,Fv=v$ and $Fa_0=-b_0$. This alternative choice uses (1) and the original characteristic-zero genus point relation. It does not impose the earlier inert-$K$ Miller nonpower conditions at this new $q$.

Now $q$ is inert in $D$. Its ideal $(q)$ is principal in $\mathcal O_D$ and is prime to all the markings and to $3$. All the maximal-order CM points with the horizontal flags are defined over the Hilbert class field, and their reductions, including their conjugate orientations, are individually defined over $k$. They are supersingular. The same statements concerning residue degrees hold for CM points of ring order $\mathbf Z+3\mathcal O_D$, since $(q)$ is principal there as an invertible prime above the inert rational prime. The degree-zero supersingular divisors on the actual modular curve thus contain both signed halves and the two $(1-c)$-translates with their full original multiplicities.

The prime $3$ splits in $D$ and $\gamma(\mathfrak l)=\chi_{137}(3)=-1$ for both primes above $3$. Consequently the true good $T_3$ correspondence applied to $A$ has its two horizontal branches both summing precisely to $B$, by permutation of the ideal classes and transport of the full level-$32p^3$ flag. The remaining two branches on each CM point descend to order $\mathbf Z+3\mathcal O_D$. Denote their complete signed sum by $C_3$. There is no central-class normalization in this correspondence: as divisors
$$
                   T_3 A=2B+C_3 .                         \tag{2}
$$
For clarity the kernel on ring classes at $3$ is $(\mathcal O_D/3)^\times/\mathbf F_3^\times$ of order two (both unit groups are $\{\pm1\}$). Thus these two descendents are both real terms of the full fiber over every parent. They retain its original $\gamma=+1$ half and the transported level structure. In (2), $T_3$ commutes with $S,e,e_+$; the operator $ST_3$ is self-adjoint. Put $c_3=\kappa_p(e e_+ C_3)(F^2)$. Then $e_p^J(Sa_0,T_3a_0)=1$, and (2) proves
$$
 e_p^J(Sa_0,c_3)=e_p^J(Sa_0,b_0)^{-2}
                         =\Lambda_0^{\,2H'(0)} .           \tag{3}
$$
Equations (1)–(3) have kept every tame ideal and both horizontal and vertical degree-three isogenies. On the supersingular ray they only require the specified complete collections of actual rational supersingular vertices. They express the known primitive comparison and the unknown physical value in the same localized Jacobian with a single genuine endomorphism $S$. No spanning assertion about arbitrary supersingular divisors proves that the particular left side of (1) or (3) is nontrivial for infinitely many study primes.
