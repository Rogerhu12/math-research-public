# R2418 — The ordinary anomalous moment and the two reductions of actual rational points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-ordinary-anomalous-moment-and-the-two-reductions-of-actual-rational-points.md)。以下保留全部证明正文。

# The ordinary anomalous moment and the two reductions of actual rational points

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $P,Q$ two fixed independent rational points. Let $r$ be a sufficiently large split study prime. At any good split auxiliary $q$ with $r\mid q-1$ put
$$
       a=v_r(q-1),\qquad b=\max\{j:E[r^j]\subset E(\mathbf F_q)\}.
$$
In the anomalous case $r\mid\#E(\mathbf F_q)$ we have $1\le b\le a$ by the split CM action and the Weil pairing. The group $E(\mathbf F_q)/r^b$ is free of rank two over $\mathbf Z/r^b$. Let $d$ be the valuation truncated at $b$ of the determinant of the images of $P,Q$ in any basis. Let $t=\log_r|\Sha(E/\mathbf Q)[r^\infty]|$ allowing infinity. The integer $B_2(q)$ is the unaveraged quaternionic moment of [the ordinary full-depth test](../notes/2026-12-12-full-depth-divisibility-of-the-ordinary-integer-moment-with-no-regularity-test-on-the-auxiliary-prime.md).

**Theorem.** At every such anomalous prime,
$$
        \min\{v_r(B_2(q)),a,t+2b\}
                 =\min\{t+2d,a,t+2b\}.                            \tag{1}
$$
In particular, if $P,Q$ span $E(\mathbf F_q)/r$, then $\min(v_r(B_2(q)),a)=\min(t,a)$ at **every** depth. If $2b\ge a$ the full truncated valuation is read from just the displayed reductions and $t$, without any spanning assumption. The moment is a unit exactly when the original primary is zero and the two reductions span modulo $r$.

## The full mixed leading coefficient

The case $t=\infty$ follows from the ordinary full-depth test. Suppose $t<\infty$. Order the two CM places with the smaller valuation of Frobenius minus one first. This valuation is $b$ since the two projections of the rational Tate module give both CM roots. Impose strictness there and relaxation at its conjugate. Write $e$ for the length of the image of the original compact kernel under the first unramified localization. Denote the mixed kernel by $L'$ and take the basis $x,z$ of [the local two-point calculation](../notes/2026-12-12-a-local-two-point-determinant-evaluates-the-mixed-angular-derivative-through-the-full-invariant-depth.md). Its connecting entry for a primitive additive angular character modulo $r^a$ is $D=D_u(x,z)$. Write $v_rD=a$ if $D=0$ at that precision. We claim the stronger equality
$$
           \min(v_r B_2(q),a)=\min(t+2(b-e)+2v_rD,a).              \tag{2}
$$

Indeed work with the [minimal mixed alternating matrix](../notes/2026-12-12-a-strict-and-a-relaxed-place-give-an-integral-pfaffian-modulo-the-full-tame-norm-even-at-anomalous-conductors.md) before projection to the norm quotient, and use the variable $X=\sigma-1$ corresponding to $u$. Modulo $r^a$ through degree two both the cyclic relation and the norm relation vanish since $r>3$. Thus the principal ideal identity of the ordinary full-depth test holds in this truncated ring. The augmented matrix has nullity two. Its nonzero constant alternating blocks have upper entries with total valuation $t/2+b-e$, by [the exact change of length](../notes/2026-12-12-the-exact-change-of-the-original-compact-torsion-length-at-a-complementary-pair-of-cm-places.md). In the coefficient linear in $X$ of its Pfaffian every nonzero summand must use all these blocks and one derivative between the two free columns. Take the final two columns to be $x,z$, using a basis change on the primitive kernel.

For clarity, the derivative restricted to these columns is the connecting pairing up to a unit. In the notation $N=F_2 M-M^t F_2^t$ of the mixed presentation, terms differentiating $F_2$ vanish between kernel vectors. The first remaining term on $x,z$ is the pairing of $x$ with the defect of a lift of $z$; the second is the transposed value. The connecting pairing on the integral kernel is alternating by complementary cup duality, so their difference is twice that value up to sign. The deformation is exactly reduction to $X^2=0$ over $O/r^a$. The inverse-label Pfaffian has opposite linear coefficient. The two constant terms vanish and the unit of association has unit augmentation. Taking the quadratic coefficient proves (2).

## Identifying the local determinant

The compact unramified coordinates in the local two-point calculation reduce to the two rows of the rational-point determinant. Indeed good reduction identifies the $r$-adic completion of the local points with the $r$-primary part of the finite reduction group. Finite-field Kummer at depth $b$ identifies its quotient with Frobenius coinvariants on $E[r^b]$ since the Lang map is surjective on geometric points. Projection to the two CM lines gives the unramified coordinates, with the second transported by conjugation because both points are rational. All coordinate changes have unit determinant. Thus the local calculation gives
$$
                  \min\{b-e+v_rD,b\}=d .
$$
Truncating (2) also at $t+2b$ proves (1). The term $t+2b$ is essential in the inference from this local calculation: after cancellation of the determinant modulo $r^b$, higher digits of the global lifting form can still enter (2).
