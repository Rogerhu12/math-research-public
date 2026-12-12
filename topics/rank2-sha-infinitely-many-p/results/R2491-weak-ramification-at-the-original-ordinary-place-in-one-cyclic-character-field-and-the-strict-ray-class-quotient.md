# R2491 — Weak ramification at the original ordinary place in one cyclic character field and the strict ray class quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-weak-ramification-at-the-original-ordinary-place-in-one-cyclic-character-field-and-the-strict-ray-class-quotient.md)。以下保留全部证明正文。

# Weak ramification at the original ordinary place in one cyclic character field and the strict ray class quotient

Let $A:y^2=x^3+225$, $E_1:y^2=x^3+1$, $K=\mathbf Q(\sqrt{-3})$. Keep the fixed cyclotomic fine-component field $K_0$, the larger old field $F$, the original strong split study prime $r=\alpha\rho$, the tame orbit field $F_1/F$ and the undivided exponent-one angular point $U_1$. All the fixed fields split at $r$. Write $m$ for its maximal global $\alpha$-division depth and $Z_1=\alpha^{-m}U_1$. At a place $v$ on the $\alpha$ side write $k_v$ for the local depth of $U_1$ over the tame field; where $v$ is a place of $K_0$ use any lift to $F$, as justified below. Set $e=r-1$.

Write $\Psi_{\alpha},\Psi_{\rho}$ for the characters of $E_1$, $\vartheta=\Psi_\alpha/\Psi_\rho$, $\eta$ for the positive Teichmüller lift of its reduction, and $\langle\vartheta\rangle=\vartheta/\eta$. The single integral Tate coefficient needed here is
$$
                   W=T_\rho A\otimes\langle\vartheta\rangle .
$$
Let $C_j=K_0(W/r^j)$ be the field of its character modulo $r^j$. There is a primitive integral angular class $z\in H^1(K_0,W)$ whose restriction gives exactly the Kummer class of $Z_1$ over $F_1$ in the chosen Tate identifications. For every $j\ge1$ its reduction cuts out a cyclic extension of order $r^j$ over $C_j$. Its behavior is as follows.

* It is unramified outside the places over $\alpha$ and completely split over every place above $\rho$.
* At a place above $v\mid\alpha$ the entire decomposition group is inertia, of order $r^{\max(0,j+m-k_v)}$, with order one for infinite depth.
* In particular the primitive class gives a cyclic quotient of order $r^j$ of the ideal class group of $C_j$ modulo the classes of the primes over $r$ if all $k_v\ge j+m$. The Galois action on this quotient is the actual character of $W/r^j$.

One has $[C_j:K_0]=(r-1)r^{j-1}$. Its degree-$r-1$ layer is the one-sided field $K_0(A[\rho])$, while the $r$-power layers are from the opposite $\alpha$ Tate character. At $j=1$ its root discriminant is $O_{K_0}(\sqrt r)$.

**The original undivided test at $j=2$.** Let $M/C_2$ be the cyclic extension from $\alpha^m z\bmod r^2$. At the original place $v_*$,
$$
 \lambda_r=2\quad\Longleftrightarrow\quad
 M/C_2\text{ is locally ramified, with degree $r$ and unique break one}.
                                                                    \tag{1}
$$
When $\lambda_r>2$ the marked place splits completely. Thus the ramified case is weakly ramified, and its conductor exponent is two. If $n_0,n_1$ count the places of $K_0$ above $\alpha$ with local depths zero and one, then
$$
 \log\frac{\operatorname{rd}(M)}{\operatorname{rd}(C_2)}
 =\frac{\log r}{[K_0:\mathbf Q]}
 \left[\left(1+\frac1r-\frac{2}{r^3}\right)n_0+
                \left(\frac2r-\frac{2}{r^2}\right)n_1\right].       \tag{2}
$$
All assertions concern sufficiently large strong split primes.

## Integral descent and the splitting field of the coefficients

