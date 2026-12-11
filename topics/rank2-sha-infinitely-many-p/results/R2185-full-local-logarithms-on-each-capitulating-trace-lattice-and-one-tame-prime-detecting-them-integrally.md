# R2185 — Full local logarithms on each capitulating trace lattice and one tame prime detecting them integrally

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-full-local-logarithms-on-each-capitulating-trace-lattice-and-one-tame-prime-detecting-them-integrally.md)。以下保留全部证明正文。

# Full local logarithms on each capitulating trace lattice and one tame prime detecting them integrally

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $p$ a sufficiently large good split prime. Use a square or unequal-precision plane of [R2176](../notes/2026-12-11-arbitrary-depth-simultaneous-capitulation-of-prescribed-original-classes-in-two-generator-tame-fields.md), attached to a prescribed mixed packet of original usual Tate–Shafarevich classes $a_i$ of exact orders $p^{h_i}$. Let $D_i/K$ be the distinguished cyclic axis of order $P_i=p^{m_i}$, $m_i\ge h_i$, let $\sigma$ generate its rotation group $C_i$, and put
$$
 H_i=\ker\big(\operatorname{Tr}:\operatorname{Res}_{D_i/K}E\to E\big),
 \quad R_i=\mathbf Z_p[C_i]/N_i,\quad N_i=\sum_{g\in C_i}g,\quad z=\sigma-1.
$$
For a split CM slot $e$ the genuine point lattice $M_i=e(H_i(K)\otimes\mathbf Z_p)$ is free of rank one over $R_i$. Write $x_{i,h_i}$ for the chosen actual finite Selmer lift of $a_i$ and $u_i$ for its reduction to the $p$-Selmer group **from its own exact order**. These residual classes are independent modulo the old Mordell–Weil space. The construction permits any of these choices of lifts.

**Theorem.** Let $v\mid p$ be the place at which the tangent space of $E$ has CM slot $e$. The semilocal elliptic logarithm on the $e$-trace lattice over the places of $D_i$ above $v$ induces an injective map of free $R_i$-modules of rank one, with finite cokernel:
$$
                  M_i\ \longrightarrow\ I_i
                 =z\mathbf Z_p[C_i]\simeq R_i .                    \tag{1}
$$
Here the normalized logarithm uses the full local elliptic point lattice as unit lattice, fixing any $\mathbf Z_p$-basis of its logarithm. Every primitive order $p^j$, $1\le j\le m_i$, has nonzero logarithm. More precisely:

* If the finite Kummer localization of $u_i$ at $v$ in this slot is nonzero, (1) is an integral isomorphism. If that localization is zero, the integral cokernel of (1) has order divisible by $p^{m_i}$. Each primitive character order contributes at least one factor of $p$ to the determinant in the latter case.
* If there is a rational old point whose $p$-Kummer localization is nonzero at the study prime, all lifts $x_{i,h_i}$ can be chosen in advance so that (1) is an isomorphism on **every** distinguished axis.
* Without a condition at the study prime, one can prescribe a single extra inert good rational prime $\ell$, of arbitrarily large size outside any stated finite set, in the prime construction. Every resulting $D_i$ splits over $K_\ell$. Its semilocal reduction map on the full actual trace lattice at $\ell$, in either CM slot, gives an integral isomorphism
$$
 M_i/P_i M_i\ \xrightarrow{\;\sim\;}\ 
  \ker\!\left(\prod_{g\in C_i}(eE(\mathbf F_{\ell^2})/P_i)
                   \xrightarrow{\rm sum} eE(\mathbf F_{\ell^2})/P_i\right).
                                                                    \tag{2}
$$
In (2) the residue groups denote their $p$-primary completions, and the product has its permutation action. The old rational point lattice can simultaneously have zero reduction in its finite Kummer quotient modulo the largest $P_i$ at this same prime. The prime $\ell$ is chosen before the conductor primes, and may be used for any finite number of pairwise conductor-disjoint planes built with the same old classes and lifts. Further test primes can independently implement any specified residual rows.

## The local Kummer scalar on the entire order

