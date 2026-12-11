# Full lifts finite away from the exceptional prime at all sufficiently high depths

Use [the multiplicative tower](R2119-exact-multiplicative-descent-throughout-the-noncyclic-tower.md) and [the higher rank alternative](R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level.md) at a noncyclic second field. Use $i\ge2$, $A=p^{i-2}$, $\delta=\tau^A-1=T^A$ on the $i$-th sphere. Keep one indicated auxiliary sibling type at a time. If $v_\ell(j(E))<0$, put
$$
                              e_\ell=v_p(-v_\ell(j(E))).
$$
Let $g_r$ be the projective $p$-adic Frobenius at the auxiliary prime $r$ of good reduction, and $f_r$ its order modulo $p$. Use $e_r$ for the largest integer $e$ with $g_r^{f_r}=1\bmod p^e$, allowing infinity. Since $E$ has good reduction at $r$, this label does not overlap the preceding ones.

**Theorem.** Suppose $i$ differs from every finite $e_\ell,e_r$ just defined. Every class of $F_{\mu,i}$ has a global full residual lift over $H_i$ that is locally Kummer at every place away from $p$. The lift can be chosen so that it belongs after restriction to the full Selmer group over $H_{i+1}$ and to $B_{i+1}+\bar S_i$ there. The exceptional set of indices is finite for each fixed pair and auxiliary prime and is independent of the auxiliary depth. The theorem leaves the full local test over $H_i$ at $p$ open.

## 1. Lifts supported over one initial line

Fix an initial line $x$ and a multiplicative row $h=\sum h_u\beta_u$ on the $i$-th sphere supported over $x$ with $\sum h_u=0$. Write
$$
       G_i=\operatorname{Gal}(H_{i+1}/H_i),\qquad
       K_x=H_{i+1}^{\ker\ell_x}
$$
where $\ell_x$ is the translation functional on $G_i$. It is independent of the intervening path in the normalized initial frames. Thus $K_x/H_i$ is cyclic of degree $p$. There exists a lift $\widehat h$ to $H^1(H_i,M)$ whose restriction to $H_{i+1}$ is a sum of actual marked classes at vertices $u$ over $x$, plus sums of the form
$$
                 \sum_{a\bmod p} d_{u,a}\lambda_{u,a},
                    \qquad \sum_a d_{u,a}=0                                \tag{1}
$$
over the children of a single $u$. Here the last derivatives are at level $i+1$.

In fact the corrections $X'_u$ in §5 of [the high additive test](R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower.md) use a polynomial of degree $p-2$ in the child label, whose sum is zero. The cross contributions to the change of $\sum h_u X'_u$ vanish because of the row sum. Its remaining change is a multiple of $\ell_x$ supported on subtree $x$ and can be canceled using the indicated linear child sums there. These also have sum zero. The resulting invariant sum descends by the inflation-restriction argument of that section. This construction requires only the row-sum condition.

In the restriction to $K_x$, the same formula using (1) holds. The marked points at $u$ are already defined there by the projective frame action. The individual derivatives in (1) use a transverse point of $E_u[p]$ determined by its line and dual image, so the pointed Kummer formulas give their descents there on adjoining the initial scalar frame and descending as usual. The identities after restriction to $H_{i+1}$ identify the classes over $K_x$ itself. Indeed all maps are on the same nontrivial auxiliary sibling types and the restriction kernel on full residual cohomology is inflated from projective data on the constant line $C$. This kernel has trivial auxiliary action by independence. The same argument will be used at $H_{i+2}$. It concerns the global maps on sibling types, before localization.

## 2. The local condition over $K_x$

Each lift in §1 is locally Kummer over $K_x$ away from $p$. We check the assertion for (1). Use [the derivative difference theorem](R2119-all-auxiliary-primes-and-depths-for-additive-differences-over-an-initial-line.md). Its formulas for two derivatives on the same initial subtree were proved with the full projective field through their level. In the present case the stronger assumption of a common immediate parent permits the smaller field $K_x$.

