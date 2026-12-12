# R2729 — A nonisotropic local line and integral global cofactors at a completely split residual conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-nonisotropic-local-line-and-integral-global-cofactors-at-a-completely-split-residual-conductor.md)。以下保留全部证明正文。

# A nonisotropic local line and integral global cofactors at a completely split residual conductor

Let $E/\mathbf Q$ be a fixed non-CM elliptic curve. Take $p\ge5$ sufficiently large, $T=T_pE$, $V=E[p]$, $k=\mathbf F_p$. We require full division image and acyclicity at the fixed bad primes, both automatic for all large $p$ by open image, local invariants and duality. Assume also $E(\mathbf Q_p)[p]=0$. The condition at $p$ in the global complex is **full**. No ordinarity is needed.

Let $q$ be any good prime different from $p$ with $\operatorname{Fr}_q=1$ on $V$. In particular $q\equiv1\bmod p$. Take any nontrivial cyclic quotient $G$ of $p$-power order of $(\mathbf Z/q)^\times$, and put
$$
           A=\mathbf Z_p[G]/(\textstyle\sum_{g\in G}g).
$$
Allow ramification at $q$ in the global complex, along with $p$, the bad primes and infinity. Twist $T$ by the inverse regular character and take a free two-term model in degrees one and two, with differential $D$. Its source rank exceeds its target rank by one. We can first take the model over $\mathbf Z_p[G]$ and then project.

**Theorem.** Suppose $z$ is a global degree-one class admitting extensions to products with arbitrarily many new silent prime directions of arbitrarily large orders, projecting back to $z$ up to units. Here the extensions must be available for any finite choice of such new primes outside fixed exclusions, as for an integral elliptic Euler system by its norm relations. A silent prime $r$ has $r\equiv1\bmod p$ and $\operatorname{Fr}_r-1$ invertible on $V$. Then
$$
                         z=u V(D)\qquad (u\in A),                    \tag{1}
$$
on the displayed norm quotient, where $V(D)$ is the signed maximal-minor column. The scalar is only asserted integral. In particular the conclusion applies to Kato's class.

The issue here is that the residual local invariant space at $q$ has dimension **two**. For a single strict fiber the local degree-zero columns then leave one row more than the available global columns. We use their actual localization and two independent local parameters.

## Residual spaces and a freely prescribed self-pairing

Use the global complexes of [R2721](../notes/2026-12-12-the-integral-kato-cofactor-and-the-usual-selmer-determinant-on-the-whole-silent-tame-group-ring.md), including the perfectness, residual identification and compact Poitou–Tate comparison there. Retain the full local complex at the new $q$ for localization. Denote by $L$ the global $H^1$ with full conditions at $p,q$, by $U\subset L$ the subgroup strict at $p$, and by $W\subset L$ the subgroup strict at $q$. All three have the same remaining conditions. Write $J=U\cap W$, and
$$
       H=H^1(\mathbf Q_q,V)\simeq V\oplus V
$$
in unramified and tame coordinates. These coordinates are obtained by evaluation at an arithmetic Frobenius lift and a tame generator. With the Weil pairing and local invariant, the symmetric local form on $H$ is a nonzero scalar times
$$
       \langle (b,c),(b',c')\rangle=e(b,c')+e(b',c).              \tag{2}
$$
This is the cup product of the two scalar local directions, using $q\equiv1\bmod p$.

For clarity first let $W_{\rm old},U_{\rm old}$ have unramified condition at $q$ and full, respectively zero, condition at $p$. Their dimensions are $m+1,m$ for some $m$, by global Euler characteristic and Poitou–Tate. Denote by $c,d$ the ranks of their localizations at $q$. Then
$$
      \dim W=m+1-c=:k_0,\quad \dim U=m+2-c=k_0+1,\quad
      \dim J=m-d .
$$
Indeed relaxing the dual unramified condition adds $2-c$ dimensions to $U_{\rm old}$. Also $0\le c-d\le1$. In particular $\operatorname{loc}_q U$ has dimension $2-c+d\ge1$. This image is totally isotropic by global reciprocity, strictness at $p$ and unramifiedness elsewhere. Choose $t\in U$ with $b_0=\operatorname{loc}_q t\ne0$.

We can take a new silent cyclic direction of any depth, split at $p,q$ and the bad primes, having the following simultaneous first-order properties, for either prescribed twist sign.

