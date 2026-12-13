# R2953 — One fixed good Hecke kernel on the whole localized Artin space and its exact integral defect over the two old copies

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-fixed-good-hecke-kernel-on-the-whole-localized-artin-space-and-its-exact-integral-defect-over-the-two-old-copies.md)。以下保留全部证明正文。

# One fixed good Hecke kernel on the whole localized Artin space and its exact integral defect over the two old copies

Let $g=\theta(\Omega)$ of level $M$, $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, as in [the first-power construction](../notes/2026-12-13-one-nonliftable-weight-one-class-at-first-power-level-gives-the-original-horizontal-derivative-with-exact-precision.md). Fix once and for all a rational inert prime $s$ outside $2,3,5$, for instance $11$. Take a sufficiently large study prime $p$ of either type, and any $a\ge1$. There is a positive-density family of regular split primes $q\equiv1\bmod p^a$ with scalar cubic action having the following property.

Use **all** weight-one cusp sections at level $\Gamma_1(M)\cap\Gamma_0(q)$ of old character $\chi_K$, localized at the residual system of $g$ away from $3qp$. For every $m\ge1$ take $R=O/p^m$ with $O$ an unramified study coefficient ring, $b=v_p(q-1)$, $j=\min(b,m)$. With no $U$ conditions, on this space
$$
              \ker T_s=R g + R V_qg \ \oplus\
                               (O/p^j)p^{m-j}D_j,                         \tag{1}
$$
where the first two generators are independent, $V_qg(z)=g(qz)$, and $D_j$ is the explicit one-sided derivative of the first-power construction. The algebra of good operators away from $p$ with $U_3,U_q$ adjoined on (1) is
$$
                 R[x,y]/(x^2,xy,y^2,(q-1)x),\qquad y=U_q-1.              \tag{2}
$$
Thus just one fixed good correspondence separates the defect, even from the entire localized space with the full old multiplicity retained.

The family can simultaneously attain the least truncated valuation of the original horizontal CM reading on the defect at depth $a$:
$$
              \min\left(a,\tfrac12\log_p|\Sha(A/\mathbf Q)[p^\infty]|\right),
                                                                            \tag{3}
$$
allowing infinity. Here one uses the canonical representative with coefficients at $1,q$ both zero. We do not assert that a general evaluation factors through quotient by both old copies without subtracting their contributions.

## Two independent scalar constraints

Let $H/K$ be cut out by $\Omega$. Over $\mathbf Q$ the group $G$ is $S_3$ and the Artin representation $\rho_0$ is standard. Write $k$ for the study residue field. Then
$$
       \operatorname{ad}^0\bar\rho_0=\chi_K\oplus V
$$
where $V$ is standard (off-diagonal matrices in the inducing basis). Consider any fixed-determinant first-order deformation unramified away from $3,q$ and trace zero at $s$. On $G_H$ its cocycle is an equivariant additive homomorphism into the displayed module. It is unramified over $3$ as well: inertia for an additive $p$-character at a place of $H$ over $3$ vanishes for $p$ large, by the fixed residue size. Restriction determines the cohomology class since $6$ is invertible in $k$.

For $q$ split completely in $H$ choose a prime $Q$ above it, and a residue log $\ell_Q$ modulo $p$. The $V$-part of the homomorphism is specified by its inertia vector $v\in V$ at $Q$ (using this log). Indeed all the conjugate values are determined by equivariance and $p$ avoids the fixed class number. For elements $z\in H^\times$ prime to $q$ the sum of the local inertia readings is, up to the common reciprocity convention,
$$
                      F_z(v)=\sum_{h\in G}\ell_Q(h^{-1}z)\,h v.           \tag{4}
$$
It vanishes for every global unit. Moreover take a place $w$ over $s$, whose stabilizer is a reflection $t$, and a generator $\delta$ of $w^{h_H}$ for $h_H$ the class number of $H$. The trace condition implies $F_\delta(v)=0$. In fact if a rational Frobenius lifts as $(1+\varepsilon B)\bar\rho_0(t)$ then the cocycle at its square is $B+tB$ in adjoint notation. The invariant line in the traceless module under $t$ is spanned by $\bar\rho_0(t)$ and belongs to $V$. The trace against this reflection on that line is nonzero on every nonzero vector. Since $\operatorname{tr}(B\bar\rho_0(t))=0$, the square has zero cocycle. The square is Frobenius at $w$, proving the assertion by reciprocity.

