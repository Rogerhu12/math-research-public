# R3069 — The six supersingular returns and their entire complement have maximal opposite orders on the actual elliptic points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-six-supersingular-returns-and-their-entire-complement-have-maximal-opposite-orders-on-the-actual-elliptic-points.md)。以下保留全部证明正文。

# The six supersingular returns and their entire complement have maximal opposite orders on the actual elliptic points

Use the fixed curve $A:y^2=x^3+225$ and the ordinary direct point $X_b$ with old trace in the [integral numerator theorem](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md). Let $p=\pi\bar\pi$ be a sufficiently large strong split study prime and $h\ge1$. Use the full old marking $M$ and auxiliary progression of the [six-return calculation](../notes/2026-12-13-six-actual-supersingular-returns-on-the-fixed-quaternionic-curve-give-a-nonzero-original-angular-digit-at-every-depth.md). Impose also $q\equiv-1\bmod M' p^h$, with $M'$ sufficiently divisible for the fixed old data, choosing the sieve primes there away from $M'$. As before $q$ is inert in $K=\mathbf Q(\sqrt{-3})$, $m=1+10M^2q$ and the cyclic Hecke correspondence of norm $m$ has exactly six arrows returning to the specified marked source. Restrict to $p\nmid 1-10M^2$.

Write $X_{b,t}=\sigma_t X_b$ for a unit label of depth $b$. Evaluate the same old-traced map on the full projective line of cyclic flags when using a nonunit or infinite label. In the reduction of the actual marked graph put
$$
       Y_b=\sum_{t\in(\mathbf Z/p^b)^\times}[t^{-1}]X_{b,t}.
$$
Use integers lifting the displayed weights. From this same sum form $U_b$ by applying the six returning arrows at the source, transporting each flag and then mapping to $A$. Form $V_b$ by doing this for **all remaining** cyclic arrows of norm $m$. These definitions are made with the old markings transported, and both sums are taken in the finite group modulo $p^b$. In particular $U_b$ uses elliptic curve values also at the flags sent to the two omitted disks.

For a positive-density subset of the indicated auxiliary primes, at a compatible choice of prime above $q$, simultaneously for $1\le b\le h$ one has in $A(\mathbf F_{q^2})/p^b$:
$$
        \operatorname{red}Y_b=0,\qquad
        U_b=-V_b,\qquad
        \operatorname{ord} U_b=\operatorname{ord}V_b=p^b .              \tag{1}
$$
In fact at least five of the six individual return operators, labeled compatibly with the old trace as below, give order $p^b$ at each depth. The auxiliary selection in (1) is available regardless of whether the original usual primary is finite. It is deliberately different from a prime preselected to detect the first moment using a nonzero original strict rational point. Thus dropping the other centers in the Hecke calculation would fail even at good auxiliary primes with vanishing of the complete first moment through the entire prescribed range.

## Prescribing an actual seventh projection at an inert prime

Write $L=L_{p^h}$ for the projective division field over $K$ and $L_{p^b}$ for its subfields (indexed here by modulus). Let $\Delta$ be the tame group, $\theta$ the lift of its point ratio, and use the connected $\pi$ coefficient. By [the global seventh-moment theorem](../notes/2026-12-13-maximal-order-of-every-singly-punctured-original-stickelberger-point-and-the-full-seventh-moment-on-all-wild-layers.md), $e_{\theta^7}X_1$ in this coefficient is primitive modulo $p$. It remains primitive in $A(L)\otimes\mathbf Z_p$, since there is no $p$-torsion over $L$ and any division there of a lower point descends. We may therefore choose a linear functional
$$
              f:(A(L)\otimes\mathbf Z_p)_\pi\longrightarrow\mathbf Z_p
$$
supported on the tame summand $\theta^7$, with $f(X_1)=1$. In this and subsequent evaluations we include the coefficient projection in $f$.

The two CM coefficient lines on torsion can coincide as characters **over $L$**. We will allow a second term in the connected finite-field evaluation; separate prescription on these two lines is not assumed.

