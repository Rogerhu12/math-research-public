# R2430 — The same integral scalar at every ordinary conductor including the anomalous ones

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-same-integral-scalar-at-every-ordinary-conductor-including-the-anomalous-ones.md)。以下保留全部证明正文。

# The same integral scalar at every ordinary conductor including the anomalous ones

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, two independent rational points $P,Q$ and a sufficiently large split study prime $r$. Work on one CM line with a fixed generator and the conjugate coefficient multiplication into the Tate twist. Use the actual unaveraged $B_2(q)$ of [the full-depth test](../notes/2026-12-12-full-depth-divisibility-of-the-ordinary-integer-moment-with-no-regularity-test-on-the-auxiliary-prime.md). We use the primitive additive angular character dual to the label generator in the moment, with either simultaneous Artin convention.

For regular conductors write $D_\ell$ for the first-order connecting pairing on $P,Q$ in this CM line normalization. Let $\gamma^\circ_r$ be the unique scalar satisfying
$$
       B_2(\ell)=(a_\ell-2)\gamma^\circ_r D_\ell^2
                                  \pmod{r^{v_r(\ell-1)}} .          \tag{1}
$$
It exists by [the common scalar theorem](../notes/2026-12-12-one-integral-point-pairing-scalar-for-every-quadratic-coefficient-of-the-true-quaternionic-sums.md): changing from its rational pairing to this one multiplies by a fixed unit independent of the conductor, as seen by the two CM projections there. Its valuation is the length of the entire original usual primary, with infinite length interpreted by $\gamma^\circ_r=0$.

Let $q$ be **any** good split conductor with $a=v_r(q-1)>0$. Use strictness at $\mathfrak q$, relaxation at its conjugate, writing $\alpha$ for arithmetic Frobenius on the chosen line at $\mathfrak q$. Put $b=v_r(\alpha-1)$, and let $e$ be the length of the unramified image of the **point plane** there. Choose an adapted basis $P_0,Q_0$ of that plane with determinant one relative to $P,Q$, with $Q_0$ mapping to zero and $P_0$ generating the image. Put
$$
        D'_q=D_{\rm mix}(r^eP_0,Q_0),\qquad
        J_q=\frac{1-\alpha}{r^e}D'_q\ \in O/r^a
$$
using the [strict connecting pairing](../notes/2026-12-12-a-local-two-point-determinant-evaluates-the-mixed-angular-derivative-through-the-full-invariant-depth.md). It is defined on these classes also in the presence of additional compact classes. The factor preceding $D'_q$ is integral since $e\le b$. A different adapted basis induces determinant one on the strict point sublattice, so the value is unchanged.

**Theorem.** At every such conductor, with the very same scalar as in (1),
$$
                      B_2(q)=\gamma^\circ_r\alpha^{-1}J_q^2
                                            \pmod {r^a}.           \tag{2}
$$
For regular $q$ the identity $(1-\alpha)^2/\alpha\equiv a_q-2$ recovers (1). An equality up to units at each anomalous $q$ would not imply (2).

## Comparing the two actual determinant lines before truncating the conductor trace

If the original primary is infinite, (2) follows from the full-depth test. Suppose it is finite and put $t=v_r\gamma^\circ_r$. Use a second, regular prime $\ell$ as in the transverse construction of the full-depth test. Demand $D_\ell$ a unit as well as invertibility on the whole residual space. These conditions are compatible with prescribing the class $x$ of $\mathfrak q$ to generate the cyclic quotient at $\ell$: take a symplectic matrix with the first pair $P,Q$ in the alternating prescription over the fixed radical fiber.

