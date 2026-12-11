# R2160 — Bounded exponent and nilpotence class for the rational norm obstruction at the critical three-generator boundary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-bounded-exponent-and-nilpotence-class-for-the-rational-norm-obstruction-at-the-critical-three-generator-boundary.md)。以下保留全部证明正文。

# Bounded exponent and nilpotence class for the rational norm obstruction at the critical three-generator boundary

Let $K=\mathbf Q(\sqrt{-3})$ and write $m=p-1$ for a sufficiently large split good prime. There are two cases.

* For $E:y^2=x^3+225$ put $B=K$. Assume $\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]>0$.
* For $E:y^2=x^3+65$ put $B=K(\sqrt5)$. Assume that the usual rational primary coranks for $E$ and its quadratic twist $E^{(5)}:y^2=x^3+8125$ are both positive.

Choose either of the two ordinary CM division lines, set $F_1=B(E[\pi])$, take the complex conjugate $F_2$, and put $F=F_1F_2$. In the first case the elementary estimates below give
$$
 b_m=\frac{2^{m+1}}m+O(m2^{m/2}).
$$
In the second put $\lambda=(7+\sqrt{17})/2$ and take
$$
 b_m=\frac{\lambda^m}{2m}+O(m\lambda^{m/2}).
$$
More precisely $b_m$ may in both cases be taken to be the integer dimension of the indicated positive-sign component of the explicit graded Lie algebra constructed below. The error terms describe these dimensions.

**Theorem.** There is a finite Galois extension $L/\mathbf Q$ containing $F$, everywhere unramified over $F$, such that $H=\operatorname{Gal}(L/F)$ has exponent $p$ and nilpotence class at most $p-2$. Let $\Gamma$ be a complement to $H$ in $J=\operatorname{Gal}(L/\mathbf Q)$ and set $T=L^\Gamma$. The ordinary rational Hasse norm obstruction satisfies
$$
 \dim_{\mathbf F_p}\big(\mathcal K(T/\mathbf Q)/p\big)
 =\dim H^2(J,\mathbf F_p)\ \ge\ b_m.
$$
The degree of $T$ is a power of $p$. All local units are norms from $T$. In the two-curve case both old quadratic signs already have the indicated lower bound in the top layer of the first division tower. The positive sign descends to the ordinary rational norm obstruction. These assertions apply to every sufficiently large ordinary prime satisfying the respective corank hypotheses. No selection of a density-one set is required for them.

The proof gives a weighted central layer of multiplicity at least $b_m$ inside an actual unramified exponent-$p$ extension of class at most $p-1$. It transgresses injectively on passing to the stated class bound $p-2$. The theorem furnishes necessary consequences of a positive usual corank and does not prove finiteness of a primary.

## The arithmetic input and actual equivariant presentations

Use $k=\mathbf F_p$, $\Delta=\operatorname{Gal}(F_1/B)=\mathbf F_p^\times$, and let $\psi$ denote the chosen faithful line character. In the first case put $A=\Delta$. In the second put $A=\operatorname{Gal}(F_1/K)=\Delta\times\langle\tau\rangle$, where $\tau$ acts on $B/K$ by its nontrivial automorphism and fixes $K(E[\pi])$. The disjointness fixing this convention follows from total ramification at the chosen prime in $K(E[\pi])/K$. Let $G$ be the maximal everywhere unramified pro-$p$ group of $F_1$, with $A$ acting by a choice of prime-to-$p$ complement over $K$. Write $d_{i,e}$ and $r_{i,e}$ for the multiplicities of $(\psi^i,e)$ in the Frattini space and in the dual degree-two cohomology of $G$, respectively. The index $e$ denotes a sign in the second case and is omitted in the first.

In the single-curve case [R2139](../notes/2026-12-11-an-infinite-hilbert-class-field-tower-over-either-single-ordinary-division-field.md) gives $d_1\ge3$. In the two-curve case each old sign of $d_{1,e}$ has multiplicity at least three. Indeed restriction to $B$ of the strict rational-CM subspace of the original curve gives the positive part. Twisting identifies the corresponding subspace of its quadratic twist with the negative part. In each case the two rational point directions and positive even usual excess give Selmer dimension at least four on the chosen CM line over $K$, and one local tangent condition costs at most one. The saturated-lattice argument of [R2151](../notes/2026-12-11-two-rank-two-quadratic-twists-and-a-rational-norm-obstruction-independent-of-the-full-cyclotomic-pro-p-tower.md) gives independent residual unramified directions of the matching sign.

