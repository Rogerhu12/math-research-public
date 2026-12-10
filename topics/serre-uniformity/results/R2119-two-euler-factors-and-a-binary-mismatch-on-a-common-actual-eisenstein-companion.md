# Two Euler factors and a binary mismatch on a common actual Eisenstein companion

**Proved.** Let $E/\mathbf Q$ be non-CM and $M=\mathbf Q(\sqrt{-3})$ an actual nonsplit-normalizer field. Assume $V=1$, where $V$ is the product of $q\ge5$ with positive odd valuation of $j(E)-1728$. Put
$$
 U=\prod_{\substack{q\ge5,\ v_qj(E)>0\\3\nmid v_qj(E)}} q,\qquad
 F=\mathbf Q(\sqrt{j(E)-1728}),\qquad D=|\operatorname{disc}F|.
$$
Allow $F=\mathbf Q$ and then $D=1$. Take any attained level $P=p^h$ with quotient $M$. More generally take a product $P=\prod_i p_i^{h_i}$ of attained levels with one common normalized companion
$$
                   E'[P]\simeq A_b[P],\qquad A_b:y^2=x^3+b^2
$$
for one rational quadratic twist $E'$ of $E$. A single level has such a comparison by the [single-factor theorem](R2119-a-single-factor-at-every-cubic-conductor-prime-from-the-original-three-division-module.md). The original and normalized binary modules coincide. Write $\gamma$ for either character of the cyclic binary splitting extension of $A_b$ over $M$, allowing the trivial character. Then:

* If $F\ne\mathbf Q,M$ and $\gamma\ne1$, one has $UD\gg_\epsilon P^{4-\epsilon}$.
* If $F=M$ and the binary cubic splitting fields of $E$ and $A_b$ over $M$ are nontrivial and different, one has $U\gg_\epsilon P^{4-\epsilon}$.

