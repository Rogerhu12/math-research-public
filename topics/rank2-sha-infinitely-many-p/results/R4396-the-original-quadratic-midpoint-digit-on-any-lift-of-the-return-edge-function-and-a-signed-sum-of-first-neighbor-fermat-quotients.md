# R4396 — The original quadratic midpoint digit on any lift of the return-edge function and a signed sum of first-neighbor Fermat quotients

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-quadratic-midpoint-digit-on-any-lift-of-the-return-edge-function-and-a-signed-sum-of-first-neighbor-fermat-quotients.md)。以下保留全部证明正文。

# The original quadratic midpoint digit on any lift of the return-edge function and a signed sum of first-neighbor Fermat quotients

Use the two original Fermat cubics, the marked inert $p$, $k=(p+1)/2$, $h=(p-1)/2$, and the genuine weight-$p+1$ Brandt lattice $\mathcal V_p$ of [the quadratic-midpoint comparison](../notes/2026-12-14-a-primitive-directed-edge-test-on-the-unique-weight-prime-plus-one-brandt-line-measures-half-the-entire-quadratic-midpoint-selmer-length.md). Use *averages* on both ring-class packets in that comparison. Write $W_q$ for its actual cubic period, $W_0$ for its passive period. The common $p^h$ and the same primitive torus covector are included in both. Then
$$
 W_q(\mathcal V_p)\subset p\mathbf Z_{p^2},\qquad
 \frac{W_q(b_d)}{pW_0(b_d)}
      \equiv \frac{W_q(H)}{pW_0(H)}\pmod p                             \tag{1}
$$
for **every** integral lift $H$ of the return-edge function $b^0(x,e)=\phi_0(\operatorname{target}e)$. Here $b_d$ is the primitive CM generator with that reduction, and both denominators $W_0$ are units. The quotient on the right involves no Hecke projection. It can be evaluated by a single signed sum of first-neighbor Fermat quotients in (4) below. It tests the first available digit of half the full Bloch–Kato length at the native quadratic midpoint. A unit reading gives finiteness of the entire original usual primary group.

## The vanishing on the whole integral lattice

