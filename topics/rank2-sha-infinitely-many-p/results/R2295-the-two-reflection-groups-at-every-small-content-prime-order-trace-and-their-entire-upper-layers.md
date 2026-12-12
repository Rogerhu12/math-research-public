# R2295 — The two reflection groups at every small-content prime-order trace and their entire upper layers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-two-reflection-groups-at-every-small-content-prime-order-trace-and-their-entire-upper-layers.md)。以下保留全部证明正文。

# The two reflection groups at every small-content prime-order trace and their entire upper layers

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $E^-=E^{(-11)}$, and $p$ sufficiently large. Write $T=\Sha(E/\mathbf Q)[p^\infty]$, $\bar T=T/T_{\rm div}$, $\delta=\operatorname{corank}T$ and $d=2+\dim_{\mathbf F_p}T[p]$. The [fixed negative curve](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md) has rank one and vanishing primary for these $p$. In particular restriction identifies $T$ with the usual primary over $F$.

Take a degree-$p$ cyclic ring class field $D/F$ of squarefree conductor supported on good primes $q\ne p$ split in $F$ with $q\equiv1\bmod p$ and $a_q-2\not\equiv0\bmod p$. Put $G=\langle\sigma\rangle$, $z=(\sigma-\sigma^{-1})/2$, $N=\sum_{g\in G}g$, and $L=D^{\langle c\rangle}$ for any reflection. Let $R$ be the actual trace to $D$ of the marked conductor point of the negative-eleven construction. It has norm zero by the Hecke relations. For a field $A$ write $M_A=E(A)^\wedge_p$. Assume
$$
         R\ne0\ \text{in }M_D,\qquad
         b=\max\{i:R\in z^i\ker(N\mid M_D)\}<e=(p-1)/2 .
$$
These hypotheses hold for **every** retained pair in [the large prime factor family](../notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md), with $\gg Y^{.67}/\log Y$ distinct $p$ and polynomially many $q\le Y$ per $p$. We use neither ordinarity nor a splitting constraint on $p$. The trace need not realize the least content among directions at $p$.

Define
$$
 \begin{gathered}
 B=\Sha(E/D)[p^\infty],\qquad \bar B=B/B_{\rm div},\qquad
 Z=\Sha(E^-/L)[p^\infty],\qquad
 P=\Sha(E/L)[p^\infty]/\mathrm{div},\\
 U=\ker(\bar T\longrightarrow\bar B),\qquad \epsilon=b\bmod 2\in\{0,1\}.
 \end{gathered}
$$
The orthogonal complement of $U$ below uses the perfect Cassels–Tate pairing on $\bar T$. Write $r_p$ for the dimension of the subgroup killed by $p$. We identify $P$ and $Z$ with the indicated reflection signs of the reduced group whenever the negative divisible part vanishes, using restriction through the degree-two extensions.

**Theorem.** The ranks over $L$ are $2+e$ for $E$ and $1+e$ for $E^-$. The usual primary for $E$ there has corank $\delta$. For some even $r$ one has
$$
 \begin{aligned}
      Z &\simeq(\mathbf Z/p)^r,\qquad
                   d-2+2\epsilon\le r\le b+\epsilon,\\
      r_p P&=r-\delta-2\epsilon,\qquad
      pP\simeq U^\perp/U,\qquad |U|\le p .                         \tag{1}
 \end{aligned}
$$
In the lower bound for $r$, the extra $2$ when $\epsilon=1$ comes from a change of sign of the primitive kernel. In that case $U=0$. The same bit $\epsilon$ is one exactly when the point trace
$$
           E^-(L)^\wedge_p\longrightarrow E^-(\mathbf Q)^\wedge_p
$$
is onto. Thus (1) determines the elementary divisors of $P$ by raising each positive exponent in $U^\perp/U$ by one and adjoining order-$p$ factors up to the specified rank. On the **entire** reduced group over $D$ one has
$$
                            N=p,\qquad pz=0 .                       \tag{2}
$$
In particular the equality $r_pP+2\epsilon=r_pZ$ is equivalent to finiteness of $T$ at any of the retained pairs. The correction can be obtained without the point trace by using the parity of the actual content. The result concerns the two usual groups over the reflection field.

## Integral divisibility at the single tame field

