# R1541 — 整个通常主部无限强制的原Heisenberg层

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md)。以下保留全部证明正文。

# A marked Heisenberg quotient of the unramified tower and the square of the original CM character

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large inert rational prime. Write $\mathcal O=\mathcal O_{K_p}$, $S_n=\mathcal O/p^n$, $V_n=K(E[p^n])$, and $G_n=\operatorname{Gal}(V_n/K)$. Fix a CM basis and write $\alpha:G_K\to\mathcal O^\times$ for the character on $T=T_pE$. The local Lubin–Tate action makes $G_n=S_n^\times$. Let $b$ be the usual $\mathbf Z_p$-corank of $\Sha(E/\mathbf Q)[p^\infty]$. It is even by $p$-parity and the sign $+1$.

Let $x$ be the primitive generator of the strict Mordell–Weil line. In terms of the normalized local logarithms $u_P,u_Q$ of $P=(-6,3)$ and $Q=(6,21)$, one can take $p^{-\min(v_pu_P,v_pu_Q)}(u_Q P-u_P Q)$. Multiplication by an $\mathcal O$-unit gives the same fields. Restriction of $x\bmod p^n$ to $V_n$ cuts out an everywhere unramified extension $X_n/V_n$ of group $S_n$, inside the simultaneous $p^n$-division fields of the two actual points. This strict lattice and the rank formula
$$
         \operatorname{rank}_{\mathcal O}\operatorname{Sel}_{\rm str}(K,T)=1+b
$$
are proved in [the division-field calculation](../notes/2026-12-09-the-first-two-higher-class-group-fitting-ideals-on-the-division-fields-and-finiteness-of-the-whole-usual-primary-group.md). Saturating the local kernel preserves its injection modulo $p$ in the global Kummer lattice.

Suppose $b>0$ and put $d=b-1$. At every $n$ there is an everywhere unramified extension $L_n/V_n$ with group
$$
 {\cal H}_d(S_n)=
 \left\{\begin{pmatrix}1&a&z\\0&1&v\\0&0&I_d\end{pmatrix}:
          a\in S_n,\quad v,z\in S_n^d\right\}.                       \tag{1}
$$
All primes above $2,3,5,p$ split completely in this extension. The first entry $a$ is the prescribed character cutting out $X_n$. The fields are compatible in $n$. The two adjacent sets of entries have character $\alpha_n$; the central entries have character $\alpha_n^2$. In particular the case $b=2$ already forces a full Heisenberg group of order $p^{6n}$ at depth $n$.

There is a consequence involving only ordinary ideal classes in the explicitly specified $X_n$. Choose compatible cocycles representing $x$. Their two-dimensional upper triangular representation identifies $\operatorname{Gal}(X_n/K)$ with $S_n\rtimes G_n$. Use its diagonal copy of $G_n$ and let $I_x$ be the augmentation ideal of $\mathbf Z[\operatorname{Gal}(X_n/V_n)]$. Then for every $n$
$$
 S_n\otimes_{\mathbf Z[G_n],\,\alpha_n^2} I_x\mathrm{Cl}(X_n)
                         \ \twoheadrightarrow\ S_n^{\,d},             \tag{2}
$$
whereas
$$
 S_n\otimes_{\mathbf Z[G_n],\,\alpha_n^2}\mathrm{Cl}(V_n)=0.         \tag{3}
$$
Conjugating the chosen diagonal complement when one changes the cocycle gives isomorphic modules. Thus failure of the marked quotient (2) with $d=1$ at even one depth suffices for finiteness of the whole usual primary group. Its failure for an unbounded set of study primes remains unknown.

## The two adjoint summands

Put $Z=\mathcal O(\alpha^2)$ and $Z'=\mathcal O(\alpha^c/\alpha)$, so $Z'=\operatorname{Hom}_{\mathcal O}(Z,\mathcal O(1))$ by the Weil pairing. The trace pairing identifies the $\mathbf Z_p$-linear Tate dual in Poitou–Tate with this convention since $\mathcal O/\mathbf Z_p$ is unramified. After extending coefficients to $\mathcal O$, induction to $\mathbf Q$ realizes $Z$ as one two-dimensional summand of $\operatorname{ad}^0(T_pE)(1)=\operatorname{Sym}^2(T_pE)$, and $Z'$ as one two-dimensional summand of $\operatorname{ad}^0(T_pE)$. Indeed the two CM characters over $K$ are $\alpha,\alpha^c$, and the trace-zero off-diagonal characters before twisting are their two ratios. These integral decompositions are valid for $p>3$.