At the unshifted finite tame point of [the companion Iwasawa class](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md) the actual point is $\rho^{-1}\sigma_{\rho^2}U_1$, since the lower layer is killed by the primitive tame projector. This is a specified unit multiple of $U_1$. The [old-character descent](../notes/2026-12-11-descent-of-the-full-marked-ordinary-towers-to-the-coefficient-225-and-coefficient-5625-tate-lines-over-a-fixed-cyclotomic-field.md) applies to this finite layer. Indeed its centered coefficient is $T_\rho A\otimes(1+X)^{-\ell(\vartheta)}$, with $1+X=(1+T)/(1+T_+)$ and $(1+T_+)^{\ell(\vartheta)}=\langle\vartheta\rangle$. At $T=0$ this gives exactly $W$. Divide out the common stabilizing unit. Over $F_1$ the old sextic isomorphism and the triviality of $\eta$ identify $W$ with $T_\alpha E_1$. Fix these compatible coefficient coordinates throughout.

The degree $[F_1:K_0]$ is prime to $r$. Restriction identifies integral cohomology with the invariants at this extension by restriction and normalized transfer. The point $U_1$ admits its maximal division in the completed point group of $F_1$; this agrees with the abelian saturation by [the original integral Kummer rows](../notes/2026-12-12-simultaneous-integral-kummer-control-of-the-exact-angular-rows-with-one-digit-separation-from-the-old-points.md). Division preserves the descended character. Indeed $E_1[\alpha]$ has no $F_1$ invariants, since at an $\alpha$ place its residual character on the tame field equals the nontrivial unramified $\bar\Psi_\rho$. Hence $H^1(F_1,T_\alpha E_1)$ has no $\alpha$-torsion, by the coefficient exact sequence. The divided Kummer class is invariant for the indicated $W$ action because its $\alpha^m$ multiple is invariant. It therefore gives $z$. The primitive Kummer homomorphism on $G_{F^{\rm ab}}$ is surjective, so its reduction is surjective over $C_j$ at every level: $C_jF/F$ is abelian and hence $C_j\subset F^{\rm ab}$. Conjugation acts on the translations by the character of $W/r^j$, directly from the cocycle law.

On inertia at an $\alpha$ place the character $W$ is the principal-unit part of the cyclotomic character; at $\rho$ it is the tame Teichmüller part of that character. Indeed the two CM curves are identified locally at the split old places, and $W$ restricts there as $\Psi_\alpha\eta^{-1}$. Each of these inertia images is full in its stated factor. This proves the degree and shows that $C_1=K_0(A[\rho])$, ramified at $\rho$ with index $e$ and unramified at $\alpha$. Outside the study primes the inertia is bounded by fixed old finite characters, killed in a fixed extension; at level one the possible contribution to the root discriminant is bounded accordingly. This gives $\operatorname{rd}(C_1)\ll_{K_0}\sqrt r$. More generally at $\alpha$ the local conductor exponents of the exact order-$r^i$ characters of the principal inertia factor are $i+1$ for $1\le i<j$, and at $\rho$ all nontrivial inertia characters have conductor one.

## Local Kummer order and splitting

On restriction to $C_jF_1$, the integral class is the original connected-point Kummer class on its trivialized finite coefficients. At $v\mid\alpha$ its local division depth is $k_v-m$, because the logarithm identifies the connected point group with the entire maximal ideal of the tame field $L=(F_1)_v$. No local class can contribute more than order $r^{\max(0,j+m-k_v)}$ there. Equality already holds on the closed commutator of $G_L$: restriction modulo $r$ of a primitive Kummer class is injectively detected there by the nontrivial residual coefficient scalar, and the integral image of that class is therefore the whole Tate line. See [the local commutator calculation](../notes/2026-12-12-an-inert-frobenius-test-for-the-original-ordinary-degree-two-using-the-local-commutator.md). This subgroup lies in inertia and fixes the abelian extension $C_jF_1/F_1$. At $\rho$ the connected-at-$\alpha$ point completion is the étale one and is zero. Away from $r$ good reduction over $F$ gives unramifiedness of all these point classes.

Passing from $C_jF_1$ down to $C_j$ keeps the entire local translation image and the inertia image: the base change has degree prime to $r$, so the corresponding global, local and inertia subgroup indices are prime to $r$. In particular the depths agree at all lifts of a given $K_0$ place, as they can be recovered from these orders as $j$ varies. This proves the local assertions and, by the unramified Artin map, the class-group assertion.

## Reduction of the upper breaks