We detail the transfer to this auxiliary field since a unit comparison from an ordinary main conjecture would impose additional conditions. Use the [integral signed graph](../notes/2026-12-10-a-compact-pfaffian-class-with-the-full-residual-vector-on-every-split-abelian-p-extension.md) on $\Lambda=\mathbf Z_p[G]$, with matrix $A$ of size $d+1$, signed Pfaffian column $f$, and reflection $J$ followed by scalar inversion, $J=\operatorname{diag}(1,\ldots,1,-1)$. The graph exists at every finite precision. The hypothesis on the residual initial Pfaffian of the cited note concerns the later leading-term claim only. Here even that hypothesis for the ambient direction space and $d-1<p$ follow from [the primitive split polynomial](../notes/2026-12-10-a-primitive-pfaffian-divides-the-first-actual-split-moment-and-bounds-the-original-residual-dimension.md) since the minimum is at most $b$. Indeed the same proof there applies starting with any such direction. One can also just take $p$ in the large prime factor family for this observation. The finite graph construction itself uses no bound on the size. Its kernel over $\Lambda$ is the compact Selmer group, its reductions give the finite Selmer groups, and $f$ has sign minus and augmentation zero.

In compatible graph coordinates the vector for $R$ belongs to $\Lambda f$. To see this, use the fresh-conductor argument of [integral divisibility before the one-variable comparison](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md), just at the tame level. The needed [codimension-three construction](../notes/2026-12-10-all-original-finite-level-selmer-classes-in-one-compact-orbit-over-a-deep-split-field.md) is itself for $F$ here. The fresh variables are independent ring class factors by class number one. At the marked curve of level prime to the fresh conductors, adding one such split prime gives trace multiplier $a_q-\Phi_q-\Phi_q^{-1}$, since the two horizontal terms act by the ideal and its inverse. The Cartan marking at $2$ is transported unchanged. Cusp differences are killed in the fixed parametrization or by the fixed exclusions. These multipliers are units by augmentation.

More explicitly, at precision $p^s$ let the radical of $\Lambda/p^s$ have nilpotence index $t$. Adjoin fresh factors of sufficiently high order to allow total-degree truncation at $N_0>2t$ in the new odd variables. Choose the factors so the residual weighted initial matrix in those variables has Pfaffians with no common nonconstant factor, by the cited construction. Applying equation (5) of the divisibility proof to the enlarged point and setting all new variables to zero gives the assertion modulo $p^s$. Matrices and kernel identifications can be projected to the old group and to all smaller precisions, since relaxed parameters lift and the finite conditions are preserved under projection. A diagonal subsequence of these finite choices, including the multipliers, proves the assertion integrally. This argument uses unramified descent of the finite flat condition at $p$ and has no wild local input.

## The primitive line and the sign of its reduction

Put $\mathcal O=\mathbf Z_p[\zeta_p]$. Write $\pi$ for the image of $z$ at $\sigma=\zeta_p$. It is a uniformizer with $\bar\pi=-\pi$ under scalar inversion. We use
$$
               \Lambda=\mathbf Z_p\times_{\mathbf F_p}\mathcal O .
$$
The two components are augmentation and primitive projection. This follows by intersecting the two monic factors of $X^p-1$ and taking their common quotient at $X=1$. The saturated norm-zero compact lattice is given in the primitive component by $\pi\ker A(\zeta_p)$. Indeed the old component must vanish, so every primitive coordinate must reduce to zero, and conversely these are exactly the gluing conditions.

Nonvanishing of $R$ now implies $f(\zeta_p)\ne0$. Hence $A(\zeta_p)$ has kernel a free line generated by
$$
                 g=\pi^{-a} f(\zeta_p),\qquad
          a=\min_i v_\pi f_i(\zeta_p)\ge1.
$$
Rationally all the nontrivial characters have rank one and are occupied by points since $R$ is nonzero on each by conjugacy. Saturation of completed points in compact Selmer therefore identifies their norm kernel with $\pi\mathcal O g$. The original component alone can contribute divisible usual classes, all in the positive sign. This proves the rank and corank assertions by the two reflection idempotents.

We may translate the conductor point trace by $G$ so that its reflection is exactly its negative. Indeed reflection reverses the odd markings, acts by the nontrivial normalizer at $2$, and otherwise introduces a ring class translate, as in the marked construction. The same description at split conductor follows by conjugating the proper ideal and its level markings. The translate can be removed because squaring is bijective in $G$. This translation preserves $b$. Since the signed action sends $f$ to $-f$, the primitive multiplier $u$ in $R(\zeta_p)=u f(\zeta_p)$ is fixed by scalar inversion. Its valuation is even, by the action on the graded pieces of $\mathcal O$. Thus
$$
           b=a-1+v_\pi u,\qquad 1\le a\le b+1\le e,\qquad
           J\bar g_0=(-1)^{a+1}\bar g_0,                            \tag{3}
$$
where $\bar g_0$ denotes reduction modulo $\pi$. In particular $\epsilon=1$ precisely for even $a$.

The norm on a point parameter is its old component regarded as an old point, since restriction of an old parameter has old component multiplied by $p$. Its residue must lie on $\mathbf F_p\bar g_0$. If this line is negative, the old negative generator can be glued to a primitive multiple of $g$, since the negative old compact lattice is the point line. The glued compact class is rationally a point and hence integrally a point by saturation. Project to the negative sign to obtain the asserted norm onto the old line. If the residual line is positive no old negative unit is a norm. On the negative sign the sum of rotations computes the reflection-field trace for the twist, using the $p$ coset representatives over $\mathbf Q$ and the twisting isomorphism over $F$. This proves the point-trace assertion.