Write $C=G_{K^{\rm ab}}$. On $C$ the Kummer evaluations of a basis of the connected coefficient lattice of $A(L)$ jointly have full image modulo $p^h$ in its dual with values in $A[\pi^h]$. Indeed modulo $p$ the Kummer classes are independent over $L$ and restriction to $C$ is injective by inflation-restriction: the abelian quotient over $L$ contains a diagonal scalar $(-1,-1)$ acting by negation on torsion. The mod-$p$ image is therefore full by linear duality. The image at level $h$ is a subgroup of a free module over $\mathbf Z/p^h$ surjecting modulo $p$, so is full as well.

Consider the joint image on both coefficient lattices at this precision, written additively. This subgroup is stable under conjugation by $G_K$. Take a lift of the scalar pair $(\zeta,1)$ on torsion modulo $p^h$, with $\zeta$ a primitive $(p-1)$st root of unity, possible by CM reciprocity. On the point field this is the tame generator with ratio $\zeta$. On evaluations supported on the point summand $\theta^j$, the conjugation action is consequently
$$
                  \zeta^{1-j}\quad(\pi),\qquad
                  \zeta^{-j}\quad(\bar\pi),
$$
from the torsion value and inverse action on the input. Its action on this image has order dividing $p-1$. Lift $f$ in the connected projection after choosing a torsion basis. Apply the integral projector onto eigenvalue $\zeta^{-6}$ to the joint image. The result is realized by some $g\in C$, with the given $f$ on the connected side and a possibly nonzero functional supported on $\theta^6$ on the other side.

Let $c$ be complex conjugation. Choose rational Frobenius $gc$ on the finite Galois field containing the marked abelian data, $A[p^h]$ and the $p^h$-divisions of a generating set of $A(L)$, including its conjugates. In this sentence $gc$ denotes its finite image; choose the prime above the rational prime to realize this representative. It gives $q\equiv-1\bmod M'p^h$ by including the indicated cyclotomic field. This field for Frobenius selection is unramified outside the fixed old primes and $p$: good reduction and the étaleness of division by $p^h$ away from $p$ give this for division of any integral section, and properness gives such sections locally. Thus the supplementary sieve congruences can be imposed independently by using primes outside that set. The product of their prime-power cyclotomic fields has no nontrivial subfield unramified at all those primes, by the inertia factors. Chebotarev gives positive density.

At the inert prime of $K$ the Kummer evaluation is that of $(gc)^2=g(cgc^{-1})$. Conjugation switches the CM slots and inverts the tame ratio on the input. Thus on the connected side the evaluation is $f$ plus a possible functional supported on $\theta^{-6}$. On the opposite side the only possible exponents are $6,-7$. These evaluations compute reduction modulo $p^h$ in $A(\mathbf F_{q^2})$, since the field of points and the torsion split there and unramified Kummer evaluates on Frobenius. In particular both sides vanish on the first numerator at every depth $b\le h$: modulo $p^b$ its tame character on points is $\theta$. This proves the first assertion in (1). No global assumption on $k_p$ was used.

## The actual elliptic points on the six returning arrows

Write $R_{b,x}$ for the indicated connected evaluation modulo $p$ on the graph point at a projective label $x$. Use the same old trace for the entire projective line: in the marked cover apply the graph of the inverse old projective action, just as on the unit flags. The result is defined over $L_{p^b}$ since the marked field for all flags is contained in the same old and projective extension. This family is equivariant for multiplication of the label by the ratio. On a nonunit output disk the sum of $R_{b,x}$ over the full disk above $0$ or $\infty$ is zero: the sum of the points is tame invariant. For a unit $z\bmod p$ the trace over the lifts is
$$
        \sum_{x\equiv z\bmod p} R_{b,x}
                 =a_p(A)^{b-1} z^7+\eta_b z^{-6}                      \tag{2}
