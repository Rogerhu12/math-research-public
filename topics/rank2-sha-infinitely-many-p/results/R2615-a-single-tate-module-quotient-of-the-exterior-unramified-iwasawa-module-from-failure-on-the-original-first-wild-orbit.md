# R2615 — A single Tate-module quotient of the exterior unramified Iwasawa module from failure on the original first wild orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-tate-module-quotient-of-the-exterior-unramified-iwasawa-module-from-failure-on-the-original-first-wild-orbit.md)。以下保留全部证明正文。

# A single Tate-module quotient of the exterior unramified Iwasawa module from failure on the original first wild orbit

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $D/K$ be the first ring class anticyclotomic layer at a sufficiently large split prime $p$, with $C=\operatorname{Gal}(D/K)$ of order $p$. Fix a split exterior prime $7\le\ell<p$, let $\lambda\mid\ell$, and write
$$
 T=T_\lambda A,\quad \rho:G_K\longrightarrow\mathbf Z_\ell^\times,\quad
 M_j=K(A[\lambda^j]),\quad B_j=DM_j,\quad B_\infty=\bigcup_j B_j.
$$
Take the same set $S$ of rational residue characteristics $2,3,5,\ell,p$ as in the [unramified class group test](../notes/2026-12-12-first-wild-vanishing-forces-every-nontrivial-angular-character-in-a-fixed-exterior-unramified-class-group.md). The notation $\operatorname{Cl}_S$ kills the classes of all primes above this set. Put $I=\ker(\mathbf Z_\ell[C]\to\mathbf Z_\ell)$.

If the genuine tame-trivial central orbit of order $p$ vanishes, the maximal abelian pro-$\ell$ extension of $B_\infty$ unramified everywhere and split at $S$ contains a single Galois extension with group
$$
                       T\otimes_{\mathbf Z_\ell}I .                  \tag{1}
$$
The conjugation action of $\operatorname{Gal}(B_\infty/K)=\operatorname{Gal}(M_\infty/K)\times C$ on this quotient is $\rho$ on $T$ and the regular augmentation action on $I$. It descends in every degree: for each $j\ge1$ there is a surjection
$$
       \operatorname{Cl}_S(B_j)/\ell^j
         \ \twoheadrightarrow\
              A[\lambda^j]\otimes_{\mathbf Z_\ell} I,                 \tag{2}
$$
equivariant for $\operatorname{Gal}(B_j/K)$. These arise from the reductions of one lattice of global classes.

In particular put $\Gamma=\operatorname{Gal}(B_\infty/B_1)$ and take a topological generator $\gamma$. In the usual one-variable unramified Iwasawa module over $B_\infty/B_1$, the characteristic ideal is divisible by
$$
                       (\gamma-\rho(\gamma))^{p-1}.                   \tag{3}
$$
The same divisor occurs for the quotient imposing splitting at $S$. Its Iwasawa $\lambda$-invariant is at least $p-1$, independently of its $\mu$-invariant. At the single primitive angular characters over unramified coefficient rings there is one specified linear factor each; (3) concerns a geometric eigenspace of dimension at least $p-1$ at the same eigenvalue. For example a smaller multiplicity for a single fixed $\ell$ implies nonvanishing at this original first wild layer.

## An integral kernel independent of the depth

Let $\mathcal S$ be the inverse limit of the usual isogeny Selmer groups on $A[\lambda^j]$ over $D$ under multiplication by a generator of $\lambda$. This is the compact Selmer lattice in $H^1(D,T)$, and its rationalization is the central Bloch–Kato Selmer space of this CM line. It has no $\ell$-torsion: $A(D)[\lambda]=0$ because at the connected ordinary place the residual inertia acts nontrivially even after the unramified local extension to $D$. The coefficient sequences also show that $\mathcal S$ is saturated in $H^1(D,T)$ locally at classes with rational finite local conditions. More explicitly, at each finite place $w$ the integral Kummer image is the completed $\lambda$-component of $A(D_w)$ and its quotient in $H^1(D_w,T)$ injects into the Tate module of $H^1(D_w,A)$, which is torsion-free. Intersecting the inverse images of these saturated images gives the asserted saturation.

Use the projector $e=1-p^{-1}\sum_{g\in C}g$. On $e\mathcal S$ kill the full localization at the places over $\lambda$, calling the resulting lattice $\mathcal L$. The local target has no $\ell$-torsion there. Over $\mathbf Q_\ell$, its representation is exactly one copy of the regular representation, by the formal logarithm, local additive normal basis, and induction. The [original first-layer corank gap](../notes/2026-12-12-integral-mordell-weil-stabilization-at-the-first-ordinary-anticyclotomic-layer-and-a-gap-for-every-exterior-selmer-corank.md) gives at least two copies of each nontrivial character in the global single-line rational Selmer, by Shapiro applied to the CM induction. Thus $\mathcal L$ has at least one copy of each. The algebra $e\mathbf Z_\ell[C]$ is a product of unramified discrete valuation rings since $\ell\ne p$. Choosing one primitive basis vector in each component gives a submodule $V\simeq I$ that is a direct summand of $\mathcal L$. By saturation of the Selmer lattice and of this localization kernel, $V$ is saturated in $H^1(D,T)$. In particular $V/\ell\hookrightarrow H^1(D,A[\lambda])$.

