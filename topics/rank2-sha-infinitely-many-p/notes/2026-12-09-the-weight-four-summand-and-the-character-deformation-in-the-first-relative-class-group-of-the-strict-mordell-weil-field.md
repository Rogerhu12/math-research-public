# The weight-four summand and the character deformation in the first relative class group of the strict Mordell–Weil field

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large inert prime. Write $\mathcal O=\mathcal O_{K_p}$, $S_n=\mathcal O/p^n$, $T=T_pE=\mathcal O(\alpha)$ and $\alpha\bar\alpha=\chi_{\rm cyc}$. Put $V_n=K(E[p^n])$ and $G_n=S_n^\times$. Use the primitive strict Mordell–Weil class $x$, its field $X_n/V_n$, the group $B=\operatorname{Gal}(X_n/V_n)=S_n(\alpha_n)$ and its augmentation ideal $I$ from [the marked Heisenberg construction](2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md). Set $D=\mathrm{Cl}(V_n)_p$, $A=\mathrm{Cl}(X_n)_p$, and put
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

At $n=1$ there are no nonzero homomorphisms $G_1\to S_1$. At general $n$, (1) gives $\ell_{\mathcal O}(\ker c)\le\ell_{\mathcal O} D_\alpha^*-n$. The class group description in [the first two higher Fitting ideals](2026-12-09-the-first-two-higher-class-group-fitting-ideals-on-the-division-fields-and-finiteness-of-the-whole-usual-primary-group.md) makes the right side bounded when $b=0$. If $b>0$ then $b\ge2$ by parity, and the $b-1$ Heisenberg central characters from that construction have $f=x_n\wedge y_{i,n}$ up to the common commutator sign. Those classes already have $c_f=0$ and give a copy of $S_n^{b-1}$ in the kernel. This proves the boundedness equivalence.

Finally normalize a primitive additive anticyclotomic character $\kappa^-$ of the principal-unit Galois group (zero on $\Delta$). On the bottom compact-support integral complex, the class $\kappa^-\cup x_c$ has nonzero rationalization. Indeed pairing with Mordell–Weil classes gives the geometric anticyclotomic height on the strict first entry by (S3) of [the supersingular mixed regulator](2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md). That pairing is nondegenerate on the four-dimensional rational Mordell–Weil space, and $x$ is nonzero there. The compatibility with finite coefficients follows from the compact-support exact triangles; the local invariants vanish, ensuring unique compact-support lifts at the bottom and modulo $p^n$. If $c_f$ pulls back along $G_K\to G_n$ to $s\kappa^-\bmod p^n$, then $s(\kappa^-\cup x_c)$ reduces to zero modulo $p^n$. The image of the nonzero integral class in the free quotient of the finitely generated $H_c^2(K_\Sigma/K,T)$ has fixed finite divisibility. Therefore the additive order of $s\bmod p^n$ is bounded independently of $n$. This bounds the pure anticyclotomic displacement, while characters with $c_f=0$ satisfy a different condition. No bound for their orders at an unbounded set of study primes is known here.
