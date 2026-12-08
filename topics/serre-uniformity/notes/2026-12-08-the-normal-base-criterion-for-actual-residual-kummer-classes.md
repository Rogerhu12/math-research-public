# Which normal bases can remove a rational residual Kummer class?

Let $p$ be a prime. All fields lie in one fixed algebraic closure of $\mathbf Q$. For a finite normal field $L/\mathbf Q$, write $L^{\rm ab}$ for its maximal abelian extension there. This is itself normal over $\mathbf Q$. A product of algebraic fields below denotes their compositum.

## 1. The residual field criterion

Let $V$ be a nonzero finite dimensional irreducible $\mathbf F_p$-representation of $G_{\mathbf Q}$. Put $F=\mathbf Q(V)$ and $H=\operatorname{Gal}(F/\mathbf Q)$, acting faithfully on $V$. Suppose $p\nmid |H|$. Let $X_0/\mathbf Q$ be normal, contain $F$, and satisfy
$$
H^1(\mathbf Q,V)\ \longrightarrow\
\operatorname{Hom}_{\rm cont}(G_{X_0},V)\quad\text{injective}.               \tag{1}
$$
One may always take $X_0=F$, because averaging kills $H^1(H,V)$ and the inflation-restriction sequence gives (1). Other choices of $X_0$ can already contain infinite division towers. Define the specific field
$$
X=X_0\prod_{\substack{L/\mathbf Q\ {\rm finite\ normal}\\ F\not\subset L}}
        L^{\rm ab}.                                                        \tag{2}
$$
Restriction to $G_X$ is still injective on **all** $H^1(\mathbf Q,V)$. More precisely, for any family $\mathcal L$ of finite normal bases, a given nonzero class $x$ becomes zero on $X_0\prod_{L\in\mathcal L}L^{\rm ab}$ if and only if some individual $L\in\mathcal L$ contains $F$. In particular this criterion uses the individual bases; several of the bases can together contain $F$. It also allows ramification at $p$ in these bases.

Here is a direct proof. Fix a cocycle for $x$ and use its affine representation on $V$, with linear part the given representation. On $G_F$ the affine action is by translations and the cocycle is a homomorphism independent of the representative. By (1) there is some $c\in G_{X_0}$ whose translation $u$ is nonzero. If $F\not\subset L$, the image $H_L$ of $G_L$ in $H$ is a nonidentity normal subgroup. Its invariant subspace is $H$-stable and therefore zero: the alternative is that all $H_L$ acts trivially on the faithful space $V$. Choose $h\in G_L$ whose linear part $t$ moves $u$. The order of $t$ is prime to $p$. Consequently $V=\ker(t-1)\oplus\operatorname{im}(t-1)$ and $(t-1)^2u\ne0$. With the commutator convention $[a,b]=aba^{-1}b^{-1}$, replace $c$ by
$$
                              [h,[h,c]].                                  \tag{3}
$$
Its affine action is translation by $(t-1)^2u$. Since $G_L$ is normal, $[h,c]\in G_L$, so (3) belongs to the commutator subgroup of $G_L$. It fixes $L^{\rm ab}$. If $c$ already fixes a normal field $X'$ then (3) also fixes $X'$. Iteration treats every finite list. For an arbitrary family, take the compact subset of $G_{X_0}$ on which the translation is nonzero. Its intersections with the closed subgroups $G_{L^{\rm ab}}$ have the finite intersection property just established. Their full intersection is nonempty. This proves the asserted injectivity. Conversely, when $F\subset L$ the cocycle on $G_L$ is a homomorphism to an abelian group. It vanishes on $G_{L^{\rm ab}}$, giving the other implication.

If $\operatorname{End}_H(V)=\mathbf F_p$, independent classes $x_1,\ldots,x_s$ give a **surjection** $G_X\to V^s$. The image is $H$-stable and linear. A proper image in the semisimple module $V^s$ would be killed by a nonzero homomorphism $V^s\to V$, hence by a nonzero scalar linear combination of the coordinate projections. That contradicts (2) applied to the corresponding independent linear combination. The same proof works for the product indexed by pairwise nonisomorphic absolutely irreducible modules whenever the restriction of each summand to the *same chosen field* is injective. The field must satisfy the hypotheses for each of them.

## 2. Full powers for the actual elliptic curves

Let $A/\mathbf Q$ be an elliptic curve with $V=A[p]$ as in §1. Suppose the field $X$ in (2) contains $A[p^\infty]$. Then
$$
 H^1(\mathbf Q,A[p^a])\ \longrightarrow\
 \operatorname{Hom}_{\rm cont}(G_X,A[p^a])\quad\text{is injective for all }a\ge1.
                                                                            \tag{4}
$$
Induct using the exact sequence $0\to A[p^{a-1}]\to A[p^a]\xrightarrow{p^{a-1}} V\to0$. A class vanishing on $G_X$ has residual image zero globally by §1. Lift it to a class with values in $A[p^{a-1}]$. Its restriction over $X$ vanishes since all the actions there are trivial and the inclusion induces an injection on homomorphisms. Induction gives (4). This argument neither asserts that every residual class lifts nor assumes surjectivity of a global reduction map. For rational points $P_i$ independent modulo $p A(\mathbf Q)$ and absolutely irreducible $V$, the actions on their joint $p^a$-division points over $X$ give the entire translation group $A[p^a]^s$. The reduction of this image is the surjection in §1 for their residual Kummer classes, so Nakayama's lemma gives the assertion at every finite level. The inverse limit is $(T_pA)^s$.

In particular take an actual prime $p>37$ with the mod-$p$ image of a non-CM original elliptic curve contained in the normalizer of a nonsplit Cartan. One can use as $X_0$ the specific compositum of original division fields and abelian extensions in [the division-tower result, §4](./2026-12-08-rational-divisions-of-the-actual-mordell-point-in-the-original-division-and-quadratic-abelian-towers.md) for that $p$. Its cohomological assertion (1) and the full torsion inclusion are detailed in [the joint Kummer result, §1](./2026-12-08-joint-kummer-images-and-distinct-realized-obstructions-of-the-original-mordell-marks.md). The target $A$ can be an original curve in that result, or a rational CM curve with $p$ unramified in its CM field and prime to the conductor of its CM order. In these cases the residual image lies in a Cartan normalizer of order prime to $p$ and the representation is absolutely irreducible: in both cases inertia at $p$ lies in the Cartan and has surjective determinant, hence contains a nonscalar Cartan element; complex conjugation exchanges its two axes. For CM, these hypotheses put the full quadratic order at $p$ in the endomorphism ring. The earlier (1) for CM targets at ramified primes continues to hold on its earlier field. The enlarged-field conclusions here require the representation hypotheses of §1. There is no assumption that a particular rational mark is primitive unless that hypothesis is used to deduce a nonzero or a full joint division extension.

For a single additional normal base $L$, (2) therefore gives an exact test for a nonzero residual Selmer class or a rational point primitive modulo $p$: it vanishes over $X_0L^{\rm ab}$ exactly when $F\subset L$. When $F\subset L$, there is no assertion here that adjoining $L^{\rm ab}$ kills all higher-order cohomology classes. When $F\not\subset L$, (4) preserves all the higher-order classes.