First take the place $r$. The extension to $H_{i+2}$ here is unramified since the auxiliary field is fixed and $E$ has good reduction at $r$. The group $\operatorname{Gal}(H_{i+2}/K_x)$ fixes the children above $u$ and acts by translations in their terminal frames. The translation functional is identical for these children. To see this, write an element modulo scalars as $1+p^i Z$ in an adapted initial basis and parametrize the children by the directions $(1,t)$ differing by multiples of $p^i$. The lower-left entry in the adapted basis $(1,t),(0,1)$ before rescaling by the path is
$$
                      p^i(Z_{21}+(Z_{22}-Z_{11})t-Z_{12}t^2).
$$
It is divisible by $p^{i+1}$ since the children are fixed, and its variation with $t$ is divisible by $p^{2i}$. After division by $p^{i+1}$ this makes the residues equal since $i\ge2$. Changes of the normalized lifts of the adapted basis preserve the terminal translation because the common initial generator and determinant are fixed. The diagonal entries are one modulo $p$ and the other off-diagonal entry disappears under the path rescaling, giving precisely the claimed translations.

Thus the relative cocycle of §1 of the derivative difference theorem holds over $K_x$ for each child with the same translation parameter. More explicitly choose a translating element $\sigma$ with parameter one on these frames, available in the last principal group. On the actual marked point $X$ at a child use the integral polynomial
$$
                  U=\frac{(\sigma-1)^{p-1}-\sum_{b=0}^{p-1}\sigma^b}{p}X .
$$
For an element with parameter $b$ the relative Weil–Châtelet cocycle is $-\sum_{h=0}^{b-1}\sigma^h U$. This construction works also for the present relative group because its action on each $X$ factors through that translation parameter. The universal derivative identity agrees over $K_x$ by §1. For ordinary reduction at $r$ the components of the translated points agree for the same sibling input at every such child by §2 of the derivative difference theorem. Consequently the cocycle of (1) has zero component and gives zero in local Weil–Châtelet cohomology by unramified reduction to components. At supersingular reduction each individual pointed character is zero at $r$ by §3 there, which uses only the scalar frame and the transported prime-to-$p$ data.

At a finite $\ell\ne p,r$ with potentially good reduction the extension to $H_{i+2}$ is unramified after a prime-to-$p$ extension for good reduction. The classes become actual Kummer at $H_{i+2}$, hence are unramified already and locally Kummer since the supporting factor has good reduction. At a denominator prime use the split Tate and scalar base changes in §4 of the derivative difference theorem. The original parameter valuation is divisible by $p^i$ over $H_i$ and remains so after the initial auxiliary path. For a multiplicative initial line it is therefore divisible by $p^2$ at the parent $u$, which suffices in the pointed valuation formula. For a nonmultiplicative initial line, the reverse kernel at $u$ is multiplicative. All outward generators above $u$ differ by this kernel and have identical component fractions, also after any given scalar diamond operation. Hence their pointed valuations are identical. In either case (1) is unramified and satisfies the local condition. The archimedean assertion is automatic.

## 3. A lift independent of the place

Every nonroot row in the multiplicative theorem can be written as $\delta^3 h$ with $h$ as in §1, allowing a sum over initial lines. Indeed its $T$-order on the sphere permutation module is at least $3A+1$ by the exponents of that theorem for large $p$, also at $i=2$. Factor out $T^{3A}$ before passing to the quotient by the constant relation. Use the global lift
$$
                                 \delta^3\widehat h .                      \tag{2}
$$
The root already has a Kummer lift. Since (2) belongs after restriction to $B_{i+1}+\bar S_i$, it differs from the lift in §2 of the higher rank alternative by an additive element of $B_i$ over $H_i$. Indeed the difference is additive after restriction, lies in the additive kernel of the marking module, and is fixed over $H_i$. The rooted orbit calculation and injectivity of restriction on sibling types give this assertion as in that proof. Thus (2) becomes full Selmer over $H_{i+1}$ once the contributions of all the initial subtrees are summed for the given finite multiplicative row. It remains to prove finiteness for (2) away from $p$ over $H_i$ itself.

