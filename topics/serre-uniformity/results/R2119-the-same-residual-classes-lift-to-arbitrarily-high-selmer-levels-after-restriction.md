# The same residual classes lift to arbitrarily high Selmer levels after restriction

Keep the good-reduction-up-to-twist hypothesis of [the lower-limit theorem](R2119-a-positive-lower-limit-for-a-single-receiver-in-the-good-supersingular-case.md). Fix **any** admissible $t$ with infinite-order projective $p$-adic Frobenius, hence in a class with finite $e$ in [the all-receivers estimate](R2119-all-admissible-receivers-in-the-single-factor-estimates.md). Write
$$
       n=p+1,\qquad s=p^{m-1},\qquad a_m=[K_m:K_1],
                 \qquad [K_m:\mathbf Q]=2n a_m .
$$
Let $V_l=T_t/p^l$ denote the actual fundamental system at $t$, with $V_1=M$, and write $S_l(m)$ for its Selmer group over $K_m$ with actual Kummer conditions. Put
$$
 \begin{split}
       h_0(m)&=\dim_{\mathbf F_p}\operatorname{Hom}
                    \big(\operatorname{Cl}(\mathcal O_{K_m}[1/p]),\mathbf F_p\big),\\
       h_1(m)&=\dim_{\mathbf F_p}\operatorname{Hom}_{\operatorname{Gal}(L_m/K_m)}
                    \big(\operatorname{Cl}(\mathcal O_{L_m}[1/p]),\mu_p\big),
                           \qquad L_m=K_m(\zeta_p).
 \end{split}
$$
The two class numbers here count characters of unramified extensions split at all places above $p$. Let $\mathcal C_m\subset S_1(m)$ be the additive finite space split at $t$, and $Q_{t,m}$ its nondivisible image as in the lower-limit theorem.

**Theorem.** For every sufficiently large $m$ there is a **single** subspace $U_m\subset S_1(m)$ of codimension at most
$$
                              h_0(m)+h_1(m)+O_t(s^2)                       \tag{1}
$$
such that for **all** $l\ge1$ and $j\ge 2m+2l+6$,
$$
              \operatorname{res}_{j/m} U_m
                   \subset \operatorname{im}\big(S_{l+1}(j)\to S_1(j)\big).
                                                                            \tag{2}
$$
The implied constants may also depend on the fixed exceptional pair. In particular,
$$
              \dim(U_m\cap\mathcal C_m)\ge (n-4)a_m-h_0(m)-O_t(s^2).       \tag{3}
$$
The localized Mordell–Weil rank at $K_j$ plus the number of independent cyclic groups of order $p^{l+1}$ in the localized Tate–Shafarevich group over $K_j$ is at least the right hand side of (3), with the same uniformity in $l,j$.

For the density-one set of fixed receivers in the lower-limit theorem, the image of $U_m\cap\mathcal C_m$ in $Q_{t,m}$ has dimension at least
$$
                         (1-4/p-o(1))a_m-h_0(m)-h_1(m).                    \tag{4}
$$
These classes are nondivisible downstairs. Their restrictions as Tate–Shafarevich classes are divisible by $p^l$ at the levels in (2), allowing the restriction itself to be zero. We also record below the analogous statement after removing all classes from the proper intermediate fields over $K_1$.

## 1. Local norms in the good supersingular tower

Let $F_i$ denote the chosen completions at $p$ as in §1 of the lower-limit theorem. Use a fixed prime-to-$p$ unramified enlargement of the initial completion so it contains the good-model field $\mathbf Q_p(p^{1/n})$. This is possible since the initial tame index is $n$ and one can split the tame unit factor by an unramified extension of prime-to-$p$ degree. Work with this same enlargement at all levels. Write $e_i=n p^{i-1}$ for the absolute index and normalize valuations by $v(p)=1$.

By §1 of [the two-block theorem](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md) each step is totally ramified of degree $p$ with single lower break $n(p^i-1)/(p-1)$ for $F_{i+1}/F_i$. Its different exponent upstairs is
$$
                         (p-1)\left(1+\frac{n(p^i-1)}{p-1}\right)
                                        =e_{i+1}-2 .
$$
Thus for $F_j/F_m$ the different in absolute valuation exceeds $j-m-1$ by transitivity. The inverse different definition gives
$$
                      \operatorname{Tr}_{F_j/F_m}\mathcal O_{F_j}
                                   \subset p^{j-m-1}\mathcal O_{F_m}.
                                                                            \tag{5}