At a place over $\alpha$ put $C=(C_2)_w$. Its ramification index over $\mathbf Q_r$ is $r$, with no tame factor. Consequently $CL/C$ is totally tamely ramified of degree $e$. Over $L$ the coefficient character is $\Psi_\alpha$, so $CL=L(E_1[\alpha^2])$. The local field obtained by adjoining the full second torsion to $L$ differs from $CL$ only by an unramified extension, since the $\rho$ torsion is étale. Thus the known upper breaks of the local division extension over the full torsion base apply over $CL$ as well. In fact local translation groups already have the full order there by the commutator argument, and unramified base change preserves these breaks.

A tame base change of degree $e$ scales the positive upper indices by $e$, by Herbrand's theorem; the extension being measured has $r$-power degree prime to $e$. For the **undivided** class the [two-level discriminant calculation](../notes/2026-12-12-the-exact-root-discriminant-of-the-second-division-field-of-the-undivided-original-ordinary-angular-point.md) over the full torsion base therefore gives
$$
 \begin{array}{c|c|c}
 k_v&\text{local degree over $C$}&\text{upper breaks}\\ \hline
 0&r^2&1,\ r+1\\
 1&r&1\\
 \ge2&1&\varnothing .
 \end{array}
$$
The exact original Abel test has $k_{v_*}=1$ or $k_{v_*}\ge2$ in the two cases of (1). Dividing the local discriminant exponents by their ramification degrees and then by $r$, the absolute ramification index of $C$, gives $(r-1)(r^2+2r+2)/r^3$ at depth zero and $2(r-1)/r^2$ at depth one. Summing over the places of $K_0$ proves (2).

## The old rational rows and the strict ray-class character

Write $S=\operatorname{Sel}_r(A/\mathbf Q)$ and $S^0=\ker(S\to H^1(\mathbf Q_r,A[r]))$. The possible single graph relation in the [joint inert prescription](../notes/2026-12-12-inert-auxiliaries-prescribe-the-original-ordinary-angular-row-and-detect-the-complete-cubic-derivatives.md) has the more precise form $x_1=y(t_*)$ with a unique nonzero $t_*\in S^0$, in compatible line coordinates. In particular the rank-one companion coordinate never occurs.

To see this, use the restrictions to $G_{F^{\rm ab}}$ of the descended $z\bmod r$ and of the old rational $\rho$ projections. The former transforms on conjugating the input by $G_{K_0}$ with the character of $A[\rho]$. The $A$ rows have the same character while the $2025$ companion row has a distinct character: the quotient is a nontrivial cubic twist, still nontrivial on $K_0$ since the cyclotomic field is abelian over $\mathbf Q$ and cannot contain a cube root of three. The old rows are linearly independent on this subgroup by the joint prescription. Thus a graph there can only involve $A$ and determines $t_*$ uniquely. Conversely equality of these restricted functions is equality of the corresponding global $K_0$ cohomology classes. Restriction across $F_1/K_0$ is injective, and on $G_{F_1}$ restriction to $G_{F^{\rm ab}}$ is injective on these residual coefficients by the central scalar on the intervening abelian quotient. At each place above $\rho$ the normalized new class is locally zero, so the connected projection of $t_*$ is locally zero. Its other projection is étale and finite, hence zero by nonanomalousness. This proves strictness of the entire rational class.

If any $k_v=m$, the graph is impossible: at that near place the new class is ramified already at level one while every old rational $\rho$ projection is étale and finite there, hence zero. In particular the fixed tangent criterion $n_0>0$ of [the quadratic-point calculation](../notes/2026-12-12-a-quadratic-point-of-logarithmic-height-isolates-the-original-ordinary-place-in-the-global-root-discriminant.md) forces $m=0$ and full independent joint readings for all sufficiently large strong primes. If instead every $k_v\ge m+1$, then $z\bmod r$ and every class from $S^0$ give equivariant homomorphisms from
$$
             (\operatorname{Cl}(C_1)/\langle w:w\mid r\rangle)/r
                              \longrightarrow A[\rho] .
$$
The old classes inject independently: projecting to one CM line over $K$, and using conjugation to recover the other one on rational classes, gives injectivity; all extensions through $C_1/K_0$ have prime-to-$r$ degree. At fixed bad primes the old classes are unramified after the prime-to-$r$ extension giving good reduction, hence also on the torsion field. When the graph is absent the new homomorphism is independent from the old ones. Thus this character space of the strict class group has dimension at least $\dim S^0+1$ in that case. These statements specify the extra class-group and ramification inputs that would be needed across the varying study primes.