For both cases the virtual-unit relation bound refined to the full operator group reads
$$
 d_{0,e}=0,\qquad
 r_{i,e}\le d_{i,e}+1-\mathbf 1_{(i,e)=(0,+)}.
$$
For the first equality use extension after norm down to the fixed field $B$, whose class number is prime to sufficiently large $p$. For the estimate use the natural Shafarevich–Koch surjection from the virtual units onto the dual relation module of the everywhere-unramified group. Its two constituents are the ordinary units modulo $p$ and the class group $p$-torsion. The complex places of $F_1$ form one free transitive $A$-set over $K$, and $F_1$ does not contain $\mu_p$ by ramification at the other prime over $p$. The free-unit character is consequently the regular character minus the trivial character. Lifted idempotents identify the multiplicities in $p$-torsion and in the Frattini quotient of the class group.

Choose lifts $x_j$ of a character basis of $G/\Phi(G)$ that satisfy the integral eigen-identities $\sigma(x_j)=x_j^{\widetilde\chi_j(\sigma)}$, with $\widetilde\chi_j$ the Teichmüller lift. This follows by averaging on successive central elementary lifting fibers as proved in [R2156](../notes/2026-12-11-pruning-single-division-characters-and-disjointness-at-every-proper-residual-index.md). Take a free pro-$p$ group $P$ on these letters. The same power formulas on its free generators define an $A$-action and $P\to G$ is equivariant. If $R$ is its kernel, the finite module $R/\overline{R^p[R,P]}$ is the dual relation module by the minimal presentation. Apply the same lifting argument to $R$ and this quotient. Lifts of its basis normally generate $R$ in $P$: any nonzero remaining pro-$p$ normal subgroup has a nonzero elementary abelian coinvariant quotient, as seen in a finite $p$-quotient detecting it. We have thus obtained actual group relators of exactly the characters and multiplicities used in the bound.

Retain just three first-character letters in the single-curve case and just three of each old sign in the two-curve case, killing all other first-character letters. Retain the $d_{i,e}$ letters at each higher weight $2\le i<m$. Each such letter has weight $i$ and sign $e$. There is no letter of weight $m$. These choices are $A$-stable by the actual power-eigen identities.

## A finite weighted Lazard quotient

Take the free ordinary graded Lie algebra over $k$ on the retained weighted letters and quotient by weights $>m$. This finite nilpotent Lie algebra has ordinary nilpotence class at most $m=p-1<p$. The Baker–Campbell–Hausdorff law defines its finite group of exponent $p$; every denominator needed through class $m$ is invertible in $k$. Map the retained free group generators to the exponentials of their Lie letters and the discarded ones to the identity. This map is onto by the Lazard correspondence, since the letters generate the Lie algebra. On the target $A$ multiplies the Lie letters by their residual characters, giving precisely the integral power action on their group exponentials.

Take logarithms of the images of the original group relators. Each logarithm is an eigenvector for its full character, because the logarithm of a group power by a $p$-adic integer is its reduct modulo $p$ times the logarithm. In weights $1,\ldots,m$ each $\Delta$-character occurs in just its own weight, with the trivial character at $m$. Therefore each nonzero log relator is homogeneous in weight and has the original sign. All weight-one relators vanish: the original minimal group relators lie in $\Phi(P)$, and their images have zero linear part in the exponent-$p$ Lie algebra. For $2\le i<m$ there are at most $1+d_{i,e}$ log relators of type $(i,e)$. In weight $m$ there is at most one per sign, and none with positive sign. Padding with zero relations is harmless.

Let $\mathfrak g$ be the resulting finite Lie algebra and $H'=\exp(\mathfrak g)$. Normal closure of the group relators corresponds to the generated Lie ideal under Lazard, so $H'$ is an actual $A$-stable quotient of $G$. Its central degree-$m$ subgroup $Z=\exp(\mathfrak g_m)$ is elementary abelian and lies in $[H',H']$. Indeed there is no independent generator of weight $m$ and every degree-$m$ Lie word is a bracket. Put $H_1=H'/Z$. It has exponent dividing $p$, with exponent exactly $p$ since the first generators survive, and ordinary nilpotence class at most $m-1=p-2$.

## A minimal-dimension comparison for the top Lie layer

Write $a=1$ for the single-curve case and $a=2$ for the two-curve case. There are $3a$ retained letters in degree one and $D_i=\sum_e d_{i,e}$ letters in degree $i$, $2\le i<m$. In each higher degree through $m$, allow exactly one relation of each sign in addition to $d_{i,e}$ of that type, taking $d_{m,e}=0$. Consider the affine parameter space of all such tuples of homogeneous Lie relations in the free weighted Lie algebra over $\bar k$. This space permits linear terms in weights $i\ge2$. The actual arithmetic relations, padded by zeros, give a point of this space. Allowing linear terms in a comparison family places no requirement that the arithmetic relators have them.