$$

Over the good-model field use the one-dimensional height-two formal factor of [the integral residual theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md). This computes the completed localized points, since the reduction on that factor has no geometric $p$-power torsion. In an integral parameter the multiplication series satisfies
$$
                       v([p]x)\ge\min(p^2 v(x),\,v(x)+1/n)
$$
on the maximal ideal: all coefficients below $p^2$ are in the maximal ideal of the good-model field. Starting at $1/e_j$, after $\lceil(j-1)/2\rceil$ steps the lower bound reaches at least $1/n$, and one further step gives at least $2/n>1/(p-1)$. The formal logarithm is an isomorphism on the region of valuation greater than $1/(p-1)$ and preserves valuation there. Indeed its derivative is an integral invariant differential with unit constant coefficient, so each degree-$i$ coefficient of the normalized logarithm has valuation at least $-v_p(i)$, giving strict contraction of the nonlinear part on every such closed ball. The logarithm converges on the full maximal ideal by the same bounds. Hence its values on the upper points lie in
$$
                      p^{-\lceil(j-1)/2\rceil-1}\mathcal O_{F_j}.
$$
By (5) and $j\ge2m+2l+6$, the logarithm of the norm is in $p^{l+1}\mathcal O_{F_m}$. It is therefore the logarithm of a $p^l$ multiple of a point over the lower field. The difference is torsion, since a high $p$-power puts it in the injective range of the logarithm.

It follows that corestriction of the local Kummer image at height $l$ lies in the image of local torsion. This descends from the unramified enlargement by the norm, since the enlargement degree is a unit and the wild tower totally ramified. In the original completions the localized $p$-primary torsion has rank at most one modulo $p$, since $M$ has the rational line and the completions have no $\mu_p$. Only this bound on the number of generators will be used.

## 2. The size of the corestriction target

In $S_l(m)$ let $T_l(m)$ require at every $p$-place that the class be a Kummer class of local torsion. The coefficient inclusions $V_l\to V_{l+1}$ take these subgroups into one another, since on local Kummer images this is multiplication of the point by $p$. By §1 the image of $S_l(j)$ under corestriction lies in $T_l(m)$ at the indicated indices.

We claim that uniformly for all $l$,
$$
                   \dim_{\mathbf F_p}T_l(m)[p]
                                  \le h_0(m)+h_1(m)+O_t(s^2).             \tag{6}
$$
Up to codimension one these classes lift to $H^1(K_m,M)$ via the coefficient inclusion. The kernel of $p$ on cohomology can also contain classes whose reduction to $V_{l-1}$ comes from the boundary of $H^0(K_m,M)$ for $0\to V_{l-1}\to V_l\to M\to0$. We allow this possible exception by passing to a subspace of codimension at most one. More explicitly $p$ factors as projection $V_l\to V_{l-1}$ followed by inclusion into $V_l$. On the kernel of the projection the claim follows from the other exact sequence $0\to M\to V_l\to V_{l-1}\to0$. For $l=1$ no passage is required.

Choose a linear section to the resulting residual lifts. They are unramified away from $p,t$ since at good primes the whole coefficient action is unramified, so restriction on inertia detects classes injectively under coefficient inclusion. At each $p$-place their local image has dimension at most two. The target local torsion images have at most one generator and the kernel on residual cohomology comes from local invariants of $V_{l-1}$, also with at most one generator. There are $O(s^2)$ places over $p$ by the local index. We may therefore impose local vanishing at $p$ with the indicated cost. We may also impose unramifiedness at $t$, which has $O_t(s^2)$ places by the finite $e$ hypothesis, with bounded residual local cohomology dimension per place.

For the resulting residual space project to $\mu_p$ in $0\to\mathbf F_p\to M\to\mu_p\to0$. The image is unramified away from $p$ and zero at $p$. Its dimension is at most $h_1(m)$ by restriction to $L_m$ of prime-to-$p$ degree and class field theory. The kernel consists of additive classes unramified away from $p$ and zero there. Indeed $M$ is unramified away from $p$, and the map from additive classes at $p$ is injective since there are no local $\mu_p$. Thus the kernel has dimension at most $h_0(m)$. This proves (6).

## 3. One annihilator for all the lifts

Use the short exact sequence
$$
                0\longrightarrow V_l\longrightarrow V_{l+1}
                               \longrightarrow M\longrightarrow0 .
