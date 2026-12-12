# R2477 — Unit global cofactors on the entire tame ray algebra and the CM tower including the unramified faces

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-unit-global-cofactors-on-the-entire-tame-ray-algebra-and-the-cm-tower-including-the-unramified-faces.md)。以下保留全部证明正文。

# Unit global cofactors on the entire tame ray algebra and the CM tower including the unramified faces

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and a single CM Tate line $T$ over $O$ at a sufficiently large study prime $r$ of either type. Let $S$ be a finite set of prime ideals away from the old ramification and $r$, with $\mathrm N v\equiv1\bmod r$ at each. They may be one-sided, paired, or over inert rational primes. Take any finite abelian $r$-extension of $K$ unramified outside $S$ and the study places, with group $G$. Take the actual smoothed twisted elliptic-unit class $z_S$ retaining the omissions at all primes of $S$. Use the unrestricted global complex in minimal bases
$$
           [O[G]^{m+1}\xrightarrow{D_S}O[G]^m]
$$
in degrees one and two, with the inverse group action in the coefficient and with ramification allowed at $S$, the bad and the study places. Let $V$ denote the signed maximal-minor column.

**Theorem.** On the **whole group ring** one has
$$
                      z_S=u_S V(D_S),\qquad u_S\in O[G]^\times.        \tag{1}
$$
One may also use the completed algebra for the full abelian pro-$r$ extension with this fixed allowed ramification. This is a cofactor identity for the specified CM twist. It does not assert a vanishing of the strict two-variable mu invariant. In the purely tame case, appending the usual study row gives the imprimitive marked determinant identity without any norm quotient. The proof uses no signed mu input.

Write $B\subset S$ for the places where the residual CM character is one. The remaining places have acyclic local complexes by derived Nakayama. The [moving-prime proof](../notes/2026-12-12-an-integral-global-cofactor-by-moving-regular-primes-with-no-two-variable-mu-hypothesis.md) on the norm quotient inverts the local inertia differential at all horizontal primes. Here that differential may vanish identically on some components. We keep those components in the same ring.

## The precise local factor

Use arithmetic Frobenius and write $t_v$ for its scalar on $T$ at $v$. Where the fixed twist is unramified at $v$ write $x_v$ for the product of its group Frobenius and the moving group Frobenius. The singular quotient of the full local complex by the unramified complex has differential up to sign
$$
                 e_v=1-\frac{t_v}{\mathrm N v}\,x_v^{-1}              \tag{2}
$$
in degrees one and two. Indeed the inertia degree-one term is the inverse cyclotomic twist and the regular coefficient uses inverse group action.