For clarity, the required vanishing is integral on both sides. Apply Diamond–Flach–Guo to the fixed normalized newform of $E$. Their exceptional residual irreducibility condition holds for large inert $p$: over the quadratic subfield of $\mathbf Q(\mu_p)$ the representation still has a nonscalar norm-one Cartan on restriction to $K$, and an element outside $G_K$ interchanges its two distinct characters. The quadratic subfield is different from $K$, and the norm-one Cartan is in the kernel of the cyclotomic character. Fixed level and weight exclusions remove only finitely many primes. Theorem 2.7 gives rational $H^1_f=0$ for both the adjoint and its Tate twist. Theorem 0.2 (Theorem 3.7) bounds the discrete adjoint Selmer group by the valuation of a fixed nonzero congruence ideal, with the auxiliary set the fixed primes of the level. Hence that group is zero away from finitely many primes. Their finite duality (56), using the preceding rational vanishing, gives the same assertion for the discrete Tate-twisted adjoint. Shapiro and the direct summands now give $H^1_f(K,Z[1/p]/Z)=H^1_f(K,Z'[1/p]/Z')=0$. [Diamond–Flach–Guo, §§0.3, 2.6, Theorems 2.7 and 3.7, and (56)](https://www.numdam.org/item/10.1016/j.ansens.2004.09.001.pdf)

Take $\Sigma$ to consist of the places over $2,3,5,p$ and infinity, using Tate-modified cochains at infinity. At each of the three old rational primes the CM character over $K$ is nontrivial on inertia of order divisible by three, which persists on both $Z$ and $Z'$ because $\alpha^c$ there is $\alpha^{-1}$. For $2,3$ the old conductors of $E_{225}$ are computed in [the marked Hamilton–Robert norm](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). At $5$ the cubic twist by $15$ has nontrivial tame cubic inertia. At $p$ the tame characters on $Z/p,Z'/p$ are respectively the square of the fundamental character and its $(p-1)$st power, both nontrivial. Thus all local invariants of these residual modules and their Tate duals vanish at the finite places of $\Sigma$.

For either $B=Z$ or $Z'$ the strictly locally zero group $H^1_{\rm str}(K,B/p)$ injects into the discrete finite Selmer group just shown to be zero. Global $H^0(K,B[1/p]/B)=0$ gives injectivity on cohomology, and zero local restriction lies in the finite condition at each place of $\Sigma$. The same argument works at every depth. Global duality and vanishing of local $H^2$ then give $H^2(G_{K,\Sigma},B/p)=0$. The global Euler characteristic over the imaginary quadratic field gives $\dim_{\mathcal O/p}H^1(G_{K,\Sigma},B/p)=1$. Passing to the integral complex gives $H^2(G_{K,\Sigma},B)=0$ by Nakayama and $H^1(G_{K,\Sigma},B)$ free of rank one by reduction and vanishing of $H^0$ modulo $p$. In particular
$$
 H^1_c(K,Z)=0,\qquad H^2_c(K,Z)\simeq\mathcal O.                    \tag{4}
$$
Here compact support means the shifted mapping fiber of restrictions in the convention giving the usual long localization sequence, equivalently $\operatorname{Cone}(C^\bullet(G_{K,\Sigma},Z)\to\bigoplus_{v\in\Sigma}C^\bullet(K_v,Z))[-1]$. In degree one it gives the strict group because the local $H^0$ vanish. In degree two use its Poitou–Tate dual $H^1(G_{K,\Sigma},Z'[1/p]/Z')$, which is $K_p/\mathcal O$ by the preceding calculation.

To obtain (3), an equivariant unramified homomorphism out of $G_{V_n}$ into $Z/p^n$ descends by Sah's lemma for the central tame scalar on $G_n$. At $p$ its unramified local restriction vanishes, since it has to be fixed by the nontrivial scalar acting on $Z/p^n$. The same argument applies to local inertia of the old division field at $2,3,5$, using its nontrivial cubic scalar. At the remaining finite primes the class is unramified downstairs. This gives a strictly locally zero class in the group considered above. Class field theory and the elementary-divisor theorem over $S_n$ prove (3).

## The global lift with a prescribed first entry

Put $M=H^1_c(K,T)=\operatorname{Sel}_{\rm str}(K,T)$; again the old and $p$ local invariants vanish. There is an exact sequence determined by the actual cocycle $x$,
$$
 0\longrightarrow Z\longrightarrow T_x\longrightarrow T\longrightarrow0,
 \qquad
 g|_{T_x}=\begin{pmatrix}\alpha(g)^2&\alpha(g)x(g)\\0&\alpha(g)\end{pmatrix}.
$$
The connecting map $\partial_x:M\to H^2_c(K,Z)$ has target of rank one by (4). Its kernel is saturated of rank at least $b$. It contains $x$: in the three-dimensional extension with both adjacent entries $x(g)$ the upper-right entry $x(g)^2/2$ supplies a lift. This is the symmetric-square formula for unipotent translations; every local coboundary for $x$ gives a split lift using the same formula. Since $x$ is primitive, we may extend $x$ by $d=b-1$ elements $y_1,\ldots,y_d$ to a partial basis of $M$ in this kernel. By exactness they lift to $H^1_c(K,T_x)$. Their cocycle columns give a representation with diagonal blocks $\alpha^2,\alpha,I_d$ and adjacent entries $\alpha x,(y_1,\ldots,y_d)$. Every local restriction of this representation is conjugate to its diagonal at the finite places of $\Sigma$: first split $x$, then use the strict triviality of each lifted column as a $T_x$-cocycle. Outside $\Sigma$ it is unramified. Reduction modulo $p^n$, restricted to $G_{V_n}$, therefore gives the claimed splitting and ramification properties.

For surjectivity the entries $x,y_1,\ldots,y_d$ are independent modulo $p$ in global degree-one cohomology. Indeed reduction of $M/p$ injects in compactly supported degree one with residual coefficients, and this injects in ordinary cohomology by local $H^0=0$. Restriction to $V_n$ preserves this independence at depth one by Sah's lemma on $G_n$. The joint adjacent image in $S_n^{d+1}$ is stable under $\alpha_n(G_n)=S_n^\times$, hence is an $S_n$-submodule. Residual independence and Nakayama give the whole module. Commutators of the translations $(a,0)$ and $(0,v)$ fill every central vector $av$, proving (1) integrally at every $n$. The construction uses single integral cocycles throughout.

Over $X_n$ the group in (1) reduces to the abelian subgroup $a=0$ with coordinates $(v,z)$, hence it is a quotient of $\mathrm{Cl}(X_n)$. Conjugating by a lift of $a$ sends $(v,z)$ to $(v,z+av)$. Differences under this action fill the whole $z$-module, giving a surjection from $I_x\mathrm{Cl}(X_n)$ onto $S_n^d$. On $z$ the diagonal $G_n$ acts by $\alpha_n^2$. This proves (2), with its actual augmentation factor. Transfer of a base ideal from $V_n$ is fixed under $\operatorname{Gal}(X_n/V_n)$ and contributes zero after applying this augmentation ideal.

The fields $V_n$ in (1) grow with $n$. The proof establishes the marked nonabelian extension over the division tower from an infinite primary group. The adjoint vanishing on $V_n$ controls the homogeneous central class, while the lifted upper-right cocycle has an inhomogeneous coboundary. A separate bound on (2) for infinitely many study primes would complete the application.

## 补证：固定权四消失与原相对类群的字符位移

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-weight-four-summand-and-the-character-deformation-in-the-first-relative-class-group-of-the-strict-mordell-weil-field.md)。以下保留全部证明正文。

