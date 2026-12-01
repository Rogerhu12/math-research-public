# The full negative elliptic Cassels–Tate group over the original short inert circle

**已证明。** 在原先指定的短惯性圈上，原椭圆曲线的整个负号通常群等于该圈忠实范数核的负号通常群。唯一可能的负号地方提升障碍由原负点在原惯性位的非零值实际消去。所得椭圆交替配对保留每个忠实偶长块的一半；其有号差的全核还能由原严格正点是否等于忠实本原首类精确判定。

Let $E=E_{137}$, $K=\mathbf Q(\sqrt{-7})$, $C/K$ the specified short degree-$p$ strong inert circle at $t$ with $p\parallel t+1$, and $p$ a common sufficiently large study prime. Let $W=\operatorname{Res}_{C/K}E$, $A=A_C=\ker(N:W\to E)$, $i:A\to W$, $g$ the marked generator, $z=g^{1/2}-g^{-1/2}$, $O=\mathbf Z_p[\zeta_p]$, $k=\mathbf F_p$. Conjugation always acts geometrically; it takes $z$ to $-z$. Use the usual $p$-primary groups $S_A=\Sha(A/K)[p^\infty]$ and $S_F=\Sha(E/F)[p^\infty]$. At the chosen prime $E(K)_p=E(K)\otimes\mathbf Z_p$ has positive rank two and negative rank one; a positive point $P$ and the original negative generator $Z$ have independent nonzero ordinary values at $t$. Also $S_K^-=0$ by the fixed rank-one twist. By [the full faithful short-circle theorem](R1082-the-full-usual-group-of-the-specified-short-inert-norm-kernel-is-finite-and-its-even-blocks-have-half-length-at-most-its-actual-hall-depth.md), $S_A$ is finite of type $\bigoplus_i O/z^{b_i}$, all $b_i$ even and smaller than $p-1$, and each socle has positive sign. Write $\ell_C=\tfrac12\sum_i b_i\le w_C$. The genuine residual $z$-Selmer of $A$ is the strict hyperplane $H$ in the base positive elliptic Selmer space. Its diagonal map $D_C:H\to S_A[z]$ has kernel $k y_C$, the Kummer of its primitive faithful point $T_C\in A(K)_p$.

## Correcting the true norm-boundary defects

On true Weil–Châtelet groups the sequence $0\to A\to W\to E\to0$ identifies the local kernel of $i_*$ with the point trace cokernel. Outside $t$ at good unramified places the trace is onto on the completed points: use Lang's theorem for the connected residue group and the surjective trace on the unramified formal filtration. At the old bad and study places use the same split, unramified, or zero $p$-target conditions of the faithful short-circle construction. At $t$, good reduction away from $p$ identifies the completed points with their residue $p$-group; the residue fields agree and the trace on them is multiplication by $p$. The trace cokernel is therefore the two-dimensional residue quotient modulo $p$, with one line of each sign. Actual base points $P,Z$ map onto it. In particular a class of negative sign needs only $Z$ to correct its local defect.

Take a class $x\in \ker(\operatorname{cor}_{C/K}:S_C\to S_K)$. Lift $x$ to $H^1(K,A)$ by the norm sequence, using Shapiro. The kernel on Weil–Châtelet groups is $E(K)/N E(C)$, killed by $p$, so a lift of a $p$-primary element is $p$-primary. All its localizations vanish away from $t$ since $x$ is usual. Subtract the boundary of an actual base point with the required residue at $t$ to make it usual there also. This proves the exact sequence
$$
 0\ \longrightarrow\ \frac{\ker(E(K)_p\to E(K_t)_p/N E(C_w)_p)}
                               {N E(C)_p}
 \ \xrightarrow{\partial}\ S_A\ \xrightarrow{i_*}\
       \ker(\operatorname{cor}_{C/K}:S_C\to S_K)\ \longrightarrow\ 0.
 \tag{1}
$$
All morphisms commute with conjugation. On the negative point line the kernel of the local norm quotient is precisely $p\mathbf Z_p Z$, already a global norm. The right term of (1) has negative part the full $S_C^-$ since $S_K^-=0$. Consequently $i_*:S_A^-\xrightarrow{\sim}S_C^-$.

On a block with positive socle a homogeneous head exists by signed lifting in the $z$-adic filtration. More explicitly, choose a basis of each exact-length socle quotient, choose a lift of exact order $b_i$ under $z^{b_i-1}$ and project it onto its negative eigenspace. Since $b_i$ is even, its resulting exact-length socle coordinate is unchanged; these heads and their translates give a homogeneous Jordan decomposition by the usual socle criterion. The even powers of $z$ on each negative head give precisely $b_i/2$ negative slots. Thus as groups with the sign-preserving nilpotent $z^2$,
$$
     (S_C^-,z^2)\ \simeq\ \bigoplus_i k[X]/X^{b_i/2},\qquad X=z^2 .
 \tag{2}