$$
It is exact with the Kummer conditions in the sense required for the finite-module Cassels–Tate pairing. Indeed reduction maps the middle local conditions onto the residual ones. The pullback under the inclusion gives precisely the height-$l$ conditions, by the Kummer sequences mapping to the same ambient abelian variety. The self-dual conditions on $V_l$ follow by local duality and the self-adjoint projection, as in §2 of [the obstruction theorem](R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field.md). The same argument applies at every height.

Write $P_{l,m}$ for the resulting pairing of $S_1(m)$ with $S_l(m)$ via the Weil pairing. We use Morgan–Smith, [Field change for the Cassels–Tate pairing and applications to class groups](https://doi.org/10.1007/s40993-024-00545-2), Theorem 2.1, formula (2.5) and Corollary 4.9(2). The left kernel is the image of $S_{l+1}(m)$. Restriction of local points preserves the Kummer conditions at the middle height, so
$$
              P_{l,j}(\operatorname{res}a,b)
                               =P_{l,m}(a,\operatorname{cor} b).
$$
Moreover $P_{l,m}(a,z)=P_{l+1,m}(a,\iota z)$ for $\iota:V_l\hookrightarrow V_{l+1}$. Indeed use the map of exact sequences from the higher to the lower one given by projection on the first two terms and identity on the last. Dual projection is inclusion under the compatible Weil forms.

Take the annihilator of $T_l(m)$ on the left at each $l$. These subspaces decrease by the last identity and the inclusions of §2. Each has codimension bounded by (6), since the pairing values are killed by $p$ and a finite abelian $p$-group has equal dimensions of its quotient modulo $p$ and its subgroup killed by $p$. Their intersection $U_m$ has the same bound. This proves (1), and the corestriction identity with §2 proves (2).

## 4. The numerical consequences

We have
$$
                         h_1(m)=\dim X_m^0-1-n a_m .                       \tag{7}
$$
Indeed use Galois cohomology unramified outside $p$ and infinity. By Poitou–Tate the second cohomology with trivial $\mathbf F_p$ coefficients is dual to the locally zero $\mu_p$ classes, since the local second cohomology is zero by absence of $\mu_p$ at $p$. The latter classes have exactly dimension $h_1(m)$ by prime-to-$p$ descent through $L_m$ and class field theory. The global Euler characteristic for the trivial module is $-n a_m$ since $K_m$ is totally imaginary. This gives (7). Here $X_m^0$ denotes additive characters unramified outside $p$, as in [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md). For the duality and Euler characteristic use Milne, [Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/ADTnot.pdf), Chapter I, §§4–5.

The finite and splitting tests remove at most $4a_m+O_t(s^2)$ from $X_m^0$ by (1) there and the count at $t$. The additive inclusion into full cohomology is injective by absence of $\mu_p$. This proves (3) from (1) and (7).

Restriction to $K_j$ on $S_1(m)$ has kernel dimension at most three for large $m$. Indeed $M^{G_{K_j}}$ is the rational line. The inflation kernel thus comes from characters of $\operatorname{Gal}(K_j/K_m)$, which has three generators by the principal tower calculation. The Kummer sequences show that the image of $S_{l+1}(j)$ in $S_1(j)$ has dimension at most the sum of the localized Mordell–Weil rank, one for the possible torsion, and
$$
                  \dim_{\mathbf F_p}p^l
                      \big(\Sha(K_j,J_t)[p^{l+1}]_{\mathfrak m_t}\big).
$$
The last dimension counts independent cyclic groups of order $p^{l+1}$ by lifting a basis of the displayed image. This proves the rank assertion, absorbing the bounded errors.

Finally intersecting with $U_m$ costs at most (1) on the image of any subspace of $S_1(m)$. Applying this to the map from $\mathcal C_m$ to $Q_{t,m}$ proves (4) by the lower-limit theorem. Applying the same argument to the further quotient in (1) of [the subfields theorem](R2119-nondivisible-classes-modulo-the-sum-from-all-subfields-of-index-divisible-by-the-exceptional-prime.md) gives the lower bound
$$
                     \left((1-p^{-2})/6-4/p-o(1)\right)a_m-h_0(m)-h_1(m)
$$
even modulo the sum of fixed classes for all subfields of index divisible by $p$. Divisibility of the restricted Tate–Shafarevich classes follows directly from (2) and the Kummer diagram, in which reduction acts on these classes by $p^l$. No finiteness of a Tate–Shafarevich group is used.