Let $v$ be a finite place away from $p$ and let $g$ in the decomposition group at $v$ belong to the terminal group $\operatorname{Gal}(H_i/H_{i-1})$. Write $Z_g$ for its leading matrix. Suppose
$$
                                \ell_x(Z_g)\ne0 .
$$
Then some power $g^c$ acts on the entire $i$-th sphere subtree over $x$ as $\tau^A$, because both act by final translation with a common parameter on that subtree. Put $\epsilon=g^c-1$. The operators $\delta,\epsilon$ commute since the terminal group is abelian. On the global class of §1,
$$
           \delta^3\widehat h-\epsilon^2\delta\widehat h
                        =\delta(\delta+\epsilon)(\delta-\epsilon)\widehat h .
$$
The class $(\delta-\epsilon)\widehat h$ has zero multiplicative projection. It belongs to $B_i$ by the same marking-kernel and restriction argument just used. Thus the right hand side lies in $TB_i$ and is finite away from $p$ already over $H_i$ by the derivative difference theorem.

On the other hand $\epsilon^2$ annihilates the local full cohomology modulo the Kummer subgroup. Indeed this quotient has dimension at most two over $\mathbf F_p$. For $v\nmid r$ it injects into $H^1(I_v,M)$ by good reduction and unramifiedness, and tame inertia at residue characteristic different from $p$ has cyclic pro-$p$ quotient. At $v\mid r$ the quotient is $H^1(H_{i,v},C)$ by the split torus calculation in §1 of [the fixed-field theorem](R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md), of dimension at most two by local reciprocity. The decomposition element $g$ has order dividing $p$ and preserves the local condition, so its difference from one has square zero on this quotient. This proves the assertion at $v$ in the displayed case.

There is a second sufficient condition. At a place away from $p,r$ it suffices that $K_x/H_i$ be unramified locally, and at $r$ it suffices that the local extension be trivial. In fact §2 then implies the result for $\widehat h$ itself, by unramified restriction at good places. The same holds for all translates occurring in (2): $\tau^A$ fixes $x$ and preserves $K_x$ because its conjugation on $G_i$ is trivial. Thus the same unramified or trivial behavior holds at the translated places.

## 4. Verifying the alternatives

At a place of potentially good reduction away from $p,r$ the relative $p$-extension is unramified by prime-to-$p$ potential good reduction. At a true denominator place the split Tate inertia in the projective tower is unipotent with parameter divisible by exactly $p^{e_\ell}$ at its first nonzero grade, by the Tate parameter formula. Passing to the auxiliary data has prime-to-$p$ cost and does not change this exponent. If $e_\ell\ge i+1$ there is no relative inertia. If $e_\ell<i$, a suitable power of the inertia generator gives an element $g$ of the last layer at $H_i$ with nonzero leading matrix along this unipotent direction. The same direction gives the next relative inertia at $H_{i+1}$. When $\ell_x(Z_g)=0$ it acts trivially on $K_x$ over $H_i$, and otherwise the first case of §3 applies. The assumption excludes the intervening value $i$.

At $r$ the relative extension is unramified and comes from the projective Frobenius. The fixed auxiliary data can be imposed by taking a further prime-to-$p$ power. If $e_r\ge i+1$, including infinity, the relative extension splits locally at level $i+1$ over $H_i$, since the order of the residual Frobenius is prime to $p$. If $e_r<i$, take powers of $g_r^{f_r}$ as above. The last group at $H_i$ contains a decomposition element with its leading direction, and the next relative decomposition group has that same direction by the congruence rule for $p$-th powers. Again either the functional is nonzero or $K_x/H_i$ splits locally. This proves the theorem.