$$
The endomorphism $z:S_A^-\to S_A^+$ is a vector-space isomorphism, by the same signed chains. The entire negative elliptic group is elementary of dimension $\ell_C$ and has zero divisible part. Conjugation is an isometry of ordinary elliptic Cassels–Tate, so its negative group has a perfect alternating pairing. With the genuine centered lattice isomorphism $\phi:W/\operatorname{diag}E=A^\vee\xrightarrow{\sim}A$, one has $\phi i^\vee i=z$. This lattice isomorphism is integral: on the permutation label, multiplication by $z=g^{-1/2}(g-1)$ identifies $\mathbf Z_p[G]/\mathbf Z_pN_G$ with the augmentation ideal. Its kernel before quotienting is exactly $\mathbf Z_pN_G$, and the displayed factor of $g-1$ is a unit. This is the quotient by the diagonal under the product polarization, so no rational idempotent or division by $p$ enters. Hence explicitly
$$
    \langle i_*b,i_*b'\rangle_{E/C}
        =\langle b,\phi^{-1}zb'\rangle_{A/K}\qquad(b,b'\in S_A^-).
 \tag{3}
$$
Here $W$ has the product principal polarization and its pairing is the Shapiro pairing. Since $g$ is an elliptic isometry, $z$ is skew-adjoint and $z^2$ is self-adjoint. No presumed finiteness of the positive elliptic part over $C$ enters (2) or (3).

## The genuine strict point and the kernel of the first signed difference

Write $kX_0$ for the unique line of actual positive base point Kummers strict at $t$. It exists since the two positive base points have rank two modulo $p$ and their values at $t$ have rank one. The negative base line is detected. The point kernel on the left of (1) is exactly $k\,D_C(X_0)$, interpreting it as zero if $kX_0=ky_C$. Indeed the completed base points locally in the trace form precisely the preimage of $kX_0$ modulo $p$; $pE(K)_p$ consists of global traces. For an actual base point $X$ its norm boundary equals its elliptic $p$-Kummer followed by the diagonal $E[p]=A[z]\hookrightarrow A$. To verify this take a $p$-division $R$ of $X$ and lift $X$ in the trace sequence by $\operatorname{diag}R$, whose trace is $pR$. The coboundary is then the diagonal $p$-Kummer cocycle. Thus on this strict point line $\partial$ is precisely $D_C$, whose residual kernel is $ky_C$. In particular $N E(C)_p/pE(K)_p$ is the point line $ky_C$ when $y_C$ is a base point class, and is zero otherwise.

For $x\in H$ define the genuine elliptic class
$$
 \beta_x=i_* (z|_{S_A^-})^{-1} D_C(x) \in S_C^- .
$$
It gives $H/ky_C\xrightarrow{\sim}\ker(z^2:S_C^-\to S_C^-)$ by (2); explicitly $z^2b=0$ is equivalent to $zb\in S_A[z]$. Under Shapiro the diagonal $E[p]\to W$ is the usual restriction, so $z\beta_x=\operatorname{res}_{C/K}[x]_{\rm WC}$. For the signed difference on the *whole* elliptic negative group, (1) and the injectivity of $z$ on the faithful negative group show
$$
 \ker(z:S_C^-\to S_C^+)=
 \begin{cases}
 0,& ky_C=kX_0,\\
 k\,\beta_{X_0},&ky_C\ne kX_0 .
 \end{cases}
$$
Indeed a negative faithful $b$ maps to this kernel exactly when $zb$ belongs to the left-hand kernel in (1). These are actual global classes and pairings at the original fixed short circle. In particular a nonzero $\beta_{X_0}$ has an actual negative elliptic Cassels–Tate dual over $C$. This does not give a corestriction of such a dual from $CJ$ for a specified regular circle $J$.

## Reference for field and polarization functoriality

Adam Morgan and Alexander Smith, *Field change for the Cassels–Tate pairing and applications to class groups*, Research in Number Theory 10, article 61 (2024), Theorem 4.5 and Corollary 4.9 ([original paper](https://doi.org/10.1007/s40993-024-00545-2)). Here ordinary point traces and restrictions give the required local compatibility; the full group identities follow on the finite isogeny pairings and then on the usual groups. The local norm correction in (1) is established explicitly above at the original inert place.