The units modulo torsion tensored with $k$ are one standard module by the archimedean permutation representation minus the trivial character. The space generated modulo $p$th powers by these units and the conjugates of $\delta$ is the direct sum of this unit module and a permutation module on the three primes above $s$, after an equivariant splitting. This follows from valuations at these primes, and an element with unit $p$th power in the global unit group is itself a unit. In particular the second module contains another standard copy. Reducing modulo units the conjugates of $\delta$ generate that permutation module.

The two standard components of the log functional in (4) can be prescribed so that the two scalar constraints on $v$ are independent. Indeed, identify the unit copy with $V$. For any functional $\lambda$ there, the map from that copy to $V$ defined by (4) is scalar, of scalar $|G|\lambda(v)/2$ by taking the trace of the averaged rank-one operator. Use an independent functional on the other standard copy under the same identifications. Once the unit constraint holds, the evaluation on $\delta$ is independent of its unit component, and its standard projection in the permutation module is nonzero. The identical trace computation gives the second condition. These choices can be made over $\mathbf F_p$, since the standard representation and these modules are split already there. Thus $v=0$. Only the sign part remains, of dimension at most one by the same inertia argument.

## Prescribing both standard copies without changing the original pairing

Use the [first obstruction prescription](../notes/2026-12-12-a-single-scalar-for-all-initial-cubic-brandt-moments-and-their-genuine-cm-poincare-pfaffians-at-arbitrary-tame-depth.md) for a single scalar prime, in the algebraic version with no point representatives adjoined. Over $K$ the necessary control can be taken inside the compositum of $H$ and a normal field $F$ which is a $p$-extension over the field of $A[p]$ and $\mu_{p^a}$. Indeed the residual elliptic evaluations and their cup primitives are successive additive extensions there, and the auxiliary roots of elements of $K$ used in the prescription are $p$-radicals. Only the residual matrix is prescribed. The additional scalar cubic condition can be imposed separately: the three CM characters differ by powers of $\Omega$. The finite prime-to-$p$ quotient of $F/K$ lies in $K(A[p])$, whose image is generated by inertia over $p$. This last fact follows from the full good CM local character on the one formal component at each split place, or the full order-$p^2-1$ formal inertia in the inert case. Thus $F\cap H=K$ since $H/K$ is cubic and unramified over $p$.

Over $H(\mu_{p^a})$ adjoin $p$th roots of representatives of the two standard components above. These classes remain independent there: already passage to $H(\mu_p)$ is of prime-to-$p$ degree, and the possible cyclic degree-$p$ subextension in the further cyclotomic field is invariant under $\operatorname{Gal}(H/K)$ with trivial action on its Galois group. The Kummer group dual to the standard components has no such quotient, since the cyclic group of order three acts without invariants and fixes the roots of unity. The same argument proves disjointness from $FH$ over $H(\mu_{p^a})$: on the Galois group of $FH/H(\mu_{p^a})$ the order-three action via the direct product is trivial. Hence both standard log components can be prescribed independently of the original Frobenius, by Kummer theory and Chebotarev with the mark fixed. Changing log normalization rescales them simultaneously and does not affect independence. This gives the asserted family, and permits the repeated or single specified plane of the [primary minimum calculation](../notes/2026-12-13-every-regular-squarefree-level-at-old-level-three-and-the-exact-minimum-for-the-original-horizontal-cm-functional.md) on the original rational Selmer space. In particular the one-letter minimum in (3) is attainable by the first-power construction: if the half-length is less than $a$, the unit entry on the free plane gives the leading Pfaffian coefficient after the finite elementary factors are removed. Otherwise every reading is zero at depth $a$.

## The full precision and the second old copy

