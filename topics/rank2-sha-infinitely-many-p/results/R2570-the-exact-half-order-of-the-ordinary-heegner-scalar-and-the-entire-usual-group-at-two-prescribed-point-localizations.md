# R2570 — The exact half-order of the ordinary Heegner scalar and the entire usual group at two prescribed point localizations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-half-order-of-the-ordinary-heegner-scalar-and-the-entire-usual-group-at-two-prescribed-point-localizations.md)。以下保留全部证明正文。

# The exact half-order of the ordinary Heegner scalar and the entire usual group at two prescribed point localizations

Fix $E:y^2=x^3-17x$, an imaginary quadratic $F$ split at $2,17$, and a sufficiently large good prime $p$ split in $F$ and in $\mathbf Q(i)$. Take the original modular Heegner system. We use the hypotheses for residual primitivity in [the ordinary primitivity and minimum-support theorem](../notes/2026-12-12-residual-primitivity-of-the-complete-ordinary-heegner-system-and-the-minimum-support-through-a-prescribed-short-conductor.md). Throughout assume that $E^F$ has analytic rank one. Use a saturated rational basis $P,Q$ of the rank-two positive curve and a generator $S$ of the negative free group up to a $p$-unit. We allow $p$-torsion in the finite negative Tate–Shafarevich group in the first result. Write
$$
 A^+=\Sha(E/\mathbf Q)[p^\infty],\qquad A^-=\Sha(E^F/\mathbf Q)[p^\infty].