$$
for some $\eta_b\in\mathbf F_p$. Indeed the trace to depth one on nontrivial tame components is $a_p(A)^{b-1}$ modulo $p$, by the parent recurrence in the seventh-moment theorem. We have $f(X_1)=1$. The same formula follows by first projecting the possible second functional onto the trace. Both (2) and the preceding zero assertions concern whole residue disks, not the values of individual deeper flags.

In the basis of the six-return calculation put $d=10M^2$ and write the actual six transformations as
$$
                  g_u(t)=\frac{t+u}{1+(d/u)t},
                         \qquad u=\kappa M\zeta_0,\quad\zeta_0\in\mu_6 .
$$
The common scale $\kappa$ is a unit in the original basis. For the old trace, changing the old mark is compatible with the entire table by the marked-return calculation. In addition if its old projective correction rescales the individual input by $\epsilon\in\mu_6$, conjugating the table by this scaling merely permutes its six members. Thus the **sum** of the returns is exactly the sum of these six transformations on the traced family. For individual transformations we use the same base labeling of the six after this permutation in each old term, so an individual operator on the traced family is the old sum with the corresponding transported choices of arrow.

For the inverse input weight $t^{-1}$ extended by zero off the unit chart, the transformed coefficient at $x=g_u(t)$ modulo $p$ is
$$
         H_u(x)=\frac{1-(d/u)x}{x-u}\quad (x\ne u,\infty),
                       \qquad H_u(u)=0 .
$$
At infinity use the projective limit; the entire disk has zero total evaluation. The same holds over zero, and at $x=u/d$ the formula already gives zero. Each projective transformation is a bijection on every depth, so one may sum by output disk using (2). For $1\le j<p-1$,
$$
       \sum_{x\in\mathbf F_p^\times} x^j H_u(x)
                         = u^{j-1}\big(d-j(1-d)\big).                  \tag{3}
$$
Indeed off the pole $H_u(x)=-d/u+(1-d)/(x-u)$. The sum of $x^j$ omitting $u$ equals $-u^j$, and the sum of $x^j/(x-u)$ there equals $-ju^{j-1}$, by subtracting $u^j$ and summing the resulting polynomial. These evaluations include the zero chart with vanishing $x^j$.

For $j=p-7$ representing $-6$, summing (3) over the six $u$ gives zero since $6\nmid j-1$. For $j=7$ it gives $6(\kappa M)^6(8d-7)$. Thus the connected evaluation of $U_b$ modulo $p$ is
$$
                 6 a_p(A)^{b-1}(\kappa M)^6(80M^2-7)\ne0
$$
at every sufficiently large study prime. Each of the six summands has the same nonzero first term and a possible second term varying by the six distinct inverse sixth roots, so at most one summand can vanish. Since $A[p^b]$ is rational over $\mathbf F_{q^2}$, the ordinary point quotient is free over $\mathbf Z/p^b$ of rank two. The nonzero evaluations give the asserted maximal orders.

Finally the input graph and the Hecke correspondence of norm $m$ are prime to one another in level, as $p\nmid1-10M^2$. Applying all the arrows at the source and then transporting the flags is the same as the full cyclic Hecke operator at each flagged target, by commutation of the prime-to-each-other isogenies. On the fixed elliptic quotient the full operator acts by its integral eigenvalue (for nonsquarefree $m$ use the cyclic operator, a polynomial in the good Hecke operators). It commutes with the old marking operations, since $m$ is prime to the old level and one modulo that level. Any constant term is killed modulo $p^b$ by the sum of the inverse weights, which is zero by pairing $t,-t$. Consequently $U_b+V_b$ equals the eigenvalue times $\operatorname{red}Y_b$ and vanishes. The two partial sums are defined over $\mathbf F_{q^2}$: the returning table acts on the marked flags there, and the complement is the difference from the full Hecke sum. This proves (1).

The result shows that even a family of vanishing first-moment reductions at every prescribed depth can coexist with maximal nonvanishing of both partial correspondences at precisely the same primes. It does not determine the global first moment, and it does not show that either partial correspondence descends to an endomorphism of the elliptic quotient.
