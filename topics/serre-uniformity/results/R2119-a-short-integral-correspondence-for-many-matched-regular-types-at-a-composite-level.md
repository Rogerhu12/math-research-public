# A short integral correspondence at a composite marking, allowing a spherical auxiliary place

**Proved.** Let $n$ be squarefree, and work on the full projective marking with all determinant components. Put $G=\prod_{r\mid n}\mathrm{PGL}_2(\mathbf F_r)$. Take a tensor $\rho$ of irreducible types as follows.

* At odd primes take regular principal or regular cuspidal types of trivial center.
* At 2, if present, allow either the sign of $S_3$ or the two-dimensional Steinberg type. The latter may arise from an unramified form.
* At least one factor must be cuspidal, counting the binary sign as cuspidal.

Let $P$ be a marking of a non-CM $E/\mathbf Q$ with $J=j(E)$, let $H\le G$ contain the actual image, and let $\xi:H\to\{\pm1\}$ be a character, possibly trivial. Its restriction to the actual image defines a Dirichlet character $\omega$ by pullback to $G_{\mathbf Q}$. Fix the cusp chart of the marked complex point using a standard fundamental domain for its underlying invariant. Write $u$ for the unitary projection to the first unipotent frequency in that chart, and $e_\xi$ for the orthogonal projection to the $\xi$-space in $\rho$. Suppose
$$
                       \operatorname{tr}_\rho(u e_\xi)\ge \kappa>0.  \tag{1}
$$
Here $u$ has rank one. The chart and the form of the mark may be chosen together, with the actual group written in that same marking.

Suppose that at least $t\ge1$ distinct normalized complex weight-two newforms $f$ of trivial central character with the indicated full-level type satisfy $L(f\otimes\omega,1)\ne0$. Count the systems with type exactly $\rho$ before taking coefficient conjugates. Use conductor exponent two at every regular or cuspidal place, and zero or one at 2 in the Steinberg-type case. Then
$$
       \boxed{\quad \log^+|J|
          \ll_\epsilon n\left(\frac{n^{1+\epsilon}}t
                             +\log(2n/\kappa)\right) .\quad}        \tag{2}
$$
All implied constants are independent of the number of primes and the subgroup. In particular this bounds the entire height for integral $J$.

The argument extends [R1947 §3](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) and [R1928 §§3–6](R1928-one-torsion-projection-full-j-height.md). Working before taking the subgroup quotient will handle a possible old vector, a nontrivial character, and a cusp whose orbit on that quotient need not be rational.

## 1. Spectrum and integral projectors

Write $X$ for the full projective marking, $\mathcal J=\operatorname{Pic}^0(X)$ (the product over components geometrically). The finite marking action is over $\mathbf Q$. The number of complex systems in type $\rho$ is at most $2\dim\rho\ll_\epsilon n^{1+\epsilon}$. Indeed away from the three branch values the fibre is the regular $G$-set, and lifting a two-loop spine gives cellular one-cochains $\mathbf C[G]^2$ as in R1928. Each system contributes at least one copy of the type, and $\dim\rho\le\prod_{r\mid n}(r+1)$.

We recall the precise spectral identification. The quotient by the product of the split diagonals is $X_0(n^2)$ via the two transverse neighbours. Each stated type has nonzero diagonal invariants. At odd $r$ these are one dimensional by the principal model or the cuspidal Whittaker basis. At 2 the diagonal is trivial. Thus no constituent of the selected types is missed by taking the $G$-span of the pullbacks from this quotient. At odd $r$ the regular types require exact local exponent two by restriction of a principal series to the maximal compact or by the depth-zero newvector description. At 2 the sign requires exponent two, and the standard representation occurs in the spherical permutation module or in its quotient by constants for an unramified Steinberg twist. In fact the only other local possibility of exponent two at 2 with trivial center and principal-congruence invariants is the cuspidal sign, since the residue multiplicative group is trivial. These are the same full-level identifications as in [the real quadratic theorem, §§3–4](R2119-an-absolute-bound-for-the-support-of-all-real-nonsplit-quadratic-relations.md). In particular all the selected simple factors are isogenous over $\mathbf Q$ to powers of the corresponding $A_f$. One can also see this by applying the rational translates of the split-diagonal pullback to the old and new degeneracy maps from the exact levels. Their images span the selected differentials by the diagonal-invariants argument. The maps commute with the Hecke operators away from $n$ and different newforms are distinguished there.