Every class of $V$ vanishes locally above $\lambda$ by construction. Above $\bar\lambda$ the $\lambda$-isogeny has invertible derivative, and the absence of residual torsion follows from rational three-torsion, Hasse, and $p>\ell$, exactly as in the unramified class group test. At the old bad primes the completed local $\lambda$-component is zero, since the original completions are unchanged and the additive component groups have order at most four. At primes above $p$ the $\lambda$-completed point group is a quotient or summand of the finite reduction group, on which $C$ acts trivially. Applying $e$ therefore kills this localization integrally. At all other finite places the local finite classes are unramified, also at finite coefficient depth. Indeed good reduction away from $\ell$ identifies the finite Kummer quotient with the unramified subgroup, by étaleness of the isogeny and Lang's theorem over the residue field.

## One evaluation for the whole division tower

The extensions $D,M_\infty$ are linearly disjoint over $K$ by total ramification of the former at $p$ and good reduction for the latter there. Restriction
$$
 H^1(D,A[\lambda])\longrightarrow H^1(B_\infty,A[\lambda])
$$
is injective. In fact the inflation kernel is cohomology of the abelian group $\operatorname{Gal}(M_\infty/K)$ on a line where a central scalar acts by a residue different from one. Such a scalar exists already in inertia at $\lambda$. The central-scalar identity in continuous group cohomology makes the kernel zero. Inertia on $T$ itself surjects onto $\mathbf Z_\ell^\times$ by the cyclotomic description of the good ordinary formal character up to an unramified twist. In particular $\Gamma$ is a copy of $\mathbf Z_\ell$ and $\rho(\gamma)-1$ has valuation one.

On $G_{B_\infty}$ the coefficient line $T$ is trivial. Evaluation of classes is independent of cocycle representatives there, and defines a continuous equivariant homomorphism
$$
           G_{B_\infty}\longrightarrow \operatorname{Hom}_{\mathbf Z_\ell}(V,T).
                                                                    \tag{4}
$$
Its image is compact, hence a closed $\mathbf Z_\ell$-submodule. The residual evaluations are linearly independent: a linear functional annihilating their image would be a nonzero member of $V/\ell$ whose class is zero upon restriction, contrary to saturation and the injectivity just proved. The image of (4) is therefore surjective modulo $\ell$, and hence surjective integrally by Nakayama. Under $C$, $I^\vee\simeq I$ using the regular permutation pairing and the orthogonal direct summand complementary to constants. Under the other Galois factor the action on the target is precisely $\rho$ because the classes are defined over $D$. This proves the module assertion in (1).

For finite $j$ evaluate the same classes modulo $\ell^j$ on $G_{B_j}$. The coefficient module $T/\ell^j=A[\lambda^j]$ is trivial there, and the homomorphism restricts to (4) modulo $\ell^j$ on $G_{B_\infty}$. It is surjective. The local conditions above give an unramified extension split at $S$, at each $j$: a locally trivial class remains zero after restriction, and an unramified cocycle on trivial coefficients vanishes on inertia. This proves (2) by ordinary class field theory. Reducing (4) at each $j$ shows in addition that the finite elementary steps inside $B_\infty$ are the base extensions of those finite-depth fields; in particular (1) has the claimed local properties.

Finally these compatible finite extensions give a quotient of the ordinary norm-limit unramified class module $X=\varprojlim_j\operatorname{Cl}(B_j)[\ell^\infty]$. To see compatibility at a place outside $S$ use restriction of unramified Frobenius, which multiplies the value by the residue degree and thus agrees with ideal norm. The natural reduction on the target is modulo $\ell^j$. Compactness and surjectivity of every finite projection yield a surjection $X\to\operatorname{Hom}(V,T)$, factoring through the corresponding $S$-split norm limit. The unramified module of a $\mathbf Z_\ell$-extension is a finitely generated torsion Iwasawa module. On its displayed quotient $\gamma$ acts by $\rho(\gamma)$ on a free $\mathbf Z_\ell$-module of rank $p-1$. Its characteristic ideal is precisely the right-hand ideal of (3); divisibility for each ambient module follows by multiplicativity. This conclusion concerns a tower in the fixed exterior prime $\ell$, as the conductor and the angular characters in the original first-layer question vary with $p$.
