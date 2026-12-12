# R2539 — One two-generated fixed field with zero whole Weil–Châtelet primary and prime-supported division differences of the original points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-two-generated-fixed-field-with-zero-whole-weil-chatelet-primary-and-prime-supported-division-differences-of-the-original-points.md)。以下保留全部证明正文。

# One two-generated fixed field with zero whole Weil–Châtelet primary and prime-supported division differences of the original points

Let $A:y^2=x^3+225$, $E_1:y^2=x^3+1$, and use the fixed Galois old field $F$ containing $K=\mathbf Q(\sqrt{-3})$ and the fixed isomorphism of $A$ with $E_1$. Fix one good inert rational prime $q$ and one place of $F$ of degree $2f$ over $q$. Write $m=(-q)^f$. Use $L/F$ for the compositum of the full marked orbit fields of all sufficiently large strong ordinary study primes, as in [the two canonical divisions on a fixed supersingular fiber](../notes/2026-12-12-one-fixed-supersingular-fiber-two-canonical-division-sections-and-the-optimal-residue-degree-for-every-ordinary-tangent.md). The old field can be enlarged once so that conjugation preserves it.

There is a choice of two prolongations of the fixed $q$-place, with arithmetic Frobenius lifts $g_1,g_2$, such that the fixed field
$$
            L_*=\overline F^{\,\overline{\langle g_1,g_2\rangle}}
$$
contains $L$. At every sufficiently large strong ordinary study prime $r$ and every $N\ge1$ it satisfies
$$
 \begin{split}
 E_1(L_*)/r^N E_1(L_*)&\ \simeq\ H^1(L_*,E_1[r^N])
                                 \ \simeq\ (\mathbf Z/r^N)^2,\\
                  H^1(L_*,A)[r^\infty]&=0.                              \tag{1}
 \end{split}
$$
The first isomorphism is the usual point Kummer map. In each split CM component an actual point of the conductor-$r^2$ orbit field, fixed independently of $N$, generates all its quotients. These statements concern the whole Weil–Châtelet primary over this one algebraic extension.

For the two canonical division sections on $E_1(L)$, their difference at the strong study primes has image contained in
$$
                          \bigoplus_r T_r E_1 .                            \tag{2}
$$
More precisely both components on a point vanish at every such $r$ unramified in a finite field of definition of the point over $F$. Its closure in the product is the full product. The original angular numerator and its reference retain their true first-order comparison in this construction. On the other hand the restriction of the entire usual finite-coefficient group is
$$
 \operatorname{res}_{L_*/F}\operatorname{Sel}_{r^N}(A/F)=0
                                  \quad\text{in }H^1(L_*,A[r^N]).        \tag{3}
$$
Thus the new field makes all original usual Selmer classes trivial even before passage to the Weil–Châtelet group. Its absolute Galois group has the displayed two topological generators; no assertion about the degree of $L_*/F$ being prime to $r$ is made.

## The two marked weight-zero commutators

At $r=\alpha\rho$ fix the original study place $v$ with connected $\alpha$, and its complex conjugate $\bar v$ with connected $\rho$. In this construction use only the weight-zero portion $h_{z,v}$ of [the local physical reader](../notes/2026-12-12-a-single-exterior-prime-reads-the-height-normalized-original-ordinary-derivative-with-an-effective-precision-budget.md). It is the product of the $r-1$ conjugates by powers of tame inertia of a local Frobenius–inertia commutator. Here the tame lift has cyclotomic value a primitive Teichmüller unit and fixes unramified points. The construction gives a primitive reference angular augmentation and the numerator $\epsilon D_r$ times the reference on this local element. Make the conjugate construction $h_{z,\bar v}$ for the conjugate angular system.

Form $h$ by the ordered product over the study primes of the pure pro-$r$ powers of these two local elements. Explicitly take the power $e_r$ which is one in $\mathbf Z_r$ and zero in all other components of $\widehat{\mathbf Z}$, on each of the two elements separately. In a finite quotient only primes dividing its order can contribute. The resulting $h$ lies in $H=G_{F^{\mathrm{ab}}}$. Every original angular point class is zero at the opposite study place, integrally through all the finite levels: all the actual quasi-canonical maps are formal about their value at the marked center there, and the isogeny for the other CM prime is a formal automorphism. This is the opposite-place calculation of [the global point towers](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md). It applies also to their conjugates at $v$. Thus the additional conjugate element leaves the original angular reading unchanged, and vice versa. On any one of the point Kummer homomorphisms over $H$, a pro-$s$ factor for $s\ne r$ has zero $r$-adic image.