This is also the factor for removing $v$ from the modulus when projecting the global class to a quotient unramified there. For detail use [Johnson-Leung–Kings, Proposition 3.3(2), §3.3 and §5](https://arxiv.org/pdf/0804.2828) for the norm of the smoothed unit. Before twisting it is $1-[{\rm Fr}_v]^{-1}$ on the Kummer class with the inverse tautological coefficient on $\mathbf Z_r(1)$. To obtain the chosen coefficient, send $[g]^{-1}$ to $t(g)\chi_{\rm cyc}(g)^{-1}$ times the desired inverse regular action. Thus the norm factor becomes exactly (2). This twisting can first be done modulo $r^j$ on a ray modulus large enough for the finite values of that character, then by passage to the limit. The modulus at the study places is already present in the unit construction. Increasing it introduces no extra Euler factor. Smooth at $(11)$ as in the [marked cofactor calculation](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md), which gives a unit for all sufficiently large $r$. The fixed prime above $11$ cannot belong to $S$ for such $r$.

## A simultaneous diagram including the unramified faces

Choose the moving one-sided regular primes of the moving-prime proof, with independent Frobenius linear forms for **all** $v\in B$ and rectangular spans for the old and single strict complexes with all other $B$ unramified. The [tangent proof](../notes/2026-12-12-full-rectangular-tame-tangents-for-the-global-cm-complex-and-the-strict-fiber-at-an-anomalous-place.md) uses at each such place only triviality of both residual local lines and the independence of the radicals of distinct prime generators. These hold also over a rational inert prime: it is one principal prime ideal, has norm one modulo $r$, and has valuation one on its own generator. The linear division and cyclotomic fields are unramified there. The product with the fixed group is direct since each new one-sided factor is totally ramified at its own new prime. Normalize the moving elliptic-unit classes by the unit Euler factors upon projection back to the original group, so the constant projection is $z_S$.

Take the limit of matrices and classes over
$$
                         R=O[G][[Y_1,\ldots,Y_n]]
$$
as in the moving-prime proof. Keep the following further diagrams in that same limit. For each character component of $G$ let $U$ be the subset of $B$ on which this character is trivial on inertia. Over the fixed quotient by the inertia groups at $U$, include the complex $C_{\rm low}$ omitting these places from the allowed ramification, its smoothed class, and the triangle
$$
           C_{\rm low}\longrightarrow C_{\rm full}
                          \longrightarrow\bigoplus_{v\in U} C_{\rm sing,v}.
                                                                    \tag{3}
$$
Here $C_{\rm full}$ is the first complex after projection to this quotient. Its class is the image of the lower class times $\prod_{v\in U} e_v$ up to a unit, by (2). This equality of degree-one classes is a vector identity in two-term models with no preceding term. Inclusion of chain homotopies implements the same identification when using cones. Keep also the single strict fibers at places in $B\setminus U$ for $C_{\rm low}$, their full local cones, and on reducing the fixed group at the maximal ideal the unramified comparison triangles for that smaller list. These are the diagrams (2) and (3) of the moving-prime proof for that list.

There are only finitely many diagrams. Their minimal sizes are fixed by residual cohomology, including when the original extension is ramified at $r$, since there is no local condition at $r$ and the residual coefficient is unchanged. The unit twists used in normalizing can be retained with their inverses. As before, lift entries of the maps, cone equivalences, homotopies, vectors and units to the compact power series rings and pass to a common subsequence. The finite-level relations $((1+Y_i)^{r^b}-1)$ tend to zero, so all the stated diagrams and identities persist. In particular (3) is formed only after a projection unramified at the specified places. The identity of constant terms with the original complex and class is retained in compatible bases.

## Dividing the vector at every height-one prime

Let $D,z$ be the limiting full matrix and class. At the unique vertical height-one prime the maximal minors generate the unit ideal there. Indeed over the fraction field of $k[[Y]]$ all $F_v=[{\rm Fr}_v]-1$ at $B$ are nonzero by their independent linear terms. The singular quotients disappear, and the old rectangular tangent matrix gives full terminal rank. Thus $z=uV(D)$ for a unique total-quotient scalar $u$, integral at this vertical prime. Here $R$ is a reduced local complete intersection, finite free over $O[[Y]]$, as in the moving-prime proof.

Consider a horizontal height-one prime. After inverting $r$ it lies on a character component $O_\chi[[Y]][1/r]$. Use (3) there for its own set $U$. On this component the terminal differential of $C_{\rm low}$ is surjective at every horizontal height-one prime. To check this assertion, each remaining anomalous inertia differential is a nonzero fixed character difference and is invertible after inverting $r$. A common horizontal divisor of the lower minors would therefore divide those of every remaining single strict version as well. Reduction of a primitive irreducible generator in $O_\chi[[Y]]$ modulo the uniformizer gives a nonzero nonunit. Any irreducible factor of the reduction must divide one of the remaining $F_v$, because away from these parameters the residual comparison with the old complex identifies the terminal cohomologies. The old maximal minors have relatively prime initial determinants by the full rectangular tangent span. On $F_v=0$, the strict version at $v$ is surjective at the generic point by the square minor on $W_v$, omitting the local $H^0$ column. The other parameters remain nonzero there. This is the special-fiber argument of the moving-prime proof, applicable also when the remaining list is empty. The residue field on a component is unchanged by the totally ramified cyclotomic values.

Work now at the horizontal localization. The lower kernel is free of rank one generated by its cofactor, so the lower class is an integral multiple of that generator. In a cone basis the extension (3) has matrix
$$
                       \begin{pmatrix}
                         D_{\rm low}& *\\
                          0&\operatorname{diag}(e_v:v\in U)
                       \end{pmatrix}.
$$
The cofactor column of this matrix is the lower cofactor embedded in the source and multiplied by $\prod_{v\in U}e_v$, up to sign. Deleting a column of the right block gives a zero minor by the lower block size. The full class has the **same** product by (2) and (3). None of the $e_v$ is the zero power series, already by its nonzero residual linear part. Therefore $u$ is integral also at this horizontal prime, even if the product is not a unit there. These computations are invariant under changing free models: contractible unit pairs contribute unit determinants and the exterior power change on a minimal model multiplies the cofactor by a unit under the source identification.

It follows that $u\in R$. Indeed its denominator ideal $\{x\in R:xu\in R\}$ avoids containment in every prime of height at most one. If proper it contains a regular sequence of length two, giving integrality by the same two-element argument as in the moving-prime proof. Evaluation at $Y=0$ proves integral divisibility on the whole finite ring.

## The unit test and the tower

Apply this divisibility first with two further fixed regular factors of sufficiently large common order $r^l$. Take one optimal angular prime as in the [unit test on the norm quotient](../notes/2026-12-12-unit-cofactors-and-the-full-unsieved-integer-denominator-criterion-at-both-types-without-the-strict-mu-input.md), and a separate one-sided prime at which the Frobenius parameters of every $v\in B$ have nonzero first coefficient, possible by the independent radicals. Take $r^l$ and $\varphi(r^l)$ larger than $s+|B|+1$, where $s=\dim\operatorname{Sel}_r(E/\mathbf Q)$. Augment the original $G$ first, retaining both new factors, and reduce modulo $r$. No study row is needed before this projection, so possible wild ramification in $G$ is harmless.

Append the unramified study row on the resulting two-factor algebra. Before accounting for the places of $S$, the marked value has total order $s$: it is at least $s$ by integral divisibility and the residual size of the usual square complex, and restriction to the optimal angular line gives exactly $s$ up to regular Euler units. Adding $S$ multiplies by (2) at every place, up to units. Every factor at $B$ has a nonzero linear term by the second direction, and the rest are units. Hence the marked row evaluated on the projected vector has order $s+|B|$. In this degree the two-variable truncated group algebra has the ordinary polynomial multiplication, so no product of nonzero initial forms is lost. The projected square determinant has order at least $s+|B|$ by the singular triangles (3) with the study row appended. Consequently the global multiplier is a unit. Removing the two new factors costs only units. This proves (1).

Finally on a fixed possibly infinite abelian pro-$r$ tower take the same global perfect complex over its completed group algebra. It is a quotient tower of the ray tower for $S$ and the study places. The standard perfect global complex and its derived specializations are those of [Johnson-Leung–Kings, §§4–5](https://arxiv.org/pdf/0804.2828) on the chosen CM twist. The unrestricted residual complex has amplitude one and two, so use its minimal two-term model. Keep the fixed modulus omissions even in lower quotients, giving compatible vectors by the elliptic-unit norm relation. The solution sets of unit multipliers modulo finite group quotients are nonempty closed conditions on the compact group of units of the completed algebra. Any finite subsystem is solved by passing to a common finite quotient and lifting a unit. Compactness gives the simultaneous assertion. In the purely tame finite case the singular row at $r$ is free and its reciprocity normalization a unit as in the unit test cited above. Appending it proves the stated determinant identity. This concerns the marked CM element and does not identify the uncorrected quaternionic trace factors with the CM Euler factors at anomalous places.
