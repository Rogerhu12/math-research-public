# R2636 — One toric center reconstructs the original fine point class and the sharp cost of usual norm lifts

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-toric-center-reconstructs-the-original-fine-point-class-and-the-sharp-cost-of-usual-norm-lifts.md)。以下保留全部证明正文。

# One toric center reconstructs the original fine point class and the sharp cost of usual norm lifts

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and independent $P,Q\in E(\mathbf Q)$. Choose one more fixed nontorsion rational point $U$, for instance $P+Q$. On the positive-density ordinary study set of [R2628](../notes/2026-12-12-one-fixed-galois-evaluation-for-the-fine-diagonal-class-and-the-trace-free-cm-adjoint.md), two coordinates of **one** toric center for the same pair of true source products recover
$$
\frac{\log_p Q}{\log_p P}\,k_p(P)-k_p(Q)
\tag{1}
$$
with coefficient of $k_p(Q)$ equal to $-1$. This is a nonzero class in the original fine Selmer space. Both central coordinates incorporate the same pure anticyclotomic, complete-old-kernel trace of [R2624](../notes/2026-12-12-a-pure-anticyclotomic-fixed-quadratic-trace-and-the-two-copies-in-the-dual-artin-product.md). The quotient in (1) loses the common Tate orientation and every common period factor.

We also determine the cost of lifting (1) using the usual integral Selmer groups at finite layers of the anticyclotomic $\mathbf Z_p$-extension. At every sufficiently large ordinary $p$ the entire usual integral lattice stabilizes under restriction from some layer $N=N(p)$. Above it, each further layer costs exactly one power of $p$ in corestriction. This assertion covers all usual Selmer classes at the higher layers, including any finite-layer Tate--Shafarevich contribution. It is independent of the finiteness question at the base.

## A single fixed rank-two torus and the original fine class

Identify $E$ with its dual by the principal polarization. The ordered pair of rational points $(P,Q)$ classifies a single extension of $E$ by $\mathbf G_m^2$: take the fiber product of the two Poincaré extensions over $E$. Lift $U$ to a rational point on the extension, which is possible since $H^1(\mathbf Q,\mathbf G_m^2)=0$. This defines one fixed one-motive with lattice $\mathbf Z$; its two toric pushouts are the separate one-motives with abelian target $U$ and respective extension classes $P,Q$. Functoriality in each pushout identifies the two central commutator coordinates using the same Weil orientation. A different choice of the lift of $U$ changes only a central coordinate of individual group elements; their commutators are unchanged.

Take the common signed product of commutators from R2624 in this one-motive. The two source points used inside that construction are the same genuine rational multiples of $P,Q$ in both pushouts. Write $C_{P,e},C_{Q,e}\in\mu_{p^e}$ for the coordinates, and write them additively after a common choice of a generator of $\mu_{p^e}$. Put $z_R=\log_p R$. By [R2604, equations (2)–(3)](../notes/2026-12-12-a-nonzero-central-commutator-of-two-genuine-global-point-products-at-every-large-prime.md) and the complete-trace sum of R2624 there is a *common* unit $\lambda_{p,e}$ such that
$$
  (C_{P,e},C_{Q,e})
   =\lambda_{p,e}\frac{z_U}{p}
       \left(\frac{z_P}{p},\frac{z_Q}{p}\right)\pmod {p^e}.
\tag{2}
$$
Indeed the local conversion units relate the shared torsion basis and Lubin--Tate coordinates, independently of the rational target. The alternating determinant of the two source evaluations is the same for either pushout. Its signed sum is the same nonzero trace $4D_s$ times the common local factors. The trace is a unit after finitely many exclusions. At the ordinary study primes under consideration, removing prime-to-$p$ torsion puts $U,P,Q$ in the formal group with logarithm in $p\mathbf Z_p$, by the nonanomalous condition used in R2596. The logarithms are nonzero.

Let $d=v_p(z_U)-1+\min(v_p(z_P),v_p(z_Q))-1$. For $e>d$, division of both coordinates by $p^d$ gives a primitive pair modulo $p^{e-d}$. Its projective class is exactly the reduction of $[z_P:z_Q]$. This conclusion is independent of the trivialization of $\mu_{p^e}$ and of any compatibility between the individual units $\lambda_{p,e}$ at different depths. The projective classes are compatible under reduction by (2). Since $z_P\ne0$, their inverse limit recovers $z_Q/z_P$ as an actual $\mathbf Q_p$-number, even if it has negative valuation. Substitution in (1) gives the claimed base class. Its local logarithm is zero and it is nonzero by independence of $P,Q$ in the rational Kummer plane. All finite conditions away from $p$ hold for point classes. This step uses a ratio of central coordinates: no Galois-equivariant identification of $\mathbf Z_p(1)$ with $\mathbf Z_p$ is required.

Over $\mathbf Q_p$, the line of (1) is therefore supplied by the physical center even when the usual Selmer space is larger than the rational Mordell--Weil plane. If the generalized Kato class of R2628 is nonzero, Castella's theorem identifies its line with (1). The center determines (1) regardless of whether that specialization is zero.

## Stabilization of the full integral usual lattice