Let $\mathcal R$ be the orbit of the finite character of $\rho$ under coefficient conjugation, and $d=|\mathcal R|$. The central element
$$
      B=\sum_{\tau\in\mathcal R}\dim(\tau)
                        \sum_{g\in G}\operatorname{tr}_\tau(g^{-1})g
                              \in\mathbf Z[G]
$$
acts by $|G|$ on the selected orbit and by zero elsewhere. Its integrality follows by summing algebraic integers over the entire orbit. The operator norms on the Hodge spaces are polynomial in $n$, since $|G|\le n^3$. Moreover **$B$ annihilates every cusp as a divisor**. A cusp is fixed by a conjugate of the unipotent group at the chosen cuspidal place alone, by CRT on translations. The group sum over this stabilizing subgroup composes with $B$ to zero since there are no invariant vectors there. Multiplying the asserted divisor equality by the subgroup order therefore proves it in the free divisor group.

Write $s$ for the number of systems at one type in the orbit. This number is the same at every conjugate type. The total $D=sd$ counts distinct systems: the full-congruence representation of each newform has a unique selected type, also at 2 where the other spherical constituent is trivial. Mark as good the systems whose rational simple packet has torsion in the $\omega$-component over the field of $\omega$. This property only refers to the Mordell–Weil group tensored with $\mathbf Q$; it means the corresponding eigenspace vanishes. Each of the $t$ specified systems is good by [Kato, *p-adic Hodge theory and values of zeta functions of modular forms* (2004), Theorem 14.2(2)](https://www.numdam.org/item/AST_2004__295__117_0.pdf#page=120). Good systems are a union of coefficient orbits, with $t'\ge t$ at each type. These conjugation statements also follow from the rational marking and Hecke actions by conjugating the simultaneous equations defining the eigenspaces.

## 2. A short Hecke operator

The coefficient rows $(a_j(f))_f$ with $(j,n)=1$ and $j\le n^{O(1)}$ span the $D$ columns. Indeed all Euler factors at the odd primes of $n$ are one. If $2\mid n$, remove its Euler factor by replacing $f$ by
$$
    f(z)-a_2(f)f(2z)+2 f(4z)
$$
at an unramified place, by $f(z)-a_2(f)f(2z)$ at exponent one, and by $f$ at exponent two. All resulting forms have level dividing $n^2$. The depleted forms are independent by their distinct simultaneous away eigenvalues and first coefficient one. The valence bound at level $n^2$ proves the assertion. This step permits unramified input at 2 without presuming all original forms have zero even coefficients.

Choose $D$ independent rows and form the corresponding operators $B T_j$. The standard away Hecke operators on the full projective marking transport the marking by the isogeny and have eigenvalues $a_j(f)$ on the systems, as can be checked on the split-diagonal quotient and its translates. They are integral, and their norms are at most $\sum_{a\mid j}a$ by pullback and trace. Take the combinations of these $D$ operators with coefficients $0,\ldots,L$. In the $R=(s-t')d$ bad coordinates the possible images lie in a real box of radius $n^{O(1)}DL$, since all eigenvalues are real algebraic integers of polynomial size. Distinct such vectors have sup distance at least one: every conjugate of any nonzero difference is among these coordinates, and the algebraic norm is a nonzero integer.

As in R1947 §3, if $R>0$ choose $\log L=O((s/t')\log(2n))$ with $(L+1)^D>(1+ n^{C}DL)^R$ for a sufficiently large absolute $C$. Two vectors coincide on the bad coordinates. Subtracting gives a nonzero integral operator $V$ killing all bad systems and all systems outside the orbit. If $R=0$ take $V=B$. In either case
$$
                    \log(2+\|V\|)\ll(s/t)\log(2n).
$$
Since the operator is rational it is nonzero on a good system of the original type $\rho$ as well. These operators can be taken self-adjoint on the selected spectrum: the finite character projector is orthogonal and away Hecke over trivial central character is self-adjoint. Equivalently their transpose acts by the same scalars there.

## 3. A logarithm on the whole marking

Let $C$ now denote the cusp in the chosen chart, and set
$$
                   D_\xi=\sum_{h\in H}\xi(h)[Ph-Ch].
$$
This is of degree zero on each component. Since $B$ kills the cusp terms, $VD_\xi$ transforms under the actual Galois action by $\omega$, by changing the index of summation on the point terms. Here we write $V=B V_0$ with $V_0$ a combination of away operators, commuting with $B$, so the point-minus-cusp expression is already defined on degree-zero classes after applying $B$. By goodness the image is torsion and defined over a field of degree at most two. Take the least prime $l\ge5$ not dividing $n$, of size $n^{O(1)}$ by Bertrand's postulate. On the selected factors $F_l^2-T_l F_l+l=0$ in good reduction by Eichler–Shimura and the rational isogenies in §1. Reduction is injective on torsion over any local extension of degree at most two since $2<l-1$. As $F_l^2$ fixes the reduction of $VD_\xi$, the argument of R1928 §4 gives
$$
         W D_\xi=0,\qquad W=(T_l^2-(l+1)^2)V .
$$
By the Hasse–Deligne bound this changes no surviving system, and $\log(2+\|W\|)\ll(s/t)\log(2n)$.

For the archimedean argument we can suppose $x=\exp(2\pi i z/n)$ in the chart of $P$ satisfies $|x|\le1/4$, since otherwise $\log^+|J|\ll n$. The cusp width is $n$ and a disk of fixed radius about zero embeds for large $n$. Apply R1928 §5 on each connected component, whose degree is at most $|G|$. Any nonzero integral period on the full product has dual Hodge norm $\gg |G|^{-1}$, and the sum of the translated path logarithms of $D_\xi$ has norm $O(|H|\,|x|)$ by the disk mean-value estimate. Thus if $-\log|x|$ exceeds a sufficiently large constant times $(s/t)\log(2n)$, its image under $W$ is the zero vector: it is an integral period strictly below that lower bound.

Use one surviving system of type $\rho$. The normalized differential pulled back from $f(z/n)\,2\pi i\,dz/n$ has first coefficient one at the standard cusp and can be translated to the chart in question. Project to the selected type, using the standard representation at 2 if needed. This preserves the coefficient, because the discarded spherical constant has no primitive frequency. On that copy of $\rho$ the first coefficient functional factors through $u$. Applying $e_\xi u$ to this differential now gives first coefficient $\operatorname{tr}(u e_\xi)$ since $u$ has rank one. The zero logarithm just proved forces the path integral of this projected differential to vanish, because $W$ acts by a nonzero scalar there and the signed sum in $D_\xi$ supplies $|H|e_\xi$.

On $|x|=1/2$ its differential coefficient is $O(n^C)$ for some absolute $C$. Indeed the projectors have polynomially bounded sums of absolute coefficients, and the translated normalized pullbacks satisfy the short-matrix estimate of R1928 §6. For completeness the determinant can be corrected by the split diagonal, which fixes the original pullback. To lift a determinant-one matrix modulo $n$, choose a nonzero lower left entry $c\le n$ in its class and a lower right entry $d$ prime to $c$ in its class with $|d|\ll n^2$, avoiding one residue at each prime of $c$ not dividing $n$ by CRT. Complete the row by Bézout and adjust the top row by a multiple of the lower row modulo $n$. This gives polynomial size, so $\Im(\gamma z/n)\gg n^{-O(1)}$ on the circle and $|a_j(f)|\le2j$ suffices. Cauchy's estimate then gives an integral of the form $a_1 x+O(n^C |x|^2)$ with $|a_1|\ge\kappa$. It cannot vanish once $-\log|x|\gg\log(2n/\kappa)$ with sufficiently large constant. This bounds $-\log|x|$ by the sum of the two thresholds. Since $\log^+|J|\le -n\log|x|+O(1)$ in the cusp and $s\ll_\epsilon n^{1+\epsilon}$, adjusting $\epsilon$ proves (2).