## Counting the two residual kernels

Over $k[[z]]$, $k=\mathbf F_p$, choose a formal lift of $A\bmod p$ from $k[z]/z^p$ preserving alternating symmetry and sign parity. The minimum order of its submaximal Pfaffians is exactly $a$. Indeed reduction modulo $p$ of the primitive projection is the same as truncation modulo $z^{p-1}$, and $a<p-1$. Its elementary alternating pairs have entries of orders $i_1,\ldots,i_{d/2}$ with sum $a$. All are positive since the residual graph at augmentation is zero.

Here the diagonalization may be taken equivariant. At a smallest nonzero order choose an entry of that order. Its parity is prescribed by the two basis signs, and the unit after dividing by the corresponding power of $z$ is even. Split off the pair by clearing the other entries in its two rows and columns. Each ratio used for clearing has the parity of a change between the relevant signs, so the homogeneous basis is preserved. Repeat to leave a free line. There is just one negative basis index. Thus either one pair has odd order and mixed signs, with the free line positive, or every pair has even order with both signs positive and the free line negative. These cases have $a$ odd and even respectively. They give $a\ge d-1$ and $a\ge d$ respectively.

In $k[z]/z^p$ the kernel on a pair of order $i$ consists of two copies of the last $i$ powers. Each sign occurs $i$ times in total, either by even length or by the opposite basis signs. The free line gives $e+1$ copies of its basis sign and $e$ of the other. Therefore the positive and negative residual Selmer dimensions are
$$
                 a+e+1-\epsilon,\qquad a+e+\epsilon .
$$
Subtracting the compact ranks $2+e+\delta$ and $1+e$ gives $r_p Z=a-1+\epsilon=:r$ and the rank formula for $P$. The bounds in (1) follow from (3).

## The norm on the reduced group

The torsion of $\operatorname{coker} A$ identifies equivariantly with $\bar B$. At each precision $p^s$ take the kernel of $A\bmod p^s$, lift a vector $v$, and take $Av/p^s$ modulo the image of $A$. Its kernel consists of reductions of the compact kernel. Its image is the $p^s$-torsion of the cokernel. The quotient of the finite Selmer group by reductions of the compact group is precisely $\bar B[p^s]$ by Kummer, since the compact image accounts for points and the Tate module of the divisible part. These identifications commute with coefficient inclusions.

Project a representative of such torsion to the primitive cokernel. The latter has torsion killed by $\pi^a$, since the elementary alternating pair orders sum to $a$ over the discrete valuation ring $\mathcal O$. Thus after multiplying the representative by $z^a$ we can subtract $A$ of a lift of a primitive vector to leave only the old component. One further $z$ kills it. In the fiber product ring, $p-N$ has components $(0,p)$ and belongs to $z^{p-1}\Lambda$ by lifting the primitive unit $p/\pi^{p-1}$. Since $a+1\le p-1$, this proves (2). On the negative sign the norm is zero since the old reduced group is positive. It follows that $Z$ itself is elementary.

For completeness, $U$ is killed by $p$ by restriction and corestriction. The map on divisible groups is onto since the dimensions agree and its kernel is finite by the same composition. Every element of $U$ thus lifts to an element of $T$ killed by restriction, necessarily in $T[p]$. The latter kernel has dimension at most one. Indeed if an old finite Selmer parameter gives a point after restriction modulo $p$, lift the point to an integral point parameter. Its old coordinate is divisible by $p$ and its primitive coordinate by $p$, because restriction has components $(p v,0)$ for an integral lift $v$ of the old parameter. Divide both components by $p$. The divided old component is still an old point parameter by saturation of the old points in the old ambient lattice and the rational trace. The divided primitive component is in $\mathcal O g$. Subtracting the restricted lift before division gave a multiple of $p$ in the full ambient lattice. Hence the residue of $v$ differs from an old point parameter by a multiple of $\bar g_0$. Its image in the usual group lies on at most one line, zero if $\bar g_0$ is negative since the old negative line is a point.

Finally restriction and corestriction on the reduced groups are adjoint under the perfect Cassels–Tate pairings, by functoriality for the diagonal and trace maps of the Weil restriction with the product polarization. Thus corestriction has image exactly $U^\perp$. Its restriction back to $D$ has image $N\bar B=p\bar B=pP$, the last equality following from $pZ=0$. As $U$ is cyclic it is isotropic, so the image is $U^\perp/U$. This proves (1).

The remaining horizontal issue is to attain the rank equality in (1) for infinitely many different study primes. The large prime factor family proves simultaneous applicability of the formula, without providing that equality.
