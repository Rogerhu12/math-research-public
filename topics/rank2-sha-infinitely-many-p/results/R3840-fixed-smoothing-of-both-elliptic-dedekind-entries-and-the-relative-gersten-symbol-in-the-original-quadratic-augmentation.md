# R3840 — Fixed smoothing of both elliptic Dedekind entries and the relative Gersten symbol in the original quadratic augmentation

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-fixed-smoothing-of-both-elliptic-dedekind-entries-and-the-relative-gersten-symbol-in-the-original-quadratic-augmentation.md)。以下保留全部证明正文。

# Fixed smoothing of both elliptic Dedekind entries and the relative Gersten symbol in the original quadratic augmentation

Let $K=\mathbf Q(\sqrt{-3})$ and $E:y^2=x^3+225$. Work with the fixed Betti cycle, the old finite tests, and the split auxiliary conductor $q$ of the [two elliptic Dedekind entries](../notes/2026-12-14-a-fixed-rational-betti-cycle-and-two-elliptic-dedekind-factors-for-the-actual-prime-conductor-second-modular-symbol.md). Let $\Delta$ be its odd cyclic tame quotient of order $n=p^a$, let $I$ be the augmentation ideal in $\mathbf Z_p[\Delta]$, and take $p>3$. This note identifies the analytic kernel with a relative Steinberg symbol at two independent tangent vectors. Its ordinary finite étale symbol vanishes even when the original quadratic coefficient is a unit.

## A fixed integral smoothing on the angular table

Use the ordering in which the group basis element at a pair $(x,y)$ is $[D(x,y)]^{-1}$, where $D$ is the reduction at $q$ of the alternating determinant of the two rational coordinate columns. Choose one integer $c>1$, prime to $6$, congruent to $1$ modulo a common modulus for the fixed old residue data in every rectangular coset decomposition of the finitely many edges. This includes any fixed lattice denominators after homothety. Exclude the fixed primes of $6c(c-1)$ and omit auxiliary conductors dividing the fixed data. On each elliptic lattice write $Z=E_1^*$ and set
$$
 L_c(z)=c^2Z(z)-cZ(cz)=\partial\log\theta_c(z),\qquad
 \operatorname {div}\theta_c=c^2[0]-\sum_{U\in E[c]}[U].
$$
For instance take the inverse division function. Its logarithmic derivative is the displayed combination by the sigma distribution, or by comparing simple polar terms and the odd symmetry. The antiholomorphic terms cancel since $c$ is real.

Replace separately the two conjugated $Z$ entries of the Betti formula by conjugated $L_c$ on their own lattices. On nontrivial angular rows this multiplies the group-valued answer by
$$
                         V_c=(c^2-c[c])^2.                         \tag{1}
$$
Indeed multiplication by $c$ is a permutation of the residue labels on each $q$-part, it fixes the old labels and $D(cx,y)=cD(x,y)=D(x,cy)$. After reindexing $[D(c^{-1}x,y)]^{-1}=[c][D(x,y)]^{-1}$. The same identity holds after each fixed edge transformation, with its unchanged scalar determinant factor. This proves (1) directly for every finite sum of entries, before combining edges. It also proves the identity for any translate of a centered row. Under the opposite basis convention invert $[c]$. All contributing arguments have a nonzero $q$-component, so they avoid $E[c]$ and zero. The argument permits an argument whose $q$-component is killed by one of the two primes above $q$.

On the true table the trivial augmentation is zero and the linear augmentation vanishes. The sum-zero centered quadratic row of the Betti formula computes its degree-two coefficient without cusp terms. Translations and their linear combinations preserve sum zero, so (1) applies to that row. Equivalently take all nontrivial finite Fourier transforms, supply the true augmentation zero, and invert Fourier transform. A possible undetermined constant multiple of the norm in the uncentered bare lattice formula is annihilated by every centered row. The fixed Gauss and Euler normalizations commute with (1). In $I^2/I^3$ the answer multiplies by $(c(c-1))^2$. This is a unit outside the stated fixed primes, also at every angular depth. There is no need to invert a conductor-dependent smoothing scalar.

## The tangent and finite Kummer images of the same symbol

On the product of the two elliptic curves take the rotation symbol
$$
                    \{\theta_c(X),\theta_c(Y)\}.
