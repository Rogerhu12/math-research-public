# R1705 — A primitive Pfaffian divides the first actual split moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-primitive-pfaffian-divides-the-first-actual-split-moment-and-bounds-the-original-residual-dimension.md)。以下保留全部证明正文。

# A primitive Pfaffian divides the first actual split moment and bounds the original residual dimension

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $k=\mathbf F_p$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $d=\dim S=2+n$ and $n=\dim\Sha(E/\mathbf Q)[p]$. Recall $n$ is even in this setting by the parity and finite alternating pairing used in [the all-length theorem](../notes/2026-12-10-all-original-primary-lengths-from-the-actual-heegner-derivatives-in-arbitrary-residual-dimension.md). Fix a volume form on $S$. Work on the direct sum $\mathcal X$ of the acyclic split characters, with the actual first nonzero moment $Y$ of degree $h\le(p-1)/2$ in [the split moment theorem](../notes/2026-12-10-the-first-nonzero-split-moment-as-a-single-polynomial-on-all-tame-directions.md).

Let $l_\chi$ be the first lifting row and $C_\chi$ the [quadratic alternating form](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md) on $L_\chi=\ker l_\chi$. On any finite space choose a homogeneous quadratic extension $\widetilde C$ to $S$. Define
$$
           \iota_{P(\chi)}\mathrm{vol}
                =l_\chi\wedge\widetilde C_\chi^{[n/2]}
                         \quad\text{in }\bigwedge^{d-1} S^\vee.      \tag{1}
$$
The bracket power is the Pfaffian exterior power, given by the principal Pfaffians of size $n$, with power zero equal to one. No factorial inversion is needed. Then there is a nonzero homogeneous **scalar polynomial** $A$ of even degree on these directions such that
$$
       \boxed{\qquad Y=A P,\qquad \deg P=n+1,\qquad
                    \min_{\chi\ne0} b(\chi)=n+\deg A.\qquad}         \tag{2}
$$
The polynomials are compatible on every finite set of directions. In particular at all the infinitely many study primes supplied by [the projected split traces](../notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md),
$$
               \dim\Sha(E/\mathbf Q)[p]\le
                  \min b(\chi)<(p-1)/2 .
$$
This bound uses $p\mid q-1$ on the initial conductors. For each such $p$, equality $\min b=n$ implies that at **every** rational direction the trace has order $n$ exactly when the first row is nonzero and the alternating form on its kernel has rank $n$. The assertion includes $n=0$.

## The polynomial line

If $l_\chi\ne0$, wedging with the row removes any ambiguity of extension from its kernel. If $l_\chi=0$ the expression vanishes for every extension. This is valid over the algebraic closure by the quadratic obstruction theorem, hence gives polynomial equality and compatibility. On a nonzero row the kernel has odd dimension $n+1$. By the normal form of alternating forms the vector $P$ is nonzero precisely for rank $n$, when it spans the radical inside $L_\chi$. At a rational point with $Y(\chi)\ne0$ the row is nonzero, and the [full differential theorem](../notes/2026-12-10-the-differential-of-the-minimum-split-trace-spans-the-original-selmer-group-and-determines-the-full-new-primary.md) shows that the level-three image is one-dimensional. Thus $P$ is nonzero there.

For the polynomial relation it is important to have the level-three lift of $Y$ at geometric points too. This follows directly from the induced Kummer class in the augmentation power $I^h$ in the first moment proof. The vanishing in the lower quotient has already been proved over $k$. Evaluation of the unique preimage at $\exp(t\chi)$ followed by division by $t^h$ modulo $t^3$ is defined after any finite scalar extension for every character vector there. It preserves the unramified and flat conditions by the coefficient maps over the unramified local splitting rings. Consequently $Y$ lies in the radical on the open subset where the row is nonzero, by the quadratic obstruction theorem. On any finite direction space containing the preceding rational nonzero value this gives $Y\wedge P=0$ identically, by the dense open set where $P\ne0$ over the algebraic closure.

## Removing the possible denominator

Take any finite coordinate subspace $U$ containing such a nonzero value and enough directions that $l:U\to S^\vee$ is onto. The latter are available by [the split prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md). We show that $U$ lies in a finite enlarged coordinate space $U'$ on which the entries of $P$ have no common nonconstant factor, even geometrically.

At any geometric point of $\mathbf P(U)$ with $l\ne0$, use a chart normalizing a nonzero entry of $l$ to one. Trivialize $L$ by the corresponding pivot. The derivative of the matrix of $C$ in directions in $\ker l$ of the linear row map, after adjoining finitely many fresh directions, surjects onto the space of alternating $(n+1)$-matrices. This is (1) of the quadratic obstruction theorem. Such derivatives stay in the chart with the pivot fixed. Surjectivity is open by the minors of the differential. The open subset $l\ne0$ of $\mathbf P(U)$ is quasi-compact, so finitely many enlargements suffice simultaneously there. Take $U'$ containing them all. At each of these points the map on the chart of $\mathbf P(U')$ to the affine space of alternating matrices is smooth by the Jacobian criterion.

For $n\ge2$, matrices there of rank at most $n-2$ form a locus of codimension at least three. Indeed choose a three-plane in the radical, with $3(n-2)$ parameters, and an arbitrary alternating form on the quotient of dimension $n-2$. This incidence variety has dimension $\binom{n+1}{2}-3$. For $n=0$ the rank-drop locus is empty. Thus around every point of $\mathbf P(U)$ off $l=0$ the simultaneous zero locus of the coordinates of $P$ inside $\mathbf P(U')$ has codimension at least three or is empty, by smooth pullback.

A common homogeneous irreducible factor of positive degree on $U'$ cannot vanish identically on $U$ since there is a point of $U$ with $P\ne0$. Its restriction to $U$ would cut out a nonempty projective hypersurface, since $\dim U\ge d\ge2$. This cannot be contained in the linear locus $l=0$, of codimension $d$ on $U$ when nonempty. At an intersection point with $l\ne0$ the corresponding hypersurface in $\mathbf P(U')$ contradicts the codimension just proved. This rules out all common factors. This argument allows primes much smaller than the number of variables, and does not use rational interpolation beyond the degree range of the first moment.

Over the fraction field on $U'$ the vector identity gives $Y=A P$ for a rational function $A$. Unique factorization and the absence of a common factor show that $A$ is polynomial. It has coefficients in $k$ by uniqueness. It is homogeneous of degree $h-(n+1)$, necessarily nonnegative and even. Restricting to $U$ gives the same polynomial there for every such enlargement by uniqueness on $U$. Taking larger $U$ containing any prescribed finite set gives compatibility on the direct sum. This proves (2). The equality statement follows from a nonzero constant $A$ and the rank criterion in (1).

The scalar in (2) measures excess order at the first surviving residual moment. It is distinct from the original integral first-derivative scalar. In particular even the equality case with $n>0$ permits the first derivative to vanish modulo $p$.