The dimension of each graded Lie quotient component in each sign is upper semicontinuous in this family. In a fixed component the relation ideal is spanned by iterated brackets of one of the given relations with generating letters, with total weight equal to the specified degree. There is a finite spanning list. Its coordinates in a fixed free Lie basis are polynomial functions of the parameters. Thus the generic point realizes the minimum of the quotient dimensions, simultaneously through degree $m$ and in both signs. Base extension from $k$ to $\bar k$ preserves the arithmetic dimensions.

For comparison, regard any parameter tuple as defining an ordinary infinite graded Lie algebra, imposing the specified homogeneous relations in weights $\le m$. Its degrees through $m$ agree with the truncated quotient. By the universal property its enveloping algebra is the free associative algebra on the same weighted letters subject to these same relations as associative polynomials. Write $h_n$ for its graded dimensions. The graded Golod–Shafarevich coefficient inequality gives, through degree $m$,
$$
 \left(1-3at+a\sum_{j\ge2}t^j\right)\sum_{n\ge0}h_nt^n\ \ge\ 1
$$
coefficient by coefficient. Indeed all the extra $D_i$ letters cancel the matching extra $D_i$ relation slots. One may use nonminimal homogeneous presentations here: the augmentation presentation of the enveloping algebra gives the inequality using all the indicated generators and relations. Zero slots increase the left side and preserve the inequality. The inverse series
$$
 h^0(t)=\frac{1-t}{1-(3a+1)t+4at^2}
$$
has positive coefficients, as can also be seen from the explicit word basis below. Multiplying by it yields $h_n\ge h_n^0$ for $n\le m$. This is a genuinely graded argument following the finite Lazard truncation, so the coefficientwise form applies directly.

Exhibit one point of the parameter family as follows. Set $d_{i,e}$ of the relations equal to the $d_{i,e}$ independent higher-weight letters, eliminating all those letters. Among the positive degree-one letters choose three distinct $x_+,y,z$. In the two-sign case choose also one negative letter $x_-$. In each degree $2\le j\le m$ take the remaining relation of each available sign $e$ to be
$$
                  [x_e,(\operatorname{ad}y)^{j-2}z].
$$
In the associative algebra its leading word for a degree-lex order is $x_e y^{j-2}z$, ordering each $x_e$ above $y$ and $y$ above $z$. The leading coefficient is one over every field. The listed leading words have no proper overlaps and none contains another. In fact $x_e$ occurs only at the start of a listed word, and for the same start the first occurrence of the final $z$ determines its length. Rewriting the leading word in each relation in terms of smaller words terminates, and disjoint replacements commute. Thus the normal words avoiding the listed patterns are a basis of the enveloping algebra.

Through degree $m$ their series is exactly $h^0(t)$. Upon adjoining a letter to a normal word, failure occurs exactly when a unique forbidden word finishes at the new end. Its preceding prefix is normal. Conversely every normal prefix followed by a forbidden word is obtained in this way: the absence of proper overlaps prevents an earlier crossing forbidden word. This proves the recurrence with generating factor $1-3at+a\sum_{j\ge2}t^j$. The same recurrence holds with multiplicative signs attached to all words. In the two-sign case the signed count of the six letters is zero, and the two forbidden words in each degree have opposite signs. Hence the integer signed dimension series of this enveloping algebra is $1$ through degree $m$. Here signed dimension means the positive eigenspace dimension minus the negative eigenspace dimension, an integer, even though the underlying field has positive characteristic.

At the generic point each sign dimension of each Lie component is at most its value in this displayed comparison. The ordinary Poincaré–Birkhoff–Witt basis shows that all enveloping dimensions through $m$ are consequently at most $h_n^0$. The graded inequality just proved forces equality in every degree. Were a Lie sign dimension strictly smaller somewhere, in the first affected total degree the single basis vectors in that degree would already give a strict drop in the enveloping dimension; all lower Lie dimensions would still agree. Therefore the generic Lie quotient dimensions agree with the comparison dimensions separately in every degree and sign. By semicontinuity *every* specialization, including the arithmetic point, is at least as large in each component. This conclusion does not require the arithmetic relations themselves to have independent leading words.