$$
Its horizontal and vertical Gersten boundaries are the signed multiplicities of the two theta divisors times the restriction of the function in the other coordinate, with inverse if one reverses the tame-symbol convention. For example, for the convention $(-1)^{v(f)v(g)} f^{v(g)}/g^{v(f)}$ the boundary on a vertical component of multiplicity $m$ in the first divisor is $\theta_c(Y)^{-m}$. On the corresponding horizontal component in the second divisor it is $\theta_c(X)^m$. This specifies the index of the symbol in the Gersten complex. The form $d\log\theta_c(X)\wedge d\log\theta_c(Y)$ on the complement of those divisors has coefficient $L_c(X)L_c(Y)$ on the product invariant frame. The Betti expression uses its complex conjugate.

More precisely, take any field $k$ of characteristic zero containing the marked points and coefficient data. Put $A=k[s,t]/(s^2,t^2)$. At a contributing pair $(U,V)$ use the first-order lifts with increments $s,t$ in their respective invariant frames. Ratios against the evaluations at $U,V$ have exact values $1+sL_c(U)$, $1+tL_c(V)$. Their relative Milnor symbol, obtained by subtracting the two axes and adding the origin, is
$$
               \{1+sL_c(U),1+tL_c(V)\}\in K_2^M(A).               \tag{2}
$$
The coefficient of $ds\wedge dt$ in its logarithmic differential, reduced at the origin in $\Omega^2_{A/k}\otimes_A k$, is exactly $L_c(U)L_c(V)$. This operation takes the fiber of the module of differentials. The pullback of the form to $\Omega^2_{k/k}$ instead vanishes.

For every $n$ each entry of (2) is itself an $n$th power in $A^\times$, with roots $1+sL_c(U)/n$ and $1+tL_c(V)/n$. Consequently (2) maps to zero even in $K_2^M(A)/n$. The whole product-rule subtraction has zero finite étale Chern class in characteristic zero. This calculation is over the field of definition of the marks. It does not use an algebraic closure to trivialize their arithmetic at the reduced point. It also follows from topological invariance of the small étale site under nilpotent thickenings. Ordinary cycle groups modulo rational equivalence likewise use integral closed subschemes of the reduction and their function fields. A direct ordinary Chow pullback to this infinitesimal point followed by reduction contains no additional tangent parameter. These assertions concern (2); they impose no vanishing on a relative regulator on a smooth family with extra boundary or path data. See [Stacks Project, §59.45](https://stacks.math.columbia.edu/tag/04DY).

## The remaining comparison in its coefficient line

Fix the tame discrete logarithm and its augmentation generator. For a cyclic group of order $n$, $(g-1)^2$ gives $I^2/I^3\simeq\mathbf Z_p/n$; this follows directly by multiplying the relation $(1+X)^n-1$ by $X$ and taking degree two in $I^2$. Use the fixed arithmetic pairing frames of the [two-point rotation symbol](../notes/2026-12-14-the-two-actual-kummer-symbols-in-the-matching-bianchi-satake-character-and-a-conjugate-commutator-for-the-squared-weil-regulator.md). On the full-division identity branch, denote the resulting scalar of the squared Weil determinant at Frobenius $s_q$ by $W_{q,n}$. Denote by $B_{q,n}^{(c)}$ the centered moment of (2) **taken by its tangent coefficient**, with the Betti, Euler, Gauss and fixed period calibrations above. These normalizations give the true analytic second symbol multiplied by $(c(c-1))^2$.

The unresolved cross-prime assertion on this branch is the existence of one nonzero fixed rational scalar, or one nonzero fixed algebraic scalar with coherently specified coefficient embeddings, $C$, such that
$$
              B_{q,n}^{(c)}=(c(c-1))^2 C\, W_{q,n}
                         \quad\text{in } I^2/I^3                  \tag{3}
$$
at all retained $p$ and all full-division test conductors. A common nonzero scalar is a unit outside fixed primes. Together with the identity-branch regulator test this would force the original scalar to be a unit there. The [order-89 witness](../notes/2026-12-14-positive-density-unit-second-modular-symbols-at-eighty-nine-on-the-actual-identity-frobenius-branch-of-arbitrarily-high-depth.md) prevents an identically zero comparison when that witness branch is included.

The known arithmetic primitive instead takes $\theta_{\bar\pi^a}$ at split $p$ and translates by an actual torsion point. Its evaluations on two true degree-zero divisors give the two point Kummer entries, its primary cup vanishes, and its secondary conjugate commutator gives $W_{q,n}$. Prime-to-$p$ smoothing cannot replace that Weil function even in the function field modulo $n$th powers, by the divisor pushforward in the cited rotation calculation. A proof of (3) therefore needs a secondary comparison retaining both boundary primitives and tangent evaluations, or a different arithmetic realization of the analytic moment. The fixed smoothing proves that the two analytic entries are actual derivatives of the Gersten rotation generator; passage to its absolute mod-$n$ symbol loses precisely the entries in (2).