Work before the old finite projector and then apply it, as in the midpoint comparison. Write $x$ for a vertex after undoing the global quadratic norm twist and $e:x\to y$ for an outgoing edge, with reverse $\check e$. For an arbitrary reduced section $F$ the normalized single-edge transport is the function $\mathbf1_{\ell\ne e}F(y,\check e)$ of the source line $\ell$. Fix the physical coordinates on $K_p$, and write any rational linear functional as $\ell(X)=aX+\bar a\bar X$. Take the invariant covector on homogeneous polynomials to be the coefficient of $X^h\bar X^h$ divided by $\binom{2h}h$. Thus the covector of $\ell^{2h}$ is $(N a)^h$ exactly. The splitting into these two coordinates is integral over the unramified quadratic extension, and the binomial is a unit. On reduction, for a primitive $\ell$ with kernel $e=t\mathbf F_p$, its covector is $(3/p)(N t/p)$. Indeed $at$ is a nonzero multiple of $\sqrt{-3}$ over the residue field. The function of the lines defined by $\ell^{p-1}$ is precisely $\mathbf1_{\ell'\ne e}$. With passive origin $e=\mathbf F_p$, the toric quadratic sign at the edge is $(Nt/p)$. The two copies of this sign cancel in their product.

Consequently, up to the displayed constant and the old norm frame, the complete $p$-side send of $F$ at *every* vertex is the scalar vertex section
$$
        \frac1{p+1}S_F(x),\qquad S_F(x)=\sum_{e:x\to y}F(y,\check e).
                                                                         \tag{2}
$$
Old type projection commutes with this sum. The scalar vertex space has the single basis element $\phi_0$. At $q$, undoing $\chi(\operatorname{Nrd}x)$ cancels $\chi(Nt)$ on the translated toric packet, leaving the constant $\chi_q(q)$ from the chosen split off-apartment neighbor. Here $\chi=\chi_{p^*}$, and fixed origins differing by toric translation have their indicated root-of-unity phase. The remaining old functional is exactly the $\nu_q$-period of $\phi_0$. This period vanishes in characteristic zero: it is the original weight-two toric product containing $L(F_q,1)=0$, with the test at the split $q$ used in [the first old packet calculation](../notes/2026-12-14-the-first-unprojected-coefficients-of-the-two-original-fermat-rows-are-the-logarithms-of-two-explicit-independent-rational-numbers.md). Thus it vanishes on (2) for *all* $F$ modulo $p$. For $b^0$ the reverse value equals $\phi_0(x)$ and the passive average is $(3/p)$ at the normalized passive vertex, with the given origin and axis. These statements prove (1) by applying $W_q$ to the difference of two lifts in $p\mathcal V_p$. For higher precisions $m\ge2$, the same proof and the ordinary divisibility $1-T_p^2\in p\operatorname{End}(\mathcal V_p^{\rm ord})$ allow the exponent $m-2$ in $W_q((1-T_p^2)^{m-2}H)$ modulo $p^m$: the ordinary part of $H$ and its image under $W_q$ each contribute one digit.

## A signed formula requiring only first edges

Here is one explicit section for (1). In a local frame at each vertex $x$ of the fixed raw class set choose a primitive integral linear form $\ell_{x,e}$ vanishing on its specified outgoing line modulo $p$. In the untwisted reduction, take the lift given at that representative by
$$
          -\sum_{e:x\to y}\phi_0(y)\,\ell_{x,e}^{\,p-1}.                \tag{3}
$$
Include $\chi(\operatorname{Nrd}x)$ when returning to algebraic frames. Apply the finite stabilizer averaging and old type projector to these polynomial values. All their orders are units. Since the outgoing *integral* sum of $\phi_0(y)$ is zero, (3) has exactly the reduction $b^0$; thus these projections preserve its desired reduction.

For precision, the following describes the finite sum even with raw quotient frames. Expand the actual $q$-colored toric average at the first $p$-neighbors, substituting (3) and expanding the fixed finite averaging. This gives terms indexed by a toric edge and one chosen outgoing linear form at its endpoint, with the extra finite old indices if needed. For each term let $M$ be its matrix in the polynomial action at $p$: compose the first-edge matrix with the change from the endpoint to its chosen frame and any integral frame actions in the old averaging. Thus $v_p(\det M)=1$. Let $c$ be its scalar coefficient *outside* that polynomial action. This includes the minus sign in (3), the old point value $\phi_0(y)$, the cubic and quadratic characters, representative norm twists, and the averaging factors. In particular the determinant powers of frame changes are kept inside $\rho(M)$, not in $c$. Write
$$
 \ell_{x,e}(\operatorname{adj}(M)X)=aX+\bar a\bar X,\qquad
             u=\frac p{\det M}N(a)\in\mathbf Z_p .
$$
This is a formula entirely in first-neighbor data: at the growing $p$ one first takes the actual toric neighbor, then uses the outgoing lines at that endpoint to specify the interpolation (3). Contraction with the chosen covector shows that the exact term in $W_q(H)$ is $c\,u^h$. If the reduced composite form vanishes then $v_p(u)\ge2$; otherwise $u$ is a unit. Write $\epsilon(u)=(u\bmod p\,/p)$ on the units and $Q_p(u)=(u^{p-1}-1)/p$. Then
$$
                  \frac{W_q(H)}p\equiv
        \frac12\sum_{u\in\mathbf Z_p^\times} c\,\epsilon(u)\,Q_p(u)
                   \pmod p .                                            \tag{4}
$$
The summation retains every occurrence, with its own $c$.

To verify that no constant carry is missing in (4), replace $u^h$ in the *whole* expression by its quadratic sign on units, and by zero otherwise. This replacement can be performed over characteristic zero as follows. Send each summand $\ell^{p-1}$ in (3) to the actual indicator of the complement of its kernel on the set of residue lines. Integral frame transformations on this signed-indicator expression act by their permutations and the quadratic determinant sign. Indeed the output sign on a nonzero line is multiplicative, and $(N a/p)$ for a primitive form is the fixed $(3/p)$ times the quadratic sign of its kernel. In the determinant-$p$ transformation, all nonreverse terms of (3) thus have the same resulting sign, since the composite linear forms reduce to nonzero rational multiples of one form. Summation over the endpoint's lines, omitting the reverse, gives minus the reverse value by $A_p\phi_0=0$ in characteristic zero. This also verifies equivariance under any old frame changes: the sign action is the actual permutation action with $\chi(\det)$ and all the finite averages preserve the old section. After the outer quadratic weighting the complete sign expression is a constant times the old *characteristic-zero* $\nu_q$-period of $\phi_0$, exactly zero. For a unit, $u^h=\epsilon(u)(1+\tfrac p2 Q_p(u))\bmod p^2$, by squaring the ratio with its sign. This proves (4). Choices of the primitive forms or frames can change individual summands, but (1) makes their total first digit after division by the passive value independent of the lift.

## Comparison with the first inverse weight

Use the same physical old cubic origin and the real normalizer convention as in [the first inverse-weight period](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md). Let $U_{q,1}$ denote its *unnormalized* active/passive ratio, and put $V_{q,1}=3U_{q,1}/(q-1)$ to use torus averages. Put $V_{q,k}=W_q(b_d)/W_0(b_d)$. For a different real cubic origin the squared expressions below are to be read as products with the conjugate, before undoing its phase. At the marked embedding one obtains
$$
            (V_{q,k}/p)^2 \equiv k^2(V_{q,1}/p)^2\pmod p .               \tag{5}
$$

Here are the scales in (5). In both realizations the normalized local factor for the changed split $q$ is $q/(q-1)^2$. For example write $\Lambda$ for the unitary-normalized adjacency trace, with distance-two matrix coefficient $(\Lambda^2-q-1)/(q(q+1))$. The raw integral is $(1-\Phi(2))/(q-1)$. In the normalized factor this is multiplied by $L_q(1,\chi_K)L_q(1,\mathrm{ad})/\zeta_q(2)$. At the split $q$, cancellation of $(q+1)^2-\Lambda^2$ gives precisely $q/(q-1)^2$. The ramified Rankin Euler factor is one and the passive normalized local factor is one. The other local factors cancel in the ratio within each weight. As in the midpoint comparison, both old base-change rows at a given weight have the same tame label. Thus the common factor multiplies $\mathcal R_q(\rho^{-j})$ times the square of the reference-to-passive central ratio, with the same old marking scalar for $j=1,k$. These two reference-to-passive ratios have quotient congruent to one: the actual divided jets at their distinguished labels have leading coefficients $(-1)^{j-1}D_{\bar\nu}(0)$ and $(-1)^{j-1}D_1(0)$, and every restored old Euler factor has the same reduction at the two weights by the negative-weight formula. Their common changing derivative scale cancels. Complex conjugation has the same effect as inversion of the cubic mark. The rational normalizer fixes the passive packet and inverts the cubic mark up to the root of unity from the split-neighbor origin; choosing the real origin removes that root. At the middle weight the infinity and study-prime normalizer signs cancel as in the midpoint comparison.

Finally the bounded native series has a factor $T^2$ by the original rank. At its two parameters $T_j=\rho(\gamma)^{-j}-1$ one has $T_k/T_1\equiv k\bmod p$. The remaining bounded factor takes equal residues at the two parameters. This gives (5), including when both sides vanish. Formula (4) retains the actual oriented sign. The squared comparison (5), by itself, permits either sign between the two oriented readings: at one weight reflecting the three old cubic color sums about their common mean preserves the passive sum, the old Hecke total, and the squared period. A signed interpolation, or an independent mixed period identity, would distinguish the signs. The full sum in (4) could still vanish at both fixed colors for a sequence of study primes.