* The obstruction for lifting $U$ with strict condition at $p$ and full condition at $q$, paired with $W$, has rank $k_0$ and kernel $kt$.
* For a first lift $t+y t_1$ of $t$ in this direction, where $y^2=0$, one has
$$
                  \langle \operatorname{loc}_q t_1,b_0\rangle\ne0. \tag{3}
$$
Here the local twist at $q$ is trivial, so this is ordinary local cohomology.

To prove these assertions choose linear cocycle representatives on all of $L$. For $z\in U$ and $x\in L$, the Weil cup $e(z\cup x)$ is locally zero in cohomology. It is zero at $p$ by strictness and outside $p,q$ by the conditions there; hence it is zero at $q$ by global reciprocity even if both inputs ramify there. Choose bilinear primitives $f_{z,x}$ with $df_{z,x}=e(z\cup x)$ by the Brauer injection. Impose the transpose identity of [R2678](../notes/2026-12-12-one-silent-prime-prescribes-the-entire-symmetric-first-lifting-form-and-every-faithful-central-valuation.md), (5), on $U\times U$. Include $q$ and all ramification of the chosen cochains in the finite set to be split by the new direction.

The normalized Frobenius prescription of R2678 applies to the whole basis of $L$: at the new prime $r$ choose $-I$ on $V$, zero values of the cocycles and splitting of the specified radicals. Joint evaluation over the division and radical fields is onto $\operatorname{Hom}_k(L,V)$ by the central $-I$ and full matrix algebra argument there. Multiplying the chosen lift by commutators changes the primitive values by
$$
      -e(z(h_1),x(h_2))+e(z(h_2),x(h_1)).
$$
On $U\times L$ these span exactly all restrictions of symmetric forms on $L$. Every diagonal is available since two is invertible. At the normalized Frobenius the primitive matrix already has the required symmetry on $U\times U$. Thus the values may be prescribed as the restriction of any symmetric form. As in R2678, the radical splitting conditions work through any prescribed cyclic depth because the new prime splits in the field of the corresponding prime-power radicals of the fixed primes over the cyclotomic field. Chebotarev supplies new primes outside every prescribed finite set.

Choose such a form pairing $W$ perfectly with $U/kt$, vanishing on $W\times kt$, and taking value one on $(t,t)$. Explicitly use an orthogonal identity block on $J$, pair complementary bases of $W/J$ and $U/(J+kt)$ by the identity, and give $t$ an orthogonal one-dimensional block. This is possible since $t\notin W$.

For $x\in W$ the obstruction pairing is a common nonzero multiple of $f_{z,x}(\operatorname{Fr}_r)$. Indeed locally at $q$ the deformation is split and there is no lifting condition; the test class is zero there. At $p$ the lift is strict. Everywhere else the calculation is (6)–(7) of R2678. More explicitly the degree-two obstruction has zero local image since the deformation is split at the old places and acyclic at $r$. The locally trivial global degree-two kernel is zero by the central scalar and Chebotarev argument for $V$. For correcting a global lift to have strict localization at $p$, finite Poitou–Tate tests the remaining defect against precisely $W$. This proves the first assertion and gives a global strict lift of $t$.

For the diagonal take the additive deformation character $\chi$ with sign such that $dt_1=-\chi\cup t$. The global two-cocycle
$$
                 e(t_1\cup t)-\chi\cup f_{t,t}
$$
has invariant sum zero. At $p$ the first term is zero in cohomology and $\chi$ is zero. The bad places give zero. At $q$ only the first term contributes; at $r$ only the second, since $t$ vanishes there as a cocycle. All remaining terms are unramified. Thus the left side of (3) is a nonzero multiple of the prescribed diagonal. A different lift changes $\operatorname{loc}_q t_1$ by an element of the totally isotropic image of $U$, so (3) is independent of the lift. This use of the diagonal does not require $t$ to be a test vector in $W$.

## The moving complexes and the local image on the Frobenius divisor

Use finitely many auxiliary cyclic factors of order $p^n$ for $n\to\infty$, writing $Y_i$ for generator minus one. Include the direction just constructed, denoted by $y$, and the spanning directions for the old rectangular complex of R2721, all completely split at $p,q$ and the bad places. Use one more silent direction split at $p$ and the bad places but with a nonzero order-$p$ Frobenius coordinate at $q$. This is possible: the radical of $q$ is independent of the other radicals by valuation at $q$ over the cyclotomic and residual division fields, which are unramified there. The Frobenius $-I$ prescription on $V$ remains possible as in R2678. All products are direct by the separate ramification primes.