For clarity the comparison dimensions may be read off by ordinary PBW over $k$, using its monomial basis to form series with integer coefficients. If $a=1$ then $h^0(t)=(1-t)/(1-2t)^2$. If $\ell_n$ denotes the dimension of the comparison Lie algebra in degree $n$, through $m$ we have
$$
       \sum_{d\mid n}d\ell_d=2^{n+1}-1.
$$
Möbius inversion gives $\ell_m=2^{m+1}/m+O(m2^{m/2})$. For $a=2$ put $\lambda'=(7-\sqrt{17})/2$. Through $m$ the corresponding identity is
$$
       \sum_{d\mid n}d\ell_d=\lambda^n+(\lambda')^n-1.
$$
In particular $\ell_m=\lambda^m/m+O(m\lambda^{m/2})$. Write $s_n=\ell_n^+-\ell_n^-$. The signed PBW series is the product of $(1-t^d)^{-\ell_d^+}(1+t^d)^{-\ell_d^-}$ and equals $1$ through $m$. Its logarithmic derivative therefore gives, for $n\le m$,
$$
    0=\sum_{d\mid n}d\big(\ell_d^++(-1)^{n/d}\ell_d^-\big).
$$
All terms besides $n s_n$ involve $d\le n/2$; using the total-rank bound gives $s_m=O(m\lambda^{m/2})$. Both $\ell_m^+$ and $\ell_m^-$ are consequently $\lambda^m/(2m)+O(m\lambda^{m/2})$. The actual top layer has at least the comparison dimension for each sign, with trivial $\Delta$-action since its weight is $p-1$.

## From the bounded layer to the ordinary rational norm knot

The five-term sequence of $1\to Z\to H'\to H_1\to1$ gives an $A$-equivariant injection $\operatorname{Hom}(Z,k)\hookrightarrow H^2(H_1,k)$. The action of $H'$ on $Z$ is trivial and every homomorphism from $H'$ to $k$ vanishes on $Z\subset[H',H']$. The preceding lower bound for the positive sign therefore gives $\dim H^2(H_1,k)^A\ge b_m$ with no loss for the number of generators.

Let $L_1/F_1$ be the actual unramified extension with group $H_1$, and let $L_2/F_2$ be its conjugate. As in R2151, $L_1\cap L_2=B$. To see this, the largest abelian subextension of $L_i/B$ is $F_i$, since inertia has prime-to-$p$ order and a cyclic degree-$p$ extension of $B$ unramified everywhere is excluded by $p\nmid h(B)$. Any nontrivial intersection would have a cyclic prime-degree subextension by solvability. Such a subfield in $F_1/B$ ramifies at the chosen prime, where the entire other factor is unramified. Thus $L=L_1L_2$ is Galois over $\mathbf Q$, and its group over $F$ is the product $H_1\times H_2$ with the asserted class and exponent. Over $K$ the first factor is preserved and its cohomology is acted on through $A$. Complex conjugation interchanges the factors. Pullback from the two factors and the invariant diagonal thus give $\dim H^2(J,k)\ge b_m$ by prime-to-$p$ descent.

Every rational local decomposition group in $L$ has prime-to-$p$ inertia and cyclic residue quotient. Its integral second homology has zero $p$-primary part. The group $J$ has no degree-$p$ abelian quotient by the same inertia observation and the class number of $\mathbf Q$. The Tate knot formula followed by universal coefficients identifies the $p$-rank of the Galois Hasse norm knot with $\dim H^2(J,k)$. Inclusion of norms from $L$ into norms from $T$ induces an isomorphism from the $p$-part of that knot to the whole knot of $T$: the reverse power map with exponent $[L:T]$ composes in each order to that prime-to-$p$ power, and $[T:\mathbf Q]$ annihilates the knot of $T$. At each place local units are norms from $T$ by the prime-to-$p$ inertia bound on the unit norm index for $L$ together with the coprime $p$-power degree of $T$, as in R2151. The central ideal-class governing field and the exact conditional norm density $1/|\mathcal K(T/\mathbf Q)|$ for locally admissible rational Frobenius classes apply unchanged by that construction.

For the single curve the same argument works with either of the individual rank-two curves from the second case whenever that curve has positive usual corank, by using $B=K$ and its own ordinary division fields. The joint hypothesis yields the larger two-sign growth constant above.

### References

* [Lazard, *Sur les groupes nilpotents et les anneaux de Lie*](https://www.numdam.org/articles/10.24033/asens.1021/).
* [Ershov, *Golod–Shafarevich groups: a survey*, §2](https://arxiv.org/abs/1206.0490).
* [Hajir–Maire–Ramakrishna, *On the Shafarevich group of restricted ramification extensions of number fields in the tame case*](https://arxiv.org/abs/1909.03689).