Apply [higher-weight doubling](../notes/2026-12-13-killing-the-inert-hecke-operators-leaves-exactly-one-cyclic-torsion-summand-of-order-the-full-p-part-of-q-minus-one.md) on the kernel of $T_s$ in the stated localization. No $U$ condition is needed for the construction at $p$. Write $T$ for the actual good away algebra. It is local with residual field $k$, and has the augmentation to $R$ given by the old form. The representation $\rho$ over $T$ has determinant $\chi_K$ and is unramified off $3,q$ by doubling and residual absolute irreducibility. At $q$ every inertia trace is two, by the conductor-one calculation. At $3$ the high-weight $U_3$ is zero on this localization. Indeed the residual representation has exact conductor $M$ at $3$, with no inertia invariants. The high characteristic-zero systems lifting the residual system have conductor at least this large, by the conductor inequality under reduction (on each ramification subgroup invariant dimension cannot decrease under reduction of a stable lattice). Thus at $3$ the exponent is exact, and there is no old multiplicity. The vanishing of inertia invariants forces the local factor to be one, so $U_3=0$. This identity passes to the doubled space. The good traces used here determine the residual system on all Frobenii by density.

Let $I$ be the augmentation ideal in $T$. Every $k$-linear reading of $I/\mathfrak m_T I$ gives an $R$-algebra map to the dual numbers over $k$ by the augmentation splitting. Its induced first-order class satisfies the two constraints above, and the map to cohomology is injective since traces generate $T$. Consequently $I$ is generated by at most one element. It has a nonzero tangent since the included $p^{m-j}D_j$ and the old stabilized form $g_0=g-V_qg$ already give the dual-number quotient of length $m+j$ of the one-prime calculation. Write $I=(x)$. On the augmentation the representation is isomorphic to $\rho_0$ by absolute irreducibility and equality of traces. Hence for a tame inertia generator $\tau$ at $q$ one has $\rho(\tau)=1+xN$. The reduction of $N$ is invertible: the nonzero tangent has only the sign component and its inertia value is nonzero by the class-number argument. This is a nonzero multiple of the traceless diagonal matrix in the inducing basis. Cayley–Hamilton gives $x^2N^2=0$, hence $x^2=0$. The relation of Frobenius with tame inertia gives $(q-1)x=0$, since $\rho(\Phi_q)$ is the identity modulo $x$ by scalar cubic splitting and wild inertia is trivial. Thus the away algebra is exactly $R[x]/(x^2,(q-1)x)$ by the same lower bound.

Adjoin $U_q$. In the [local operator identities](../notes/2026-12-13-the-exact-weight-one-quotient-without-mutual-splitting-and-a-simultaneous-sign-average-at-every-squarefree-level.md) keep $U_q$ as an operator. It is invertible by the high-weight old polynomial and the special new eigenvalue, and the good-determinant power $q^{k'-1}$ in high weight $k'$ is one modulo $p^m$. Now $t(\Phi_q)=2$ since $\rho(\Phi_q)\equiv1\bmod x$ with determinant one and $x^2=0$. Hence $U_q+U_q^{-1}=2$. The other identity, after multiplication by arbitrary global matrices and taking traces, gives
$$
                  \rho(\Phi_q)xN=u\,xN,\qquad
                     u=U_q\ \text{or}\ qU_q .
$$
Here the away representation is extended to the larger operator algebra, and the trace pairing separates matrices since the global images span by residual absolute irreducibility. The left side is $xN$, proving $xy=0$ for $y=U_q-1$. The preceding quadratic relation gives $y^2=0$. This proves the upper bound (2), including $m>b$.

The first-coefficient pairing embeds the simultaneous space into the $R$-dual of this operator algebra: good recursion and the two bad operators recover all coefficients away from $p$, and the remaining kernel is zero by the Katz theta argument on the socle. Its length is therefore at most $2m+j$. The two old forms are independent at indices $1,q$. The included derivative vanishes at those indices and has exact length $j$ by the first-power calculation. All three are killed by $T_s$, so equality holds in both length bounds. This proves (1) and (2). Formula (3) still calls for nonzero evaluation at the designated old CM data for infinitely many different $p$.