Take the limit over $R=A[[Y_i]]$ as in R2721, using lifts of inverse norm multipliers so the vector at the origin is $z$. Write $D_*,z_*$ for the limiting differential and vector. We spell out the diagrams needed in addition to $D_*z_*=0$. Keep both twist signs and the localization at $q$ of the full complex $C$. Keep also its strict fiber at $q$, the analogous pair with strict condition at $p$, and the Poitou–Tate equivalences with their pairings on the localization triangles. Over the reduction $B=k[[Y_i]]$ killing the fixed group and $p$, keep the triangle comparing the full complex with the old unramified one at $q$ and the singular quotient. Here the coefficient is unramified at $q$. Over $B$ the Frobenius group coordinate minus one at $q$ is denoted by $F$, a parameter: it is a product of $(1+Y_i)^{a_i}$ minus one with exponents in $\mathbf Z_p$, and the last exponent is a unit. In fact only the last auxiliary has nonzero exponent. The opposite twist has the same divisor. One can take the exponents convergent in $\mathbf Z_p$ along the subsequence.

These finite diagrams can be taken simultaneously. As in the [moving complex comparison](../notes/2026-12-12-an-integral-global-cofactor-by-moving-regular-primes-with-no-two-variable-mu-hypothesis.md), retain bounded free models, the comparison maps of cones and homotopies witnessing the equivalences and compatibilities, including the inverse equivalences. The sizes are bounded by the fixed residual dimensions and local models. The strict complexes have no third cohomology by duality and absence of global invariants. The global-to-local maps, local dualities and duality of fibers are the compact Poitou–Tate maps, using the group-inverted dual and the coefficient-of-identity pairing at the finite group-ring stages **before** derived projection. They give maps of finite free complexes and thus persist under derived projection even to the norm quotient. Local tame cohomology at $q$ is computed by the unramified cone on the two-term tame inertia complex (inertia generator minus one), and the unramified comparison after killing fixed inertia is the ordinary localization triangle. All entries may be lifted to compact series rings before subsequence extraction. The auxiliary relation ideals tend to zero. Reduction to the first two steps along $y$ preserves the specified obstruction and local lift calculation: these are identities of maps on cohomology of finite complexes modulo $y^2$, in fixed residual identifications. This construction uses only these finite diagrams, without assuming the limiting complex is the cohomology of a single infinite extension.

Over $B/(F)$ the local complex at $q$ is constant with degree-one group $H$, extended by scalars. Put $K_0=\operatorname{Frac}(B/(F))$. We claim that over $K_0$ the localization at $q$ for the **opposite** twist strict at $p$ and full at $q$ is injective from a one-dimensional space, with image a nonisotropic line.

In fact denote this opposite complex by $C_U$. Its residual first group is $U$ (there is no degree-zero contribution from $p$). By duality its second group pairs perfectly with the first group for full $p$ and strict $q$, which is an extension of $W$ by $H^0(\mathbf Q_q,V)$ of dimension two in the subspace. Over $B/(F)$ these two boundary classes remain independent: the full global complex has no degree zero and the local complex is constant. More precisely the boundary map from local degree zero is split injective on the underlying degree-one free module of a minimal strict model, by its residual injection. It lands in cycles. Consequently in a minimal free model of $C_U$ the differential has rank at most $k_0$ over the fraction field, also on the single $y$-axis. Its first coefficient along that axis, choosing the orientation for the opposite twist, has rank $k_0$ by the prescription above.

On that axis over $k[[y]]$, divide the minimal differential by $y$. Its rank modulo $y$ and over $k((y))$ is $k_0$, so its kernel is a direct summand generated by a vector reducing to $t$. Localize the corresponding cycle at $q$. By (3) the self-pairing of its local value in the constant form (2) has first coefficient $2\langle\operatorname{loc}_q t_1,b_0\rangle\ne0$. This assertion only uses the fixed local coefficient identification at $q$, where the direction is exactly split. The same nonvanishing holds over $K_0$: take a nonzero $k_0$-row minor along the axis, use signed cofactors of these rows for the generic kernel, and specialize. The specialized vector is a nonzero multiple of the axis generator over $k((y))$. For $k_0=0$ use the empty minor. This proves the claim.