The complementary cubic conductor calculation extends [R2114's two-division comparison on the explicit parameter family](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md). The binary-sign comparison in the first assertion uses a quadratic and a cubic character on the fixed field, including moving (F). The thresholds may be ineffective. In the first case $D$ divides a fixed constant times the radical of the odd-width poles. Indeed $j-1728=c_6^2/\Delta$, the positive odd contacts at $q\ge5$ are absent, and negative odd valuations are exactly the odd-order poles. These primes and the positive radical $U$ are disjoint. Thus in either case the radical of $U\,\operatorname{den}(j(E))$ outside all selected coefficients is $\gg_\epsilon P^{3-\epsilon}$. The stronger bound before deleting coefficients also applies with any denominator and any number of coefficient primes. In particular, at a single $p\mid U$ the character $\gamma$ is nontrivial. The case $F=\mathbf Q$, $p\mid U$ is impossible: tame binary inertia has order three while $p\equiv2\bmod3$; a Frobenius conjugating its generator to its inverse is an odd permutation.

## Original Frobenius and the small Euler factors

The reduction analysis of the linked comparison gives good reduction of $A_b$ away from $6U$: a pole is multiplicative for $E'$ and good for $A_b$; a potentially good place outside six has cubic geometric inertia precisely at $U$. At each own coefficient the normalized minimal discriminant valuation is $0,4,8$, matching the CM target. The character $\gamma$ is anticyclotomic, with conductor norm $O(U^2)$, squarefree as an ideal outside six, ramified at every $q\mid U$. This follows also from the root polynomial $x^3+b^2$: on the three nonzero binary points nontrivial cubic inertia acts by a three-cycle. Conductors at two and three are bounded.

For split $q\ge5$ outside the selected coefficient primes (all of which are inert in $M$) and away from the indicated bad primes, any potentially good $E'$ has a degree-one good-model trace congruent modulo $P$ to that of the same lift on $A_b$. This follows either by a common totally ramified good-reduction extension or by adjoining a Frobenius lift to the common inertia kernel. For $q<P^2/16$ the two integer traces agree. No split pole occurs in this range: the primitive Tate line on $E'[p_i^{h_i}]$ forces scalar Frobenius at every split pole, and hence the two roots of the ordinary Eisenstein Frobenius $\pi,\bar\pi$ of the good $A_b$ at that pole are congruent at every $p_i^{h_i}$. These coefficients are inert in $M$, so $P^2\le |N(\pi-\bar\pi)|\le4q$; the roots are distinct since their prime ideals are different.

In the first case set $\xi=\chi_F\circ N_{M/\mathbf Q}$, a nonprincipal quadratic Hecke character of $M$. Delete all ideal Euler factors over $6UD$, denoting this common deletion by a superscript $*$. At a split prime $\mathfrak q\mid q<P^2/16$ where $\xi(\mathfrak q)=-1$, the original binary permutation is a transposition, of even trace modulo two. Equality of the good traces makes the mark on $A_b[2]$ of even trace. Since its permutation over $M$ is even, it must be the identity. Thus $\gamma(\mathfrak q)=1$. At a degree-two inert prime $\gamma=1$ where unramified, since the square of any outside Frobenius has value equal to its own inverse under an anticyclotomic cubic character. Therefore at every undeleted prime ideal of norm below $P^2/16$, either $\xi=1$ or $\gamma=1$, and the multisets $\{1,\xi\gamma\}$ and $\{\xi,\gamma\}$ agree. This proves equality of every ideal Dirichlet coefficient of norm below $P^2/16$ in
$$
       \zeta_M^*(s)L_M^*(s,\xi\gamma),\qquad
       L_M^*(s,\xi)L_M^*(s,\gamma).                              \tag{1}
$$
The two right characters are nonprincipal, and so is $\xi\gamma$. The conductor of $\xi$ has norm $O(D^2)$, that of $\gamma$ has norm $O(U^2)$; hence the conductor norm of the nonprincipal left factor and the product of the two right conductor norms are both $O((UD)^2)$.

For the second case take either nonprincipal binary cubic character $\alpha$ of $E[2]$ over $M$, and delete the factors over $6U$. Both $\alpha,\gamma$ are anticyclotomic. Their inertia at $q\mid U$ is genuinely cubic, at the own coefficient as well; away from six there is no other ramification. Indeed even-width multiplicative Tate inertia is trivial on binary torsion and an odd width would ramify the binary sign $M$. At every undeleted split prime in the same range equality of the binary traces says that the two permutations in $A_3$ are either both trivial or both nontrivial. Thus $\{\alpha,\bar\alpha\}=\{\gamma,\bar\gamma\}$ there; all four values are one at inert prime ideals. Multiplying the two unordered pairs at each prime by the same value $\bar\alpha$ yields equality of every ideal coefficient in the range for
$$
       \zeta_M^*(s)L_M^*(s,\alpha),\qquad
       L_M^*(s,\bar\alpha\gamma)L_M^*(s,\bar\alpha\bar\gamma).     \tag{2}
$$
This uses $\bar\alpha^2=\alpha$. Distinct kernels make both right characters nonprincipal. Exactly one of the right characters is unramified at each $q\mid U$, since the two local cubic characters both have order three on cyclic tame inertia. The cancelling choice agrees at conjugate places by anticyclotomicity. The product of the two primitive conductor norms is consequently $O(U^2)$, as is the conductor norm of the left nonprincipal character. The deletions keep this cancellation available in the primitive sums.

## The two-variable estimate with deletions

Here is the analytic comparison used in (1) and (2). In the fixed field $M$ let $Z\ge2$. Suppose a nonprincipal finite-order character $\phi$ has conductor norm $Q_\phi\ll Z^2$, and two nonprincipal finite-order characters $\chi_1,\chi_2$ have $Q_1Q_2\ll Z^2$. The bounded character orders, squarefree tame conductor outside a fixed set, and bounded fixed-prime parts are as above. Delete factors of all three and the zeta function over a rational radical $R\ll Z^A$ containing their ramification, with $A$ fixed. For every fixed small $\eta>0$, the two products $\zeta_M^* L_M^*(\phi)$ and $L_M^*(\chi_1)L_M^*(\chi_2)$ differ in an ideal coefficient of norm $\ll_{\eta,A} Z^{1/2+\eta}$.

For the proof put $X=Z^{1/2+\eta}$ and fix a nonnegative nonzero smooth function $h$ supported in $(1/2,1)$. At scale $H\ge Q^{1/4}Z^{\eta/12}$, the [centered ideal Burgess estimate](R2119-centered-gaussian-character-sums-and-the-full-external-contact-radical.md) gives a power saving for a smooth dyadic sum of a primitive nonprincipal character of conductor norm $Q\ll Z^2$. Indeed the fixed power margin $Z^{\eta/12}$ allows a fixed smaller Burgess exponent margin, while $H\gg Z^{\eta/12}$. Imprimitive deletion over $R$ uses the finite ideal Möbius expansion. Divisors of norm below $Z^\kappa$ preserve the saving for small $\kappa>0$. The tail divided by $H$ is bounded by $Z^{-t\kappa}\prod_{\mathfrak q\mid R}(1+(N\mathfrak q)^{-1+t})\ll Z^{-t\kappa+o(1)}$, $0<t<1/2$, using the linear ideal count for each nonempty inner range. For $H$ arbitrarily large one can use cutoff $H^\kappa$ with a smaller $\kappa$: $Q\ll Z^2$ and $H\ge Q^{1/4} Z^{\eta/12}$ supply a uniform saving $O(H^{1-c})$, after shrinking $c>0$. Estimates are uniform for smooth dyadic weights with bounded derivatives of sufficiently many orders.

In the two nonprincipal convolution sum with weight $h(N\mathfrak a N\mathfrak b/X)$, partition the two norm variables smoothly into dyadic scales $A,B$ with $AB\asymp X$. At least one is $\ge Q_j^{1/4}Z^{\eta/12}$ for its character, since $Q_1Q_2\ll Z^2$. Fixing the other ideal leaves exactly a smooth dyadic character sum with uniform derivatives. Summing trivially over the other variable and the logarithmically many blocks gives $O(XZ^{-c'})$.

For the zeta times character side put $B_0=Q_\phi^{1/4} Z^{\eta/4}$ and insert a smooth cutoff on the character variable equal to one below $B_0$ and zero above $2B_0$. The complementary dyadic blocks give the same power-saving error by summing that character variable first. On the retained range the principal ideal scale $H=X/N\mathfrak b\gg Z^{\eta/2}$. The planar ideal count with deletion gives
$$
 \sum_{(\mathfrak a,R)=1}h(N\mathfrak a/H)
   = c_h H\prod_{\mathfrak q\mid R}(1-(N\mathfrak q)^{-1})
          +O_h(R^{o(1)}(1+\sqrt H)),\qquad c_h>0 .
$$
The error follows by inclusion-exclusion and the fixed planar lattice count. Summing it over $N\mathfrak b\le2B_0$ costs $O(XZ^{-c'})$. The smooth cut harmonic sum of $\phi^*$ can be extended to $L_M^*(1,\phi)$ with error $O(Z^{-c'})$ by dyadic partial summation and the just established saving for all $H\ge B_0$. The resulting main term is $c_h X\prod_{\mathfrak q\mid R}(1-(N\mathfrak q)^{-1})L_M^*(1,\phi)$.

Its magnitude is $\gg_\tau XZ^{-\tau}$ for every $\tau>0$. The deleted Euler factors have this lower bound by the elementary Euler product over divisors of $R$. For the primitive $L_M(1,\phi)$ one may use Brauer–Siegel on the cyclic extension cut out by $\phi$ over $M$, which is normal over $\mathbf Q$ in both applications: conjugation preserves the character kernel. Its bounded-degree absolute discriminant is $Z^{O(1)}$ by the conductor-discriminant formula, and the zeta residue is $\gg_\tau Z^{-\tau}$. In the residue factorization every other nonprincipal power of $\phi$ has $L_M(1,\phi^j)\ll_\tau Z^\tau$ by the usual convexity bound at one. This gives the lower bound after adjusting $\tau$. More generally bounded-degree Brauer–Siegel applies in fixed degree. Bounded conductor cases are absorbed by constants. Thus the two smooth sums cannot agree for large $Z$; enlarging the implicit constant covers the finitely many bounded conductors. This proves the comparison.

Apply it with $Z=2UD$ or $2U$, respectively. Coefficient equality for ideals below $P^2/16$ gives $P^2\ll_\eta Z^{1/2+\eta}$. Adjusting $\eta$ yields the assertions.