Fix a sufficiently large split good study prime $p$. Let $D_n/K$ be the $p^n$-degree layer of the anticyclotomic extension, and set
$$
T=T_pE,\qquad V=T\otimes\mathbf Q_p,\qquad
S_n=H_f^1(D_n,T)=\{x\in H^1(D_n,T):x_V\in H_f^1(D_n,V)\}.
$$
The finite condition is the usual Bloch--Kato one at every place.

First there is $N=N(p)$ such that $H_f^1(D_n,V)$ for $n\ge N$ has only characters of $\operatorname{Gal}(D_N/K)$ under the action of $\operatorname{Gal}(D_n/K)$. To see this, decompose the rational group algebra after scalar extension. Shapiro and local Shapiro for the finite condition identify each character part with the Selmer group over $K$ for $V|_{G_K}$ twisted by the character or its inverse, according to the chosen convention. The two CM lines give, by induction to $\mathbf Q$, weight-two CM theta representations. For twists of sufficiently high $p$-power conductor the Hecke central values of both lines are nonzero: the twisting prime splits in $K$, the signs are the original sign $+1$, and the Greenberg--Rohrlich nonvanishing theorem applies to this fixed $p$-tower. Kato, Theorem 14.2 with the CM case in §15, applies to each resulting theta newform over $\mathbf Q$, including when $p$ divides its level. Equivalently one may take both inverse characters together before descent. The resulting rational usual Selmer spaces at these new characters are zero. The base curve can have positive rank and the argument places no upper bound on its base Selmer space.

At the large $p$ in question the residual CM image over $K$ has no invariants and has order prime to $p$. The pro-$p$ extension $D_\infty/K$ is disjoint from $K(E[p])$. In particular $E[p](D_n)=0$ and $E[p^\infty](D_n)=0$ at every level. Thus $H^1(D_n,T)$ injects into $H^1(D_n,V)$, and $S_n$ is a torsion-free finite $\mathbf Z_p$-lattice. For $n\ge m\ge N$, rational character stabilization shows that $\operatorname{Gal}(D_n/D_m)$ acts trivially on $S_n$. Inflation-restriction is an isomorphism
$$
H^1(D_m,T)\xrightarrow{\sim} H^1(D_n,T)^{\operatorname{Gal}(D_n/D_m)}
$$
since $T^{G_{D_n}}=0$. The finite local conditions descend on rational classes: restriction and corestriction preserve them and their composite on the smaller field is multiplication by the local degree, invertible over $\mathbf Q_p$. The inverse-image definition of $S_m$ now gives the exact integral identity
$$
 S_n=\operatorname{res}_{n/m}S_m,\qquad
 \operatorname{cor}_{n/m}S_n=p^{n-m}S_m.
\tag{3}
$$
The same reasoning applies to either integral CM summand at this split $p$.

## The cost of a point or usual Selmer lift

If $x\in S_N\setminus\{0\}$ has lattice valuation $d_N(x)=\max\{a:x\in p^aS_N\}$, the least nonnegative $t$ for which some $y\in p^{-t}S_n$ satisfies $\operatorname{cor}_{n/N}y=x$ is exactly
$$
 \max(0,n-N-d_N(x)).
\tag{4}
$$
This follows directly from (3), and $y=p^{-(n-N)}\operatorname{res}_{n/N}x$ realizes the stated denominator after cancellation. In particular $\varprojlim_n S_n=0$ under corestriction. At the original level, even when $N>0$, the exact image is
$$
 \operatorname{cor}_{n/0}S_n=p^{n-N}\operatorname{cor}_{N/0}S_N .
$$
Consequently a compatible integral system with a fixed nonzero usual value at the base can lie in the usual lattice at only finitely many higher levels. The same statement holds with uniformly bounded denominators, after clearing them once. This applies to any attempted norm lift of a nonzero multiple of the explicit class (1), after restriction to $K$ and clearing its denominator. When working with a reversed local-condition CM tower, a nonzero bottom specialization must therefore be accompanied by failure of at least one usual rational local condition at every sufficiently high layer of an integral, or uniformly bounded-denominator, corestriction system. This last assertion refers to the actual layer classes implementing an inverse limit under Shapiro.

Formula (4) accounts for all higher-layer point classes, even if the points and coefficients vary by layer. It gives an obstruction to producing the missing diagonal specialization by usual classes alone. The upper bound on the original usual Selmer dimension remains open.

## References

* D. Rohrlich, *On $L$-functions of elliptic curves and anticyclotomic towers*, Invent. Math. 75 (1984), 383–408. [Paper](https://doi.org/10.1007/BF01388635).
* R. Greenberg, *On the Birch and Swinnerton-Dyer conjecture*, Invent. Math. 72 (1983), 241–265. The sign-$+1$ ordinary anticyclotomic case is also described in the introduction of A. Agboola and B. Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*. [Agboola–Howard](https://web.math.ucsb.edu/~agboola/papers/cm1-final.pdf).
* K. Kato, *$p$-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), §§14–15. [Paper](https://www.numdam.org/item/AST_2004__295__117_0/).
* F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, Theorem B and Definition 6.1.2. [Author's manuscript](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf).