By the localization duality sequence, the image of $H^1(C)$ in $H\otimes K_0$ is precisely the three-dimensional orthogonal complement $M$ of this line. Also $H^2(C)$ maps isomorphically onto $H^2(\mathbf Q_q,V)\otimes K_0$ of dimension two: the map out of local degree one onto the dual of the one-dimensional opposite space is surjective, and the strict fiber has no degree three. Here and below $C$ means the full complex at both $p,q$ with the original twist. In particular $H^1(C)$ has dimension three and maps isomorphically to $M$.

## The two-parameter calculation on each nontrivial component

For a nontrivial character $\eta$ of $G$, use its coefficient ring $O_\eta$, uniformizer $\varpi=\eta(g)-1$ for a generator $g$ of $G$, and the regular local ring
$$
                   O_\eta[[Y_i]]_{(\varpi,F)} .
$$
Use the same symbol $F$ for a lift given by the moving group Frobenius minus one. This ring has dimension two and residue field $K_0$. At $q$ the tame inertia action of the fixed twist has nonzero linear term in $\varpi$, and the unramified twisting character has nonzero linear term in $F$. We choose the Frobenius lift trivial on the totally ramified fixed cyclic field. The original $T$ action contributes no linear term: it is unramified and its Frobenius is one modulo $p$, while $p\in(\varpi)^{p-1}$. Also $q\equiv1\bmod p$. Hence, up to signs and constant units, the linearized local differential on degree one into degree two is
$$
             (b,c)\longmapsto F c-\varpi b .                        \tag{4}
$$
This follows directly by cupping with the first-order character, or by the two-term tame inertia resolution. We have used coordinates for the exponent of the chosen tame generator; any other nonzero scaling of the second coordinate changes only the scalar in (2).

Cancel the unit pairs of $C$ over this local ring. Its remaining matrix is two by three. By naturality of the connecting homomorphism with respect to localization and the two isomorphisms just proved, its linear matrix is (4) restricted to $M$. For every nonzero geometric pair of parameters $(F,\varpi)$ this restriction is surjective. Indeed a nonzero functional on $V$ killing its image would give an element of $M^\perp$ whose two coordinates are proportional, by (2). Such an element is isotropic. The line $M^\perp$ stays nonisotropic after any field extension. This is impossible. The initial quadratic minors therefore have no common projective zero. They generate a primary ideal for the homogeneous maximal ideal in the two-variable graded ring, so the actual maximal minors generate an ideal of height two in the displayed local ring.

## Removing height-one denominators

In $B$, away from $F$, the singular local complex at $q$ is acyclic: its two-term differential is scalar Frobenius minus one on $V(-1)$, a unit there. Thus on this open set $C$ is the old complex. The old maximal minors have no common height-one factor over $B$, by the independent rectangular directions of R2721. For precision, the old initial matrix restricted to the prescribed variables is a generic symmetric block with an independent column. The two coprime homogeneous initial minors there stay coprime before restriction: a common positive-degree homogeneous factor would either survive as one or make both restrictions zero. The old comparison thus applies even with the last variable present.

It follows that there is no horizontal height-one prime supporting the terminal cokernel on any component. Indeed a common irreducible factor in $O_\eta[[Y_i]]$ other than $\varpi$ would reduce to a nonzero nonunit whose irreducible factors over $B$ all divide $F$. It would belong to $(\varpi,F)$, contradicting the height-two calculation. The vertical height-one prime of $R$ causes no problem either, since over $\operatorname{Frac}B$ the old differential has full terminal rank. This prime is unique over $p$ in height one, as the fixed augmentation variable becomes nilpotent modulo $p$. Inverting $p$ splits the ring into the indicated components after inverting $p$ there, since the finite normalization index in the fixed cyclic algebra gives a common denominator on all coefficients.

Finally $R$ is a reduced complete intersection, finite free over $\mathbf Z_p[[Y_i]]$. The maximal minors of $D_*$ thus generate either the unit ideal or an ideal containing a regular sequence of length two. Over the total quotient ring the vector $z_*$ is a scalar multiple of the signed cofactor column, by full terminal rank in every component. Multiplying the scalar by each minor gives an integral element. If $a,b$ form a regular sequence in the ideal, then $b(au_*)=a(bu_*)$ implies $au_*\in(a)$ and cancellation gives $u_*\in R$. Setting all moving variables equal to zero proves (1). Contractible unit pairs and isomorphic choices of minimal bases only multiply the comparison by units.

The proof uses the entire local degree-two space at residual splitting. It gives divisibility on the norm quotient without an assumption on the localization rank of the original rational points at $q$. A primitive special-value application uses only nonidentity characters of this one cyclic group.
