# R2469 — An integral global cofactor by moving regular primes with no two-variable mu hypothesis

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-integral-global-cofactor-by-moving-regular-primes-with-no-two-variable-mu-hypothesis.md)。以下保留全部证明正文。

# An integral global cofactor by moving regular primes with no two-variable mu hypothesis

Use the CM line $T$ of $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, $O,k,r$ as in [the rectangular tangent theorem](../notes/2026-12-12-full-rectangular-tame-tangents-for-the-global-cm-complex-and-the-strict-fiber-at-an-anomalous-place.md), with $r$ sufficiently large of either type. Take finitely many good split anomalous primes $q$, so $q\equiv1\bmod r$ and Frobenius is trivial on $E[r]$. At each take the angular group $G_q$ of order $r^{a_q}>1$ with $r^{a_q}\mid q-1$ and norm element $\nu_q$. Write $B$ for the set of **individual** places above these primes. We may include an arbitrary finite abelian $r$-group $G'$ of ray characters at other regular split auxiliaries, using the group of the corresponding extension as label group. Set
$$
       A=O[G'\times\prod_q G_q]/(\nu_q:q),\qquad
       \mathcal C_A=[A^{m+1}\xrightarrow{D_A} A^m].
$$
The displayed model in degrees one and two is minimal for the global complex with the tautological twist, allowing ramification at all the indicated places, study places and fixed bad places. No condition is imposed at the study places. Write $V(D)$ for the column of signed maximal minors of a matrix with one more column than rows.

**Theorem.** There are a fixed number $n$ and sets of $n$ fresh regular one-sided prime ideals with cyclic factors of order $r^b$, for arbitrarily large $b$, with the following property. If $z_A\in H^1(\mathcal C_A)$ lifts as a global class over the enlarged group rings for these sets along any unbounded subsequence, then
$$
                            z_A\in A V(D_A).                       \tag{1}
$$
Allowing unit multiples upon projection gives the same assertion. No compatibility between the different moving sets is needed. This is an integral statement on the full indicated quotient, including where different primitive conductor depths meet. It applies in particular to the smoothed elliptic-unit class. We give the proof independently of any vanishing assertion about a two-variable strict Iwasawa module.

## Directions and complexes at finite level

Use variables $Y_1,\ldots,Y_n$ for generator minus one in the moving set. At depth $b$ the enlarged ring is the quotient of $R=A[[Y_1,\ldots,Y_n]]$ by
$$
              J_b=((1+Y_i)^{r^b}-1:1\le i\le n).
$$
Take the sets in the rectangular tangent theorem for the old global complex, with all $B$ unramified, and for each complex strict at one $v\in B$ with all the others unramified. Include the old-place vanishing conditions on all of $B$ for these directions. Also take one direction per $v\in B$ giving the coordinate vectors of the residue Frobenius data at these places. The proof of the tangent theorem works with this entire finite list: the Kummer radicals of the distinct principal primes are independent by valuations, and the choices for the maps are made separately at disjoint regular primes. Pad the lists if necessary. Only a spanning family over $k$, not realization of every matrix by one residue character, is used.

We specify two finite diagrams. The first is over $R/J_b$. Let $C$ be the unrestricted global complex and $C^{[v]}$ the fiber of its map to the **full** local complex at $v$. Use the triangle
$$
            C^{[v]}\longrightarrow C\longrightarrow R\Gamma(K_v,\mathcal T)
                                                               \tag{2}
$$
for each $v$, where $\mathcal T$ is the deformed line. The global complexes have perfect free models in degrees one and two, with rank difference one. Indeed residual invariants vanish, global cohomological dimension is two and the dual residual global invariants vanish for the fibers by Poitou–Tate. Equivalently the map on residual global $H^2$ to the one local $H^2$ is surjective by the localization sequence. The local Euler characteristic at $v$ is zero. Perfectness and derived base change are the usual ones for the global and local cochains, as in [the complementary complex construction](../notes/2026-12-12-a-strict-and-a-relaxed-place-give-an-integral-pfaffian-modulo-the-full-tame-norm-even-at-anomalous-conductors.md). The full local complex is the Frobenius cone on the free two-term inertia complex with differential $\sigma_q-1$ up to a unit, for a generator $\sigma_q$ of the corresponding cyclic factor. Here inertia maps onto $G_q$, the other variables are unramified and $q\equiv1\bmod r^{a_q}$. One uses the procyclic resolution for pro-$r$ tame inertia and then the unramified quotient. In particular this cone is acyclic after the inertia differential is inverted.

The second diagram is over $W/\bar J_b$, where $W=k[[Y_1,\ldots,Y_n]]$ and the map $A\to k$ kills all fixed group parameters. At this point the twist is unramified at every $v\in B$. **Only now** use unramified and singular local complexes. Write $C_0$ for the complex unramified at all $B$ and $C_v$ for the one strict at $v$ and unramified elsewhere in $B$. Include the triangles
$$
 \begin{aligned}
    C_0&\longrightarrow \bar C\longrightarrow
                           \bigoplus_{w\in B} C_{\rm sing,w},\\
    C_v&\longrightarrow \bar C^{[v]}\longrightarrow
                           \bigoplus_{w\in B\setminus\{v\}} C_{\rm sing,w}.
 \end{aligned}                                                       \tag{3}
$$
Here bars mean the reduction of (2). These are localization triangles for removing the ramification allowance. In the second line the zero condition at $v$ is retained on both sides of the first arrow. The singular quotient at $w$ is a two-term complex with differential, up to a unit,
$$
                           F_w=[{\rm Fr}_w]-1
$$
in the moving variables, since the original scalar on $V(-1)$ is one at $w$. This follows from the degree-one inertia term in the same tame resolution. The unramified complex at $v$ has that differential in degrees zero and one. In particular $C_v$ agrees with the fiber in the tangent theorem. We have not commuted underived inertia invariants with a change from a ramified to an unramified representation.

## Taking a common limit of the diagrams

Choose minimal models for the global complexes, and keep the indicated bounded free models for local terms. Their sizes are fixed: residual dimensions do not change on adding regular auxiliaries, by acyclicity at those places on the residual coefficients and their duals. Over the newly unramified specialization the same holds for the old complexes. Identify residual bases in $C_0,C_v$ with those of the tangent theorem, respecting the local $H^0$ column. The reduction of $C$ at $Y=0$ identifies with $\mathcal C_A$ since the added local complexes are acyclic by residual vanishing. Choose compatible bases for this last identification, possible since a homotopy equivalence between minimal complexes over a local ring is an isomorphism and invertible matrices lift. The lifting classes can be scaled to have exactly the prescribed projection and are actual vectors in degree one in these models.

Keep the maps of (2) and (3), their cone descriptions including the identifications with the third terms, and the compatibility of the reductions in (3). Concretely, represent each arrow used to form a cone by a chain map, and the identification of that cone with the remaining complex by maps both ways with homotopies of their composites to the identity. This is possible for bounded free complexes, since a quasi-isomorphism between such complexes is a homotopy equivalence. Keep these finitely many matrices, the homotopies and the class vector together. Their sizes are uniformly bounded, also before canceling any free pairs in a cone.

Lift all entries as power series over $A$ or $k$ as appropriate. These rings of power series are compact in the maximal-ideal topology, and $J_b$ tends to zero in that topology by the binomial coefficients. Along a subsequence all entries converge. The differential, chain map, compatible reduction, homotopy and cocycle identities are finite polynomial identities modulo $J_b$ or $\bar J_b$, hence hold exactly in the limits. Thus we have (2) and (3) over $R$ and $W$ respectively with their actual cone comparisons. The full local terms retain the inertia differential. The limit Frobenius series in $W$ have independent linear parts. All specified tangent spans are retained since these are finite residue data and one can pass to constant such data on the subsequence. In particular the limiting differential $D$ of $C$ projects at $Y=0$ to $D_A$, and the limiting vector $z$ satisfies $Dz=0$ with $z(0)=z_A$.

## No common divisor in the special fiber of the three types of matrices

Work over $W$. The maximal minors for the old $C_0$ have no common irreducible divisor. Indeed its minimal matrix is $d$ by $d+1$ with zero constant term. Its linear part is a matrix of independent linear forms by the span assertion, even on the subspace of directions trivial at $B$. Its degree-$d$ minors have no common homogeneous factor: after a linear change they are those of a generic rectangular matrix, and two different maximal minors are relatively prime determinants of generic square matrices. The case $d=0$ uses the empty minor one. Taking lowest homogeneous terms proves the power series assertion.

Suppose an irreducible $g$ divides all maximal minors for $\bar C$ and for every $\bar C^{[v]}$. Equivalently their degree-two cohomologies do not vanish upon localization at $(g)$, by the cokernel description and Nakayama. If $g$ divides none of the $F_w$, the first triangle of (3) contradicts the preceding paragraph. Each $F_w$ has nonzero linear term, so it is a regular parameter, and their independent linear terms make these parameters pairwise nonassociate. Hence $g$ must be associated to just one $F_v$.

Pass to the fraction field of $W/(F_v)$. The second triangle of (3) removes all other singular quotients. But $C_v$ has surjective differential over this field. Indeed discard the single local $H^0$ column in its minimal matrix. The resulting square minor has nonzero initial determinant on the tangent hyperplane of $F_v$, by the full square span using the directions trivial on $B$. Taking $F_v$ itself as a formal coordinate shows this minor is nonzero modulo the entire $F_v$. This contradicts the proposed common divisor. Also $\bar C$ alone has full terminal rank over the fraction field of $W$, by the first triangle.

## Horizontal primes and the integral kernel

The ring $R$ is finite free over $O[[Y]]$ and is a local complete intersection. Indeed use a decomposition of $G'$ into cyclic factors and the monic norm polynomials in the anomalous parameters. It is reduced by inverting $r$ and using freeness. The unique height-one prime containing $r$ is the kernel of $R\to W$, since all finite group parameters are nilpotent modulo $r$. At that prime $D$ has full terminal rank by the last assertion.

After inverting $r$ the ring is a finite product of $O_\chi[[Y]][1/r]$ over the characteristic-zero character orbits of the fixed finite group that are nontrivial at each anomalous factor. Here $O_\chi$ denotes the coefficient integers of the corresponding field. This description uses a single bounded denominator for the finite-index inclusion of the fixed order in the product of integer rings, valid simultaneously on all coefficients. At any height-one prime off $r$, each full local complex in (2) is acyclic by invertibility of the inertia differential. Thus if $D$ fails to be surjective there, so do all the matrices of $C^{[v]}$. In the pertinent regular local power series ring $O_\chi[[Y]]$ an irreducible element $f$ different from the uniformizer then divides all the maximal minors of all these matrices. The reduction of $f$ modulo the uniformizer is nonzero and is a nonunit. The finite character values have $r$-power order, so this reduction on the matrices is exactly (3), with the same residue field since the cyclotomic extension is totally ramified. Any irreducible factor of the reduction of $f$ contradicts the special-fiber assertion.

Therefore the minors of $D$ generate an ideal $I$ of height at least two, or the unit ideal. Over the total quotient ring every kernel vector is $uV(D)$ for a unique scalar $u$. For an integral vector we have $u I\subset R$. If $I$ is proper, choose a regular sequence $a,b$ in $I$ by Cohen–Macaulayness. From $b(ua)=a(ub)$ we get $ua\in aR$, hence $u\in R$. This proves the kernel assertion in the limiting ring itself, without a normality assumption on $A$. Evaluation at zero proves (1).

For the smoothed elliptic-unit system take the class before any local condition at $r$. The integral classes and their norm relation are those in [the marked cofactor construction](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md). Only existence and the Euler norm relation are used here, not basicness at the anomalous places. At each added ideal the extra unramified Euler factor has nonzero residue at augmentation, since the residual linear action is $-1$ and the residue norm is one modulo $r$. Thus the projections differ by units, as required. This verifies (1) for the actual class. It remains a separate question in this argument whether the integral multiplier is a unit.
