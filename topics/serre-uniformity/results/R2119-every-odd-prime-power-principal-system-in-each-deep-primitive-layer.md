# Exact odd prime-power angular spectra in a primitive Mordell–Weil layer

Let $p>73$ be prime, $X=X_{\rm ns}^+(p)$, $J=\operatorname{Jac}(X)$, and $g_0=g(X_0(p))$. Let $V\subset J(L)\otimes\mathbf Q$ be a good-Hecke-stable subspace over a finite extension of $\mathbf Q$. Denote its integral good-Hecke image by $A$. Assume a surjection of unital good-Hecke algebras $A\twoheadrightarrow R_p$, respecting all $T_q$ for $q\ne p$, where $R_p$ is the good-Hecke image on the original supersingular component quotient $C_p$. In particular, take $V=V_k$ to be the span of actual isogeny target differences of siblings in a sufficiently deep primitive layer of a full projective auxiliary division tower. The [geometric surjection in that case](R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer.md) is obtained by the full supersingular specialization, generation by siblings at one place, descent of torsion to $\mathbf Q$, and vanishing of the integral coinvariants of the sibling augmentation.

**Theorem (proved).** For any odd $s\mid p-1$, write $s^v\Vert p-1$. Then **every characteristic-zero newform of level $p^2$ with trivial nebentypus and unordered principal-series inertial characters $\{\alpha,\alpha^{-1}\}$ of exact order $s^j$, for each $1\le j\le v$, acts on $V$.** This includes every embedding of every coefficient field. The number of distinct normalized eigenforms at exactly this order is
$$
\frac{\varphi(s^j)}2\Bigl(g_0-1+\mathbf 1_{s=3,\ j=v}\Bigr).
$$
There is no condition on the Merel number. For a primitive full $r$-division layer satisfying the depth hypothesis of the linked theorem, each surviving normalized eigenform contributes the whole complex Galois representation $\mathbf C[\mathbf P^1(\mathbf Z/r^k)]\ominus\mathbf C[\mathbf P^1(\mathbf Z/r^{k-1})]$, of degree $r^k-r^{k-2}$. Each rational eigenform orbit contributes its coefficient-field degree times this dimension.

## The trace element and the determinant bound

Complete $A$ at $s$. It is a finite torsion-free $\mathbf Z_s$-algebra whose generic fibre is a product of fields indexed by the occurring $s$-adic eigenpackets. This follows from the semisimple good-Hecke action and multiplicity one. Let $R=R_p\otimes\mathbf Z_s$. Retain in $A\otimes\mathbf Z_s$ the product $A'$ of the completed local factors above the maximal ideals in the support of $R$. Thus $A'\twoheadrightarrow R$ and some characteristic-zero factors may have been omitted. The finite quotient $R$ is also the image of the prime-level cuspidal Hecke algebra on $C_p$. By the [integral component calculation](R2119-the-integral-good-hecke-image-on-the-full-component-quotient.md),
$$
\operatorname{length}_{\mathbf Z_s}R
=v(g_0-1)+\mathbf 1_{s=3}.
$$

Take a lift $\tau$ in inertia at $p$ of a generator of the tame inertia quotient. The simultaneous trace of $\tau$ in the two-dimensional $s$-adic representations of all forms acting on $A'$ defines $Z\in A'$. To see the compatibility with the map to $R$, take simultaneously the $s$-adic representations of all the level-$p$ forms. For each precision, choose by Chebotarev a good prime whose Frobenius is conjugate to the image of $\tau$ in the common finite residual quotient at that precision. These $T_q$ converge coordinatewise to the simultaneous trace. Orders in their generic fibres are closed and finite over $\mathbf Z_s$, so the limits belong to the respective orders. The integral good-Hecke quotient maps are continuous, and each level-$p$ form has Steinberg type with unramified twist at $p$ and inertia trace $2$. Hence $Z$ maps to $2$ in $R$.

Every form on $J$ has conductor exactly $p^2$ and trivial nebentypus by the nonsplit-normalizer/Fricke-plus newspace Hecke correspondence. In particular at $p$ no wild inertia can act nontrivially. Indeed its finite image inside determinant one has no common fixed vector if it is nontrivial (finite-image semisimplicity and determinant one); the Artin conductor would then be at least $2$ plus a positive Swan conductor. Tame inertia therefore has eigenvalues $\zeta,\zeta^{-1}$ roots of unity in the Weil–Deligne semisimplification. Frobenius preserves this unordered pair, and its order divides $p-1$ or $p+1$. An unramified inertia semisimplification would give conductor at most one, even with nonzero monodromy. In every factor of $A'$, $Z\equiv2$ in its residue field, because the completed factor lies over the support of $R$ and $Z$ has image $2$ there. Thus the reductions of both roots coincide with $1$. The prime-to-$s$ part of $\zeta$ is trivial and its order is exactly $s^j$ for some $1\le j\le v$, since $s$ is odd and $s\mid p-1$. The two eigenvalues are distinct and fixed separately by arithmetic Frobenius, so monodromy vanishes and the type is a tame principal series, with character pair of the indicated order.