$$
Put $h=\frac12(\log_p\#A^++\log_p\#A^-)$ if both groups are finite, and $h=\infty$ otherwise.

**The scalar and every conductor.** The actual alternating Mordell–Weil scalar $\lambda_{F,p}$ of the prime-conductor Heegner point formula satisfies
$$
                    v_p(\lambda_{F,p})=h.                                      \tag{1}
$$
Use $v_p(0)=\infty$. For a prime conductor $q$ of available depth $e_q$ let $J_q$ be the integral order parameter from the two local point rows in the alternating formula, and let $L_q$ be the order parameter from its actual derivative. Then
$$
       v_p(L_q)=\max(0,v_p(J_q)-h),\qquad
       v_p(J_q/L_q)=\min(v_p(J_q),h).                                          \tag{2}
$$
These formulas include the conductors where either point row is imprimitive. At an arbitrary height $k$ and a conductor $q$ with available depth at least $2k-1$ where both point rows are primitive mod $p$, the exponent of the order of the actual $E[p^k]$ class is exactly
$$
 k-\min\left(k,\ \frac{\operatorname{length}A^+[p^k]
                         +\operatorname{length}A^-[p^k]}2\right).                \tag{3}
$$
Here an exponent of zero means the zero class. In particular the divisions by two in these two assertions produce integers. For comparison, the earlier order bound used a given finite reading to give an inequality on the product of the two group orders. Equation (1) identifies precisely the global scalar in **every** reading, for this ordinary Heegner system. The analogous compact scalar in [R1103](R1103-the-original-compact-ray-scalar-has-the-exact-usual-primary-order.md) concerns the elliptic-unit system of a different curve at inert study primes. [Earlier alternating point formula](../notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md) · [Earlier finite reading bound](../notes/2026-12-12-the-order-of-both-usual-primary-groups-from-one-finite-heegner-reading-and-rank-one-twists-of-bounded-primary-order.md)

**Two prescribed primes.** Now assume $A^-=0$. Fix two distinct auxiliary primes $q_1,q_2$ of common available depth at least $k$. Suppose $S$ has nonzero residual localization at $q_1$ and the finite positive evaluations of $P,Q$ at $q_1,q_2$ have invertible determinant mod $p$. Define the Selmer group with transverse conditions at both primes and the usual conditions elsewhere. Its positive subgroup lies in the original usual Selmer group, and the original Kummer quotient gives a canonical isomorphism
$$
          H_k(q_1q_2)^+\ \xrightarrow{\sim}\ A^+[p^k].                           \tag{4}
$$
Its negative subgroup is a free $\mathbf Z/p^k$-line. In particular, if $s=\dim_{\mathbf F_p}A^+[p]>0$, a basis of the actual usual group $A^+[p]$ consists of images of original Heegner classes **all containing these same two prescribed primes**. Each has exactly $s-1$ further prime factors, which can have arbitrary prescribed minimum depth and avoid any finite forbidden set disjoint from the prescribed factors. The full support $1+s$ is the absolute minimum. This last assertion uses only the residual conditions at the prescribed primes. One may, in particular, start at any of the short simultaneous point conductors in [the primitive pairing theorem](../notes/2026-12-12-primitive-weil-pairings-of-fixed-points-at-large-prime-factors-of-heegner-conductors.md), and then complete the second row by Chebotarev.

## Rigidity for the original classes

Set $R_k=\mathbf Z/p^k$ and write $H_k(n)$ for the Selmer group on $E[p^k]$ made transverse at divisors of $n$. Available depth at $\ell$ is $\min(v_p(\ell+1),v_p(a_\ell(E)))$. We recall the exact abstract result of [Zanarella, §2.2, Lemma 2.3.1 and Proposition 2.3.3](https://arxiv.org/pdf/1908.09197), also [BCGS, Lemma 2.2.4](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf). The odd self-dual Selmer structure has
$$
          H_k(n)\simeq R_k\oplus M_k(n)\oplus M_k(n).
$$
Write $b_k(n)=\operatorname{length}M_k(n)$. The cyclic submodule $p^{b_k(n)}H_k(n)$ is called the stub; it is zero if $b_k(n)\ge k$. For a primitive system and $n$ supported on primes of depth at least $2k-1$, the order of its component at $n$ equals the order of that cyclic module, namely $p^{\max(0,k-b_k(n))}$. For clarity, we verify the hypotheses and passage to the raw system.

* Howard's H.0–H.5 hold for the usual conditions on $T_pE$ and its Cartier dual. Absolute irreducibility follows from the split Cartan with distinct characters over $F\mathbf Q(i)$ and the interchange over $F$. For H.2 use $F(E[p^\infty])/\mathbf Q$. It contains $\mu_{p^\infty}$ by the Weil pairing, and its group over $F$ has the central scalar $-1$, which kills the residual first cohomology by Sah's lemma. The cartesian local conditions are those propagated from the Bloch–Kato conditions. The excluded Tamagawa primes and the absence of anomalous $p$-torsion identify these with the original point conditions. The pairing in Howard's H.4 is the Weil pairing with conjugation inserted in one argument, and the ordinary rational conjugation action on $T_pE$ gives H.5. Weil duality identifies the dual case. We take the full set of Kolyvagin primes, which contains each sufficiently deep set required in the connectivity theorem. [Howard, §§1.3 and 1.7](https://arxiv.org/pdf/1202.6340)
* The parity parameter $\epsilon$ in the paired structure theorem is common to the auxiliary vertices and coefficient levels. Residual primitivity supplies a nonzero component at level one. Howard's stub inclusion (Lemma 1.6.4, with $k=1$) forces $\epsilon=1$, since when $\epsilon=0$ the group is $M\oplus M$ and its stub is zero. Thus the odd-rank hypothesis in Zanarella's §§2.2–3 holds independently of the rank assertion one wants for the positive primary group.
* The proof of the rigidity formula needs only equality of orders at the two ends of the finite–singular comparison for the components and their coefficient multiples. This applies to the original complete derivatives by Howard Proposition 1.7.4, whose local comparison is an automorphism at the full available depth and hence at all smaller depths. In the proof of Howard's stub inclusion the induction in the coefficient length uses cartesian compatibility. Its induction in residual dimension uses zero localization at one endpoint if and only if the other endpoint has zero localization. In Zanarella Corollary 2.2.9 equality of localized orders gives identical lengths at adjacent core vertices, so the connectedness theorem 2.2.12 gives a common index there. The passage in Lemma 2.3.1 from core vertices to other vertices tests every $p^a$ multiple on an injective localization of the cyclic stub, and compares vanishing of that multiple across the edge (equations (2.3.a) and following). Thus all these length assertions apply using the raw comparisons, without applying a chosen local automorphism to a global cohomology class. The final common shift $d$ is zero because the raw system has a nonzero coefficient reduction at $k=1$: the expression $p^d$ times any residual stub would otherwise vanish. This is the argument of Proposition 2.3.3. [Original primitivity](../notes/2026-12-12-residual-primitivity-of-the-complete-ordinary-heegner-system-and-the-minimum-support-through-a-prescribed-short-conductor.md)

## Reading the length and comparing the scalar

Take $q$ as in (3). The evaluations on both signs of the usual finite Selmer group over $F$ are surjective at height $k$. On the negative line use $S$, and on the positive line use the one of $P,Q$ with nonzero residual evaluation. At fixed depth $k$ both local lines are free over $R_k$. The transverse Selmer group coincides with the strict kernel of the original finite localization. Indeed global reciprocity paired against all original Selmer classes forces the transverse part of any modified localization to vanish; the two local subgroups are complementary and pair perfectly. Conversely zero localization meets both conditions. Hence
$$
 \operatorname{length}H_k(q)=\operatorname{length}\mathrm{Sel}_{p^k}(E/F)-2k
                  =k+\operatorname{length}A^+[p^k]+\operatorname{length}A^-[p^k].
$$
The last equality uses the finite Kummer sequence for both signs and the Mordell–Weil ranks two and one. Since $2$ is a unit at $p$, restriction and corestriction split the positive and quadratic-twist parts under the quadratic base change. The paired structure identifies $b_k(q)$ with one half of the last two lengths. Applying rigidity gives (3).

For every $k$ one can select such a $q$ of arbitrarily large depth. For example use CGS Proposition 6.3.1 with a nonzero positive rational point and $S$ at residual height, since its error is zero for the Cartan normalizer. For either local row, primitivity at residual height implies primitivity through the available depth. The earlier alternating class formula expresses the actual class as the Kummer image of
$$
 \lambda_{F,p}\big(W_{q,k}(Q)P-W_{q,k}(P)Q\big).
$$
The row $W_{q,k}$ pairs the positive finite localization transported across the edge with the negative localization of $S$. It is primitive, by local duality and the two point hypotheses. Thus this Kummer class has order $p^{\max(0,k-v_p\lambda_{F,p})}$. Comparing orders gives
$$
 \min(k,v_p\lambda_{F,p})=
 \min\left(k,\frac{\operatorname{length}A^+[p^k]+\operatorname{length}A^-[p^k]}2\right)
 \quad(k\ge1).                                                            \tag{5}
$$
If both primary groups are finite, their truncated lengths stabilize and choosing $k$ larger than the stabilized half-length gives (1). If either is infinite, the truncated lengths tend to infinity since the groups are cofinitely generated. For every $B$, both arguments of the minimum on the right of (5) then exceed $B$ for some $k$. It follows that $\lambda_{F,p}=0$. Formula (2) is now the known local reading formula with its global offset determined. In particular no depth-$k$ rigidity theorem was applied at a conductor of available depth less than $2k-1$. [The alternating class and local order formula](../notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md)

## Removing both rational point directions

For the rest assume $A^-=0$. Write $V_k^+$ for the original positive Selmer group and $U_k$ for its rational point submodule. At $q_1$ both signed localizations are onto, as above. The one-prime transverse group on the positive side is $\ker(V_k^+\to R_k)$, evaluated at $q_1$. On the negative side it is zero, since the entire negative group is the line generated by $S$.

The determinant condition implies that evaluation at $q_2$ maps the $q_1$-strict rational points onto $R_k$. More precisely the two positive evaluations identify $U_k$ with $R_k^2$. Global reciprocity on the positive side of the first modified group now identifies the twice-modified group with the common kernel inside $V_k^+$. Changing the second local condition alters no local contribution at the first place, where both classes already satisfy the same self-annihilating condition. Given any element in the original Kummer quotient, one can subtract from a lift the unique rational point class having its two prescribed evaluations. The resulting lift is in the common kernel, and is independent of the initial lift. This proves (4), including for nonfree $A^+[p^k]$.

For the negative side, relax at $q_2$ starting from the one-prime modified group. Poitou–Tate gives an isomorphism from the relaxed negative group to the singular quotient at $q_2$, since the old negative group and its local image are zero. On the signed local plane the finite and transverse lines are each isotropic and pair perfectly for the symmetric local Tate form. Symmetry follows from the two signs contributed by degree-one cup product and the alternating Weil pairing. All other local contributions of the self-pairing of a relaxed class vanish. Choose a relaxed generator whose singular coefficient $t$ is a unit. In coordinates along the two lines, orthogonality to itself says $2uft=0$ in $R_k$, where $f$ is its finite coefficient and $u$ a unit depending on bases. Since $p$ is odd this gives $f=0$. Thus the full relaxed negative line already satisfies the transverse condition, as claimed. This also shows that in the depth range $2k-1$ the **two-prime** raw class has the same order (3) as the **one-prime** class, with $A^-=0$. Indeed the lengths of the two modified groups just computed agree, and both vertices have the same zero primitivity shift. The components have opposite signs.

For the residual basis, fix the finite exclusions and the depth required of all new factors. Apply the previous minimum-support theorem with $q_1$ held fixed and $q_2$ avoided in the new supports. The resulting classes span the whole first strict positive group. Some member localizes nontrivially at $q_2$ because the strict rational point line does. Its $q_2$ edge proves the twice-prescribed family $n\mapsto c(q_1q_2 n)$ nonzero with the requested restrictions on $n$. In the base group of that family the signed dimensions are $(s,1)$ by (4). They cannot be equal: the initial family has nonzero residual system, whose triangular formula says that the first nonzero support is $1+s$ and its sign is positive. For our positive-root-number curve an actual support of size $j$ has sign $(-1)^{j+1}$, so $s$ is even. Thus if $s>0$ we have $s\ge2$ and the positive group is the larger eigenspace. The relative triangular formula gives first additional support $s-1$, and actual classes with this support form a basis of the entire positive group. Under (4) these are the asserted basis of $A^+[p]$. If $s=0$, the twice-prescribed family instead has its first nonzero term at additional support zero and spans the negative residual line. In this case the singleton $q_1$ already attains the absolute minimum for the original family.

The comparison also yields a field-independent interpretation for each fixed pair $F_1,F_2$ of rank-one negative twists. For any sufficiently large common permitted $p$ where $A^+$ is finite,
$$
 2\big(v_p\lambda_{F_1,p}-v_p\lambda_{F_2,p}\big)
   =v_p\#\Sha(E^{F_1}/\mathbf Q)-v_p\#\Sha(E^{F_2}/\mathbf Q).
$$
At a common permitted $p$ with infinite $A^+$ both scalars vanish. In particular at all sufficiently large common primes, the two scalar valuations agree, allowing the value infinity. This controls variation in the auxiliary quadratic field. Determining that the common valuation is finite at infinitely many different $p$ remains necessary.