Use a cyclic quotient of order $r^B$ at $\ell$, with $B$ arbitrarily large. Write $Y$ for its augmentation coordinate and use $X$ at $q$. The image $x$ is $(1+Y)^u$ with $r\nmid u$. Take the mixed alternating presentation at $q,\ell$ of [the complementary determinant](../notes/2026-12-12-a-strict-and-a-relaxed-place-give-an-integral-pfaffian-modulo-the-full-tame-norm-even-at-anomalous-conductors.md) and write $W'=P'P'^\iota$ for its Pfaffian times the inverse-label Pfaffian. Use $W$ for the analogous product of the usual presentation at $\ell$. Set $W'_0=W'|_{X=0}$ over the **full** $\ell$-algebra, before imposing the $q$-norm relation. In this algebra there is an exact equality
$$
              (W'_0)^2=V_2\big((1-\alpha x)(1-\alpha/x)W\big)^2       \tag{3}
$$
for a unit $V_2$. Indeed compare the two projected complexes via the two local triangles of [the change-of-length calculation](../notes/2026-12-12-the-exact-change-of-the-original-compact-torsion-length-at-a-complementary-pair-of-cm-places.md). Raising the condition at $\bar{\mathfrak q}$ contributes the singular differential with scalar $1-(\alpha x)^{-1}$ since $\beta=q/\alpha$. Imposing strictness at $\mathfrak q$ contributes the unramified differential $1-\alpha x$ shifted from degrees zero and one into degrees one and two. Thus the mixed determinant is associated to $(1-\alpha x)^2$ times the usual one. Choosing the opposite Artin conventions just inverts $x$. The comparison follows in free bases from the two triangles; one can equally trivialize the local pairs over every characteristic-zero character, where both scalars are nonzero by the absolute values of the Weil roots. Taking the inverse-label product gives (3).

Fix $n>a+t+2e$, and in the following comparisons choose all truncation lengths first, then $B$ sufficiently large. In the truncated $Y$-algebra modulo $r^n$ one can remove the square in (3) to any prescribed lower degree, giving
$$
             W'_0=V(1-\alpha x)(1-\alpha/x)W .                    \tag{4}
$$
Here and below units may be taken over a common finite unramified coefficient extension. Indeed $W$ has order $s$ modulo $r$ for $s=\dim\operatorname{Sel}_r(E/\mathbf Q)$ by integral cancellation and the optimal valuation at $\ell$. The product on the right before $V$ has order $d=s$ for regular $q$ and $d=s+2$ otherwise. Take a square root of $V_2$, choose its sign by the residual leading coefficient and apply the nilpotent coefficient cancellation of [the unsquared ideal proof](../notes/2026-12-12-an-unsquared-integral-toric-ideal-and-lossless-moments-at-all-regular-angular-conductors.md). Each nilpotent step costs at most $d$ degrees.

## Calibrating the projection unit

Use $A$ for the toric sum at conductor $q\ell$, $A_\ell$ at $\ell$. By the same cancellation in the proof of the full-depth test,
$$
            A=U' W'\pmod{\nu_q,r^a},\qquad A_\ell=U W              \tag{5}
$$
through any prescribed lower degree in $Y$. Here $\nu_q$ is the full norm element at $q$. The second equality holds in the full cyclic group ring. For the first equality, in the proof with $Y$ as the fresh coordinate simply retain more than the constant after cancellation. In particular we can project $X=0$ modulo $r^a$. On that projection the conductor trace of $A$ is $F A_\ell$ with $F=a_q-x-x^{-1}$. As $\alpha\beta=q$ and $q=1\bmod r^a$,
$$
                 (1-\alpha x)(1-\alpha/x)=\alpha F\bmod r^a .
$$
Equations (4) and (5) give $(U-\alpha U'_0 V)FW=0$ over the truncation modulo $r^a$, where $U'_0$ denotes $X=0$. Since $FW$ has residual order $d$, the same coefficient cancellation gives
$$
                      U(0)=\alpha U'(0,0)V(0)\pmod{r^a}.         \tag{6}
$$
For example, let $h$ kill the maximal ideal by its $h$th power in the finite coefficient ring $O[G_q]/(\nu_q,r^a)$. It suffices to start all truncations through degree $(n+h+a+5)(s+2)$ and choose $B$ so the cyclic relation at $\ell$ vanishes through this degree modulo $r^n$, with $\varphi(r^B)$ larger than the truncation. The two square removals are parallel and the last cancellation follows them. This proves (6) even when $F(0)=0\bmod r^a$.

## The two free columns

The quadratic parts of $W'$ and $W$ are, respectively,
$$
                C'(D'_q X+r^eD_\ell Y)^2,\qquad C D_\ell^2 Y^2 .    \tag{7}
$$
The first is read modulo $r^a$ on the two coordinates, and through $r^n$ on the $Y$ axis of the **unquotiented** mixed presentation. The second is read through $r^n$. Here $C,C'$ are the squares of the constant-block products with the common inversion sign and the fixed paired row factors absorbed. Their valuations are $t,t+2(b-e)$ by the mixed length formula. Formula (7) follows by taking the linear Pfaffian term on the two compact columns as in [the anomalous moment calculation](../notes/2026-12-12-the-ordinary-anomalous-moment-and-the-two-reductions-of-actual-rational-points.md). Its row normalization is common to directions since it uses the constant duality on the same two columns.

For the $Y$ entry in the mixed complex, the twist is unramified at the two places over $q$. The mixed pairing on the strict point sublattice then agrees with the usual one restricted to this sublattice. To verify this, map both complexes to the one with the unrestricted condition at $\bar{\mathfrak q}$ and usual at $\mathfrak q$. On the testing side use the dual of this latter complex, strict at $\mathfrak q$ and usual at $\bar{\mathfrak q}$. Both test classes come from it. Connecting maps commute with the two maps, which exist also on the deformation since it is unramified at $q$. Naturality of the duality pairing therefore gives equal values. The determinant of the strict lattice basis in the ordinary one is $r^e$. This proves the factor in (7) even at the higher precision.

Taking the quadratic coefficient in (4) gives
$$
          C'r^{2e} D_\ell^2=V(0)(1-\alpha)^2 C D_\ell^2\bmod r^n .
$$
Since $D_\ell$ is a unit we obtain $C'=V(0)((1-\alpha)/r^e)^2 C$ modulo $r^a$. In (5) the coefficient on the $Y$ axis of $A_\ell$ gives $U(0)C=(a_\ell-2)\gamma^\circ_r$ by (1). The coefficient on the $X$ axis of $A$ gives $(a_\ell-2)B_2(q)=U'(0,0)C'(D'_q)^2$ by the trace at $\ell$ and the vanishing lower terms. The norm relation at $q$ is zero through degree two modulo $r^a$. Substitute (6) and cancel the regular unit $a_\ell-2$ to prove (2).

When $\alpha\equiv1\bmod r^a$, the strict null homotopy computation of the local two-point calculation identifies $J_q$ up to sign with the two-row determinant modulo $r^a$ in compatible Tate coordinates. Indeed the local term is $r^e w/(\alpha-1)$ times the second evaluation, paired with the primitive tame character. Use the coefficient generator identifying the tame invariant pairing with evaluation, or include its unit in the second row. The assertion holds first through depth $\min(e,a)$ for $D'_q$, sufficient after multiplying by $(1-\alpha)/r^e$ since $b\ge a$. Thus the same scalar calibrates the square of this local determinant at a totally split division level.