Fix one residue map $i$ and take the second to be $i\circ h$. Take $g_1$ at $i$ and $g_2=h^{-1}g_1h$. As in the supersingular-fiber calculation, they both fix $L$ and act by the same integer $m$ on every prime-to-$q$ elliptic Tate module. On $E_1(L)$ the difference of their canonical division sections is $\kappa_P(h)$ for the actual point $P$, at all primes away from $q(m-1)$.

## Locally finite support on actual algebraic points

Let $P$ be defined over a finite subfield unramified at the chosen places over $r$. At $v$ all tame inertia elements fix $P$. On the local commutator the $\alpha$-Kummer of $P$ is a homomorphism, and conjugation by the tame lift multiplies it by the tame value of $\Psi_\alpha$, which is the primitive Teichmüller unit $w$. The homomorphism assertion here is needed only on the subgroup fixing the point and the torsion; the local commutator lies in inertia, hence in this subgroup for an unramified field of definition. Its summed evaluation on $h_{z,v}$ is zero because $\sum_{j=0}^{r-2}w^j=0$ in $\mathbf Z_r$. At $\bar v$ the $\alpha$-division is étale. Over the maximal unramified local extension all $\alpha^N$-divisions of an unramified point are again unramified, by good reduction and finite étaleness. Their Kummer characters vanish on the inertia element $h_{z,\bar v}$. This proves exact vanishing in $T_\alpha$ at all depths. Interchanging the places proves the same for $T_\rho$. Every individual point is defined over a finite number field, proving (2).

At depth $N=1$ the angular reference sum from the supersingular-fiber reading has primitive $T_\alpha/r$ value. All its original points are defined in $F_{r,2}$, the conductor-$r^2$ orbit field. Choose integral representatives of its old and angular coefficients on the finite quotient, including the tame projector and unit stabilization. Their sum is one actual point $Q_{r,\alpha}\in E_1(F_{r,2})$ with nonzero first digit of $\kappa(Q_{r,\alpha})(h)$ in the $\alpha$ component. Its full $\alpha$-adic reading is hence primitive and generates at every depth. Use the conjugate reference to obtain $Q_{r,\rho}$ with primitive $\rho$-adic reading. The conjugate field is the same orbit field, or may equivalently be included in its fixed conjugate compositum; the character ratio cutting it out is inverted under conjugation, leaving its kernel unchanged. Each such field is unramified over $F$ at every other study prime. Thus the readings of these two points vanish at all $s\ne r$ in (2). The point Kummer map and its evaluation commute with the CM action (for the full $r$-adic Kummer use the two CM projections). By the split CM idempotents modulo $r^N$, their $\mathcal O_K$-multiples span the complete rank-two target modulo $r^N$. Taking these points for any finite set of primes proves the asserted density of actual point values. Passing between integer $r^N$-division and individual CM division introduces a unit on the corresponding component and does not change primitivity.

## The whole primary over the fixed field and restriction from $F$

Let $G_*=\overline{\langle g_1,g_2\rangle}$. On $V_N=E_1[r^N]$ the two generators act by $m$. The assignment
$$
                  H^1(G_*,V_N)\longrightarrow V_N,\qquad
                           z\longmapsto z(g_2)-z(g_1)                    \tag{4}
$$
is injective. Coboundaries have equal values on the two elements. If a cocycle has equal values there, subtract the coboundary with parameter $(m-1)^{-1}z(g_1)$. It vanishes on both topological generators and hence on the group. Here $r\nmid m-1$ by the fixed exceptions.

For a point $P$ over $L$, the value of (4) on its point Kummer is $(m-1)\kappa_P(h)$, because $h$ fixes $V_N$ and $g_2=h^{-1}g_1h$. The two conductor-$r^2$ reference points and CM multiplication therefore make the point image onto $V_N$. The ordinary Kummer exact sequence over $L_*$ and (4) prove both isomorphisms of (1), and then the vanishing of $H^1(L_*,E_1)[r^N]$. This holds for every $N$ and transports to $A$ over $F$.

For (3) take a usual Selmer cocycle on $A[r^N]$, using the old isomorphism over $F$. On $H$ it is a homomorphism since the torsion is abelian over $F$. At the connected marked place its $\alpha$-component vanishes on $h_{z,v}$ by the same tame-character summation, now applied directly to a cocycle defined over the base local field. At the opposite place its finite local condition is the Kummer image of a local point. Étale $\alpha$-division of this point gives an unramified torsor, hence zero evaluation on $h_{z,\bar v}$. The conjugate verification covers the $\rho$ component. The other prime components of the product defining $h$ act trivially on this homomorphism. Thus $z(h)=0$, and the cocycle identity gives $z(g_2)-z(g_1)=(m-1)z(h)=0$. Injectivity of (4) proves (3). In particular (1) supplies no bound on the original usual Selmer corank over $\mathbf Q$, and nonzero original ordinary center derivatives for infinitely many $r$ are still required.