Consider one axis, abbreviating $D=D_i$, $H=H_i$, $P=P_i$, $h=h_i$, $R=R_i$, and $S=\operatorname{Res}_{D/K}E$. At the group-scheme level the difference of cyclic coordinates $z:S\to H$ has kernel the diagonal $E$. Its restriction to $H$ has kernel the constant $E[P]$ tuples. The connecting maps for the two exact sequences commute with $E[P]\hookrightarrow E$. Over $K$ the complete axis splits integrally into old points and trace-zero points by R2176. Hence in the chosen slot
$$
 H(K)^{\wedge}_{p,e}/z H(K)^{\wedge}_{p,e}\ \simeq\
 e\ker\big(H^1(K,E)\to H^1(D,E)\big)\ \simeq\ \mathbf Z/P .       \tag{3}
$$
Indeed the second connecting map gives $H(K)/zS(K)$, and $zS(K)^{\wedge}_{p,e}=zH(K)^{\wedge}_{p,e}$ by the splitting. The boundary for $z:H\to H$ gives the particular coefficient lift in $H^1(K,eE[P])$. By the full trace proof of R2176 the image of the chosen $x_{i,h}$ under $E[p^h]\hookrightarrow E[P]$ is exactly one of these $z$-Kummer classes.

Choose a generator $w$ for the cyclic group (3) with $p^{m_i-h}w$ equal to the $e$-projection of the original $a_i$. Choose an $R$-basis point $Q$ of the completed lattice representing $w$. To see that this is possible, first choose its class modulo $z$ using (3); its residue in $R/(p,z)=\mathbf F_p$ is nonzero, so any lift generates the full free rank-one $R$-lattice by Nakayama. The $z$-Kummer class of $p^{m_i-h}Q$ equals the indicated included $x_{i,h}$: their Weil–Châtelet images agree, and the map from the $z$-Kummer image to the actual restriction kernel is injective by (3).

Now suppose a place $v$ of $K$ splits in $D$ and let $L=eE(K_v)^{\wedge}_p$. In the split product one has $eS(K_v)^{\wedge}_p=L[C_i]$, and the trace kernel is its sum-zero submodule $I(L)=zL[C_i]$. Locally write $Q=zt$. The augmentations of the possible $t$ differ by $P L$, as their difference is a constant tuple. With the constant-tuple identification of $H[z]$, the local boundary on $Q$ is
$$
                 \delta_z(Q)=-\delta_P\big(\operatorname{aug}(t)\big).
                                                                    \tag{4}
$$
For actual points choose $b$ with $Pb=\operatorname{aug}(t)$; then $t-(b,\ldots,b)$ has trace zero, is a $z$-preimage of $Q$, and its cocycle is the negative of the diagonal Kummer cocycle of $b$. Finite reduction gives the same identity on completions, since each Kummer map in (4) factors through its finite source quotient. If $c_{i,v}\in L/p^h L$ is the actual local finite Kummer coordinate of $x_{i,h}$, its image under inclusion of coefficients is the old $P$-Kummer class of $p^{m_i-h}c_{i,v}$. Equation (4) therefore gives
$$
              p^{m_i-h}\big(\operatorname{aug}(t)+c_{i,v}\big)=0
                           \quad\text{in }L/PL .                   \tag{5}
$$
At $v\mid p$ in the appropriate slot $L\simeq\mathbf Z_p$. At inert good test primes $\ell\equiv-1\bmod P$ it is cyclic of order at least $P$, since Frobenius over $\mathbf F_{\ell^2}$ on the old Tate module is $-\ell$. In both cases (5) is equivalent to
$$
                  \operatorname{aug}(t)=-c_{i,v}\pmod{p^h L}.
                                                                    \tag{6}
$$
Thus the lower-order factor imposes its actual digit even when embedded in a deeper cyclic kernel.

## Nonvanishing and the integral dichotomy at the study prime

For the present split ordinary primes the local elliptic point group has no $p$-torsion. Indeed a fixed rational point of order three and the Hasse bound exclude $p\mid\#E(\mathbf F_p)$ for all sufficiently large ordinary $p$ on this curve, and the formal group over $\mathbf Q_p$ has no $p$-torsion for these primes. The elliptic logarithm identifies its free completed point lattice with a rank-one $\mathbf Z_p$-lattice on the tangent space. The selected idempotent acts by one there. Its conjugate slot has the same calculation at the conjugate place. As $D$ splits above $p$, the semilocal target is $I_i$ in (1). Multiplication by $z$ identifies $R$ with $I_i$. Under any fixed local basis and the global basis $Q$, the logarithm map is multiplication by a scalar $l\in R$, and (6) computes its augmentation in $R/(z)=\mathbf Z/P$ modulo $p^h$.