# The weight-four summand and the character deformation in the first relative class group of the strict Mordell–Weil field

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large inert prime. Write $\mathcal O=\mathcal O_{K_p}$, $S_n=\mathcal O/p^n$, $T=T_pE=\mathcal O(\alpha)$ and $\alpha\bar\alpha=\chi_{\rm cyc}$. Put $V_n=K(E[p^n])$ and $G_n=S_n^\times$. Use the primitive strict Mordell–Weil class $x$, its field $X_n/V_n$, the group $B=\operatorname{Gal}(X_n/V_n)=S_n(\alpha_n)$ and its augmentation ideal $I$ from [the marked Heisenberg construction](../notes/2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md). Set $D=\mathrm{Cl}(V_n)_p$, $A=\mathrm{Cl}(X_n)_p$, and put
$$
 Y_n=\operatorname{Hom}_{\mathbf Z_p[G_n]}(IA/I^2A,S_n(\alpha_n^2)),
 \qquad D_\alpha^*=\operatorname{Hom}_{\mathbf Z_p[G_n]}(D,S_n(\alpha_n)).
$$
The class $x_n\in D_\alpha^*$ gives the surjection to $B$. The following statements hold for all $n\ge1$, with one finite set of excluded study primes.

1. The summand from $\bar\alpha_n$ in $\mathcal O\otimes_{\mathbf Z_p}B$ contributes zero to $Y_n$. Its prospective other factor is the central twist of the fixed weight-four newform $\eta(3z)^8$.
2. There is a canonical $\mathcal O$-linear map
$$
                   c:Y_n\longrightarrow\operatorname{Hom}(G_n,S_n).
                                                                    \tag{1}