Set $d_j=\varphi(s^j)/2$. For primitive $\zeta$ of order $s^j$, one has
$$
v_s(\zeta+\zeta^{-1}-2)=2v_s(1-\zeta)=1/d_j
$$
with $v_s(s)=1$. Write $N_j$ for the sum of the degrees over $\mathbf Q_s$ of the fields of that type in $A'\otimes\mathbf Q_s$. Multiplication by $Z-2$ is injective on $A'$, and by the determinant-index formula on a full $\mathbf Z_s$-lattice,
$$
v(g_0-1)+\mathbf 1_{s=3}
\le \operatorname{length}_{\mathbf Z_s} A'/(Z-2)A'
=\sum_{j=1}^v N_j/d_j.                                    \tag{1}
$$
The inequality uses the surjection onto $R$. No normality of the good-Hecke order or compatibility of its idempotents in characteristic $s$ is needed.

## The exact capacity at each angular order

For a fixed unordered pair choose one ordering $\alpha$, regarded as a Dirichlet character modulo $p$ via local reciprocity. Twisting by $\alpha$ identifies the full space of systems of this inertial type with the systems in weight two and primitive nebentypus $\alpha^2$ at level $p$. Indeed twisting the two distinct characters by $\alpha$ leaves one unramified and one of conductor $p$, so the conductor exponent becomes one. Conversely a level-$p$ form of this nebentype must have tame principal local parameter with one ramified character, because its central character has conductor exponent one. Twisting back gives exactly the indicated unordered inertial type; the conductor away from $p$ is unchanged. All such forms belong to the normalizer-plus space. For instance the product of the two prime-conductor Gauss factors for the inverse character pair gives local root sign $\alpha(-1)=1$ when twisting back to trivial central character, so the $p^2$ Fricke sign is plus. Equivalently, in the finite induced representation the nonsplit torus acts transitively on the split lines and its one invariant vector is normalizer invariant precisely for $\alpha(-1)=1$. Distinct inverses give the same pair, so there are $d_j$ unordered pairs.

Compute $\dim_{\mathbf C} S_2(\Gamma_0(p),\alpha^2)$ using the degree-$s^j$ cyclic diamond subcover $Y_j\to X_0(p)$ of $X_1(p)\to X_0(p)$; let $Y_0=X_0(p)$. Each cusp has trivial inertia (the generator or its negative of a cyclic subgroup gains no extra width at a cusp at prime level). Away from the cusps the sole possible inertia groups in the full diamond cover have orders two and three, at the elliptic points of these orders. Thus $Y_j\to X_0(p)$ is étale if $s\ge5$. If $s=3$, there are two order-three elliptic points on $X_0(p)$ since $p\equiv1\bmod3$: an automorphism of order three preserves precisely its two eigenlines in $E[p]$. Its image on a generator of either such line, modulo the central sign, has exact order three. In a cyclic group of 3-part $3^v$ this order-three subgroup is killed in every degree-$3^j$ quotient for $j<v$ and survives at $j=v$. At $j=v$ these two points have ramification index three and exhaust ramification.

All primitive diamond characters of a fixed order have equal multiplicity in holomorphic differentials because the modular curve and diamond operators are defined over $\mathbf Q$ and $H^0(Y_j,\Omega^1)$ is obtained by scalar extension from $\mathbf Q$. The nonprimitive subspace is the pullback of $H^0(Y_{j-1},\Omega^1)$ by descent in characteristic zero. Riemann–Hurwitz now gives
$$
g(Y_j)-g(Y_{j-1})=\varphi(s^j)\Bigl(g_0-1+\mathbf 1_{s=3,\ j=v}\Bigr).
$$
Indeed the extra contribution to $g(Y_v)$ at $s=3$ is $2\cdot3^{v-1}=\varphi(3^v)$. Since squaring preserves exact order for odd $s$, the dimension for the chosen $\alpha^2$ is the parenthesized quantity. Consequently
$$
N_j\le d_j\Bigl(g_0-1+\mathbf 1_{s=3,\ j=v}\Bigr).
$$
Summing these bounds divided by $d_j$ recovers exactly the left side of (1). Every inequality is therefore an equality. Each $N_j$ exhausts the entire set of geometric eigenpackets available at its order; this proves the theorem. It also proves $A'/(Z-2)A'\simeq R$ as rings by equality of lengths.

## Scope and references

The proof only requires the good-Hecke quotient and hence works on any Mordell–Weil construction giving that same quotient. It does not prove an upper bound for $p$. It supplies a way to select a specific characteristic-zero factor before applying a global rank obstruction; over a deep projective division field, no such rank bound follows from residual congruence alone.

For the level-$p^2$ correspondence see I. Chen, *The Jacobians of non-split Cartan modular curves*, Proc. London Math. Soc. 77 (1998), 1–38, and B. de Smit and B. Edixhoven, *Sur un résultat d'Imin Chen*, Math. Res. Lett. 7 (2000), [arXiv:math/9911271](https://arxiv.org/abs/math/9911271). For compatible representations and local types use P. Deligne, *Formes modulaires et représentations l-adiques*, Séminaire Bourbaki 355 (1969), and H. Carayol, *Sur les représentations l-adiques associées aux formes modulaires de Hilbert*, Ann. Sci. ENS 19 (1986), 409–468. The geometric and integral inputs here are the linked layer theorem and integral component calculation, which use the supersingular correspondence of M. Emerton, *Supersingular elliptic curves, theta series and weight two modular forms*, [Theorems 0.5 and 0.6](https://www.math.uchicago.edu/~emerton/pdffiles/two.pdf).