The scalar is a nonzero divisor on $R$. For each $j$ the rational group-algebra projector for the order-$p^j$ orbit is defined over $\mathbf Q$. That orbit has actual nonzero points by R2176; clearing the rational projector denominator gives a nontorsion point $T$ in the orbit on the original elliptic curve over $D$. At each embedding above the selected place its elliptic logarithm is nonzero: the kernel of the local elliptic logarithm is torsion and an actual nontorsion point remains nontorsion under a field embedding. Projection to its tangent CM slot retains this logarithm. The $\mathbf Q_p$-representation of the cyclic orbit in that slot is irreducible, namely $\mathbf Q_p(\zeta_{p^j})$, and occurs once in source and target. Thus the map is invertible on that whole orbit. This proves the injectivity and finite cokernel in (1).

If the old finite localization of $u_i$ is nonzero, (6) makes $l$ nonzero in $R/(p,z)$. It is therefore a unit of the entire local order, proving integral surjectivity. If it is zero, $l\in(p,z)$. On every primitive order its image lies in $(\zeta_{p^j}-1)$ in $\mathbf Z_p[\zeta_{p^j}]$; the residue degree is one. Taking the rational determinant of multiplication by $l$, the product of the norms of its nonzero primitive evaluations, gives the stated lower bound $p^{m_i}$ on the index. This calculation also shows why rational nonvanishing at all orders alone does not decide the integral case. If an old rational point has nonzero finite localization, add a suitable multiple of its $p^{h_i}$-Kummer class to each lift separately to make the residual localization nonzero. The elliptic images and their independence are preserved.

## A genuine tame place with full reduction on all trace lattices

Put $P_*=\max_iP_i$. On the kernel of the full $P_*$-division field, the joint evaluations of $x_{i,h_i}$ and the $P_*$-Kummer lifts of a basis of the two old rational completed points fill their mixed coefficient product. Indeed the residual reductions are independent: the former are independent modulo the old point space and the latter give its basis. The central scalar and matrix argument of R2176 gives the full residual joint image; the image at the displayed individual orders is then full by Nakayama. The two old points can be chosen as actual free generators modulo the prime-to-$p$ torsion.

Normalize cocycles to vanish on a chosen complex conjugation. Choose an element of that division kernel having zero evaluation on the two full old point lifts and, on every $x_{i,h_i}$, a primitive vector of the corresponding conjugation-fixed line (any desired coordinates in those lines can be used). Multiplication by complex conjugation and Chebotarev give infinitely many unramified inert primes $\ell$ realizing these prescriptions, with $\ell\equiv-1\bmod P_*$. Over $K_\ell$ the squared Frobenius gives twice the fixed-line vector, whose projection on each CM slot is primitive. The finite Kummer coordinate consequently is a unit modulo $p$ for every $u_i$, in both slots, while the two old point evaluations vanish even at order $P_*$. This selection can be repeated for independent additional test rows.

Include all these test places in the finite splitting list of the subsequent conductor construction of R2176; in fact an inert rational ideal is principal with rational generator and splits automatically in every distinct projective ring class conductor used there. The usual independent row and alternating-form prescriptions at those conductor primes are retained. At the test prime the local slot $L$ is cyclic, and $L/P_i L$ is free of rank one over $\mathbf Z/P_i$. Reduction of its sum-zero array is the full sum-zero array over $L/P_i L$ because the sum map splits by selecting one coordinate. Equations (4)–(6) say that the image of the global basis generator gives a multiplier which is a unit modulo $(p,z)$ in $R_i/P_i R_i$. Thus multiplication by it is an isomorphism on the entire order modulo $P_i$. This is (2), with all axes detected by the same prime, even if some of the original Smith orders were strictly shorter than the corresponding angular precision.

These tests express actual Mordell–Weil nonvanishing and integral generation over split completions. They leave open whether the original ordinary divisible corank is zero for infinitely many study primes.