$$
Its kernel injects into $D_\alpha^*/S_nx_n$. For every image $c$, the strict global class $x_n$ lifts to the deformation of $T/p^n$ by $1+\epsilon c$ over $S_n[\epsilon]/(\epsilon^2)$, up to replacing $c$ by $-c$. Every character of the center obtained from the strict Heisenberg lifts in the preceding note belongs to this kernel.
3. In particular $\dim_{\mathbf F_{p^2}}Y_1\le\dim_{\mathbf F_{p^2}}D_\alpha^*-1$ at $n=1$. At arbitrary $n$, if $b$ denotes the usual $\mathbf Z_p$-corank of $\Sha(E/\mathbf Q)[p^\infty]$, the orders of $\ker c$ stay bounded as $n$ grows exactly when $b=0$. The bound is allowed to depend on $p$. In a pure anticyclotomic character direction, the orders of the possible values of $c$ stay bounded as $n$ grows, independently of $b$.

## The integral weight-four vanishing

Put $\sigma=\alpha^2/\bar\alpha=\alpha^3/\chi_{\rm cyc}$. Over $K$, the CM character of $E$ differs from that of $y^2=x^3+1$ by a cubic character since $225=15^2$. Cubing removes it. The latter curve has conductor $36$, so its Hecke character has conductor $2\sqrt{-3}$. Its cubic power is unramified at $2$ since the residue units there have order three. At $\sqrt{-3}$ its finite character is the sign on the two residue units, which cubing preserves. Equivalently the cubic power sends an ideal prime to $\sqrt{-3}$ to the cube of a generator congruent to $1$ modulo $\sqrt{-3}$. The ambiguity from the three cubic units disappears. Its theta series is the normalized form $f=\eta(3z)^8$ of weight four, level nine and trivial character. The CM theta series has these weight and level data and this cusp space is one-dimensional. The Mellin integral of the product for $\eta(3it)^8$ is strictly positive at $s=2$. [Lennon, on the weight-four level-nine form](https://arxiv.org/abs/1003.1157)

In Kato's cohomological convention $V(f)(2)$ is the induction of $\sigma$, after extending coefficients to $K_p$. Indeed $V(f)$ restricts to the inverses of the two CM cubic characters, and $\chi_{\rm cyc}^2/\bar\alpha^3=\alpha^3/\chi_{\rm cyc}$. Kato's Theorem 14.2(2), with base $\mathbf Q$, says that the discrete Selmer group for any stable lattice is zero for almost all coefficient primes when this central value is nonzero. Coefficient extension is finite free and Shapiro preserves the unramified and crystalline local conditions. Thus
$$
                   H^1_f(K,(K_p/\mathcal O)(\sigma))=0.
                                                                    \tag{2}
$$
[Kato, Astérisque 295, pp. 234–235 and §15 for CM](https://archive.numdam.org/item/AST_2004__295__117_0.pdf#page=120)

To pass from (2) to $D$ one needs the local conditions over $K$ itself. A $\sigma_n$-equivariant homomorphism $D\to S_n$ descends to $H^1(K,S_n(\sigma))$ since a central tame scalar acts with $\sigma-1$ a unit on the coefficient, killing $H^1$ and $H^2$ of $G_n$. At $p$ the local torsion field is totally ramified with full tame action. The unramified value over $V_n$ is invariant under this inertia on the residue quotient, so its image under the homomorphism vanishes. Local inflation gives zero on $K_p$ by the same central-scalar argument. At the old primes the torsion-field inertia has order prime to $p$ by potential good reduction, so a class unramified after this extension is unramified before it. At the other good primes the torsion field is unramified. To use the discrete Bloch–Kato condition away from $p$, remove the finitely many primes $p$ dividing the nonzero local factors $1-\sigma(\mathrm{Fr}_v)$ on the fixed old inertia-invariant spaces. These factors are nonzero by the weight of $\sigma$. At the remaining good places unramified classes of the lattice quotient lie in the discrete finite condition, by surjectivity of $\mathrm{Fr}_v-1$ on the divisible unramified coefficient (the eigenvalue has complex absolute value $\sqrt{\mathrm N v}$). The finite-level global cohomology injects in the discrete cohomology by absence of invariant elements. It follows that, simultaneously for all $n$,
$$
                 \operatorname{Hom}_{G_n}(D,S_n(\sigma_n))=0.       \tag{3}
$$

## The alternating form attached to a class character

Let $U$ be the maximal everywhere unramified pro-$p$ Galois group of $V_n$ and $J$ its subgroup for $X_n$. Transitivity of unramifiedness, also after taking the Galois closure, identifies $U^{\rm ab}=D$, $J^{\rm ab}=A$. Take the quotient $Q$ of $U$ by the closed normal subgroup generated by $[J,J]$ and $[U,[U,J]]$. In $Q$ the image of $[U,J]$ is central and is exactly $IA/I^2A$. The lower central series $\gamma_iQ$ has $\gamma_4Q=1$. Triple commutators are quotients of $B^{\otimes3}$: replacing any input by an element of $J$ kills the triple commutator. Thus the central tame scalar $-1$ acts by $-1$ on $\gamma_3Q$, while it acts by $+1$ on the requested target. Also $\gamma_2Q/[U,J]$ is a quotient of $\bigwedge^2_{\mathbf Z_p}B$, of tame type $\chi_{\rm cyc}$. This type differs from that of $\alpha_n^2$. Here and in these quotients $[U,J]$ denotes its image in $Q$. Inner actions are trivial on all the indicated graded pieces, so the $G_n$-actions are unambiguous.

Extend coefficients to $\mathcal O$ and take idempotents only for the tame group $\Delta=\mu_{p^2-1}$. Writing $\omega=\alpha|_\Delta$, these observations identify the $\omega^2$ piece of $IA/I^2A$ with that of $\gamma_2Q/\gamma_3Q$. The latter is an equivariant quotient of $\bigwedge^2 D$ by the commutator. It kills $\bigwedge^2\ker(D\to B)$ since $J$ became abelian. Every member of $Y_n$ therefore gives, injectively, an alternating $S_n$-bilinear form $f$ on $D\otimes_{\mathbf Z_p}S_n$, covariant under $G_n$ with output $\alpha_n^2$ and zero on two elements of the kernel of $D\otimes S_n\to B\otimes S_n$. The last kernel is the image of the original integral kernel by right exactness.

The quotient $B\otimes S_n$ has its two actual slots of characters $\alpha_n,\bar\alpha_n$. On all pairs of tame types except $(\omega,\omega)$ and $(\omega^p,\omega^{2-p})$ and their transposes the form is zero: either both arguments are in the kernel, or their tame product is incorrect. On the second type it factors through the $\bar\alpha_n$ quotient in the first argument and the whole $\omega^{2-p}$ space in the other. Its coefficient is precisely a $G_n$-equivariant map to $S_n(\sigma_n)$, which is zero by (3). This proves the first assertion without imposing semisimplicity on the wild subgroup.

Let $D_0$ denote the $\omega$ part of $D\otimes S_n$ and write $x_n:D_0\to S_n$ in the chosen basis. Choose $t\in D_0$ with $x_n(t)=1$. Then $f=x_n\wedge y$ with $y(u)=f(t,u)$, since the form kills two kernel arguments. Changing $t$ changes $y$ by a scalar times $x_n$. From covariance one obtains a unique $c_f(g)\in S_n$ satisfying
$$
     \alpha_n(g)^{-1}y(gu)-y(u)=c_f(g)x_n(u).
                                                                    \tag{4}
$$
This is independent of the choice of $y$ and additive as a function of $g$. Its kernel consists of forms represented by genuine equivariant $y$, modulo $S_nx_n$, proving (1). When $c_f\ne0$, the map $u\mapsto(y(u),x_n(u))$ on all of $D$ extends the two components by zero on other tame types and takes values equivariantly in
$$
 S_n^2,\qquad
      g\longmapsto\alpha_n(g)
           \begin{pmatrix}1&c_f(g)\\0&1\end{pmatrix}.
$$
Its tame character remains $\omega$. The same descent as for (3) applies; at the three old primes the original $\alpha$ is nontrivial on inertia and local invariants vanish. The descended class is locally zero at the old places and $p$, unramified elsewhere, and projects to $x_n$ by the uniqueness of descent. Thus the compact-support coefficient Bockstein in the direction $c_f$ kills $x_n$. This proves the stated necessary condition for a nonzero displacement.

At $n=1$ there are no nonzero homomorphisms $G_1\to S_1$. At general $n$, (1) gives $\ell_{\mathcal O}(\ker c)\le\ell_{\mathcal O} D_\alpha^*-n$. The class group description in [the first two higher Fitting ideals](../notes/2026-12-09-the-first-two-higher-class-group-fitting-ideals-on-the-division-fields-and-finiteness-of-the-whole-usual-primary-group.md) makes the right side bounded when $b=0$. If $b>0$ then $b\ge2$ by parity, and the $b-1$ Heisenberg central characters from that construction have $f=x_n\wedge y_{i,n}$ up to the common commutator sign. Those classes already have $c_f=0$ and give a copy of $S_n^{b-1}$ in the kernel. This proves the boundedness equivalence.

Finally normalize a primitive additive anticyclotomic character $\kappa^-$ of the principal-unit Galois group (zero on $\Delta$). On the bottom compact-support integral complex, the class $\kappa^-\cup x_c$ has nonzero rationalization. Indeed pairing with Mordell–Weil classes gives the geometric anticyclotomic height on the strict first entry by (S3) of [the supersingular mixed regulator](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md). That pairing is nondegenerate on the four-dimensional rational Mordell–Weil space, and $x$ is nonzero there. The compatibility with finite coefficients follows from the compact-support exact triangles; the local invariants vanish, ensuring unique compact-support lifts at the bottom and modulo $p^n$. If $c_f$ pulls back along $G_K\to G_n$ to $s\kappa^-\bmod p^n$, then $s(\kappa^-\cup x_c)$ reduces to zero modulo $p^n$. The image of the nonzero integral class in the free quotient of the finitely generated $H_c^2(K_\Sigma/K,T)$ has fixed finite divisibility. Therefore the additive order of $s\bmod p^n$ is bounded independently of $n$. This bounds the pure anticyclotomic displacement, while characters with $c_f=0$ satisfy a different condition. No bound for their orders at an unbounded set of study primes is known here.


## 补证：零字符位移部分的准确紧支撑 cup 方程

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-exact-compact-support-cup-equation-for-the-first-relative-class-group-characters-with-zero-displacement.md)。以下保留全部证明正文。

# The exact compact-support cup equation for the first relative class-group characters with zero displacement

Retain $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large inert $p$. Set $T=\mathcal O_{K_p}(\alpha)$, $S_n=\mathcal O_{K_p}/p^n$, $T_n=T/p^n$ and $Z_n=S_n(\alpha_n^2)$. Use the fields $V_n=K(E[p^n])$, $X_n$ cut out by the primitive strict Mordell–Weil class $x_n$, the groups $G_n$, $B$, and the $G_n$-module
$$
Y_n=\operatorname{Hom}_{G_n}(I_B\mathrm{Cl}(X_n)_p/
                       I_B^2\mathrm{Cl}(X_n)_p,Z_n)
$$
of [the weight-four decomposition](../notes/2026-12-09-the-weight-four-summand-and-the-character-deformation-in-the-first-relative-class-group-of-the-strict-mordell-weil-field.md). In that note $c:Y_n\to\operatorname{Hom}(G_n,S_n)$ is the displacement of the second row of the alternating commutator. Write $\Sigma=\{2,3,5,p,\infty\}$ in $K$, $M_n=H_c^1(\mathcal O_{K,\Sigma},T_n)$ with modified complex places, and $D=\mathrm{Cl}(V_n)_p$. Vanishing of local invariants and the strict class-field identification give $M_n=\operatorname{Hom}_{G_n}(D,T_n)$. Put
$$
 \partial_{x_n}(y)=x_n\cup y\ \in\
               H_c^2(\mathcal O_{K,\Sigma},Z_n)\simeq S_n .              \tag{1}
$$
Here the cup uses the compact-support lift in the second argument, equivalently the boundary of $0\to Z_n\to T_{x,n}\to T_n\to0$, where $T_{x,n}$ is obtained by tensoring $T_n$ with the extension of the trivial module by $T_n$ given by $x_n$. A change of sign for the boundary does not affect its kernel. The target in (1) follows by reduction from the integral Poitou–Tate calculation for the two adjoint summands: $H_c^2(Z)=\mathcal O_{K_p}$ and $H_c^3(Z)=0$ since its Tate dual has no invariant elements. See [the marked Heisenberg note](../notes/2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md).

For every $n$ one has the isomorphism and length formula
$$
 \ker(c)\simeq\ker(\partial_{x_n}:M_n\to S_n)/S_n x_n,\qquad
 \ell_{\mathcal O}(\ker c)=\ell_{\mathcal O}M_n-n-
                            \ell_{\mathcal O}\operatorname{im}\partial_{x_n}.
                                                                        \tag{2}
$$
In particular $0\le\ell_{\mathcal O}\operatorname{im}\partial_{x_n}\le n$. This identifies the last undetermined term in this specific class-group calculation with a single compact-support cup. The proof has two integral descent steps.

## The whole required tame part of the base class group vanishes

Write $\omega=\alpha|_\Delta$ for the Teichmüller character of $\Delta=\mu_{p^2-1}\subset G_n$. The entire $\omega^2$-part of $\mathcal O\otimes_{\mathbf Z_p}D$ is zero. In fact a nonzero such part would have a nonzero quotient modulo $p$ and the augmentation ideal of the wild $p$-group $G_n/\Delta$, by Nakayama for its finite local residue group ring. This gives a $G_n$-equivariant map from $D$ to $S_1(\alpha_1^2)$. The same descent as in the marked Heisenberg note works with this mod-$p$ target over $V_n$ for arbitrary $n$: central tame scalars give global inflation–restriction, an unramified value at $p$ over $V_n$ is killed by inertia, and the old inertia has order prime to $p$. The resulting class is in the residual adjoint square Selmer group, which is zero for every sufficiently large $p$ by Diamond–Flach–Guo for both integral adjoint factors as in that note. There is no comparison of two different levels via a possibly noninjective norm. The identical argument, using the central twist of $\eta(3z)^8$ in the preceding note and Kato's integral Theorem 14.2(2), also kills the entire tame type $\omega^{2-p}$.

In particular both $\operatorname{Hom}_{\mathbf Z_p}(D,Z_n)$ and $\operatorname{Ext}^1_{\mathbf Z_p}(D,Z_n)$ have zero $\Delta$-invariants. To see the assertion for Ext, extend scalars to $\mathcal O$, which is finite étale, decompose into the tame idempotents and compute Ext in each summand. No assumption of wild semisimplicity is involved.

## From an alternating commutator to a strictly unramified lift

Write $U=\operatorname{Gal}(V_n^{\rm ur,p}/V_n)$ for the maximal everywhere unramified pro-$p$ group and $\widehat U=\operatorname{Gal}(V_n^{\rm ur,p}/K)$. Let $\gamma_j U$ be its closed lower central series. From the commutator construction in the preceding note, any $f\in\ker c$ yields $y\in M_n/S_nx_n$ and a $G_n$-equivariant character $\lambda:\gamma_2 U/\gamma_3 U\to Z_n$ whose value on $[a,b]$ is
$$
                        x_n(a)y(b)-x_n(b)y(a).                         \tag{3}
$$
Indeed the character on the $\omega^2$ piece of $IA/I^2A$ inflates to the corresponding piece of $\gamma_2U/\gamma_3U$, and is extended by zero on the other tame types. All classes on $D$ on the right are evaluated on the image of $a,b$. Conversely the form determines $f$ and determines $y$ modulo $S_nx_n$, since $x_n$ is surjective.

The finite abelian group $D=U^{\mathrm{ab}}$ acts trivially on $Z_n$ over $V_n$. For a trivial coefficient the central-extension exact sequence reads
$$
 0\longrightarrow \operatorname{Ext}^1_{\mathbf Z_p}(D,Z_n)
 \longrightarrow H^2(D,Z_n)
 \longrightarrow\operatorname{Hom}_{\mathbf Z_p}(\bigwedge\nolimits^2D,Z_n)
 \longrightarrow0 .
$$
The last map records the commutator. The transgression of $\lambda$ for $U\to D$ and $x_n\cup y$ have the same image there, after the common transgression sign in (3). Their difference is $\Delta$-invariant and its Ext group has zero invariant part. These classes agree up to that sign, so inflation of $x_n\cup y$ to $H^2(U,Z_n)$ is zero.

Both adjacent characters lift uniquely to $H^1(\widehat U,T_n)$ by their equivariance and the central tame action. The restriction $H^2(\widehat U,Z_n)\to H^2(U,Z_n)$ is injective: in Hochschild–Serre the possible kernel pieces are subquotients of $H^2(G_n,Z_n)$ and $H^1(G_n,\operatorname{Hom}(D,Z_n))$. The first is zero by the nontrivial tame character of $Z_n$, the second by $\operatorname{Hom}(D,Z_n)^\Delta=0$ and $|\Delta|$ prime to $p$. Thus a global lift of $y$ to $H^1(\widehat U,T_{x,n})$ exists.

It remains to verify the strict local condition for this lift. At the places above $p,2,3,5$, both adjacent entries are zero locally, and the restriction of $T_{x,n}$ splits after a local change of section. Its remaining class is a $Z_n$-valued class unramified over $V_n$, since the constructed extension factors through $\widehat U$. The inertia action of $\alpha_n^2$ is nontrivial of order prime to $p$ on a subgroup at each of these places: use Lubin–Tate at $p$ and the nontrivial cubic inertia at each old place. The unramified value over $V_n$ therefore vanishes, since inertia acts trivially on the residue quotient. Its descent is locally zero by the same scalar argument in the abelian local decomposition group of $V_n/K$. Away from $\Sigma$ the lift is unramified. It is consequently a compact-support lift over $K$, proving $\partial_{x_n}(y)=0$.

Conversely, if $\partial_{x_n}(y)=0$, choose a strict lift to $T_{x,n}$. Its triangular representation over $V_n$ is everywhere unramified and has adjacent entries $x_n,y$. Its central commutator is (3); the subgroup fixing $X_n$ is abelian in this representation and its commutator with $U$ is central. Hence (3) gives an element of $Y_n$ with zero displacement. It is independent of the chosen lift, being determined by the two adjacent entries. Replacing $y$ by $y+s x_n$ has no effect. Finally $\partial_{x_n}(x_n)=0$ by the square cochain $x_n^2/2$ with its strict local splittings. These two constructions are inverse, proving (2).

By compact-support duality the last term of (2) can also be read by pairing (1) with a generator of the relaxed adjoint-dual group for $\bar\alpha/\alpha$. Its size can change the length by at most one copy of $S_n$. If the strict lattice has rank $1+b$ with $b\ge2$, the kernel of a single row already contains at least $b-1$ independent directions modulo the known line after passing to the fraction field. An independent bound on these classes at an unbounded set of study primes is still required.
